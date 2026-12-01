"""Build the full Lab 07 worksheet for any saved team run."""

from __future__ import annotations

import json
import re
import shutil
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from dotenv import load_dotenv

from .closes_reader import build_market_summary, official_daily_closes
from .freeze_numeric_config import freeze_numeric_config
from .investor_worksheet import spin_sections_for_ticker
from .sec_ownership_audit import audit_issuer
from .sec_spinoff_discovery import SecClient, _sec_user_agent_from_env_file
from .worksheet_persona_call import run_persona
from .spinoff_filing_facts import extract_spinoff_facts


REPOSITORY_ROOT = Path(__file__).resolve().parents[3]
HUMAN_PERSONA = REPOSITORY_ROOT / "week04" / "HUMAN_INVESTOR_PERSONA.md"
HUMAN_CONFIG = REPOSITORY_ROOT / "week04" / "HUMAN_WORKSHEET_CONFIG.md"
MILLION = Decimal("1000000")


def _load(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Expected a JSON object in {path}.")
    return value


def _decimal_text(value: Decimal, places: int = 0) -> str:
    quantum = Decimal("1").scaleb(-places)
    return format(value.quantize(quantum, rounding=ROUND_HALF_UP), f".{places}f")


def _exact_text(value: Decimal) -> str:
    return format(value.normalize(), "f")


def _json_value_line(path: Path, value: int | float) -> int:
    needle = f'"value": {value}'
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if needle in line:
            return number
    raise ValueError(f"Could not locate {needle} in {path.name}.")


def _statement_line(path: Path, label: str, *, after: str | None = None) -> tuple[int, str]:
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    if after:
        headings = [
            index
            for index, line in enumerate(lines)
            if line.strip().casefold().startswith(after.casefold())
        ]
        for start in reversed(headings):
            for index in range(start, min(len(lines), start + 120)):
                if lines[index].strip().casefold().startswith(label.casefold()):
                    return index + 1, lines[index]
    for index, line in enumerate(lines):
        if line.strip().casefold().startswith(label.casefold()):
            return index + 1, line
    raise ValueError(f"Could not find {label!r} in {path.name}.")


def _first_number(line: str) -> Decimal:
    values = re.findall(r"(?<![A-Za-z])[-+]?\d[\d,]*(?:\.\d+)?", line)
    if not values:
        raise ValueError(f"No number was found in filing line: {line}")
    return Decimal(values[0].replace(",", ""))


def _share_line(path: Path) -> tuple[int, str, Decimal]:
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    starts = [
        index
        for index, line in enumerate(lines)
        if "weighted" in line.casefold() and "shares" in line.casefold()
    ]
    for start in starts:
        for index in range(start + 1, min(len(lines), start + 8)):
            if lines[index].strip().casefold().startswith("diluted"):
                raw = _first_number(lines[index])
                shares = raw if raw >= MILLION else raw * MILLION
                return index + 1, lines[index], shares
    raise ValueError(f"Could not find diluted weighted-average shares in {path.name}.")


def copy_human_inputs(run: Path, *, persona_file: Path | None = None, config_file: Path | None = None) -> None:
    # A saved run owns its approved inputs. Replaying it must never replace them
    # with the current global rules (which can describe a different valuation).
    for source, name in ((persona_file or HUMAN_PERSONA, HUMAN_PERSONA.name), (config_file or HUMAN_CONFIG, HUMAN_CONFIG.name)):
        target = run / name
        if target.exists() and (persona_file if name == HUMAN_PERSONA.name else config_file):
            raise ValueError("Explicit human inputs cannot replace an existing run's frozen evidence.")
        if not target.exists():
            shutil.copy2(source, target)
    frozen = run / "frozen_numeric_config.json"
    if not frozen.exists():
        freeze_numeric_config(run / HUMAN_CONFIG.name, frozen)


def _write_market_summary(run: Path, ticker: str, through_date: date) -> dict[str, Any]:
    path = run / "market_summary.json"
    if path.exists():
        saved = _load(path)
        if not str(saved.get("source", "")).startswith("LSEG"):
            raise ValueError("Saved market summary is not from LSEG. Retain the historical run and create a new run with LSEG or unavailable price inputs.")
        return saved
    load_dotenv(REPOSITORY_ROOT / ".env", override=False)
    start_date = through_date - timedelta(days=45)
    result = official_daily_closes(ticker, start_date, through_date, provider="lseg")
    if result.status == "available":
        payload = build_market_summary(result)
    else:
        print("LSEG close unavailable: price, median daily dollar volume, view, and conviction are not computed.", flush=True)
        payload = {
            "status": "not available",
            "source": "LSEG",
            "instrument": ticker,
            "period": {"start": start_date.isoformat(), "end": through_date.isoformat()},
            "latest_close": "not computed",
            "median_daily_dollar_volume": "not computed",
            "message": result.message,
        }
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return payload


def _write_ownership_audit(
    run: Path,
    manifest: dict[str, Any],
    spin_status: dict[str, Any],
    through_date: date,
) -> dict[str, Any]:
    path = run / "ownership_audit.json"
    if path.exists():
        return _load(path)
    company = manifest.get("company", {})
    cik = str(company.get("cik_10_digit") or company.get("cik") or "")
    if not cik:
        raise ValueError("The manifest does not contain the issuer CIK required for the ownership audit.")
    start_date = through_date - timedelta(days=365)
    distribution = spin_status.get("distribution_date")
    if spin_status.get("applicable") and isinstance(distribution, str):
        try:
            start_date = date.fromisoformat(distribution)
        except ValueError:
            pass
    client = SecClient(_sec_user_agent_from_env_file(REPOSITORY_ROOT / ".env"))
    payload = audit_issuer(cik=cik, start_date=start_date, through_date=through_date, client=client)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return payload


def _save_spinoff_filing(run: Path, status: dict[str, Any]) -> None:
    """Retain the complete registration submission, including its exhibits."""
    if not status.get("applicable"):
        return
    accession = str(status.get("form10_accession") or "")
    url = str(status.get("form10_url") or "")
    parsed = urlparse(url)
    if not re.fullmatch(r"\d{10}-\d{2}-\d{6}", accession) or parsed.scheme != "https" or parsed.hostname != "www.sec.gov" or not parsed.path.endswith(".txt") or accession.replace("-", "") not in parsed.path.replace("-", ""):
        raise ValueError("Spinoff registry requires the exact SEC complete-submission URL and accession.")
    path = run / "form-10.txt"
    if path.exists():
        text = path.read_text(encoding="utf-8")
    else:
        client = SecClient(_sec_user_agent_from_env_file(REPOSITORY_ROOT / ".env"))
        text = client.get_text(url)
    form_match = re.search(r"<TYPE>(10-12[BG](?:/A)?)\s", text)
    if accession not in text or not form_match:
        raise ValueError("Saved spinoff submission does not match its accession and registration form.")
    if not path.exists():
        path.write_text(text, encoding="utf-8")
    manifest = _load(run / "manifest.json")
    manifest.setdefault("filings", {})["form10"] = {
        "form": form_match.group(1), "accession_number": accession, "source_url": url,
        "local_filename": path.name,
        "scope": "complete registration submission; transaction facts require checked filing lines",
    }
    (run / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def _filing_claim(
    *, claim_id: str, token: str, value: str, unit: str, period: str, current: dict[str, Any],
    source_file: str, source_line: int, source_token: str, source_multiplier: str | None = None,
    section: str = "annual financial statements",
) -> dict[str, Any]:
    claim: dict[str, Any] = {
        "id": claim_id,
        "token": token,
        "kind": "filing_fact",
        "value": value,
        "unit": unit,
        "period": period,
        "source": current["source_url"],
        "tag": current.get("xbrl_tag") or "filing table",
        "filing": current["filing_form"],
        "accession": current["accession_number"],
        "section": section,
        "saved_line": source_line,
        "source_file": source_file,
        "source_line": source_line,
        "source_token": source_token,
    }
    if source_multiplier is not None:
        claim["source_multiplier"] = source_multiplier
    return claim


def build_full_worksheet(
    run: Path,
    ticker: str,
    spin_status: dict[str, Any],
    *,
    through_date: date | None = None,
) -> Path:
    """Write human inputs, evidence, persona output, worksheet, and numeric claims."""

    through_date = through_date or date.today()
    copy_human_inputs(run)
    _save_spinoff_filing(run, spin_status)
    manifest = _load(run / "manifest.json")
    facts = _load(run / "facts.json")
    config = _load(run / "frozen_numeric_config.json")
    market = _write_market_summary(run, ticker, through_date)
    ownership = _write_ownership_audit(run, manifest, spin_status, through_date)
    spin_facts = extract_spinoff_facts(run, spin_status)

    concepts = facts["concepts"]
    net = concepts["net_income"]["current"]
    capex = concepts["property_equipment_additions"]["current"]
    if not net or not capex:
        raise ValueError("Net income and capital expenditures are required for owner cash flow.")
    annual = run / "10-k.txt"
    depreciation_line, depreciation_source = _statement_line(
        annual, "Depreciation and amortization", after="CONSOLIDATED STATEMENTS OF CASH FLOWS"
    )
    depreciation_millions = _first_number(depreciation_source)
    share_line, share_source, shares = _share_line(annual)
    shares_millions = shares / MILLION
    net_millions = Decimal(str(net["value"])) / MILLION
    capex_millions = Decimal(str(capex["value"])) / MILLION
    owner_millions = net_millions + depreciation_millions - capex_millions
    low_multiple = Decimal(str(config["low_multiple"]))
    mid_multiple = Decimal(str(config["mid_multiple"]))
    low_value = owner_millions * low_multiple / shares_millions if owner_millions > 0 else None
    mid_value = owner_millions * mid_multiple / shares_millions if owner_millions > 0 else None
    if spin_status.get("applicable"):
        # The current generic parser cannot prove recurring standalone costs.
        # Preserve historical cash flow; do not present a normalized spin value.
        low_value = mid_value = None

    market_available = market.get("status") == "available"
    price = Decimal(str(market["latest_close"])) if market_available else None
    median_volume_raw = market.get("median_daily_dollar_volume")
    median_volume = (
        Decimal(str(median_volume_raw))
        if market_available and median_volume_raw not in {None, "not available", "not computed"}
        else None
    )
    price_pass = None if price is None or low_value is None else price <= low_value
    purchase = Decimal(str(config["intended_purchase_size_usd"]))
    max_fraction = Decimal(str(config["maximum_purchase_fraction"]))
    liquidity_pass = None if median_volume is None else purchase <= median_volume * max_fraction
    if price_pass is None or liquidity_pass is None:
        view = "not computed"
        conviction = "not computed"
    elif price_pass and liquidity_pass:
        view = "passes the frozen valuation and client-liquidity rules"
        conviction = "high"
    else:
        view = "fails at least one frozen valuation or client-liquidity rule"
        conviction = "low"

    calculations = {
        "ticker": ticker,
        "spinoff_facts": spin_facts,
        "owner_cash_flow_usd_millions": _exact_text(owner_millions),
        "diluted_weighted_average_shares_millions": _decimal_text(shares_millions, 6),
        "low_value_usd_per_share": _decimal_text(low_value, 2) if low_value is not None else "not computed",
        "mid_value_usd_per_share": _decimal_text(mid_value, 2) if mid_value is not None else "not computed",
        "price_against_low_case": (
            "passes" if price_pass is True else "fails" if price_pass is False else "not computed"
        ),
        "median_daily_dollar_volume_usd": (
            _decimal_text(median_volume, 2) if median_volume is not None else "not computed"
        ),
        "judgment": "The persona evidence is qualitative and is not converted into a numeric score.",
        "view": view,
        "conviction": conviction,
        "qualifying_form4_purchases": len(ownership.get("officer_or_director_code_p_purchases", [])),
    }
    (run / "worksheet_calculations.json").write_text(
        json.dumps(calculations, indent=2) + "\n", encoding="utf-8"
    )
    run_persona(run)

    lines: list[str] = []
    claims: list[dict[str, Any]] = []

    def add(text: str, *line_claims: dict[str, Any]) -> None:
        lines.append(text)
        number = len(lines)
        for claim in line_claims:
            claim["worksheet_line"] = number
            claims.append(claim)

    period = str(net["period_end"])
    accession = str(net["accession_number"])
    url = str(net["source_url"])
    add(f"# {ticker} full investor worksheet")
    add("")
    if spin_status.get("applicable"):
        add(f"Spinoff registration source: accession {spin_status['form10_accession']}; {spin_status['form10_url']}; complete submission saved locally.")
        for fact in spin_facts:
            if fact["status"] != "found":
                add(f"{fact['label']}: not known. {fact['reason']}")
                continue
            value_text = fact["value_text"]
            line_claims = []
            if fact["unit"] != "date":
                for index, token in enumerate(re.findall(r"(?<![A-Za-z])\d[\d,]*(?:\.\d+)?(?![A-Za-z])", value_text)):
                    line_claims.append(_filing_claim(
                        claim_id=f"SPIN_{fact['label'].replace(' ', '_').upper()}_{index}",
                        token=token, value=token.replace(",", ""), unit=fact["unit"], period=fact["period"],
                        current=fact, source_file=fact["source_file"], source_line=fact["source_line"],
                        source_token=token, section=fact["section"],
                    ))
            line_claims.append({"id": f"SPIN_SOURCE_LINE_{len(lines)}", "kind": "line_number", "token": str(fact["source_line"])})
            unit_text = "" if fact["unit"] in {"text", "date"} else " " + fact["unit"]
            add(f"{fact['label']}: {value_text}{unit_text}. {fact['period']}. Source: {fact['filing_form']} accession {fact['accession_number']}; {fact['source_file']}:{fact['source_line']}; {fact['source_url']}.", *line_claims)
        add("One-time separation-cost classification: not known; no unsupported addback or annualization is made.")
    else:
        add("Spinoff parent, distribution, financing, liabilities and restrictions: not applicable.")
    add(
        "Owner cash flow: "
        f"{_exact_text(net_millions)} + {_exact_text(depreciation_millions)} - "
        f"{_exact_text(capex_millions)} = {_exact_text(owner_millions)} USD millions. "
        f"Period: {period}. Source: 10-K accession {accession}, annual financial statements, {url}.",
        _filing_claim(
            claim_id="NET_INCOME", token=_exact_text(net_millions), value=_exact_text(net_millions),
            unit="USD millions", period=period, current=net, source_file="facts.json",
            source_line=_json_value_line(run / "facts.json", net["value"]), source_token=str(net["value"]),
            source_multiplier="0.000001",
        ),
        _filing_claim(
            claim_id="DEPRECIATION", token=_exact_text(depreciation_millions),
            value=_exact_text(depreciation_millions), unit="USD millions", period=period,
            current=net, source_file="10-k.txt", source_line=depreciation_line,
            source_token=str(_first_number(depreciation_source)), source_multiplier="1",
        ),
        _filing_claim(
            claim_id="CAPEX", token=_exact_text(capex_millions), value=_exact_text(capex_millions),
            unit="USD millions", period=period, current=capex, source_file="facts.json",
            source_line=_json_value_line(run / "facts.json", capex["value"]), source_token=str(capex["value"]),
            source_multiplier="0.000001",
        ),
        {
            "id": "OWNER_CASH_FLOW", "token": _exact_text(owner_millions), "kind": "arithmetic",
            "value": _exact_text(owner_millions), "unit": "USD millions", "period": period,
            "source": "net income plus depreciation and amortization minus capital expenditures",
            "operation": "a_plus_b_minus_c",
            "inputs": [_exact_text(net_millions), _exact_text(depreciation_millions), _exact_text(capex_millions)],
        },
    )
    add(
        f"Diluted weighted-average shares: {_decimal_text(shares_millions, 6)} million shares. "
        f"Period: {period}. Source: 10-K accession {accession}, earnings-per-share note, {url}.",
        _filing_claim(
            claim_id="DILUTED_SHARES", token=_decimal_text(shares_millions, 6), value=_decimal_text(shares_millions, 6),
            unit="million shares", period=period, current=net, source_file="10-k.txt", source_line=share_line,
            source_token=str(_first_number(share_source)).replace("E+", "e"),
            source_multiplier="0.000001" if _first_number(share_source) >= MILLION else None,
        ),
    )
    if low_value is None or mid_value is None:
        reason = "recurring standalone costs are not verified" if spin_status.get("applicable") else "owner cash flow is not positive"
        add(f"Low value: not computed. Mid value: not computed because {reason}.")
    else:
        add(
            f"Low value: {_decimal_text(low_value, 2)} USD/share using multiple {_decimal_text(low_multiple, 2)}. "
            f"Mid value: {_decimal_text(mid_value, 2)} USD/share using multiple {_decimal_text(mid_multiple, 2)}.",
            {
                "id": "LOW_MULTIPLE", "token": _decimal_text(low_multiple, 2), "kind": "human_rate",
                "value": str(low_multiple), "unit": "multiple", "period": "frozen human rule",
                "source": "HUMAN_WORKSHEET_CONFIG.md", "config_file": "frozen_numeric_config.json",
                "config_key": "low_multiple", "frozen_value": str(low_multiple),
            },
            {
                "id": "MID_MULTIPLE", "token": _decimal_text(mid_multiple, 2), "kind": "human_rate",
                "value": str(mid_multiple), "unit": "multiple", "period": "frozen human rule",
                "source": "HUMAN_WORKSHEET_CONFIG.md", "config_file": "frozen_numeric_config.json",
                "config_key": "mid_multiple", "frozen_value": str(mid_multiple),
            },
            {
                "id": "LOW_VALUE", "token": _decimal_text(low_value, 2), "kind": "arithmetic",
                "value": _decimal_text(low_value, 2), "unit": "USD/share", "period": period,
                "source": "owner cash flow multiplied by frozen low multiple divided by diluted shares",
                "operation": "multiply_divide",
                "inputs": [_exact_text(owner_millions), str(low_multiple), _decimal_text(shares_millions, 6)],
                "round_places": 2,
            },
            {
                "id": "MID_VALUE", "token": _decimal_text(mid_value, 2), "kind": "arithmetic",
                "value": _decimal_text(mid_value, 2), "unit": "USD/share", "period": period,
                "source": "owner cash flow multiplied by frozen mid multiple divided by diluted shares",
                "operation": "multiply_divide",
                "inputs": [_exact_text(owner_millions), str(mid_multiple), _decimal_text(shares_millions, 6)],
                "round_places": 2,
            },
        )
    if price is None:
        add("Price against the low case: not computed because no LSEG close is present.")
    else:
        add(
            f"Price against the low case: {calculations['price_against_low_case']} at "
            f"{_decimal_text(price, 2)} USD/share.",
            {
                "id": "CURRENT_PRICE", "token": _decimal_text(price, 2), "kind": "licensed_price",
                "value": str(price), "unit": "USD/share", "period": str(market["period"]["end"]),
                "source": str(market["source"]), "instrument": ticker,
                "price_date": str(market["period"]["end"]), "reader_source": str(market["source"]),
                "reader_file": "market_summary.json",
            },
        )
    purchases = ownership.get("officer_or_director_code_p_purchases", [])
    if not ownership.get("complete"):
        add("Form 4 purchases: not known because the ownership audit is incomplete; see ownership_audit.json.")
    else:
        add(
            "Form 4 purchases: qualifying officer or director transaction-code P purchases were "
            + ("found; see ownership_audit.json." if purchases else "not found in the audited period.")
        )
    if median_volume is None:
        add("Median daily dollar volume: not computed because no complete LSEG close-and-volume series is present.")
    else:
        add(
            f"Median daily dollar volume: {_decimal_text(median_volume, 2)} USD.",
            {
                "id": "MEDIAN_DOLLAR_VOLUME", "token": _decimal_text(median_volume, 2),
                "kind": "market_metric", "value": str(median_volume), "unit": "USD",
                "period": f"{market['period']['start']} through {market['period']['end']}",
                "source": str(market["source"]), "instrument": ticker,
                "metric": "median_daily_dollar_volume", "reader_source": str(market["source"]),
                "reader_file": "market_summary.json",
            },
        )
    add("Judgment: The persona evidence is qualitative and is not converted into a numeric score.")
    add(f"View: {view}.")
    add(f"Conviction: {conviction}.")
    missing = []
    if spin_status.get("applicable"):
        missing.extend(fact["label"] for fact in spin_facts if fact["status"] != "found")
        missing.append("verified one-time separation-cost classification")
    if not ownership.get("complete"):
        missing.append("complete Form 4 purchase audit")
    if price is None:
        missing.append("official LSEG close")
    if median_volume is None:
        missing.append("median daily dollar volume")
    if not spin_status.get("applicable"):
        missing.append("spinoff-only filing facts are not applicable")
    add("Not known list: " + ("; ".join(missing) if missing else "none for the required calculation inputs") + ".")
    add("Persona output: see persona_output.md. The model does not calculate the values or decide conviction.")

    worksheet = run / "worksheet.md"
    worksheet.write_text("\n".join(lines) + "\n", encoding="utf-8")
    (run / "worksheet.json").write_text(
        json.dumps({"worksheet_file": "worksheet.md", "numeric_claims": claims}, indent=2) + "\n",
        encoding="utf-8",
    )
    return worksheet
