"""Bounded spinoff fact extraction from the run's saved SEC filings."""

from datetime import date
import json
from pathlib import Path
import re
from urllib.parse import urlparse


AMOUNT = r"\d[\d,]*(?:\.\d+)?"


def _date_text(value: str) -> str:
    parsed = date.fromisoformat(value)
    return f"{parsed:%B} {parsed.day}, {parsed.year}"


def extract_spinoff_facts(run: Path, status: dict) -> list[dict]:
    if not status.get("applicable"):
        return []
    manifest = json.loads((run / "manifest.json").read_text(encoding="utf-8"))
    sources = []
    for name in ("10-q", "10-k"):
        path = run / f"{name}.txt"
        filing = manifest.get("filings", {}).get(name, {})
        document = manifest.get("documents", {}).get(name, {})
        url = document.get("source_url") or filing.get("source_url")
        accession = filing.get("accession_number") or document.get("accession_number")
        parsed = urlparse(str(url or ""))
        if path.is_file() and parsed.scheme == "https" and parsed.hostname in {"www.sec.gov", "sec.gov"} and re.fullmatch(r"\d{10}-\d{2}-\d{6}", str(accession or "")):
            sources.append({
                "text": path.read_text(encoding="utf-8"), "source_file": path.name,
                "source_url": url, "accession_number": accession,
                "filing_form": filing.get("form") or name.upper(),
                "period_end": filing.get("reporting_period") or "not known",
            })
    sources.sort(key=lambda source: source["period_end"], reverse=True)
    facts = []

    def find(label, pattern, unit="text", qualifier="", predicate=None, normalize=None):
        for source in sources:
            if unit.startswith("USD") and not re.search(r"iso4217:USD|(?:millions of )?U\.S\. dollars|United States dollars", source["text"], re.I):
                continue
            found = []
            for match in re.finditer(pattern, source["text"], re.I):
                if predicate and not predicate(match, source):
                    continue
                value = match.group("value").strip()
                line = source["text"].count("\n", 0, match.start("value")) + 1
                found.append((value, line, match.group(0)))
            if not found:
                continue
            if len({normalize(value) if normalize else value for value, _, _ in found}) != 1:
                break  # Conflicting values require review, not an arbitrary pick.
            value, line, quote = max(found, key=lambda item: len(item[0])) if normalize else found[0]
            facts.append({
                "label": label, "status": "found", "value_text": qualifier + value,
                "unit": unit, "period": f"Source filing period {source['period_end']}; transaction scope as cited",
                **{key: source[key] for key in ("source_file", "source_url", "accession_number", "filing_form", "period_end")},
                "source_line": line, "source_quote": quote,
                "section": "separation, financing and related-party disclosures",
            })
            return
        facts.append({"label": label, "status": "not known", "reason": "No unambiguous source match in the saved filings."})

    parent = str(status.get("parent") or "")
    alias = re.sub(r",?\s+(?:Corporation|Corp\.?|Company|Inc\.?)$", "", parent, flags=re.I)
    if alias:
        find("Parent", rf"(?:subsidiar[^\n]{{0,70}}?of\s+|parent\s+)(?P<value>{re.escape(alias)}(?:\s+Corporation)?)\b", normalize=lambda value: re.sub(r"\s+Corporation$", "", value, flags=re.I).casefold())
    else:
        facts.append({"label": "Parent", "status": "not known", "reason": "No parent candidate in the frozen registry."})
    find("Distribution ratio", r"(?:stockholders|holders of record)[^\n]{0,240}?(?P<value>one share[^\n]{0,100}?for every (?:one|two|three|four|five|\d+) shares[^.\n]{0,70})")
    for key, label, scope in (("record_date", "Record date", r"record"), ("distribution_date", "Distribution date", r"completed|distributed")):
        value = str(status.get(key) or "")
        try:
            date_text = _date_text(value)
        except ValueError:
            date_text = ""
        candidates = []
        if date_text:
            for source in sources:
                for number, line in enumerate(source["text"].splitlines(), 1):
                    if date_text in line and re.search(scope, line, re.I):
                        candidates.append({
                            "label": label, "status": "found", "value_text": value, "unit": "date",
                            "period": "Distribution event", "source_line": number, "source_quote": line,
                            "section": "completed distribution and record date",
                            **{k: source[k] for k in ("source_file", "source_url", "accession_number", "filing_form", "period_end")},
                        })
                if candidates:
                    break
        facts.append(candidates[0] if candidates else {"label": label, "status": "not known", "reason": "Registry date not confirmed in a matching saved filing line."})

    find("Senior notes issued", rf"\$(?P<value>{AMOUNT})\s+billion\s+in\s+(?:our\s+)?senior notes", "USD billions")
    find("Term loan issued", rf"\$(?P<value>{AMOUNT})\s+billion\s+term loan", "USD billions")
    if alias:
        find("Cash paid to parent", rf"approximately\s+\$(?P<value>{AMOUNT})\s+billion\s+in\s+cash\s+to\s+{re.escape(alias)}\b", "USD billions", "approximately ")
    find("Transition services term", r"(?P<value>generally not longer than \d+ months after the Spin-Off)", "months")
    find("Historical transition expense", rf"(?P<value>{AMOUNT})\s+million under the Transition Services Agreement during the three and four-month periods ended [A-Z][a-z]+ \d{{1,2}}, \d{{4}}, respectively", "USD millions", "four-month expense: ", predicate=lambda match, source: source["period_end"] != "not known" and _date_text(source["period_end"]) in match.group(0))
    find("Reported annual separation costs", rf"costs related to the Spin-Off of \$(?P<value>{AMOUNT}) million in (?P<year>\d{{4}})", "USD millions", predicate=lambda match, source: source["filing_form"] == "10-K" and source["period_end"][:4] == match.group("year"))
    find("Reported transition-period separation and other costs", rf"separation and other costs of \${AMOUNT} million in the third quarter and \$(?P<value>{AMOUNT}) million in the four months ended [A-Z][a-z]+ \d{{1,2}}, \d{{4}}", "USD millions", "four-month reported expense: ", predicate=lambda match, source: source["period_end"] != "not known" and _date_text(source["period_end"]) in match.group(0))

    def current_balance_column(match, source):
        if source["period_end"] == "not known":
            return False
        preceding = source["text"][:match.start()].splitlines()[-40:]
        if not any(re.search(r"in millions", line, re.I) for line in preceding):
            return False
        for line in reversed(preceding):
            dates = re.findall(r"[A-Z][a-z]+\s+\d{1,2},\s+\d{4}", line) if "|" in line else []
            if len(dates) >= 2:
                return dates[0] == _date_text(source["period_end"])
        return False

    find("Funded debt carrying amount excluding finance leases", rf"(?m)^Total unsecured debt\s*\|\s*(?P<value>{AMOUNT})", "USD millions", predicate=current_balance_column)
    find("Finance-lease liabilities", rf"(?m)^Finance lease liabilities\s*\|\s*(?P<value>{AMOUNT})", "USD millions", predicate=current_balance_column)
    find("Reported cash", rf"Cash totaled\s+\$(?P<value>{AMOUNT})\s+million\s+as of\s+[A-Z][a-z]+ \d{{1,2}}, \d{{4}}", "USD millions", predicate=lambda match, source: source["period_end"] != "not known" and _date_text(source["period_end"]) in match.group(0))
    find("Net pension liabilities", rf"net pension liabilities of\s*\$\s*(?P<value>{AMOUNT})\s*million", "USD millions", predicate=lambda match, source: source["period_end"] != "not known" and _date_text(source["period_end"]) in source["text"][max(0, match.start()-100):match.start()])

    # A source paragraph can establish a risk or obligation without establishing
    # the amount to normalize. Preserve that distinction; do not estimate it.
    for label, pattern in (
        ("Recurring standalone costs", r"(?P<value>(?:we\s+)?(?:will continue to incur|expect to incur)\s+(?:incremental|recurring) costs)"),
        ("Liabilities requiring review", r"(?P<value>we agreed to assume and indemnify[^.\n]+liabilities)"),
        ("Restrictions requiring review", r"(?P<value>The Credit Facilities contain certain negative covenants[^\n]{1,2000})"),
        ("Tax-related restrictions requiring review", r"(?P<value>We have agreed in the Tax Matters Agreement[^\n]{1,2400})"),
    ):
        find(label, pattern)
    facts.append({
        "label": "Verified recurring annual standalone cost", "status": "not known",
        "reason": "No validated full-year recurring-cost input. Historical transition expenses are not annualized or treated as all incremental or non-recurring.",
    })
    return facts
