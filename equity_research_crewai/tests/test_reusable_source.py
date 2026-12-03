from __future__ import annotations

import json
import re
from pathlib import Path

from equity_research_crewai.worksheet_persona_call import build_handoff


def test_src_has_no_issuer_specific_accession_or_literal_dates() -> None:
    source_root = Path(__file__).parents[1] / "src"
    source = "\n".join(path.read_text(encoding="utf-8") for path in source_root.rglob("*.py"))

    assert "SUNE" not in source.upper()
    assert "0001213900-26-122794" not in source
    assert re.search(r"\b20\d{2}-\d{2}-\d{2}\b", source) is None


def test_persona_handoff_uses_saved_run_and_excludes_market_figures(tmp_path: Path) -> None:
    accession = "0000000001-27-000001"
    (tmp_path / "HUMAN_INVESTOR_PERSONA.md").write_text("Use a conservative view.\n", encoding="utf-8")
    (tmp_path / "manifest.json").write_text(
        json.dumps({"filings": {"10-k": {"form": "10-K", "accession_number": accession}}}),
        encoding="utf-8",
    )
    current = {
        "value": 1,
        "period_end": "test period",
        "filing_form": "10-K",
        "accession_number": accession,
        "source_url": "https://www.sec.gov/test",
        "xbrl_tag": "test",
    }
    (tmp_path / "facts.json").write_text(
        json.dumps(
            {"concepts": {"net_income": {"current": current}, "property_equipment_additions": {"current": current}}}
        ),
        encoding="utf-8",
    )
    (tmp_path / "worksheet_calculations.json").write_text(
        json.dumps(
            {
                "owner_cash_flow_usd_millions": "12345.67",
                "low_value_usd_per_share": "543.21",
                "mid_value_usd_per_share": "654.32",
            }
        ),
        encoding="utf-8",
    )
    (tmp_path / "ownership_audit.json").write_text(
        json.dumps({"complete": True}),
        encoding="utf-8",
    )

    handoff = build_handoff(tmp_path)
    saved_input = json.dumps(handoff)

    assert accession in saved_input
    assert "Annual net income" in saved_input
    assert "31.75" not in saved_input
    assert "900000" not in saved_input
    assert "volume" not in saved_input.casefold()
    assert all(value not in saved_input for value in ("12345.67", "543.21", "654.32"))
    assert "positive" in handoff["code_results"]["C1"]
    assert "computed" in handoff["code_results"]["C2"]
