from __future__ import annotations

import json
import socket
from pathlib import Path

import pytest

from equity_research_crewai.numeric_hook import verify_file
from equity_research_crewai.one_desk import PART_ORDER, _raw_report_candidate, run_prepared_desk, verify_saved_outputs


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def prepared_run(tmp_path: Path, *, bad_team: bool = False) -> Path:
    run = tmp_path / "prepared"
    run.mkdir()
    write_json(
        run / "manifest.json",
        {
            "main_ticker": "TEST",
            "filings": {
                "10-k": {"form": "10-K", "accession_number": "0000000001-26-000001"},
                "10-q": {"form": "10-Q", "accession_number": "0000000001-26-000002"},
                "8-k": {"form": "8-K", "accession_number": "0000000001-26-000003"},
            },
        },
    )
    counts = "Wrong: 1. Unsupported: 0. Missing: 0." if bad_team else "Wrong: 0. Unsupported: 0. Missing: 0."
    (run / "verified_report.md").write_text(
        "# TEST — filings read: 10-K accession 0000000001-26-000001; "
        "10-Q accession 0000000001-26-000002; 8-K accession 0000000001-26-000003\n\n"
        f"Code-checked claims: 11. {counts}\n\nVerified body.\n",
        encoding="utf-8",
    )
    (run / "worksheet.md").write_text(
        "# Worksheet\n\nJudgment: less.\n\nDeciding number: not computed.\n",
        encoding="utf-8",
    )
    write_json(run / "worksheet.json", {"worksheet_file": "worksheet.md", "numeric_claims": []})
    (run / "persona_output.md").write_text("Persona threshold: 12 months.\n", encoding="utf-8")
    return run


def registry(tmp_path: Path, *, include: bool = False) -> Path:
    path = tmp_path / "registry.json"
    rows = []
    if include:
        rows.append(
            {
                "child_ticker": "TEST",
                "parent": "Parent",
                "ratio": "one for two",
                "record_date": "date saved in registry",
                "distribution_date": "date saved in registry",
                "form10_accession": "0000000001-26-000004",
                "form10_url": "https://example.test/filing",
                "section": "The Spin-Off",
            }
        )
    write_json(path, {"included_distributions": rows})
    return path


def test_joined_desk_uses_fixed_order_one_folder_and_filing_first_line(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    source = prepared_run(tmp_path)
    result = run_prepared_desk(
        ticker="TEST",
        source_run=source,
        output_root=tmp_path / "runs",
        registry_path=registry(tmp_path),
        stamp="fixed",
    )

    assert result.part_order == PART_ORDER
    assert result.run_folder == tmp_path / "runs" / "desk_TEST_fixed"
    assert result.report_path.read_text(encoding="utf-8").splitlines()[0].startswith("Filings read:")
    manifest = json.loads((result.run_folder / "one_desk_manifest.json").read_text(encoding="utf-8"))
    assert manifest["one_run_folder"] is True
    assert manifest["new_fetches"] == 0
    hook = json.loads((result.run_folder / "hook_result.json").read_text(encoding="utf-8"))
    assert hook["ok"] is True
    assert hook["checks"] == {
        "screen.md": "pass",
        "persona_output.md": "pass",
        "verified_report.md": "pass",
        "worksheet.json": "pass",
        "report.md": "pass",
    }
    printed = capsys.readouterr().out
    assert [line.split(" |", 1)[0] for line in printed.splitlines()] == [f"Part: {name}" for name in PART_ORDER]


def test_non_registry_name_marks_spin_parts_not_applicable_and_continues(tmp_path: Path) -> None:
    source = prepared_run(tmp_path)
    result = run_prepared_desk(
        ticker="TEST",
        source_run=source,
        output_root=tmp_path / "runs",
        registry_path=registry(tmp_path),
        stamp="nonspin",
    )

    screen = (result.run_folder / "screen.md").read_text(encoding="utf-8")
    assert "not applicable" in screen
    assert result.report_path.exists()


def test_deciding_number_falls_back_to_complete_low_value_sentence(tmp_path: Path) -> None:
    source = prepared_run(tmp_path)
    (source / "worksheet.md").write_text(
        "Judgment: less.\n\nThe low value is below the official close.\n",
        encoding="utf-8",
    )
    result = run_prepared_desk(
        ticker="TEST",
        source_run=source,
        output_root=tmp_path / "runs",
        registry_path=registry(tmp_path),
        stamp="fallback",
    )

    assert "Deciding number: The low value is below the official close." in result.report_path.read_text(encoding="utf-8")


def test_network_free_replay_produces_same_final_report(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def refuse_network(*args, **kwargs):
        raise AssertionError("offline replay attempted network access")

    monkeypatch.setattr(socket.socket, "connect", refuse_network)
    monkeypatch.setattr(socket, "getaddrinfo", refuse_network)
    source = prepared_run(tmp_path)
    first = run_prepared_desk(
        ticker="TEST",
        source_run=source,
        output_root=tmp_path / "runs",
        registry_path=registry(tmp_path),
        stamp="first",
    )
    second = run_prepared_desk(
        ticker="TEST",
        source_run=first.run_folder,
        output_root=tmp_path / "runs",
        registry_path=registry(tmp_path),
        stamp="second",
    )

    assert first.report_path.read_bytes() == second.report_path.read_bytes()


def test_persona_can_come_from_a_separate_worksheet_run(tmp_path: Path) -> None:
    source = prepared_run(tmp_path)
    (source / "persona_output.md").unlink()
    worksheet = tmp_path / "worksheet"
    worksheet.mkdir()
    (worksheet / "worksheet.md").write_text(
        "# Worksheet\n\nJudgment: less.\n\nDeciding number: not computed.\n",
        encoding="utf-8",
    )
    write_json(worksheet / "worksheet.json", {"worksheet_file": "worksheet.md", "numeric_claims": []})
    (worksheet / "persona_output.md").write_text("Persona threshold: 12 months.\n", encoding="utf-8")

    result = run_prepared_desk(
        ticker="TEST",
        source_run=source,
        worksheet_run=worksheet,
        output_root=tmp_path / "runs",
        registry_path=registry(tmp_path),
        stamp="separate_persona",
    )

    assert json.loads((result.run_folder / "hook_result.json").read_text(encoding="utf-8"))["ok"] is True
    assert verify_saved_outputs(result.run_folder).ok is True


def test_numeric_error_by_one_is_refused_with_claim_and_line(tmp_path: Path) -> None:
    source = prepared_run(tmp_path)
    (source / "worksheet.md").write_text("Result: 6 USD.\n", encoding="utf-8")
    write_json(
        source / "worksheet.json",
        {
            "worksheet_file": "worksheet.md",
            "numeric_claims": [
                {
                    "id": "L001_T01",
                    "worksheet_line": 1,
                    "token": "6",
                    "kind": "arithmetic",
                    "value": "6",
                    "unit": "USD",
                    "period": "test period",
                    "source": "test calculation",
                    "operation": "sum",
                    "inputs": ["2", "3"],
                }
            ],
        },
    )

    result = verify_file(source / "worksheet.json")
    assert result.ok is False
    assert any("L001_T01" in error and "recompute" in error for error in result.errors)


def test_changed_final_report_is_refused_by_line(tmp_path: Path) -> None:
    source = prepared_run(tmp_path)
    result = run_prepared_desk(
        ticker="TEST",
        source_run=source,
        output_root=tmp_path / "runs",
        registry_path=registry(tmp_path),
        stamp="seeded_report_error",
    )
    changed = tmp_path / "changed_report.md"
    changed.write_text(
        result.report_path.read_text(encoding="utf-8").replace("Deciding number: not computed.", "Deciding number: 1 USD."),
        encoding="utf-8",
    )

    verification = verify_saved_outputs(result.run_folder, report_path=changed)

    assert verification.ok is False
    assert any("report.md line" in error for error in verification.errors)


def test_changed_persona_output_is_refused_by_line(tmp_path: Path) -> None:
    source = prepared_run(tmp_path)
    result = run_prepared_desk(
        ticker="TEST",
        source_run=source,
        output_root=tmp_path / "runs",
        registry_path=registry(tmp_path),
        stamp="seeded_persona_error",
    )
    changed = tmp_path / "changed_persona.md"
    changed.write_text("Persona threshold: 13 months.\n", encoding="utf-8")

    verification = verify_saved_outputs(result.run_folder, persona_path=changed)

    assert verification.ok is False
    assert any("persona_output.md line 1" in error for error in verification.errors)


def test_hook_failure_stops_and_retains_folder(tmp_path: Path) -> None:
    source = prepared_run(tmp_path, bad_team=True)
    with pytest.raises(RuntimeError, match="hook refused"):
        run_prepared_desk(
            ticker="TEST",
            source_run=source,
            output_root=tmp_path / "runs",
            registry_path=registry(tmp_path),
            stamp="failed",
        )

    failed = tmp_path / "runs" / "desk_TEST_failed"
    assert failed.exists()
    record = json.loads((failed / "one_desk_failure.json").read_text(encoding="utf-8"))
    assert record["folder_retained"] is True
    assert "report-with-view" not in record["completed_parts"]


def test_trimmed_zero_peer_run_can_create_empty_peer_context(tmp_path: Path) -> None:
    source = prepared_run(tmp_path)
    assert not (source / "peers.json").exists()

    result = run_prepared_desk(
        ticker="TEST",
        source_run=source,
        output_root=tmp_path / "runs",
        registry_path=registry(tmp_path),
        stamp="no_peers",
    )

    assert result.report_path.exists()


def test_successful_join_replay_prefers_raw_team_report_over_joined_wrapper(tmp_path: Path) -> None:
    run = tmp_path / "joined"
    run.mkdir()
    (run / "report.md").write_text("joined wrapper", encoding="utf-8")
    (run / "team_report_source.md").write_text("raw team report", encoding="utf-8")

    assert _raw_report_candidate(run) == run / "team_report_source.md"
