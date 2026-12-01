"""Select a cited full-year GAAP EPS basis without changing annual core facts."""

from datetime import datetime
from decimal import Decimal, InvalidOperation
import json
import math
from pathlib import Path
import re
from urllib.parse import urlparse


def _number(cell: str) -> float | None:
    text = cell.strip().replace(",", "").replace("$", "").strip()
    if not re.fullmatch(r"-?\d+(?:\.\d+)?|\(\s*\d+(?:\.\d+)?\s*\)", text):
        return None
    negative = text.startswith("(")
    try:
        value = Decimal(text.strip("() "))
    except InvalidOperation:
        return None
    return float(-value if negative else value)


def extract_annual_eps(run: Path) -> dict:
    """Read explicit FY columns before outlook/non-GAAP rows; never annualize."""
    path = run / "exhibit-99-1.txt"
    lines = path.read_text(encoding="utf-8").splitlines()
    manifest = json.loads((run / "manifest.json").read_text(encoding="utf-8"))
    filing = manifest.get("filings", {}).get("8-k", {})
    document = manifest.get("documents", {}).get("exhibit-99-1", {})
    result = {
        "label": "Full-year release GAAP diluted EPS", "status": "not_found",
        "source_filename": path.name, "unit": "USD/share", "period_end": None,
        "accession_number": document.get("accession_number") or filing.get("accession_number"),
        "source_url": document.get("source_url"), "candidates": [],
    }
    periods = []
    for number, line in enumerate(lines[:100], 1):
        match = re.search(r"\b(?:fiscal\s+)?year\s+ended\s+([A-Za-z]+\.?)\s+(\d{1,2}),?\s+(\d{4})", line, re.I)
        if not match:
            continue
        token = " ".join(match.groups()).replace(".", "")
        for fmt in ("%B %d %Y", "%b %d %Y"):
            try:
                periods.append((datetime.strptime(token, fmt).date(), number))
                break
            except ValueError:
                continue
    if not periods:
        result["reason"] = "No explicit completed full-year end date; quarterly EPS is not annualized."
        return result
    period, period_line = max(periods)
    result.update(period_end=period.isoformat(), period_source_line=period_line)
    filed = filing.get("filing_date")
    if filed and period.isoformat() > str(filed):
        result["reason"] = "The claimed completed fiscal year ends after the release filing date."
        return result
    gaap_section = False
    for index, line in enumerate(lines):
        if re.match(r"\s*(?:business\s+outlook|outlook|guidance)\s*$", line, re.I):
            break
        if re.fullmatch(r"\s*(?:non[-\s]?gaap|adjusted).*", line, re.I):
            gaap_section = False
        elif re.fullmatch(r"\s*(?:GAAP results|Results Summary|Consolidated Statements of (?:Income|Operations|Earnings)).*", line, re.I):
            gaap_section = True
        if not gaap_section:
            continue
        columns = [cell.strip() for cell in line.split("|") if re.fullmatch(r"(?:Q[1-4]\s+)?FY\s*\d{4}", cell.strip(), re.I)]
        target = [i for i, cell in enumerate(columns) if re.fullmatch(rf"FY\s*{period.year}", cell, re.I)]
        if len(target) != 1:
            continue
        for row_index in range(index + 1, min(index + 30, len(lines))):
            row = lines[row_index]
            if re.search(r"non[-\s]?gaap|adjusted|outlook|guidance", row, re.I):
                break
            if not re.match(r"\s*(?:GAAP\s+)?(?:diluted earnings per share|earnings per diluted share|diluted EPS)\s*\|", row, re.I):
                continue
            values = [value for cell in row.split("|")[1:] if (value := _number(cell)) is not None]
            if len(values) != len(columns):
                continue
            result["candidates"].append({
                "value": values[target[0]], "source_line_start": row_index + 1,
                "source_line_end": row_index + 1, "quoted_source_text": row,
                "header_source_line": index + 1, "header_text": line,
            })
    candidates = result["candidates"]
    if len({item["value"] for item in candidates}) == 1:
        url = urlparse(str(result["source_url"] or ""))
        accession = str(result["accession_number"] or "")
        if not re.fullmatch(r"\d{10}-\d{2}-\d{6}", accession) or url.scheme != "https" or url.hostname not in {"www.sec.gov", "sec.gov"} or accession.replace("-", "") not in url.path.replace("-", ""):
            result["reason"] = "Release EPS candidate lacks filing accession or source URL."
            return result
        result.update(candidates[0], status="found")
    elif candidates:
        result.update(status="candidate_ambiguity", reason="Conflicting full-year GAAP diluted-EPS candidates.")
    else:
        result["reason"] = "No unambiguous GAAP diluted-EPS row aligned to the explicit full-year column."
    return result


def pe_calculations(facts: dict, price: float | None) -> dict:
    """Keep the 10-K multiple and select a newer verified full-year release basis."""
    annual = facts.get("concepts", {}).get("diluted_eps", {}).get("current") or {}
    release = facts.get("earnings_release_extraction", {}).get("claims", {}).get("annual_diluted_eps", {})
    annual_period = str(annual.get("period_end") or "")
    release_period = str(release.get("period_end") or "")
    newer = bool(annual_period and release_period and release_period > annual_period)

    def make(eps, period, basis, source, invalid=None):
        reason = invalid
        if reason is None and (price is None or not math.isfinite(price) or price <= 0):
            reason = "A positive finite share price was not supplied."
        if reason is None and (not isinstance(eps, (float, int)) or not math.isfinite(eps) or eps == 0):
            reason = "The selected diluted EPS is missing, non-finite or zero."
        note = f"Basis: {basis}. This is not TTM P/E."
        if isinstance(eps, (float, int)) and eps < 0:
            note += " Negative EPS makes the arithmetic multiple economically non-meaningful."
        return {
            "measure": "Price-to-earnings ratio", "formula": "Share price / explicitly selected full-year GAAP diluted EPS",
            "inputs": {"share_price": price, "diluted_eps": eps},
            "fiscal_periods": {"diluted_eps_period_end": period}, "sources": source,
            "valuation_basis": basis, "unit": "multiple",
            "arithmetic": f"{price} / {eps}" if reason is None else "",
            "result": price / eps if reason is None else None,
            "validation_status": "available" if reason is None else "unavailable",
            "unavailable_reason": reason, "note": note,
        }

    annual_pe = make(annual.get("value"), annual_period, "latest filed 10-K GAAP diluted EPS", {
        "diluted_eps": "facts.json:diluted_eps:current", "filing": annual.get("filing_form", "10-K"),
        "accession": annual.get("accession_number"), "url": annual.get("source_url"),
    })
    selected = dict(annual_pe)
    if newer:
        valid = release.get("status") == "found" and release.get("unit") == "USD/share" and release.get("accession_number") and release.get("source_url")
        selected = make(release.get("value"), release_period, "newer full-year release GAAP diluted EPS", {
            "diluted_eps": f"exhibit-99-1.txt:{release.get('source_line_start')}",
            "filing": "8-K Exhibit 99.1", "accession": release.get("accession_number"), "url": release.get("source_url"),
            "period_line": release.get("period_source_line"), "header_line": release.get("header_source_line"),
        }, None if valid else "A newer full-year release exists but its GAAP diluted EPS is not verified; the older 10-K multiple is separate.")
    return {"price_to_earnings": selected, "price_to_earnings_10k": annual_pe}
