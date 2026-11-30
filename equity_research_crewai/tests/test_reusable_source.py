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
        json.dumps({"filings": {"8-k": {"accession_number": accession}}}),
        encoding="utf-8",
    )
    (tmp_path / "exhibit-99-1.txt").write_text(
        "\n".join(
            [
                "The issuer requires additional capital to meet its obligations and operating needs.",
                "The issuer had a working capital deficit. Net cash used in operating activities was reported.",
                "Current and long-term loans payable and related interest were reported.",
                "The merger remains subject to the required conditions and approvals.",
            ]
        ),
        encoding="utf-8",
    )

    handoff = build_handoff(tmp_path)
    saved_input = json.dumps(handoff)

    assert accession in saved_input
    assert "saved line 1" in saved_input
    assert "31.75" not in saved_input
    assert "900000" not in saved_input
    assert "volume" not in saved_input.casefold()
