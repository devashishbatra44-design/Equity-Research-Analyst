"""The fresh team runs inside the dated folder and its measured team part."""

import json
import shutil
from datetime import datetime, timezone

import pytest

from equity_research_crewai import main, one_desk
from test_one_desk import prepared_run, registry, write_json


def test_fresh_team_has_one_folder_frozen_inputs_and_real_timings(tmp_path, monkeypatch):
    source = prepared_run(tmp_path)
    clock = [0.0]
    monkeypatch.setattr(one_desk.time, "perf_counter", lambda: clock[0])
    started = datetime(2030, 1, 2, 3, 4, 5, tzinfo=timezone.utc)
    def team(run, started_at):
        assert started_at == started.isoformat()
        for name in ("pick.json", "screen.md", "registry.json", "HUMAN_INVESTOR_PERSONA.md", "frozen_numeric_config.json"):
            assert (run / name).exists()
        clock[0] += 42
        shutil.copytree(source, run, dirs_exist_ok=True)
        return run
    monkeypatch.setattr(one_desk, "build_full_worksheet", lambda run, *a: run / "worksheet.md")
    result = one_desk.run_prepared_desk(ticker="TEST", source_run=None, output_root=tmp_path / "out", registry_path=registry(tmp_path), team_runner=team, started_at=started)
    assert result.run_folder.name == "desk_TEST_20300102_030405"
    assert result.timings_seconds["team"] == 42
    record = json.loads((result.run_folder / "one_desk_manifest.json").read_text())
    assert record["command_started_at"] == started.isoformat()
    assert record["source_run"] == "same joined run folder"
    assert record["new_fetches"] is None
    assert len(list((tmp_path / "out").iterdir())) == 1


def test_fresh_team_failure_keeps_one_folder_and_names_part(tmp_path):
    def fail(run, started):
        (run / "evidence.txt").write_text("Partial synthetic evidence")
        raise RuntimeError("synthetic team failure")
    with pytest.raises(RuntimeError, match="Part 'team' failed"):
        one_desk.run_prepared_desk(ticker="TEST", source_run=None, output_root=tmp_path / "out", registry_path=registry(tmp_path), team_runner=fail, stamp="failed")
    run = tmp_path / "out/desk_TEST_failed"
    assert (run / "evidence.txt").exists()
    assert (run / "one_desk_failure.json").exists()
    assert not (run / "one_desk_manifest.json").exists()


def test_flow_directs_data_subprocess_into_requested_folder(tmp_path, monkeypatch):
    run = tmp_path / "joined"
    run.mkdir()
    calls = []
    def data(command, **kwargs):
        calls.append(command)
        write_json(run / "manifest.json", {"main_ticker": "TEST", "arguments": {}, "filings": {}})
    monkeypatch.setattr(main.subprocess, "run", data)
    flow = main.EquityResearchTeamFlow()
    flow.state.ticker = "TEST"
    flow.state.output_run = str(run)
    flow.state.started_at = "2030-01-02T03:04:05+00:00"
    assert flow.run_steps() == str(run)
    assert calls[0][calls[0].index("--run-folder") + 1] == str(run)
    assert calls[0][calls[0].index("--started-at") + 1] == flow.state.started_at


def test_changed_structured_worksheet_is_refused_by_saved_hash(tmp_path):
    source = prepared_run(tmp_path)
    first = one_desk.run_prepared_desk(ticker="TEST", source_run=source, output_root=tmp_path / "first", registry_path=registry(tmp_path))
    worksheet = first.run_folder / "worksheet.json"
    worksheet.write_text(worksheet.read_text() + "\n")
    with pytest.raises(ValueError, match="worksheet.json.*SHA-256"):
        one_desk.run_prepared_desk(ticker="TEST", source_run=first.run_folder, output_root=tmp_path / "replay", replay=True)


def test_failed_manager_cannot_be_hidden_by_a_passing_verifier(tmp_path):
    source = prepared_run(tmp_path)
    write_json(source / "manager_review.json", {"status": "failed_after_one_retry"})
    with pytest.raises(RuntimeError, match="Strategy Manager did not pass"):
        one_desk.run_prepared_desk(ticker="TEST", source_run=source, output_root=tmp_path / "out", registry_path=registry(tmp_path))


def test_existing_replay_folder_is_refused_without_changing_files(tmp_path):
    source = prepared_run(tmp_path)
    existing = tmp_path / "out/desk_TEST_existing"
    existing.mkdir(parents=True)
    sentinel = existing / "preserve.txt"
    sentinel.write_text("Existing evidence")
    with pytest.raises(FileExistsError):
        one_desk.run_prepared_desk(ticker="TEST", source_run=source, output_root=tmp_path / "out", registry_path=registry(tmp_path), stamp="existing", replay=True)
    assert sentinel.read_text() == "Existing evidence"
    assert list(existing.iterdir()) == [sentinel]


def test_explicit_human_inputs_are_frozen_before_fresh_team(tmp_path):
    from equity_research_crewai.full_worksheet import HUMAN_CONFIG
    persona = tmp_path / "approved-persona.md"
    persona.write_text("Human supplied synthetic persona.")
    config = tmp_path / "approved-config.md"
    config.write_bytes(HUMAN_CONFIG.read_bytes())
    def team(run, started):
        assert (run / "HUMAN_INVESTOR_PERSONA.md").read_text() == persona.read_text()
        assert (run / "HUMAN_WORKSHEET_CONFIG.md").read_bytes() == config.read_bytes()
        assert (run / "frozen_numeric_config.json").exists()
        raise RuntimeError("synthetic stop after checking inputs")
    with pytest.raises(RuntimeError, match="synthetic stop"):
        one_desk.run_prepared_desk(ticker="TEST", source_run=None, output_root=tmp_path / "out", registry_path=registry(tmp_path), team_runner=team, persona_file=persona, config_file=config)


def test_replay_cannot_replace_human_inputs(tmp_path):
    with pytest.raises(ValueError, match="only valid for a fresh run"):
        one_desk.run_prepared_desk(ticker="TEST", source_run=tmp_path, replay=True, persona_file=tmp_path / "new.md")


def test_fresh_failed_manager_stops_before_persona(tmp_path, monkeypatch):
    source = prepared_run(tmp_path)
    def team(run, started):
        shutil.copytree(source, run, dirs_exist_ok=True)
        write_json(run / "manager_review.json", {"status": "failed_after_one_retry"})
        return run
    def refuse(*a):
        pytest.fail("Worksheet must not run after team refusal")
    monkeypatch.setattr(one_desk, "build_full_worksheet", refuse)
    with pytest.raises(RuntimeError, match="Part 'team' failed.*Strategy Manager"):
        one_desk.run_prepared_desk(ticker="TEST", source_run=None, output_root=tmp_path / "out", registry_path=registry(tmp_path), team_runner=team)
