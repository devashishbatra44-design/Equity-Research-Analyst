"""Synthetic saved SEC text; no model call, vendor data or issuer constants."""

import json

from equity_research_crewai.spinoff_filing_facts import extract_spinoff_facts


def inputs(run):
    accession = "0000000001-30-000001"
    manifest = {"filings": {"10-q": {"form": "10-Q", "reporting_period": "2030-09-30", "accession_number": accession}}, "documents": {"10-q": {"source_url": "https://www.sec.gov/Archives/test.htm"}}}
    (run / "manifest.json").write_text(json.dumps(manifest))
    text = """iso4217:USD
As a subsidiary of Parent Corporation prior to the Spin-Off, we used shared services.
The stockholders received one share of the Company's stock for every two shares of Parent common stock.
Holders of record as of May 15, 2030 received the distribution.
The Spin-Off was completed on June 1, 2030.
We issued $3.7 billion in senior notes and a $0.6 billion term loan.
The distribution of approximately $4.1 billion in cash to Parent was funded by borrowing.
Services are provided generally not longer than 24 months after the Spin-Off.
We recognized expenses of $
20
million and $
30
million under the Transition Services Agreement during the three and four-month periods ended September 30, 2030, respectively.
We expect to incur recurring costs required to operate new functions.
We incurred separation and other costs of $105 million in the third quarter and $127 million in the four months ended September 30, 2030.
We agreed to assume and indemnify Parent for certain liabilities.
The terms may restrict our ability to issue stock without consent.
"""
    # Keep a late exception in a long covenant paragraph; never truncate it.
    text += "The Credit Facilities contain certain negative covenants " + "qualified terms; " * 150 + "subject to stated exceptions.\n"
    (run / "10-q.txt").write_text(text)
    return {"applicable": True, "parent": "Parent Corporation", "record_date": "2030-05-15", "distribution_date": "2030-06-01"}


def test_source_lines_units_and_historical_scope_are_saved(tmp_path):
    status = inputs(tmp_path)
    facts = {fact["label"]: fact for fact in extract_spinoff_facts(tmp_path, status)}
    for name in ("Parent", "Distribution ratio", "Record date", "Distribution date", "Senior notes issued", "Term loan issued", "Cash paid to parent", "Transition services term", "Historical transition expense"):
        assert facts[name]["status"] == "found", name
    assert facts["Senior notes issued"]["value_text"] == "3.7"
    assert facts["Senior notes issued"]["unit"] == "USD billions"
    assert facts["Cash paid to parent"]["value_text"].startswith("approximately ")
    expense = facts["Historical transition expense"]
    assert expense["value_text"] == "four-month expense: 30"
    assert (tmp_path / expense["source_file"]).read_text().splitlines()[expense["source_line"] - 1] == "30"
    assert facts["Verified recurring annual standalone cost"]["status"] == "not known"
    assert facts["Reported transition-period separation and other costs"]["value_text"] == "four-month reported expense: 127"
    assert facts["Restrictions requiring review"]["value_text"].endswith("subject to stated exceptions.")


def test_conflicting_amounts_are_not_arbitrarily_selected(tmp_path):
    status = inputs(tmp_path)
    path = tmp_path / "10-q.txt"
    path.write_text(path.read_text()+"\nA second event issued $4.7 billion in senior notes.\n")
    fact = next(f for f in extract_spinoff_facts(tmp_path, status) if f["label"] == "Senior notes issued")
    assert fact["status"] == "not known"


def test_registry_date_must_appear_in_the_right_filing_context(tmp_path):
    status = inputs(tmp_path)
    status["record_date"] = "2030-06-01"
    fact = next(f for f in extract_spinoff_facts(tmp_path, status) if f["label"] == "Record date")
    assert fact["status"] == "not known"


def test_non_registry_issuer_does_not_get_spin_facts(tmp_path):
    assert extract_spinoff_facts(tmp_path, {"applicable": False}) == []


def test_untrusted_source_and_mismatched_transition_period_are_not_used(tmp_path):
    status = inputs(tmp_path)
    path = tmp_path / "10-q.txt"
    path.write_text(path.read_text().replace("periods ended September 30, 2030", "periods ended September 30, 2029"))
    data = {f["label"]: f for f in extract_spinoff_facts(tmp_path, status)}
    assert data["Historical transition expense"]["status"] == "not known"
    manifest = json.loads((tmp_path / "manifest.json").read_text())
    manifest["documents"]["10-q"]["source_url"] = "https://example.test/untrusted"
    (tmp_path / "manifest.json").write_text(json.dumps(manifest))
    assert all(f["status"] == "not known" for f in extract_spinoff_facts(tmp_path, status))


def test_dollar_sign_does_not_establish_us_currency_or_one_time_addback(tmp_path):
    status = inputs(tmp_path)
    path = tmp_path / "10-q.txt"
    path.write_text(path.read_text().replace("iso4217:USD", "iso4217:CAD"))
    data = {f["label"]: f for f in extract_spinoff_facts(tmp_path, status)}
    assert data["Senior notes issued"]["status"] == "not known"
    assert data["Reported transition-period separation and other costs"]["status"] == "not known"
    assert data["Parent"]["status"] == "found"
    assert data["Verified recurring annual standalone cost"]["status"] == "not known"


def test_reported_annual_separation_cost_requires_the_annual_period(tmp_path):
    status = inputs(tmp_path)
    manifest = json.loads((tmp_path / "manifest.json").read_text())
    manifest["filings"]["10-k"] = {"form": "10-K", "reporting_period": "2030-05-31", "accession_number": "0000000001-30-000002"}
    manifest["documents"]["10-k"] = {"source_url": "https://www.sec.gov/Archives/annual.htm"}
    (tmp_path / "manifest.json").write_text(json.dumps(manifest))
    path = tmp_path / "10-k.txt"
    path.write_text("iso4217:USD\nWe incurred costs related to the Spin-Off of $492 million in 2030.\n")
    data = {f["label"]: f for f in extract_spinoff_facts(tmp_path, status)}
    assert data["Reported annual separation costs"]["value_text"] == "492"
    assert data["Reported annual separation costs"]["period_end"] == "2030-05-31"
    assert data["Verified recurring annual standalone cost"]["status"] == "not known"
    path.write_text(path.read_text().replace("in 2030", "in 2029"))
    data = {f["label"]: f for f in extract_spinoff_facts(tmp_path, status)}
    assert data["Reported annual separation costs"]["status"] == "not known"


def test_balance_amount_excludes_new_lease_additions_and_checks_the_current_column(tmp_path):
    status = inputs(tmp_path)
    path = tmp_path / "10-q.txt"
    path.write_text(path.read_text()+"\nDebt amounts (in millions)\nAmount | September 30, 2030 | May 31, 2030\nTotal unsecured debt | 4,166 | 4,264\nFinance lease liabilities | 255 | 263\nRight-of-use assets obtained in exchange for new finance lease liabilities | 7 | 65\n")
    data = {f["label"]: f for f in extract_spinoff_facts(tmp_path, status)}
    assert data["Finance-lease liabilities"]["value_text"] == "255"
    assert data["Funded debt carrying amount excluding finance leases"]["value_text"] == "4,166"
    path.write_text(path.read_text().replace("September 30, 2030 | May 31, 2030", "May 31, 2030 | September 30, 2030"))
    data = {f["label"]: f for f in extract_spinoff_facts(tmp_path, status)}
    assert data["Finance-lease liabilities"]["status"] == "not known"


def test_full_worksheet_checks_found_spin_amounts_and_rejects_a_changed_copy(tmp_path, monkeypatch):
    from datetime import date
    from equity_research_crewai import full_worksheet as worksheet
    from equity_research_crewai.numeric_hook import verify_file
    from equity_research_crewai.worksheet_persona_call import build_handoff
    status = inputs(tmp_path)
    accession = "0000000001-30-000001"
    status.update(form10_accession=accession, form10_url=f"https://www.sec.gov/Archives/{accession}.txt")
    manifest = json.loads((tmp_path / "manifest.json").read_text())
    manifest["filings"]["10-k"] = {"form": "10-K", "accession_number": accession}
    (tmp_path / "manifest.json").write_text(json.dumps(manifest))
    def fact(value):
        return {"current": {"value": value, "period_end": "2030-01-31", "source_url": "https://www.sec.gov/Archives/test.htm", "filing_form": "10-K", "accession_number": accession}}
    (tmp_path / "facts.json").write_text(json.dumps({"concepts": {"net_income": fact(100000000), "property_equipment_additions": fact(20000000)}}, indent=2))
    (tmp_path / "10-k.txt").write_text("CONSOLIDATED STATEMENTS OF CASH FLOWS\nDepreciation and amortization | 10\nWeighted average shares\nDiluted | 50\n")
    (tmp_path / "form-10.txt").write_text(f"ACCESSION NUMBER: {accession}\n<TYPE>10-12B\nSynthetic registration")
    monkeypatch.setattr(worksheet, "_write_market_summary", lambda *a: {"status": "not available", "source": "LSEG"})
    def ownership(run, *a):
        data = {"complete": True}
        (run / "ownership_audit.json").write_text(json.dumps(data))
        return data
    monkeypatch.setattr(worksheet, "_write_ownership_audit", ownership)
    def persona(run):
        handoff = json.dumps(build_handoff(run))
        assert "spinoff_filing_evidence" in handoff
        assert "volume" not in handoff.casefold()
        assert "latest_close" not in handoff
        (run / "persona_output.md").write_text("Synthetic qualitative assessment")
    monkeypatch.setattr(worksheet, "run_persona", persona)
    worksheet.build_full_worksheet(tmp_path, "TEST", status, through_date=date(2030, 10, 1))
    result = verify_file(tmp_path / "worksheet.json")
    assert result.ok, result.errors
    text = (tmp_path / "worksheet.md").read_text()
    assert "Senior notes issued: 3.7 USD billions" in text
    assert "four-month expense: 30 USD millions" in text
    assert "View: not computed" in text
    (tmp_path / "worksheet.md").write_text(text.replace("Senior notes issued: 3.7", "Senior notes issued: 4.7"))
    assert not verify_file(tmp_path / "worksheet.json").ok
