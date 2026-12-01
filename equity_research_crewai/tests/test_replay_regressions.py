"""Regressions from the independent November 30 clean-clone audit."""

import json
import hashlib
import socket
import shutil
import subprocess
from pathlib import Path

import pytest

from equity_research_crewai.full_worksheet import copy_human_inputs
from equity_research_crewai.one_desk import _extract_view, _team_hook_errors, run_prepared_desk, verify_saved_outputs
from test_one_desk import prepared_run, registry, write_json


def test_saved_frozen_config_and_human_files_are_not_overwritten(tmp_path):
    source = prepared_run(tmp_path)
    originals = {
        "HUMAN_WORKSHEET_CONFIG.md": "Original approved configuration\n",
        "HUMAN_INVESTOR_PERSONA.md": "Original approved persona\n",
        "frozen_numeric_config.json": '{"stress_multiple": "7", "low_value_usd_per_share": "0.3"}\n',
    }
    for name, content in originals.items():
        (source / name).write_text(content)
    copy_human_inputs(source)
    assert all((source / name).read_text() == content for name, content in originals.items())


def test_structured_verifier_failure_cannot_hide_behind_passing_header(tmp_path):
    source = prepared_run(tmp_path)
    write_json(source / "verifier_output.json", {"code_marks": [{"claim": "Insight", "mark": "Wrong"}]})
    errors = _team_hook_errors(source, (source / "verified_report.md").read_text())
    assert errors == ["team verifier contains 1 non-passing marks"]


def test_real_run_with_empty_worksheet_claims_is_refused(tmp_path):
    source = prepared_run(tmp_path)
    write_json(source / "facts.json", {"concepts": {}})
    with pytest.raises(RuntimeError, match="no numeric claims"):
        run_prepared_desk(ticker="TEST", source_run=source, output_root=tmp_path / "out", registry_path=registry(tmp_path))


def test_offline_replay_preserves_report_inputs_and_never_uses_global_inputs(tmp_path, monkeypatch):
    def refuse(*args, **kwargs):
        raise AssertionError("Replay attempted network access")

    monkeypatch.setattr(socket.socket, "connect", refuse)
    monkeypatch.setattr(socket, "getaddrinfo", refuse)
    source = prepared_run(tmp_path)
    first = run_prepared_desk(ticker="TEST", source_run=source, output_root=tmp_path / "first", registry_path=registry(tmp_path))
    before = {p.name: p.read_bytes() for p in first.run_folder.iterdir() if p.is_file()}
    second = run_prepared_desk(ticker="TEST", source_run=first.run_folder, output_root=tmp_path / "second", registry_path=tmp_path / "absent-global-registry", replay=True)
    assert second.report_path.read_bytes() == first.report_path.read_bytes()
    for name in ("frozen_numeric_config.json", "HUMAN_WORKSHEET_CONFIG.md", "pick.json", "screen.json", "registry.json"):
        assert (second.run_folder / name).read_bytes() == before[name]
    assert all((first.run_folder / name).read_bytes() == content for name, content in before.items())


def test_stale_joined_report_is_refused_instead_of_silently_changed(tmp_path):
    source = prepared_run(tmp_path)
    first = run_prepared_desk(ticker="TEST", source_run=source, output_root=tmp_path / "first", registry_path=registry(tmp_path))
    with (first.run_folder / "report.md").open("a") as stream:
        stream.write("Unrecorded change\n")
    with pytest.raises(RuntimeError, match="Saved report is inconsistent"):
        run_prepared_desk(ticker="TEST", source_run=first.run_folder, output_root=tmp_path / "second", replay=True)


def test_missing_saved_worksheet_never_triggers_a_persona_call_on_replay(tmp_path):
    source = prepared_run(tmp_path)
    first = run_prepared_desk(ticker="TEST", source_run=source, output_root=tmp_path / "first", registry_path=registry(tmp_path))
    (first.run_folder / "worksheet.json").unlink()
    with pytest.raises(RuntimeError, match="Offline replay requires"):
        run_prepared_desk(ticker="TEST", source_run=first.run_folder, output_root=tmp_path / "second", replay=True)


def test_full_worksheet_view_takes_precedence_and_decimal_is_not_truncated():
    view, deciding = _extract_view("Judgment: qualitative only.\nLow value: 18.75 USD/share.\nView: passes the frozen rules.\n")
    assert view == "passes the frozen rules"
    assert deciding == "18.75 USD/share"


def test_persona_digest_detects_changes_without_the_original_machine(tmp_path):
    source = prepared_run(tmp_path)
    first = run_prepared_desk(ticker="TEST", source_run=source, output_root=tmp_path / "first", registry_path=registry(tmp_path))
    # Remove references to the original machine to model a clean clone.
    manifest = json.loads((first.run_folder / "one_desk_manifest.json").read_text())
    manifest["source_run"] = "missing-on-this-machine"
    manifest["worksheet_run"] = "missing-on-this-machine"
    write_json(first.run_folder / "one_desk_manifest.json", manifest)
    (first.run_folder / "persona_output.md").write_text("Changed persona result\n")
    assert any("SHA-256" in error for error in verify_saved_outputs(first.run_folder).errors)


def test_windows_text_writes_do_not_change_report_or_component_bytes(tmp_path, monkeypatch):
    original = Path.write_text

    def windows_write_text(path, data, encoding=None, errors=None, newline=None):
        if newline is None:
            data = data.replace("\r\n", "\n").replace("\n", "\r\n")
        return original(path, data, encoding=encoding, errors=errors, newline="")

    monkeypatch.setattr(Path, "write_text", windows_write_text)
    source = prepared_run(tmp_path)
    reg = registry(tmp_path)
    first = run_prepared_desk(ticker="TEST", source_run=source, output_root=tmp_path / "first", registry_path=reg)
    second = run_prepared_desk(ticker="TEST", source_run=first.run_folder, output_root=tmp_path / "second", replay=True)
    assert b"\r\n" not in first.report_path.read_bytes()
    assert second.report_path.read_bytes() == first.report_path.read_bytes()
    assert (second.run_folder / "verified_report.md").read_bytes() == (first.run_folder / "verified_report.md").read_bytes()


def test_legacy_crlf_report_replays_with_its_original_bytes(tmp_path):
    source = prepared_run(tmp_path)
    first = run_prepared_desk(ticker="TEST", source_run=source, output_root=tmp_path / "first", registry_path=registry(tmp_path))
    legacy = first.report_path.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
    first.report_path.write_bytes(legacy)
    manifest_path = first.run_folder / "one_desk_manifest.json"
    manifest = json.loads(manifest_path.read_text())
    manifest["output_sha256"]["report.md"] = hashlib.sha256(legacy).hexdigest()
    write_json(manifest_path, manifest)
    replay = run_prepared_desk(ticker="TEST", source_run=first.run_folder, output_root=tmp_path / "replay", replay=True)
    assert replay.report_path.read_bytes() == legacy
    assert first.report_path.read_bytes() == legacy


def test_crlf_line_endings_do_not_hide_changed_amounts(tmp_path):
    source = prepared_run(tmp_path)
    first = run_prepared_desk(ticker="TEST", source_run=source, output_root=tmp_path / "first", registry_path=registry(tmp_path))
    changed = first.report_path.read_bytes().replace(b"Code-checked claims: 11.", b"Code-checked claims: 12.").replace(b"\n", b"\r\n")
    first.report_path.write_bytes(changed)
    with pytest.raises(RuntimeError, match="saved report.md line"):
        run_prepared_desk(ticker="TEST", source_run=first.run_folder, output_root=tmp_path / "replay", replay=True)


def test_changed_newline_bytes_require_matching_saved_hash(tmp_path):
    source = prepared_run(tmp_path)
    first = run_prepared_desk(ticker="TEST", source_run=source, output_root=tmp_path / "first", registry_path=registry(tmp_path))
    first.report_path.write_bytes(first.report_path.read_bytes().replace(b"\n", b"\r\n"))
    with pytest.raises(RuntimeError, match="saved SHA-256"):
        run_prepared_desk(ticker="TEST", source_run=first.run_folder, output_root=tmp_path / "replay", replay=True)


def test_git_autocrlf_preserves_run_snapshot_bytes(tmp_path):
    git = shutil.which("git")
    if not git:
        pytest.skip("Git is required to test checkout attributes")
    attributes = Path(__file__).resolve().parents[2] / ".gitattributes"
    (tmp_path / ".gitattributes").write_bytes(attributes.read_bytes())
    subprocess.run([git, "init", "-q", str(tmp_path)], check=True, capture_output=True)
    for week in ("week02", "week03", "week04", "week05"):
        for data in (b"Saved evidence\n", b"Saved evidence\r\n"):
            raw = subprocess.run([git, "hash-object", "--stdin"], cwd=tmp_path, input=data, check=True, capture_output=True).stdout
            filtered = subprocess.run([git, "-c", "core.autocrlf=true", "hash-object", "--path", f"{week}/runs/example/report.md", "--stdin"], cwd=tmp_path, input=data, check=True, capture_output=True).stdout
            assert filtered == raw
