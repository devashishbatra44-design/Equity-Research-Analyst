from __future__ import annotations

import json
import shutil
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

import equity_research_crewai.main as main
from equity_research_crewai.closes_reader import CloseReaderResult, CloseRecord


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
CLEAN_RUN = REPOSITORY_ROOT / "week02" / "runs" / "COSTCO_WHOLESALE_CORP_NEW_COST_20261102_234708"
NETFLIX_RUN = REPOSITORY_ROOT / "week02" / "runs" / "NETFLIX_INC_NFLX_20261102_202506"


def test_full_flow_has_fixed_order_and_required_verifier(monkeypatch, tmp_path: Path) -> None:
    run = tmp_path / "flow_run"
    shutil.copytree(CLEAN_RUN, run)
    saved_outputs = json.loads((run / "role_outputs.json").read_text(encoding="utf-8"))

    def fake_call_role(role: str, handoff: str) -> str:
        if role in saved_outputs:
            return saved_outputs[role]
        if role == "Strategy Manager":
            return json.dumps({"status": "pass", "issues": [], "sections_to_retry": []})
        if role == "Verifier":
            return json.dumps({"assessments": []})
        raise AssertionError(role)

    monkeypatch.setattr(main, "call_role", fake_call_role)
    monkeypatch.setattr(main, "create_week03_run", lambda source: run)
    monkeypatch.setattr(main, "lab05_personas_ready", lambda: False)
    monkeypatch.setattr(main, "_number_issues", lambda run_folder, output: [])
    monkeypatch.setattr(main, "verify_core_claims", lambda run_folder, report: [])
    flow = main.EquityResearchTeamFlow()
    flow.kickoff(
        inputs={
            "ticker": "COST",
            "peers": ["WMT", "TGT", "BJ"],
            "saved_run": str(run),
        }
    )
    assert flow.state.node_order == [
        "Steps",
        "Research Analyst",
        "Financial Analyst",
        "Investment Advisor",
        "Strategy Manager",
        "Verifier",
    ]
    assert Path(flow.state.verified_report_path).exists()


def test_cli_has_no_verifier_disable_flag() -> None:
    destinations = {action.dest for action in main.build_parser()._actions}
    assert "verify_only" in destinations
    assert not any("disable" in name or "skip" in name for name in destinations)


def test_course_run_command_accepts_optional_price_provenance_and_no_price() -> None:
    parser = main.build_parser()
    with_price = parser.parse_args(["COST", "--peers", "WMT,TGT,BJ", "--price", "992.13"])
    without_price = parser.parse_args(["COST", "--peers", "WMT,TGT,BJ"])
    assert with_price.price == 992.13
    assert with_price.price_date == ""
    assert with_price.price_source == ""
    assert without_price.price is None


def test_cli_accepts_week4_filed_override_and_licensed_export() -> None:
    args = main.build_parser().parse_args(
        [
            "TEST",
            "--filed",
            "2026-11-10T16:05:00-05:00",
            "--price-instrument",
            "TEST.O",
            "--closes-export",
            "/tmp/licensed-closes.csv",
        ]
    )
    assert args.filed == "2026-11-10T16:05:00-05:00"
    assert args.price_instrument == "TEST.O"
    assert args.closes_export == Path("/tmp/licensed-closes.csv")


def test_filed_close_replaces_manual_price_before_flow(monkeypatch) -> None:
    captured: dict[str, object] = {}

    class FakeFlow:
        def kickoff(self, *, inputs: dict[str, object]) -> None:
            captured.update(inputs)

    result = CloseReaderResult(
        "available",
        (CloseRecord(date(2026, 11, 10), "TEST.O", Decimal("101.25"), "USD", "LSEG Workspace export"),),
        "",
    )
    monkeypatch.setattr(main, "EquityResearchTeamFlow", FakeFlow)
    monkeypatch.setattr(main, "last_close_before", lambda *args, **kwargs: result)
    monkeypatch.setattr(
        sys,
        "argv",
        ["main", "TEST", "--price", "999", "--filed", "2026-11-10T16:05:00-05:00", "--price-instrument", "TEST.O"],
    )
    main.kickoff()
    assert captured["price"] == 101.25
    assert captured["price_date"] == "2026-11-10"
    assert captured["price_source"] == "LSEG Workspace export"
    assert captured["filed_at"] == "2026-11-10T16:05:00-05:00"


def test_verify_only_survives_model_failure_and_writes_new_artifact(monkeypatch, tmp_path: Path) -> None:
    run = tmp_path / "verify_only"
    shutil.copytree(CLEAN_RUN, run)
    (run / "verified_report.md").write_text("sentinel original\n", encoding="utf-8")
    original = (run / "verified_report.md").read_text(encoding="utf-8")

    def unavailable(_: str) -> str:
        raise RuntimeError("model unavailable")

    monkeypatch.setattr(main, "_semantic_check", unavailable)
    output = main.verify_only(run)
    assert output.name.startswith("verified_report_rerun_")
    assert output.exists()
    rendered = output.read_text(encoding="utf-8").lower()
    assert "model definition review was requested but did not produce a parsed review" in rendered
    assert "runtimeerror: model unavailable" in rendered
    assert "code marks remain authoritative" in rendered
    assert (run / "verified_report.md").read_text(encoding="utf-8") == original


def test_report_section_keeps_lower_level_subheadings() -> None:
    output = "## Valuation Insights\n\n### Revenue\nText\n\n## Investment Recommendation\nHold"
    section = main.desk_app.extract_markdown_section(output, "Valuation Insights")
    assert section is not None
    assert "### Revenue" in section
    assert "Investment Recommendation" not in section


def test_insight_check_requires_last_line_and_rejects_release_first_paragraph(tmp_path: Path) -> None:
    release = tmp_path / "exhibit-99-1.txt"
    release.write_text(
        "Header\nCompany today announced its quarterly results for the period.\nA later supported claim.\n",
        encoding="utf-8",
    )
    outputs = {
        "Research Analyst": "Section\n\nInsight: A later supported claim. (exhibit-99-1.txt:3)",
        "Financial Analyst": "Section\n\nInsight: Quarterly results. (exhibit-99-1.txt:2)",
        "Investment Advisor": "Section without an insight",
    }
    issues = main.insight_issues(outputs, tmp_path)
    assert {issue["role"] for issue in issues} == {"Financial Analyst", "Investment Advisor"}


def test_three_lab05_personas_have_all_six_required_parts() -> None:
    assert main.lab05_personas_ready()


def test_report_assembly_does_not_duplicate_financial_section() -> None:
    research = (
        "# Overview\nOne\n\n"
        "# Market Positioning and Growth Outlook\nTwo\n\n"
        "# Future Developments and Strategic Recommendations\nThree\n\n"
        "Insight: Research insight. (10-k.txt:1)"
    )
    financial = "## Valuation Insights\nFour\n\nInsight: Financial insight. (10-k.txt:2)"
    advisor = "# Investment Recommendation\nFive\n\nInsight: Advisor insight. (10-k.txt:3)"
    report, missing = main.desk_app.assemble_report(research, financial, advisor)
    assert missing == []
    assert report is not None
    assert report.count("Valuation Insights") == 1
    assert report.count("Insight:") == 3


def test_financial_source_notes_keep_existing_insight_as_final_line() -> None:
    state = main.TeamState(
        price=992.13,
        price_date="2026-10-27",
        price_source="Nasdaq",
    )
    context = main._context(CLEAN_RUN, state)
    output = (
        "## Valuation Insights\nBody\n\n"
        "**Annual XBRL source details**\nOld notes\n\n"
        "Insight: Supported fact. (10-k.txt:1044)"
    )
    result = main._attach_quantitative_source_notes(output, context)
    assert result.splitlines()[-1].startswith("Insight:")
    assert "**Annual XBRL source details**" not in result


def test_score_heading_is_joined_to_its_cited_evidence_paragraph() -> None:
    output = (
        "**Business-Model Durability: 5**\n"
        "The filing supports the assessment (10-k.txt:729)."
    )
    normalized = main._join_score_evidence_lines(output)
    assert normalized.splitlines() == [
        "**Business-Model Durability: 5** The filing supports the assessment (10-k.txt:729)."
    ]


def test_score_ratio_heading_is_joined_to_its_cited_evidence_paragraph() -> None:
    output = (
        "**Business-Model Durability: 5/5**\n"
        "The filing supports the assessment (10-k.txt:729)."
    )
    normalized = main._join_score_evidence_lines(output)
    assert normalized.splitlines() == [
        "**Business-Model Durability: 5/5** The filing supports the assessment (10-k.txt:729)."
    ]


def test_live_close_provider_defaults_to_lseg() -> None:
    args = main.build_parser().parse_args(["TEST"])
    assert args.closes_provider == "lseg"


def test_insight_normalization_preserves_source_supported_period_year_and_citation() -> None:
    output = "Insight: In 2026, the filing line supports the claim. (10-k.txt:2025)"
    normalized = main._normalize_insight_prefix(output)
    assert "In 2026" in normalized
    assert "10-k.txt:2025" in normalized


def test_advisor_normalization_removes_blocked_vendor_citation() -> None:
    output = (
        "# Investment Recommendation\nHold. "
        "Valuation support is limited (faskills_metrics.json:dupont_5_factor).\n\n"
        "Insight: Margin was 3.8%. (calculations.json:operating_margin)"
    )
    normalized = main._normalize_advisor_output(output)
    assert "faskills_metrics.json" not in normalized
    assert "calculations.json:operating_margin" in normalized


def test_required_claim_block_names_net_sales_peer_definition() -> None:
    state = main.TeamState(price=992.13, price_date="2026-10-27", price_source="Nasdaq")
    context = main._context(CLEAN_RUN, state)
    block = main._render_required_course_claims(context)
    assert "TGT labels its issuer-reported top operating-revenue line `Net sales`" in block
    assert "peers.json:TGT:operating_margin" in block


def test_reconcile_only_command_is_removed() -> None:
    destinations = {action.dest for action in main.build_parser()._actions}
    assert "reconcile_only" not in destinations


def test_node_record_saves_role_and_operating_rule_hashes(tmp_path: Path) -> None:
    state = main.TeamState(run_folder=str(tmp_path))
    main._save_node_record(state, "Research Analyst", {"task": "test"}, "output")
    record = json.loads((tmp_path / "node_records.json").read_text(encoding="utf-8"))
    provenance = record["Research Analyst"][0]["instruction_provenance"]
    assert provenance["role"] == "Research Analyst"
    assert len(provenance["role_file_sha256"]) == 64
    assert len(provenance["operating_rules_sha256"]) == 64


def test_replay_saves_deterministic_quarter_revenue_growth(tmp_path: Path) -> None:
    run = tmp_path / "quarter_growth"
    shutil.copytree(CLEAN_RUN, run)
    calculations_path = run / "calculations.json"
    calculations = json.loads(calculations_path.read_text(encoding="utf-8"))
    calculations["calculations"].pop("quarter_revenue_growth", None)
    calculations_path.write_text(json.dumps(calculations), encoding="utf-8")

    main._save_quarter_revenue_growth_calculation(run)

    saved = json.loads(calculations_path.read_text(encoding="utf-8"))["calculations"]["quarter_revenue_growth"]
    assert saved["validation_status"] == "available"
    assert saved["result"] == 0.111043
    assert saved["inputs"] == {
        "current_quarter_revenue_usd": 95_723_000_000,
        "prior_year_same_quarter_revenue_usd": 86_156_000_000,
    }


def test_manager_requires_code_citation_for_derived_basis_point_gap(tmp_path: Path) -> None:
    shutil.copytree(CLEAN_RUN, tmp_path / "run")
    run = tmp_path / "run"
    outputs = {
        role: "Section\n\nInsight: Supported filing statement. (10-k.txt:1)"
        for role in main.ANALYST_ROLES
    }
    outputs["Financial Analyst"] = (
        "Section\n\nInsight: Margin expanded by 511 basis points (10-k.txt:1)."
    )
    issues = main.insight_issues(outputs, run)
    assert any(
        issue["role"] == "Financial Analyst" and "calculations.json" in issue["reason"]
        for issue in issues
    )


def test_manager_rejects_duplicate_sourced_insights_across_roles(tmp_path: Path) -> None:
    shutil.copytree(CLEAN_RUN, tmp_path / "run")
    run = tmp_path / "run"
    duplicate = (
        "Insight: Digitally-enabled comparable sales grew 20.9% "
        "(exhibit-99-1.txt:18)."
    )
    outputs = {
        "Research Analyst": duplicate,
        "Financial Analyst": (
            "Insight: Annual revenue growth was 10.14% "
            "(calculations.json:revenue_growth)."
        ),
        "Investment Advisor": (
            "Insight: Digitally-enabled comparable sales grew 20.9% "
            "(exhibit-99-1.txt:18), while the P/E was 47.79x "
            "(calculations.json:price_to_earnings)."
        ),
    }
    issues = main.insight_issues(outputs, run)
    assert any(
        issue["role"] == "Investment Advisor"
        and "repeats the same sourced numerical claim" in issue["reason"]
        for issue in issues
    )


def test_manager_rejects_model_derived_growth_without_code_calculation(tmp_path: Path) -> None:
    run = tmp_path / "run"
    shutil.copytree(CLEAN_RUN, run)
    filing = run / "10-k.txt"
    filing.write_text(
        filing.read_text(encoding="utf-8")
        + "\nOperating income | 11,685 | 10,387\n",
        encoding="utf-8",
    )
    source_line = len(filing.read_text(encoding="utf-8").splitlines())
    output = (
        "Operating income growth was 12.5% "
        f"(10-k.txt:{source_line})."
    )
    issues = main._model_derived_growth_issues("Financial Analyst", output, run)
    assert len(issues) == 1
    assert issues[0]["mark"] == "Unsupported"
    assert "calculations.json" in issues[0]["reason"]


def test_manager_accepts_filing_reported_or_code_supplied_growth(tmp_path: Path) -> None:
    run = tmp_path / "run"
    shutil.copytree(CLEAN_RUN, run)
    filing = run / "10-k.txt"
    filing.write_text(
        filing.read_text(encoding="utf-8")
        + "\nMembership fee revenue increased 11%.\n",
        encoding="utf-8",
    )
    source_line = len(filing.read_text(encoding="utf-8").splitlines())
    output = (
        f"Membership fee revenue increased 11% (10-k.txt:{source_line}).\n"
        "Annual revenue growth was 10.1437% (calculations.json:revenue_growth)."
    )
    assert main._model_derived_growth_issues("Financial Analyst", output, run) == []


def test_manager_accepts_percentage_in_saved_table_but_rejects_new_rate(tmp_path: Path) -> None:
    run = tmp_path / "run"
    run.mkdir()
    (run / "exhibit-99-1.txt").write_text(
        "Gross margin | 74.8 | % | 75.0 | %\n", encoding="utf-8"
    )
    reported = "Gross margin increased to 74.8% (exhibit-99-1.txt:1)."
    assert main._model_derived_growth_issues("Research Analyst", reported, run) == []
    derived = "Gross margin growth was 0.2% (exhibit-99-1.txt:1)."
    issues = main._model_derived_growth_issues("Research Analyst", derived, run)
    assert len(issues) == 1
    assert issues[0]["mark"] == "Unsupported"


def test_number_retry_retains_research_section_contract(monkeypatch) -> None:
    captured = {}

    def fake_call(role, handoff):
        captured.update(json.loads(handoff))
        return "unchanged stub output"

    monkeypatch.setattr(main, "call_role", fake_call)
    main._retry_role_numbers("Research Analyst", "saved output", {}, [{"claim": "bad source"}])
    headings = captured["context"]["required_section_headings"]
    assert headings == ["Overview", "Market Positioning and Growth Outlook", "Future Developments and Strategic Recommendations"]
    assert all(heading in captured["expected_output"] for heading in headings)
    assert "unheaded line beginning Insight:" in captured["expected_output"]
    assert captured["context"]["original_output"] == "saved output"


def test_insight_normalization_preserves_text_for_bold_label_variants() -> None:
    body = "The reported KPI has a strategic consequence (10-k.txt:4)."
    for prefix in ("Insight:", "**Insight:**", "**Insight**:", "## Insight:"):
        assert main._normalize_insight_prefix(prefix + " " + body) == "Insight: " + body


def test_citation_aliases_do_not_change_amounts_signs_or_conditions() -> None:
    original = "The loss may remain −12.50 USD (10‑K.txt:4‑6); a separate source is exhibit–99–1.txt:8. A 10–20% range remains unchanged."
    assert main._normalize_saved_citations(original) == "The loss may remain −12.50 USD (10-k.txt:4-6); a separate source is exhibit-99-1.txt:8. A 10–20% range remains unchanged."


def test_operating_candidates_use_only_complete_supplied_prose_rows() -> None:
    source = {"business": "10-k.txt:4: Backlog was $10 million during the reported period.\n10-k.txt:5: Gross margin | 50 | %\n10-k.txt:6: Backlog consists of (1) accepted orders worth $5 million and (2) service commitments.\nUncited installed base was 999."}
    candidates = main._operating_input_candidates(source)
    assert candidates == ['The filing states: "Backlog was $10 million during the reported period." (10-k.txt:4).']


def test_bare_insight_heading_is_formatting_only() -> None:
    body = "The result may remain negative (10-k.txt:4)."
    assert main._normalize_insight_prefix("# Insight\n" + body) == "Insight: " + body


def test_calculation_markup_resolves_only_to_a_saved_key(tmp_path: Path) -> None:
    from equity_research_crewai.verifier import _source_numbers_for_line
    (tmp_path / "calculations.json").write_text(json.dumps({"calculations": {"known_key": {"result": 2.5, "validation_status": "available", "arithmetic": "5 / 2"}}}))
    values, evidence, invalid = _source_numbers_for_line(tmp_path, "_calculations.json:known_key_")
    assert not invalid and 2.5 in values
    _, _, invalid = _source_numbers_for_line(tmp_path, "_calculations.json:missing_")
    assert invalid


def test_split_insight_and_outer_markdown_fence_preserve_claim_and_condition() -> None:
    body = "The result may change if the filed 12.50 USD amount declines (10-k.txt:4)."
    output = "```markdown\n# Overview\nSaved text.\n\nInsight:\n\n" + body + "\n```"
    normalized = main._normalize_insight_prefix(output)
    assert normalized == "# Overview\nSaved text.\n\nInsight: " + body


def test_negative_debt_ratio_is_verified_with_its_sign(tmp_path: Path) -> None:
    run = tmp_path / "run"
    shutil.copytree(CLEAN_RUN, run)
    path = run / "calculations.json"
    calculations = json.loads(path.read_text())
    calculations["calculations"]["debt_to_equity"]["result"] = -2.5
    calculations["calculations"]["debt_to_equity"]["arithmetic"] = "1000 / -400"
    path.write_text(json.dumps(calculations))
    report = "# Valuation Insights\nDebt to equity was -2.5000x (calculations.json:debt_to_equity)."
    marks = main.verify_core_claims(run, report)
    assert next(mark for mark in marks if mark.claim.startswith("7.")).mark == "Correct"
    flipped = main.verify_core_claims(run, report.replace("-2.5000x", "2.5000x"))
    assert next(mark for mark in flipped if mark.claim.startswith("7.")).mark == "Wrong"


def test_advisor_reported_inputs_are_exact_supplied_filing_sentences() -> None:
    sentence = "Annual GAAP diluted EPS was $1.25 (10-k.txt:4)."
    financial = "# Valuation Insights\n" + sentence + "\nPrice was 9.00 (calculations.json:price_to_earnings)."
    handoff = json.loads(main._advisor_handoff("Saved research output", financial))
    assert handoff["context"]["reported_input_candidates"] == [sentence]
    assert handoff["context"]["Financial Analyst"] == financial
    assert "copying one of those complete sourced sentences exactly" in handoff["task"]
    assert "Insight: " + sentence in handoff["expected_output"]


def test_advisor_evidence_prefix_uses_a_different_supplied_filing_line() -> None:
    first = "Quarter total revenue was $10 million (exhibit-99-1.txt:4)."
    second = "Quarter GAAP diluted EPS was $1.25 (exhibit-99-1.txt:8)."
    financial = "# Valuation Insights\n" + first + "\n" + second + "\nInsight: " + first + " Analyst interpretation."
    handoff = json.loads(main._advisor_handoff("Saved research", financial))
    assert "exact supplied evidence: Insight: " + second in handoff["expected_output"]


def test_exact_standalone_sections_keep_report_text_but_renamed_sections_still_fail() -> None:
    research = (
        "**Overview**  \nReported amount: 12.50 USD (10-k.txt:4).\n\n"
        "**Market Positioning and Growth Outlook**\nSourced market statement.\n\n"
        "**Future Developments and Strategic Recommendations**\nConditional next-filing statement."
    )
    financial = "**Valuation Insights**\nSaved financial statement."
    advisor = "**Investment Recommendation**\nSaved conditional conclusion."
    report, missing = main.desk_app.assemble_report(research, financial, advisor)
    assert missing == []
    assert "Reported amount: 12.50 USD (10-k.txt:4)." in report
    assert all("# " + heading in report for heading in main.desk_app.HEADINGS)
    plain_report, plain_missing = main.desk_app.assemble_report(
        research.replace("**", ""), financial.replace("**", ""), advisor.replace("**", "")
    )
    assert plain_missing == []
    assert plain_report == report
    nested_report, nested_missing = main.desk_app.assemble_report(
        research.replace("**", "").replace("Overview", "### Overview"),
        main._normalize_live_section_levels("Financial Analyst", "### **Valuation Insights**\nSaved financial statement.\n### Required Course Claims\nSaved code facts."),
        advisor,
    )
    assert nested_missing == []
    assert "Saved code facts." in nested_report
    assert main.desk_app.extract_markdown_section("## Valuation Insights\nArchived text.", "Valuation Insights") == "## Valuation Insights\nArchived text."
    changed = research.replace("**Market Positioning and Growth Outlook**", "**Market overview**")
    report, missing = main.desk_app.assemble_report(changed, financial, advisor)
    assert report is None
    assert missing == ["Market Positioning and Growth Outlook"]


def test_netflix_margin_gap_is_computed_in_code_and_manager_accepts_its_citation(tmp_path: Path) -> None:
    run = tmp_path / "netflix"
    shutil.copytree(NETFLIX_RUN, run)
    main._save_insight_calculations(run)
    calculations = json.loads((run / "calculations.json").read_text(encoding="utf-8"))["calculations"]
    gap = calculations["quarter_vs_annual_operating_margin_gap_basis_points"]
    assert gap["validation_status"] == "available"
    assert round(gap["result"]) == 511
    assert gap["fiscal_periods"] == {
        "current_quarter_end": "September 30, 2026",
        "annual_fiscal_year_end": "2025-12-31",
    }
    assert gap["sources"] == {
        "quarter_operating_margin": "exhibit-99-1.txt:14",
        "annual_operating_margin": "calculations.json:operating_margin",
    }

    outputs = {
        "Research Analyst": "Section\n\nInsight: Filing-supported conclusion. (10-k.txt:1721)",
        "Financial Analyst": (
            "Section\n\nInsight: The Q3 2026 operating margin of 34.6% (exhibit-99-1.txt:14) "
            "exceeded the FY2025 annual operating margin of 29.49% (calculations.json:operating_margin) "
            "by 511 basis points (calculations.json:quarter_vs_annual_operating_margin_gap_basis_points)."
        ),
        "Investment Advisor": "Section\n\nInsight: Filing-supported conclusion. (10-k.txt:1721)",
    }
    issues = main.insight_issues(outputs, run)
    assert not any(issue["role"] == "Financial Analyst" for issue in issues)
