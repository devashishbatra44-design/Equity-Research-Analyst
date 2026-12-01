"""Synthetic data-step checks for the coordinator's one-folder contract."""

import json
from datetime import datetime

import pytest

from week02 import desk_steps


def stub_data_steps(monkeypatch):
    monkeypatch.setattr(desk_steps, "load_sec_user_agent", lambda: "Synthetic test")
    monkeypatch.setattr(desk_steps, "SECClient", lambda *a: object())
    monkeypatch.setattr(desk_steps, "resolve_ticker", lambda *a: desk_steps.Company(ticker="TEST", name="Synthetic Company", cik=1))
    monkeypatch.setattr(desk_steps, "validate_complete_run", lambda *a: [])


def test_data_steps_use_the_coordinator_folder_and_start_time(tmp_path, monkeypatch):
    stub_data_steps(monkeypatch)
    run = tmp_path / "joined"
    run.mkdir()
    (run / "pick.json").write_text('{"ticker":"TEST"}')
    folders = []
    monkeypatch.setattr(desk_steps, "execute_step", lambda number, client, company, args, folder, manifest: folders.append(folder))
    started = "2030-01-02T03:04:05+00:00"
    assert desk_steps.main(["TEST", "--run-folder", str(run), "--started-at", started]) == 0
    manifest = json.loads((run / "manifest.json").read_text())
    assert manifest["local_run_time"] == started
    assert folders == [run] * 6
    assert len(list(tmp_path.iterdir())) == 1


def test_data_steps_refuse_existing_evidence(tmp_path, monkeypatch):
    stub_data_steps(monkeypatch)
    (tmp_path / "facts.json").write_text("Keep this evidence")
    assert desk_steps.main(["TEST", "--run-folder", str(tmp_path)]) == 1
    assert (tmp_path / "facts.json").read_text() == "Keep this evidence"


def test_coordinator_folder_cannot_be_used_as_single_step_target(tmp_path):
    with pytest.raises(SystemExit):
        desk_steps.main(["TEST", "--run-folder", str(tmp_path), "--step", "2"])
