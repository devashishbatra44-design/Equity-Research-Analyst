"""Compute eight release reactions from a private, licensed WRDS/CRSP extract."""

import argparse
from datetime import datetime
from decimal import Decimal, InvalidOperation
import hashlib
import json
import os
from pathlib import Path
import re
from statistics import median
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[3]


def _timestamp(value: str) -> datetime:
    result = datetime.fromisoformat(value)
    if result.tzinfo is None or result.utcoffset() is None:
        raise ValueError("Every event and regular-close timestamp needs an explicit UTC offset.")
    return result


def _positive(value: object) -> Decimal:
    try:
        number = Decimal(str(value))
    except (InvalidOperation, ValueError):
        raise ValueError("Prices and adjustment factors must be positive finite decimals.") from None
    if not number.is_finite() or number <= 0:
        raise ValueError("Prices and adjustment factors must be positive finite decimals; negative CRSP prices are bid/ask proxies.")
    return number


def calculate(payload: dict) -> dict:
    if payload.get("source") != "WRDS/CRSP" or payload.get("currency") != "USD":
        raise ValueError("A licensed WRDS/CRSP extract in USD is required.")
    if not payload.get("ticker") or not payload.get("permno"):
        raise ValueError("Ticker and CRSP PERMNO are required.")
    reference = _timestamp(payload["reference_run_at"])
    events, raw = payload["events"], payload["regular_closes"]
    if not isinstance(events, list) or len(events) != 8:
        raise ValueError("Exactly eight prior releases are required.")
    if payload.get("complete_session_extract") is not True:
        raise ValueError("Confirm that the extract contains every regular session across the event windows.")
    closes = []
    for record in raw:
        if record.get("regular_session") is not True:
            raise ValueError("Only regular-session closing observations are allowed.")
        closes.append((_timestamp(record["close_at"]), _positive(record["prc"]), _positive(record["cfacpr"])))
    if len({stamp for stamp, _, _ in closes}) != len(closes):
        raise ValueError("Duplicate regular-close timestamps are not allowed.")
    closes.sort()
    accessions, event_times, rows = set(), set(), []
    for event in events:
        accession = str(event["accession"])
        url = urlparse(event["filing_url"])
        if not re.fullmatch(r"\d{10}-\d{2}-\d{6}", accession) or url.scheme != "https" or url.hostname not in {"www.sec.gov", "sec.gov"} or accession.replace("-", "") not in url.path.replace("-", ""):
            raise ValueError("Each release requires its SEC accession and matching HTTPS filing URL.")
        stamp = _timestamp(event["accepted_at"])
        if stamp >= reference or accession in accessions or stamp in event_times:
            raise ValueError("Release accessions and times must be unique and precede the reference run.")
        accessions.add(accession)
        event_times.add(stamp)
        before = max((row for row in closes if row[0] < stamp), default=None)
        after = min((row for row in closes if stamp < row[0] < reference), default=None)
        if before is None or after is None:
            raise ValueError("A release lacks a pre-close or post-close before the reference run.")
        if (after[0] - before[0]).days > 7:
            raise ValueError("A release has an unexplained gap in the regular-session extract.")
        if before[2] != after[2]:
            raise ValueError("A split-factor change needs a separately reviewed adjustment; raw-price reaction refused.")
        reaction = (after[1] / before[1] - Decimal("1")) * Decimal("100")
        rows.append({
            "accession": accession, "filing_url": event["filing_url"], "accepted_at": stamp.isoformat(),
            "pre_close_at": before[0].isoformat(), "pre_close_usd_per_share": str(before[1]),
            "post_close_at": after[0].isoformat(), "post_close_usd_per_share": str(after[1]),
            "reaction_percent": str(reaction), "absolute_reaction_percent": str(abs(reaction)),
            "source": "WRDS/CRSP", "hand_check": "pending",
        })
    rows.sort(key=lambda row: _timestamp(row["accepted_at"]))
    return {
        "ticker": payload["ticker"], "permno": payload["permno"], "source": "WRDS/CRSP",
        "price_unit": "USD/share", "reaction_unit": "percent", "reference_run_at": reference.isoformat(),
        "formula": "100 * (post regular close / pre regular close - 1)", "rows": rows,
        "median_absolute_reaction_percent": str(median(Decimal(row["absolute_reaction_percent"]) for row in rows)),
        "acceptance": "pending human event selection, session coverage, filing verification and one hand-recomputed row",
    }


def private_path(path: Path) -> Path:
    result = path.resolve()
    if result.is_relative_to(ROOT):
        raise ValueError("Keep licensed extracts and close-containing results outside this repository.")
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    try:
        source, target = private_path(args.input), private_path(args.output)
        if target.exists():
            raise ValueError("Output already exists; preserve the prior evidence and use a new path.")
        data = source.read_bytes()
        result = calculate(json.loads(data))
        result["input_sha256"] = hashlib.sha256(data).hexdigest()
        descriptor = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
            json.dump(result, handle, indent=2)
            handle.write("\n")
    except (OSError, ValueError, TypeError, KeyError) as exc:
        # Do not echo a raw input value, path, or licensed row in a failure log.
        raise SystemExit(f"Base-rate calculation refused ({type(exc).__name__}). Check private input and output requirements.") from None
    print("Private base-rate result saved. Human verification and one hand-recomputed row remain required.")


if __name__ == "__main__":
    main()
