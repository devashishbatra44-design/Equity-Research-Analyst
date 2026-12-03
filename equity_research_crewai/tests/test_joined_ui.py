"""Streamlit wiring tests use a synthetic subprocess, never an actual model."""

import io
import json
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from equity_research_crewai import ui


def fake_backend(tmp_path, monkeypatch, *, fail=False):
    monkeypatch.setattr(ui, "REPOSITORY_ROOT", tmp_path)
    run = tmp_path / "week05/runs/desk_TEST_ui"
    run.mkdir(parents=True, exist_ok=True)
    (run / "report.md").write_text("# Synthetic joined final report\n\nView: not computed.\n")
    (run / "one_desk_manifest.json").write_text(json.dumps({"status": "success"}))
    calls = []
    def popen(command, **kwargs):
        calls.append(command)
        class Process:
            stdout = io.StringIO(f"Part: screen | seconds: 0.001\nFinal report: {run / 'report.md'}\n")
            def wait(self):
                return 1 if fail else 0
        return Process()
    monkeypatch.setattr(ui.subprocess, "Popen", popen)
    return calls


def app():
    return AppTest.from_string("from equity_research_crewai.ui import render_joined_desk\nrender_joined_desk()", default_timeout=15).run()


def test_page_runs_joined_command_and_displays_final_report(tmp_path, monkeypatch):
    calls = fake_backend(tmp_path, monkeypatch)
    page = app()
    page.text_input(key="joined_ticker").set_value("test")
    page.button[0].click().run()
    assert not page.exception
    assert calls[0][1:4] == ["-m", "equity_research_crewai.one_desk", "TEST"]
    assert "--price" not in calls[0]
    assert any("Synthetic joined final report" in item.value for item in page.markdown)
    page.run()
    assert any("Synthetic joined final report" in item.value for item in page.markdown)


def test_page_screen_mode_runs_the_same_joined_command(tmp_path, monkeypatch):
    calls = fake_backend(tmp_path, monkeypatch)
    page = app()
    page.radio[0].set_value("Latest saved screen").run()
    page.button[0].click().run()
    assert not page.exception
    assert calls[0][3] == "screen"


def test_explicit_saved_screen_inputs_reach_the_joined_command(tmp_path, monkeypatch):
    calls = fake_backend(tmp_path, monkeypatch)
    page = app()
    page.radio[0].set_value("Latest saved screen").run()
    page.text_input(key="joined_seeker_report").set_value("saved/report.md")
    page.text_input(key="joined_registry").set_value("saved/registry.json")
    page.button[0].click().run()
    assert not page.exception
    assert calls[0][3:] == ["screen", "--seeker-report", "saved/report.md", "--registry", "saved/registry.json"]


def test_screen_paths_do_not_replace_ticker_or_replay_inputs():
    command = ui.joined_command("Offline replay", saved_run="saved/run", seeker_report="ignored.md", registry="ignored.json")
    assert command[3:] == ["--replay", "saved/run"]
    command = ui.joined_command("Ticker", ticker="FDXF", seeker_report="ignored.md", registry="ignored.json")
    assert command[3:] == ["FDXF"]


def test_page_passes_both_explicit_approved_input_files(tmp_path, monkeypatch):
    calls=fake_backend(tmp_path, monkeypatch)
    page=app()
    page.text_input(key='joined_ticker').set_value('OTHER')
    page.text_input(key='joined_persona_file').set_value('approved/persona.md')
    page.text_input(key='joined_worksheet_config').set_value('approved/config.md')
    page.button[0].click().run()
    assert not page.exception
    assert calls[0][3:]==['OTHER','--persona-file','approved/persona.md','--worksheet-config','approved/config.md']


def test_page_refuses_a_partial_input_pair_without_starting_process(tmp_path, monkeypatch):
    calls=fake_backend(tmp_path, monkeypatch)
    page=app()
    page.text_input(key='joined_ticker').set_value('OTHER')
    page.text_input(key='joined_persona_file').set_value('approved/persona.md')
    page.button[0].click().run()
    assert page.error
    assert calls==[]


def test_page_replay_mode_and_failure_never_show_success_report(tmp_path, monkeypatch):
    calls = fake_backend(tmp_path, monkeypatch, fail=True)
    page = app()
    page.radio[0].set_value("Offline replay").run()
    page.text_input(key="joined_saved_run").set_value("week05/runs/saved")
    page.button[0].click().run()
    assert not page.exception
    assert calls[0][3:] == ["--replay", "week05/runs/saved"]
    assert page.error
    assert not any("Synthetic joined final report" in item.value for item in page.markdown)


def test_empty_ticker_does_not_start_a_subprocess(tmp_path, monkeypatch):
    calls = fake_backend(tmp_path, monkeypatch)
    page = app()
    page.button[0].click().run()
    assert page.error
    assert calls == []


def test_report_path_cannot_point_outside_run_folder(tmp_path, monkeypatch):
    monkeypatch.setattr(ui, "REPOSITORY_ROOT", tmp_path)
    with pytest.raises(RuntimeError, match="inside the desk run folders"):
        ui._joined_report(tmp_path / "private.md")


def test_failed_second_run_clears_the_previous_success_report(tmp_path, monkeypatch):
    fake_backend(tmp_path, monkeypatch)
    page = app()
    page.text_input(key="joined_ticker").set_value("test")
    page.button[0].click().run()
    assert any("Synthetic joined final report" in item.value for item in page.markdown)
    fake_backend(tmp_path, monkeypatch, fail=True)
    page.button[0].click().run()
    assert page.error
    assert not any("Synthetic joined final report" in item.value for item in page.markdown)


def test_full_page_renders_joined_controls_and_keeps_legacy_team_available():
    page = AppTest.from_file(str(Path(ui.__file__)), default_timeout=25).run()
    assert not page.exception
    labels = [button.label for button in page.button]
    assert "Run joined desk" in labels
    assert "Run agent team" in labels
