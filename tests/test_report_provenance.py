import json
from pathlib import Path

from week02.desk_app import render_report_text, report_body_from_role_outputs
from week02.report_provenance import correction_status, expected_report, record_correction


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RUNS_ROOT = PROJECT_ROOT / "week02" / "runs"

FINAL_RUNS = (
    "COSTCO_WHOLESALE_CORP_NEW_COST_20261102_234708",
    "Apple_Inc_AAPL_20261102_184430",
    "BELDEN_INC_BDC_20261102_233949",
    "NETFLIX_INC_NFLX_20261102_202506",
)


def test_final_reports_match_saved_role_outputs():
    for name in FINAL_RUNS:
        run_folder = RUNS_ROOT / name
        actual = (run_folder / "report.md").read_text(encoding="utf-8")
        header = "\n".join(actual.splitlines()[:2])
        outputs = json.loads((run_folder / "role_outputs.json").read_text(encoding="utf-8"))
        expected = render_report_text(header, report_body_from_role_outputs(outputs))
        assert actual == expected, f"{name}/report.md differs from saved role outputs."


def make_corrected_run(tmp_path: Path) -> Path:
    run = tmp_path / "run"
    run.mkdir()
    (run / "report.md").write_text(
        "# Example (TEST)\n# Run time: 2026-11-29T12:00:00-05:00\n\nHuman correction.\n",
        encoding="utf-8",
    )
    (run / "role_outputs.json").write_text(
        json.dumps(
            {
                "Research Analyst": (
                    "# Overview\nRaw overview.\n\n"
                    "# Market Positioning and Growth Outlook\nRaw outlook.\n\n"
                    "# Future Developments and Strategic Recommendations\nRaw developments."
                ),
                "Financial Analyst": "# Valuation Insights\nRaw valuation.",
                "Investment Advisor": "# Investment Recommendation\n**Recommendation:** Hold",
            }
        ),
        encoding="utf-8",
    )
    (run / "manager_review.json").write_text(
        json.dumps({"status": "failed_after_one_retry"}), encoding="utf-8"
    )
    return run


def test_explicit_correction_preserves_raw_output_and_validates_hashes(tmp_path: Path) -> None:
    run = make_corrected_run(tmp_path)

    record_correction(run)

    assert (run / "raw_model_report.md").read_text(encoding="utf-8") == expected_report(run)
    assert correction_status(run)[0] is True


def test_changed_report_invalidates_correction_manifest(tmp_path: Path) -> None:
    run = make_corrected_run(tmp_path)
    record_correction(run)

    (run / "report.md").write_text("changed", encoding="utf-8")

    valid, reason = correction_status(run)
    assert valid is False
    assert "hash" in reason
