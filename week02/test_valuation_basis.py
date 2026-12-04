"""Synthetic release-basis regressions; no market-data lists or model calls."""

import copy
import json

import pytest

from week02 import desk_steps
from week02.valuation_basis import extract_annual_eps, pe_calculations


def facts():
    def value(number, end="2030-01-31"):
        return {"current": {"value": number, "period_end": end, "unit": "USD/shares"}}
    concepts = {key: value(10) for key in ("total_revenue", "operating_income", "net_income", "stockholders_equity", "long_term_debt", "current_long_term_debt", "cash_from_operations", "property_equipment_additions")}
    concepts["diluted_eps"] = value(2)
    return {"concepts": concepts}


def release(tmp_path, *, row="Diluted earnings per share | $ | 1.20 | $ | 0.80 | $ | 4.00 | $ | 2.00 | 50% | 100%", heading="Results Summary"):
    (tmp_path / "manifest.json").write_text(json.dumps({"filings": {"8-k": {"accession_number": "0000000001-31-000001"}}, "documents": {"exhibit-99-1": {"source_url": "https://www.sec.gov/Archives/000000000131000001/release.htm"}}}))
    text = "Reported results for its fourth quarter and fiscal year ended Jan. 31, 2031.\n" + heading + "\nQ4 FY2031 | Q4 FY2030 | FY2031 | FY2030 | FY2031 vs. FY2030\n" + row + "\nNon-GAAP Results\nNon-GAAP diluted EPS | 2 | 1 | 9 | 8\n"
    (tmp_path / "exhibit-99-1.txt").write_text(text)
    return extract_annual_eps(tmp_path)


def with_release(data, claim):
    return {**data, "earnings_release_extraction": {"claims": {"annual_diluted_eps": claim}}}


def test_newer_full_year_eps_selects_the_annual_column_and_preserves_core_facts(tmp_path):
    data = facts()
    original = copy.deepcopy(data)
    claim = release(tmp_path)
    assert claim["value"] == 4
    assert claim["period_end"] == "2031-01-31"
    assert claim["source_line_start"] == 4
    result = desk_steps.calculate_measures(with_release(data, claim), 40)["calculations"]
    assert result["price_to_earnings"]["result"] == 10
    assert result["price_to_earnings_10k"]["result"] == 20
    assert result["price_to_earnings"]["sources"]["diluted_eps"] == "exhibit-99-1.txt:4"
    assert "not TTM" in result["price_to_earnings"]["note"]
    assert data == original


@pytest.mark.parametrize("change", ["non_gaap", "missing_row", "missing_source", "zero", "conflict"])
def test_unverified_or_zero_newer_annual_eps_cannot_silently_use_old_eps(tmp_path, change):
    claim = release(tmp_path, heading="Non-GAAP Results" if change == "non_gaap" else "Results Summary", row="Revenue | 1 | 2 | 3 | 4" if change == "missing_row" else "Diluted earnings per share | 1 | 2 | 0 | 4" if change == "zero" else "Diluted earnings per share | 1 | 2 | 4 | 3")
    if change == "missing_source": claim["source_url"] = None
    if change == "conflict":
        path = tmp_path / "exhibit-99-1.txt"
        path.write_text(path.read_text()+"\nGAAP Results\nQ4 FY2031 | Q4 FY2030 | FY2031 | FY2030\nDiluted EPS | 1 | 2 | 5 | 3\n")
        claim = extract_annual_eps(tmp_path)
        assert claim["status"] == "candidate_ambiguity"
    result = pe_calculations(with_release(facts(), claim), 40)
    assert result["price_to_earnings"]["validation_status"] == "unavailable"
    assert result["price_to_earnings_10k"]["result"] == 20


def test_older_or_same_release_keeps_explicit_10k_basis(tmp_path):
    claim = release(tmp_path)
    data = facts()
    data["concepts"]["diluted_eps"]["current"]["period_end"] = claim["period_end"]
    result = pe_calculations(with_release(data, claim), 40)
    assert result["price_to_earnings"]["result"] == 20
    assert "10-K" in result["price_to_earnings"]["valuation_basis"]


def test_quarter_only_release_is_not_annualized(tmp_path):
    release(tmp_path)
    (tmp_path / "exhibit-99-1.txt").write_text("Third quarter ended October 31, 2031.\nGAAP diluted EPS was $1.00.\n")
    claim = extract_annual_eps(tmp_path)
    assert claim["status"] == "not_found"
    assert claim["period_end"] is None
    assert pe_calculations(with_release(facts(), claim), 40)["price_to_earnings"]["result"] == 20


def test_step_six_refreshes_pe_before_models_without_discarding_other_calculations(tmp_path, monkeypatch):
    claim = release(tmp_path)
    data = facts()
    (tmp_path / "facts.json").write_text(json.dumps(data))
    (tmp_path / "calculations.json").write_text(json.dumps({"calculations": {"existing_check": {"result": 123}}}))
    monkeypatch.setattr(desk_steps, "extract_release_claims", lambda *a: {"claims": {"annual_diluted_eps": claim}})
    args = desk_steps.build_parser().parse_args(["TEST", "--price", "40"])
    manifest = {"steps": {}, "arguments": {}, "run_status": "running"}
    desk_steps.execute_step(6, None, None, args, tmp_path, manifest)
    result = json.loads((tmp_path / "calculations.json").read_text())["calculations"]
    assert result["price_to_earnings"]["result"] == 10
    assert result["existing_check"]["result"] == 123


def test_negative_annual_eps_is_not_replaced_with_positive_adjusted_eps(tmp_path):
    claim = release(tmp_path, row="Diluted earnings per share | 1 | 2 | (0.50) | 4")
    result = pe_calculations(with_release(facts(), claim), 40)["price_to_earnings"]
    assert result["inputs"]["diluted_eps"] == -0.5
    assert "non-meaningful" in result["note"]


def test_missing_price_stays_unavailable(tmp_path):
    result = pe_calculations(with_release(facts(), release(tmp_path)), None)
    assert result["price_to_earnings"]["result"] is None
    assert result["price_to_earnings_10k"]["result"] is None


def test_source_notes_use_the_selected_denominator_and_period(tmp_path):
    from week02.desk_app import quantitative_source_notes
    calculated = pe_calculations(with_release(facts(), release(tmp_path)), 40)
    context = {"annual_facts": {}, "calculations": calculated, "price_provenance": {"share_price": 40, "result": 10, "date": "test date", "source": "synthetic"}, "peers": {}, "quarterly_release_claims": {}}
    text = quantitative_source_notes(context)
    assert "40 / 4.0" in text
    assert "2031-01-31" in text
    assert "newer full-year release" in text


def test_completed_year_after_filing_date_is_refused(tmp_path):
    release(tmp_path)
    path = tmp_path / "manifest.json"
    payload = json.loads(path.read_text())
    payload["filings"]["8-k"]["filing_date"] = "2030-12-31"
    path.write_text(json.dumps(payload))
    claim = extract_annual_eps(tmp_path)
    assert claim["status"] == "not_found"
    assert "after the release filing date" in claim["reason"]
