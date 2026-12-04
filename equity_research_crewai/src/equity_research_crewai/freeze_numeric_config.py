"""Freeze a human-authored JSON block for the investor worksheet."""

from __future__ import annotations

import argparse
import json
import re
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any


BLOCK = re.compile(r"```frozen-numeric-config\s*\n(?P<body>.*?)\n```", flags=re.DOTALL)
COMMON_REQUIRED_KEYS = {
    "owner_cash_flow_method",
    "valuation_method",
    "intended_purchase_size_usd",
    "maximum_purchase_fraction",
    "high_conviction_requires_valuation_pass",
    "high_conviction_requires_liquidity_pass",
    "missing_required_input_result",
    "human_author",
    "human_frozen_date",
}
COMMON_DECIMAL_KEYS = {
    "intended_purchase_size_usd",
    "maximum_purchase_fraction",
}


def load_human_config(path: Path) -> dict[str, Any]:
    """Read and validate the one machine-readable block in a human config."""

    matches = list(BLOCK.finditer(path.read_text(encoding="utf-8")))
    if len(matches) != 1:
        raise ValueError("The human config must contain exactly one frozen-numeric-config JSON block.")
    try:
        payload = json.loads(matches[0].group("body"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"The frozen-numeric-config block is invalid JSON: {exc}.") from exc
    if not isinstance(payload, dict):
        raise ValueError("The frozen-numeric-config block must be a JSON object.")
    required = set(COMMON_REQUIRED_KEYS)
    decimal_keys = set(COMMON_DECIMAL_KEYS)
    if payload.get("valuation_method") == "multiple":
        required.update({"low_multiple", "mid_multiple"})
        decimal_keys.update({"low_multiple", "mid_multiple"})
    else:
        required.update({"low_value_usd_per_share", "mid_value_usd_per_share"})
        decimal_keys.update({"low_value_usd_per_share", "mid_value_usd_per_share"})
    missing = sorted(required - payload.keys())
    if missing:
        raise ValueError("The frozen numeric config is missing: " + ", ".join(missing) + ".")
    for key in decimal_keys:
        try:
            value = Decimal(str(payload[key]))
        except (InvalidOperation, ValueError) as exc:
            raise ValueError(f"{key} must be a finite decimal.") from exc
        if not value.is_finite():
            raise ValueError(f"{key} must be a finite decimal.")
    purchase = Decimal(str(payload["intended_purchase_size_usd"]))
    maximum_fraction = Decimal(str(payload["maximum_purchase_fraction"]))
    if purchase <= 0:
        raise ValueError("intended_purchase_size_usd must be greater than 0.")
    if maximum_fraction <= 0 or maximum_fraction > 1:
        raise ValueError("maximum_purchase_fraction must be greater than 0 and no more than 1.")
    for key in ("high_conviction_requires_valuation_pass", "high_conviction_requires_liquidity_pass"):
        if not isinstance(payload[key], bool):
            raise ValueError(f"{key} must be true or false.")
    return payload


def freeze_numeric_config(human_config: Path, output: Path) -> Path:
    """Write the validated human input without adding model-selected values."""

    payload = load_human_config(human_config)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--human-config", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    try:
        freeze_numeric_config(args.human_config, args.output)
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc


if __name__ == "__main__":
    main()
