"""Saved-screen selection never asks a model to choose or rerank a name."""

import json
import shutil
import sys
from pathlib import Path

import pytest

from equity_research_crewai import one_desk
from test_one_desk import prepared_run, registry


def saved_screen(tmp_path, *, empty=False, ticker="TEST"):
    folder = tmp_path / "seeker"
    folder.mkdir()
    report = folder / "report.md"
    rows = "- None.\n" if empty else "- Synthetic Top | 1 point\n- Synthetic Second | 99 points\n"
    report.write_text("Run date: synthetic\n\n## Ranked\n" + rows + "\n## Watch\n- Synthetic Watch | 100 points\n\nscreens, not recommendations\n")
    path = registry(folder, include=True)
    payload = json.loads(path.read_text())
    payload["included_distributions"][0].update({"child": "Synthetic Top", "child_ticker": ticker})
    path.write_text(json.dumps(payload))
    return report, path


def test_selects_first_saved_rank_without_rescoring(tmp_path):
    report, reg = saved_screen(tmp_path)
    ticker, metadata = one_desk.select_screen(report, reg)
    assert ticker == "TEST"
    assert metadata["selected_company"] == "Synthetic Top"
    assert metadata["screen_empty"] is False
    assert len(metadata["seeker_report_sha256"]) == 64


def test_empty_screen_requires_an_explicit_fallback(tmp_path):
    report, reg = saved_screen(tmp_path, empty=True)
    with pytest.raises(ValueError, match="screen is empty"):
        one_desk.select_screen(report, reg)
    ticker, metadata = one_desk.select_screen(report, reg, fallback="other")
    assert ticker == "OTHER"
    assert metadata["screen_empty"] is True


def test_missing_top_ticker_does_not_choose_a_different_name(tmp_path):
    report, reg = saved_screen(tmp_path, ticker="")
    with pytest.raises(ValueError, match="no valid saved ticker"):
        one_desk.select_screen(report, reg, fallback="OTHER")


def test_incomplete_report_is_refused(tmp_path):
    report, reg = saved_screen(tmp_path)
    report.write_text("## Ranked\n- Synthetic Top | 1 point\n")
    with pytest.raises(ValueError, match="incomplete"):
        one_desk.select_screen(report, reg)


def test_screen_cli_routes_selected_ticker_and_saves_pick(tmp_path, monkeypatch):
    from equity_research_crewai.full_worksheet import HUMAN_CONFIG, HUMAN_PERSONA
    report, reg = saved_screen(tmp_path)
    source = prepared_run(tmp_path)
    calls = []
    def fresh(ticker, peers, run, started_at):
        calls.append((ticker, peers))
        assert (run / "pick.json").exists()
        shutil.copytree(source, run, dirs_exist_ok=True)
        return run
    monkeypatch.setattr(one_desk, "REPOSITORY_ROOT", tmp_path)
    monkeypatch.setattr(one_desk, "_fresh_agent_run", fresh)
    monkeypatch.setattr(one_desk, "build_full_worksheet", lambda run, *args: run / "worksheet.md")
    monkeypatch.setattr(sys, "argv", ["one_desk", "screen", "--seeker-report", str(report), "--output-root", str(tmp_path / "runs"), "--stamp", "screen_test", "--peers", "AAA,BBB", "--persona-file", str(HUMAN_PERSONA), "--worksheet-config", str(HUMAN_CONFIG)])
    one_desk.main()
    assert calls == [("TEST", ["AAA", "BBB"])]
    run = tmp_path / "runs/desk_TEST_screen_test"
    pick = json.loads((run / "pick.json").read_text())
    assert pick["ticker"] == "TEST"
    assert pick["selection"] == "top ranked name from saved seeker report"
    assert pick["model_selected_ticker"] is False
    assert (run / "registry.json").read_bytes() == reg.read_bytes()
    assert (run / "report.md").exists()


def test_screen_cannot_replace_replay_pick(tmp_path, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["one_desk", "screen", "--replay", str(tmp_path)])
    with pytest.raises(SystemExit, match="saved ticker and pick"):
        one_desk.main()


def test_latest_report_uses_saved_time_instead_of_clone_file_times(tmp_path, monkeypatch):
    monkeypatch.setattr(one_desk, "REPOSITORY_ROOT", tmp_path)
    for folder, stamp in (("seeker_z", "2030-01-01T12:00:00+00:00"), ("seeker_a", "2030-02-01T12:00:00+00:00")):
        path = tmp_path / "week04/runs" / folder
        path.mkdir(parents=True)
        (path / "report.md").write_text(f"Run time: {stamp}\n")
    assert one_desk.latest_seeker_report().parent.name == "seeker_a"
