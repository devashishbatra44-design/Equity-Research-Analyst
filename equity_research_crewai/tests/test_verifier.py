from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

from equity_research_crewai.verifier import (
    _numbers,
    _quarter_eps,
    _release_quarter_revenues,
    load_json,
    verify_core_claims,
    verify_all_other_numbers,
    verify_insight_claims,
    verify_saved_run,
)


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
CLEAN_RUN = REPOSITORY_ROOT / "week02" / "runs" / "COSTCO_WHOLESALE_CORP_NEW_COST_20261102_234708"
NETFLIX_RUN = REPOSITORY_ROOT / "week02" / "runs" / "NETFLIX_INC_NFLX_20261102_202506"


def copy_run(tmp_path: Path, name: str) -> Path:
    destination = tmp_path / name
    shutil.copytree(CLEAN_RUN, destination)
    return destination


def mark_for(marks, prefix: str):
    return next(mark for mark in marks if mark.claim.startswith(prefix))


def test_clean_report_has_all_eleven_core_claims_correct() -> None:
    report = (CLEAN_RUN / "report.md").read_text(encoding="utf-8")
    marks = verify_core_claims(CLEAN_RUN, report)
    assert len(marks) == 11
    assert {mark.mark for mark in marks} == {"Correct"}


def test_repeated_identical_free_cash_flow_is_not_marked_wrong() -> None:
    report = (CLEAN_RUN / "report.md").read_text(encoding="utf-8")
    report = report.replace(
        "Free cash flow was $9,382 million.",
        "Free cash flow was $9,382 million.\n\nDalio lens: positive free cash flow of $9,382 million.",
        1,
    )
    marks = verify_core_claims(CLEAN_RUN, report)
    assert mark_for(marks, "8.").mark == "Correct"


def test_negative_free_cash_flow_with_standard_currency_sign_is_correct(tmp_path: Path) -> None:
    run = copy_run(tmp_path, "negative_fcf")
    calculations_path = run / "calculations.json"
    calculations = json.loads(calculations_path.read_text(encoding="utf-8"))
    calculations["calculations"]["free_cash_flow"]["result"] = -9_382_000_000
    calculations_path.write_text(json.dumps(calculations), encoding="utf-8")
    report = (run / "report.md").read_text(encoding="utf-8")
    report = report.replace("Free cash flow was $9,382 million.", "Free cash flow was -$9,382 million.", 1)
    marks = verify_core_claims(run, report)
    assert mark_for(marks, "8.").mark == "Correct"


def test_accounting_parentheses_are_parsed_as_negative_values() -> None:
    assert _numbers("Total (deficit) equity | ( 497 ) | 2,393") == [-497.0, 2393.0]


def test_seeded_eps_error_is_wrong_and_corrected(tmp_path: Path) -> None:
    run = copy_run(tmp_path, "seeded_eps")
    report_path = run / "report.md"
    report = report_path.read_text(encoding="utf-8")
    report = report.replace(
        "annual GAAP diluted earnings per share of $20.76",
        "annual GAAP diluted earnings per share of $21.76",
        1,
    )
    report_path.write_text(report, encoding="utf-8")
    _, marks, _, _ = verify_saved_run(run)
    mark = mark_for(marks, "5.")
    assert mark.mark == "Wrong"
    assert "$21.76" in mark.report_said
    assert mark.filing_says == "$20.76"
    assert "10-k.txt:1294" in mark.evidence


def test_invented_growth_is_wrong(tmp_path: Path) -> None:
    run = copy_run(tmp_path, "invented_growth")
    report_path = run / "report.md"
    report = report_path.read_text(encoding="utf-8")
    insertion = "\nInvented test claim: Annual revenue growth was 14.14%.\n"
    report = re.sub(r"(Annual revenue growth was 10\.14%\.)", r"\1" + insertion, report, count=1)
    report_path.write_text(report, encoding="utf-8")
    _, marks, _, _ = verify_saved_run(run)
    assert mark_for(marks, "2.").mark == "Wrong"


def test_verified_report_keeps_filings_line_first(tmp_path: Path) -> None:
    run = copy_run(tmp_path, "clean")
    original_first = (run / "report.md").read_text(encoding="utf-8").splitlines()[0]
    verified_path, _, _, _ = verify_saved_run(run)
    verified = verified_path.read_text(encoding="utf-8")
    assert verified.splitlines()[0] == original_first
    assert "## Verifier marks" in verified


def test_deterministic_reaudit_does_not_call_model_review_unavailable(tmp_path: Path) -> None:
    run = copy_run(tmp_path, "deterministic_reaudit")
    verified_path, _, _, _ = verify_saved_run(run)
    verified = verified_path.read_text(encoding="utf-8")
    assert "did not request a new model definition review" in verified
    assert "does not imply that the graph's original model review was unavailable" in verified


def test_attempted_model_review_failure_is_disclosed(tmp_path: Path) -> None:
    run = copy_run(tmp_path, "failed_model_review")

    def fail_review(_: str) -> str:
        raise RuntimeError("provider unavailable")

    verified_path, _, semantic_review, _ = verify_saved_run(run, fail_review)
    verified = verified_path.read_text(encoding="utf-8")
    assert semantic_review is None
    assert "was requested but did not produce a parsed review" in verified
    assert "RuntimeError: provider unavailable" in verified


def test_completed_model_review_is_rendered(tmp_path: Path) -> None:
    run = copy_run(tmp_path, "completed_model_review")

    def completed_review(_: str) -> str:
        return json.dumps(
            {
                "assessments": [
                    {
                        "claim": "Definition check",
                        "mark": "Correct",
                        "reason": "The period and definition match.",
                    }
                ]
            }
        )

    verified_path, _, semantic_review, _ = verify_saved_run(run, completed_review)
    verified = verified_path.read_text(encoding="utf-8")
    assert semantic_review is not None
    assert "**Correct — Definition check:** The period and definition match." in verified


def test_sentence_period_after_eps_is_not_parsed_as_part_of_number() -> None:
    report = (CLEAN_RUN / "report.md").read_text(encoding="utf-8")
    report = report.replace(
        "annual GAAP diluted earnings per share of $20.76 for",
        "annual GAAP diluted EPS was $20.76. The period was",
        1,
    )
    marks = verify_core_claims(CLEAN_RUN, report)
    assert mark_for(marks, "5.").mark == "Correct"


def test_plain_arithmetic_label_and_attributable_net_income_word_order() -> None:
    report = (CLEAN_RUN / "report.md").read_text(encoding="utf-8")
    report = report.replace("**Formula:**", "Arithmetic:")
    report = report.replace(
        "annual net income of $9,226 million",
        "annual net income attributable to the company was $9,226 million",
        1,
    )
    marks = verify_core_claims(CLEAN_RUN, report)
    assert {mark.mark for mark in marks} == {"Correct"}


def test_insight_number_is_checked_against_its_cited_line() -> None:
    correct = "Insight: Annual GAAP diluted EPS was $20.76. (10-k.txt:1294)"
    wrong = "Insight: Annual GAAP diluted EPS was $21.76. (10-k.txt:1294)"
    correct_marks = verify_insight_claims(CLEAN_RUN, correct)
    wrong_marks = verify_insight_claims(CLEAN_RUN, wrong)
    assert correct_marks[0].mark == "Correct"
    assert wrong_marks[0].mark == "Wrong"


def test_insight_accepts_line_range_and_code_calculation() -> None:
    insight = (
        "Insight: Total revenue was $95,723 million and the FY-EPS P/E was 47.7905x. "
        "(exhibit-99-1.txt:37-39) (calculations.json:price_to_earnings)"
    )
    marks = verify_insight_claims(CLEAN_RUN, insight)
    assert marks[0].mark == "Correct"


def test_insight_accepts_code_computed_quarter_growth_from_cited_release_row() -> None:
    insight = (
        "Insight: Current-quarter revenue growth was 11.10% (exhibit-99-1.txt:39), "
        "compared with latest-fiscal-year revenue growth of 10.14% "
        "(calculations.json:revenue_growth)."
    )
    marks = verify_insight_claims(CLEAN_RUN, insight)
    assert marks[0].mark == "Correct"


def test_unavailable_debt_to_equity_does_not_crash_or_invent_zero(tmp_path: Path) -> None:
    run = copy_run(tmp_path, "unavailable_debt")
    calculations_path = run / "calculations.json"
    calculations = json.loads(calculations_path.read_text(encoding="utf-8"))
    calculations["calculations"]["debt_to_equity"].update(
        {
            "inputs": {},
            "arithmetic": "",
            "result": None,
            "validation_status": "unavailable",
            "unavailable_reason": "The current portion of long-term debt is not stated in the supplied facts.",
        }
    )
    calculations_path.write_text(json.dumps(calculations), encoding="utf-8")
    report_path = run / "report.md"
    report = report_path.read_text(encoding="utf-8")
    report = re.sub(
        r"Debt to equity was 0\.17[^\n]*",
        "Debt to equity was not stated in the filings because the current debt input is unavailable.",
        report,
        count=1,
        flags=re.IGNORECASE,
    )
    marks = verify_core_claims(run, report)
    mark = mark_for(marks, "7.")
    assert mark.mark == "Not in filings"
    assert mark.report_said.lower().startswith("debt to equity")


def test_number_for_unavailable_debt_to_equity_is_unsupported(tmp_path: Path) -> None:
    run = copy_run(tmp_path, "invented_debt")
    calculations_path = run / "calculations.json"
    calculations = json.loads(calculations_path.read_text(encoding="utf-8"))
    calculations["calculations"]["debt_to_equity"].update(
        {
            "inputs": {},
            "arithmetic": "",
            "result": None,
            "validation_status": "unavailable",
            "unavailable_reason": "The current portion of long-term debt is not stated in the supplied facts.",
        }
    )
    calculations_path.write_text(json.dumps(calculations), encoding="utf-8")
    marks = verify_core_claims(run, (run / "report.md").read_text(encoding="utf-8"))
    assert mark_for(marks, "7.").mark == "Unsupported"


def test_release_parser_uses_same_quarter_and_table_units() -> None:
    facts = load_json(NETFLIX_RUN / "facts.json")
    current, prior, _ = _release_quarter_revenues(NETFLIX_RUN, facts)
    eps, _ = _quarter_eps(facts)
    assert current == 12_874_176_000
    assert prior == 11_510_307_000
    assert eps == 0.87


def test_release_parser_prefers_three_month_columns_over_transition_columns(tmp_path: Path) -> None:
    run = tmp_path / "transition_table"
    run.mkdir()
    (run / "exhibit-99-1.txt").write_text(
        "(In millions)\n"
        "One Month Ended | Three Months Ended | Four Months Ended\n"
        "June 30, 2026 | June 30, 2025 | September 30, 2026 | September 30, 2025 | September 30, 2026 | September 30, 2025\n"
        "Revenue | $ 839 | $ 745 | $ 2,442 | $ 2,259 | $ 3,281 | $ 3,004\n",
        encoding="utf-8",
    )
    facts = {
        "earnings_release_extraction": {
            "claims": {
                "total_revenue": {
                    "quoted_source_text": "Revenue | $ 839 | $ 745 | $ 2,442 | $ 2,259 | $ 3,281 | $ 3,004",
                    "source_line_start": 4,
                }
            }
        }
    }
    current, prior, _ = _release_quarter_revenues(run, facts)
    assert current == 2_442_000_000
    assert prior == 2_259_000_000


def test_release_parser_falls_back_to_consolidated_revenue_prose(tmp_path: Path) -> None:
    run = tmp_path / "prose_revenue"
    run.mkdir()
    (run / "exhibit-99-1.txt").write_text(
        "heading\nConsolidated revenue was $11.20 million, compared with $18.99 million in Q3 2025.\n",
        encoding="utf-8",
    )
    facts = {"earnings_release_extraction": {"claims": {"total_revenue": {"quoted_source_text": None}}}}

    current, prior, evidence = _release_quarter_revenues(run, facts)

    assert current == 11_200_000
    assert prior == 18_990_000
    assert "exhibit-99-1.txt:2" in evidence


def test_eps_parser_prefers_three_month_columns_when_saved_extraction_is_ambiguous(tmp_path: Path) -> None:
    run = tmp_path / "transition_eps_table"
    run.mkdir()
    (run / "exhibit-99-1.txt").write_text(
        "CONDENSED CONSOLIDATED STATEMENTS OF INCOME\n"
        "One Month Ended | Three Months Ended | Four Months Ended\n"
        "June 30, 2026 | June 30, 2025 | September 30, 2026 | September 30, 2025 | September 30, 2026 | September 30, 2025\n"
        "Diluted | $ 0.56 | $ 0.76 | $ 0.98 | $ 1.95 | $ 1.54 | $ 2.70\n",
        encoding="utf-8",
    )
    facts = {"earnings_release_extraction": {"claims": {"diluted_eps": {"quoted_source_text": None}}}}

    eps, evidence = _quarter_eps(facts, run)

    assert eps == 0.98
    assert "exhibit-99-1.txt:4" in evidence


def test_eps_parser_preserves_loss_sign_from_release_table(tmp_path: Path) -> None:
    run = tmp_path / "loss_eps_table"
    run.mkdir()
    (run / "exhibit-99-1.txt").write_text(
        "Three Months Ended\n"
        "September 30, 2026 | September 30, 2025\n"
        "Basic and diluted net loss per share | $ | (1.81) | $ | (0.12)\n",
        encoding="utf-8",
    )
    facts = {"earnings_release_extraction": {"claims": {"diluted_eps": {"quoted_source_text": None}}}}

    eps, evidence = _quarter_eps(facts, run)

    assert eps == -1.81
    assert "exhibit-99-1.txt:3" in evidence


def test_eps_parser_ignores_date_and_reads_gaap_value_from_release_prose() -> None:
    quote = (
        "NVIDIA today reported revenue for the third quarter ended October 25, 2026, of $115.8 billion. "
        "For the quarter, GAAP and non-GAAP gross margins were 74.8% and 74.9%, respectively. "
        "GAAP and non-GAAP earnings per diluted share were $2.70 and $2.68, respectively."
    )
    facts = {
        "earnings_release_extraction": {
            "claims": {"diluted_eps": {"quoted_source_text": quote}}
        }
    }

    eps, evidence = _quarter_eps(facts)

    assert eps == 2.70
    assert evidence == quote


def test_core_verifier_accepts_negative_income_margin_eps_and_roe(tmp_path: Path) -> None:
    run = copy_run(tmp_path, "negative_core")
    facts = json.loads((run / "facts.json").read_text(encoding="utf-8"))
    calculations = json.loads((run / "calculations.json").read_text(encoding="utf-8"))
    facts["concepts"]["operating_income"]["current"]["value"] = -1_000_000
    facts["concepts"]["net_income"]["current"]["value"] = -2_000_000
    facts["concepts"]["diluted_eps"]["current"]["value"] = -0.50
    calculations["calculations"]["operating_margin"]["result"] = -0.01
    calculations["calculations"]["return_on_average_equity"]["result"] = -0.02
    (run / "facts.json").write_text(json.dumps(facts), encoding="utf-8")
    (run / "calculations.json").write_text(json.dumps(calculations), encoding="utf-8")
    report = (
        "# Valuation Insights\n\n"
        "### Required Course Claims — Code-Built Audit Block\n\n"
        "Annual operating income was $-1.000 million (facts.json:operating_income).\n"
        "Annual operating margin was -1.0000% (calculations.json:operating_margin).\n"
        "Annual net income attributable to the company was $-2.000 million (facts.json:net_income).\n"
        "Annual GAAP diluted EPS was $-0.50 (facts.json:diluted_eps).\n"
        "Return on average equity was -2.0000% (calculations.json:return_on_average_equity).\n"
    )

    marks = verify_core_claims(run, report)

    assert all(mark_for(marks, prefix).mark == "Correct" for prefix in ("3.", "4.", "5.", "6."))


def test_web_number_and_unsourced_number_are_unsupported() -> None:
    report = """# Test report
# Overview
Executive memberships grew 9.6% to 35.4 million ([Yahoo](https://finance.yahoo.com/example)).
An uncited operating KPI improved 7.5%.
# Investment Recommendation
The Advisor thesis uses 47.79x and is outside this deterministic check.
"""
    marks = verify_all_other_numbers(CLEAN_RUN, report)
    assert marks
    assert {mark.report_said for mark in marks} >= {"9.6%", "35.4 million", "7.5%"}
    assert {mark.mark for mark in marks} == {"Unsupported"}
    assert not any(mark.report_said == "47.79x" for mark in marks)


def test_correctly_rounded_growth_from_cited_inputs_is_correct(tmp_path: Path) -> None:
    run = copy_run(tmp_path, "rounded_growth")
    filing_path = run / "10-k.txt"
    filing_path.write_text(
        filing_path.read_text(encoding="utf-8")
        + "\nMembership fee revenue | 5,907 | 5,323\n"
        + "Net income | 9,226 | 8,099\n",
        encoding="utf-8",
    )
    lines = filing_path.read_text(encoding="utf-8").splitlines()
    membership_line = len(lines) - 1
    net_income_line = len(lines)
    report = f"""# Test report
# Overview
Membership fee revenue increased 11% (10-k.txt:{membership_line}).
Net income increased 14% (10-k.txt:{net_income_line}).
# Investment Recommendation
No number is checked here.
"""
    marks = verify_all_other_numbers(run, report)
    assert [mark.mark for mark in marks] == ["Correct", "Correct"]
    assert all("report rounding holds" in mark.evidence for mark in marks)


def test_growth_is_not_inferred_from_unrelated_percentages(tmp_path: Path) -> None:
    run = copy_run(tmp_path, "unrelated_percentages")
    filing_path = run / "10-k.txt"
    filing_path.write_text(
        filing_path.read_text(encoding="utf-8")
        + "\nOperating margin was 34.6%, up from 28.2%.\n",
        encoding="utf-8",
    )
    source_line = len(filing_path.read_text(encoding="utf-8").splitlines())
    report = f"""# Test report
# Overview
Revenue grew 23% (10-k.txt:{source_line}).
# Investment Recommendation
No number is checked here.
"""
    mark = verify_all_other_numbers(run, report)[0]
    assert mark.mark == "Unsupported"


def test_number_inside_factor_label_is_not_a_claim() -> None:
    report = """# Test report
# Overview
The DuPont 5-factor framework is used as an analytical label.
# Investment Recommendation
No number is checked here.
"""
    assert verify_all_other_numbers(CLEAN_RUN, report) == []


def test_week_count_in_period_label_is_not_a_financial_claim() -> None:
    report = """# Test report
# Overview
The company reported results for the 52 weeks ended August 30, 2026 (exhibit-99-1.txt:9).
# Investment Recommendation
No number is checked here.
"""
    assert verify_all_other_numbers(CLEAN_RUN, report) == []


def test_insight_accepts_basis_point_difference_from_cited_percentages() -> None:
    insight = (
        "Insight: The quarter operating margin of 34.6% (exhibit-99-1.txt:14) "
        "exceeded the annual operating margin of 29.49% "
        "(calculations.json:operating_margin) by 511 basis points."
    )
    marks = verify_insight_claims(NETFLIX_RUN, insight)
    assert len(marks) == 1
    assert marks[0].mark == "Correct"
    assert "basis points" in marks[0].evidence


def test_persona_criterion_score_is_analytical_not_a_filing_value() -> None:
    report = """# Test report
# Overview
* **Business-model durability:** 5. Evidence supports the score (10-k.txt:1010).
# Investment Recommendation
No number is checked here.
"""
    marks = verify_all_other_numbers(CLEAN_RUN, report)
    score = next(mark for mark in marks if mark.report_said == "5")
    assert score.mark == "Correct"
    assert "Analytical score" in score.filing_says


def test_persona_ratio_score_is_analytical_not_a_filing_value() -> None:
    report = """# Test report
# Overview
* **Business-model durability: 5/5** Evidence supports the score (10-k.txt:1010).
# Investment Recommendation
No number is checked here.
"""
    marks = verify_all_other_numbers(CLEAN_RUN, report)
    score = next(mark for mark in marks if mark.report_said == "5/5")
    assert score.mark == "Correct"
    assert "Analytical score" in score.filing_says


def test_insight_accepts_cited_period_year_and_reduction_magnitude(tmp_path: Path) -> None:
    run = tmp_path / "reduction"
    run.mkdir()
    (run / "10-k.txt").write_text(
        "Gross margin | 71.1 | % | 75.0 | % | -3.9 pts\n",
        encoding="utf-8",
    )
    (run / "calculations.json").write_text('{"calculations": {}}', encoding="utf-8")
    (run / "facts.json").write_text("{}", encoding="utf-8")
    insight = (
        "Insight: The transition reduced gross margin by 3.9 points in fiscal year 2026 "
        "(10-k.txt:1)."
    )

    mark = verify_insight_claims(run, insight)[0]

    assert mark.mark == "Correct"


def test_insight_accepts_ratio_calculated_from_two_cited_amounts(tmp_path: Path) -> None:
    run = tmp_path / "ratio"
    run.mkdir()
    (run / "exhibit-99-1.txt").write_text(
        "Data Center revenue was $107.6 billion.\n"
        "Total revenue was $115,844 million.\n",
        encoding="utf-8",
    )
    (run / "calculations.json").write_text('{"calculations": {}}', encoding="utf-8")
    (run / "facts.json").write_text("{}", encoding="utf-8")
    insight = (
        "Insight: Data Center revenue of $107.6 billion (exhibit-99-1.txt:1) represents "
        "92.9% of total revenue of $115,844 million (exhibit-99-1.txt:2)."
    )

    mark = verify_insight_claims(run, insight)[0]

    assert mark.mark == "Correct"
    assert "107.6" in mark.evidence


def test_next_filing_threshold_is_analytical_not_a_reported_value() -> None:
    report = """# Test report
# Overview
A decline from 10.14% (calculations.json:revenue_growth) to below 5% in the next filing would change my view.
# Investment Recommendation
No number is checked here.
"""

    marks = verify_all_other_numbers(CLEAN_RUN, report)
    threshold = next(mark for mark in marks if mark.report_said == "5%")

    assert threshold.mark == "Correct"
    assert "Analytical decision threshold" in threshold.filing_says


def test_xbrl_appendix_format_is_a_valid_source_and_metadata_is_not_a_claim() -> None:
    report = """# Test report
# Overview
Appendix total revenue: $303,154 million at 2026-08-30; XBRL tag us-gaap:RevenueFromContractWithCustomerExcludingAssessedTax; 10-K accession 0000909832-26-000093; CIK 909832; source line 39.
# Investment Recommendation
No number is checked here.
"""
    marks = verify_all_other_numbers(CLEAN_RUN, report)
    assert len(marks) == 1
    assert marks[0].report_said == "$303,154 million"
    assert marks[0].mark == "Correct"
    assert "facts.json:total_revenue:current" in marks[0].evidence


def test_peer_appendix_accepts_rounded_million_inputs() -> None:
    report = """# Test report
# Overview
- BJ'S WHOLESALE CLUB HOLDINGS, INC. (BJ) operating margin: 3.8057% = 817 / 21,457 million; period end 2026-01-31; denominator line label `Total revenues`.
# Investment Recommendation
No number is checked here.
"""
    marks = verify_all_other_numbers(CLEAN_RUN, report)
    assert marks
    assert {mark.mark for mark in marks} == {"Correct"}


def test_wrong_line_citation_prints_the_real_filing_location(tmp_path: Path) -> None:
    run = copy_run(tmp_path, "source_search")
    filing = run / "10-k.txt"
    filing.write_text(
        filing.read_text(encoding="utf-8")
        + "\nAPAC revenue increased 21% to $5,353,717 thousand.\n",
        encoding="utf-8",
    )
    correct_line = len(filing.read_text(encoding="utf-8").splitlines())
    report = """# Test report
# Overview
APAC revenue increased 21% (10-k.txt:1).
# Investment Recommendation
No number is checked here.
"""
    marks = verify_all_other_numbers(run, report)
    assert marks[0].mark == "Unsupported"
    assert f"Found at 10-k.txt:{correct_line}" in marks[0].filing_says


def test_standalone_small_integer_does_not_match_item_number(tmp_path: Path) -> None:
    run = copy_run(tmp_path, "small_integer_source_search")
    (run / "10-q.txt").write_text(
        "Item 3. Quantitative and Qualitative Disclosures About Market Risk | 27\n",
        encoding="utf-8",
    )
    report = """# Test report
# Overview
The report discusses 3 operating risks.
# Investment Recommendation
No number is checked here.
"""
    marks = verify_all_other_numbers(run, report)
    small_integer = next(mark for mark in marks if mark.report_said == "3")
    assert small_integer.mark == "Unsupported"
    assert small_integer.filing_says == "Not stated in the saved filings"


def test_insight_report_said_retains_its_citation() -> None:
    insight = "Insight: Annual GAAP diluted EPS was $20.76 (10-k.txt:1294)."
    mark = verify_insight_claims(CLEAN_RUN, insight)[0]
    assert "(10-k.txt:1294)" in mark.report_said
    assert "()" not in mark.report_said
