from __future__ import annotations

import json
from pathlib import Path

import pytest

from equity_research_crewai.freeze_numeric_config import freeze_numeric_config


CONFIG = {
    "owner_cash_flow_method": "after-tax earnings plus depreciation and amortization minus capital expenditures",
    "valuation_method": "negative owner-cash-flow floor",
    "low_value_usd_per_share": "0",
    "mid_value_usd_per_share": "0",
    "intended_purchase_size_usd": "500000",
    "maximum_purchase_fraction": "0.05",
    "high_conviction_requires_valuation_pass": True,
    "high_conviction_requires_liquidity_pass": True,
    "missing_required_input_result": "not computed",
    "view_change_min_working_capital_usd": "0",
    "view_change_min_runway_months": "12",
    "human_author": "Test Human",
    "human_frozen_date": "2026-11-29",
}


def write_human_config(path: Path, payload: dict[str, object]) -> None:
    path.write_text(
        "# Human Worksheet Configuration\n\n"
        "```frozen-numeric-config\n"
        + json.dumps(payload, indent=2)
        + "\n```\n",
        encoding="utf-8",
    )


def test_freezer_writes_exact_human_selected_values(tmp_path: Path) -> None:
    human = tmp_path / "HUMAN_WORKSHEET_CONFIG.md"
    write_human_config(human, CONFIG)

    output = freeze_numeric_config(human, tmp_path / "run" / "frozen_numeric_config.json")

    assert json.loads(output.read_text(encoding="utf-8")) == CONFIG


def test_freezer_refuses_missing_human_value(tmp_path: Path) -> None:
    human = tmp_path / "HUMAN_WORKSHEET_CONFIG.md"
    incomplete = dict(CONFIG)
    incomplete.pop("maximum_purchase_fraction")
    write_human_config(human, incomplete)

    with pytest.raises(ValueError, match="maximum_purchase_fraction"):
        freeze_numeric_config(human, tmp_path / "frozen_numeric_config.json")

    assert not (tmp_path / "frozen_numeric_config.json").exists()
