"""Make the single bounded persona call for one saved investor worksheet."""

from __future__ import annotations

import argparse
import json
import re
from decimal import Decimal
from pathlib import Path

from .main import run_role


INSTRUCTION = """You are a bounded investor-persona analyst.
Use only the human persona, cited facts, and code-built results supplied in the JSON hand-off.
Do not calculate a number. Do not repeat a financial amount, rate, score or threshold. Refer to evidence by its fact or calculation ID.
An exact supplied SEC accession or filing-form name may appear as a citation; it is a source identifier, not a financial quantity.
Do not decide liquidity, conviction, a recommendation, or a final release view.
Return exactly three headings: Why the security may be cheap; Why the security may not be cheap; What would change my view.
Under each heading, write one short paragraph. Preserve the human next-filing condition without adding a threshold.
"""


def build_handoff(run: Path) -> dict[str, object]:
    """Build an issuer-neutral handoff with no close or volume figures."""

    persona = (run / "HUMAN_INVESTOR_PERSONA.md").read_text(encoding="utf-8")
    manifest = json.loads((run / "manifest.json").read_text(encoding="utf-8"))
    facts_document = json.loads((run / "facts.json").read_text(encoding="utf-8"))
    calculations = json.loads((run / "worksheet_calculations.json").read_text(encoding="utf-8"))
    ownership = json.loads((run / "ownership_audit.json").read_text(encoding="utf-8"))
    annual = manifest["filings"]["10-k"]
    concepts = facts_document["concepts"]
    net = concepts["net_income"]["current"]
    capex = concepts["property_equipment_additions"]["current"]
    facts = {
        "F1": (
            "Annual net income is saved in facts.json with period, units, form, accession, URL, "
            f"and XBRL tag. Source accession: {net['accession_number']}."
        ),
        "F2": (
            "Annual capital expenditures are saved in facts.json with period, units, form, accession, URL, "
            f"and XBRL tag. Source accession: {capex['accession_number']}."
        ),
        "F3": (
            "The annual filing is saved locally for the owner-cash-flow calculation. "
            f"Source: {annual['form']} accession {annual['accession_number']}."
        ),
        "F4": (
            "The ownership audit records whether officer or director transaction-code P purchases were found. "
            f"Audit complete: {bool(ownership.get('complete'))}."
        ),
    }
    owner = Decimal(str(calculations["owner_cash_flow_usd_millions"]))
    sign = "positive" if owner > 0 else "negative" if owner < 0 else "zero"
    code_results = {
        "C1": f"Historical course-formula owner cash flow is {sign}. The exact amount, units and source inputs remain in worksheet_calculations.json:owner_cash_flow_usd_millions. Refer only to this evidence ID.",
        "C2": "The frozen low value is " + ("not computed" if calculations["low_value_usd_per_share"] == "not computed" else "computed") + ". Its exact saved result remains in worksheet_calculations.json:low_value_usd_per_share. Refer only to this evidence ID.",
        "C3": "The frozen mid value is " + ("not computed" if calculations["mid_value_usd_per_share"] == "not computed" else "computed") + ". Its exact saved result remains in worksheet_calculations.json:mid_value_usd_per_share. Refer only to this evidence ID.",
    }
    if calculations.get("spinoff_facts"):
        fields = ("label", "status", "unit", "source_file", "source_url", "accession_number", "filing_form", "reason")
        facts["F5"] = {
            "spinoff_filing_evidence": [{key: fact[key] for key in fields if key in fact} for fact in calculations["spinoff_facts"]],
            "normalization_limit": "Historical transition expenses do not establish a recurring annual standalone cost. Do not annualize or estimate it.",
        }
    return {
        "human_persona": persona,
        "facts": facts,
        "code_results": code_results,
        "task": [
            "Explain why the security may be cheap.",
            "Explain why the security may not be cheap.",
            "State the human next-filing condition that would change the view.",
        ],
        "expected_output": (
            "Exactly three Markdown headings with one short paragraph under each. "
            "No calculations, no repeated numbers, no liquidity decision, no conviction, "
            "no recommendation, and no final release view."
        ),
    }


def run_persona(run: Path) -> Path:
    """Save the exact handoff, make one bounded call, and save its output."""

    handoff = build_handoff(run)
    (run / "model_input.md").write_text(
        "# Saved Persona-Call Input\n\n```json\n"
        + json.dumps(handoff, indent=2)
        + "\n```\n",
        encoding="utf-8",
    )
    output = run_role(
        "Investor Persona",
        INSTRUCTION,
        json.dumps(handoff),
        model="",
        temperature=0.1,
    )

    def refuse(reason: str) -> None:
        (run / "persona_refusal.json").write_text(
            json.dumps({"status": "refused", "reason": reason, "unaccepted_output": output}, indent=2) + "\n",
            encoding="utf-8",
        )
        raise RuntimeError(reason)

    if not output.strip():
        refuse("The Investor Persona returned no output.")
    headings = re.findall(r"(?m)^#{1,6}\s+(.+?)\s*$", output)
    expected = [
        "Why the security may be cheap",
        "Why the security may not be cheap",
        "What would change my view",
    ]
    if headings != expected:
        refuse("The Investor Persona must return the three required headings in order.")
    separators = str.maketrans({character: "-" for character in "‐‑‒–—―"})
    bounded = output.translate(separators)
    supplied_accessions = set(re.findall(r"\b\d{10}-\d{2}-\d{6}\b", json.dumps(handoff.get("facts", {})).translate(separators)))
    for accession in supplied_accessions:
        bounded = bounded.replace(accession, "")
    bounded = re.sub(r"\b[FC]\d+\b|\bForm\s+4(?:/A)?\b|\b(?:10-[KQ]|8-K)\b", "", bounded, flags=re.I)
    if re.search(r"(?<!\w)[+-]?\d", bounded):
        refuse("The Investor Persona repeated or calculated a number; use supplied evidence IDs only.")
    path = run / "persona_output.md"
    path.write_text(output.strip() + "\n", encoding="utf-8")
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", required=True, type=Path)
    args = parser.parse_args()
    print(run_persona(args.run))


if __name__ == "__main__":
    main()
