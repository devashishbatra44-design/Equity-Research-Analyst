Ready check: PENDING. No eligible independent README-only fresh-clone run is certified. Record the runner, chosen ticker, exact snapshot, command, environment, time, help and resulting report before marking this complete.

# Audits of our own live reports

> **Human review required.** Original tables: Jeenay Dedhia, preserved at `week05/evidence/checkpoint4_original_drafts/`. OpenAI Codex updated this review copy on December 2, 2026. The proposed entries are AI-assisted source notes. No human mark, auditor identity or hand calculation is certified.

Method: the course report-audit checklist. Filings = those named on the report's first line, as saved in the
run folder at the in-window commit. Marks: Correct, Wrong (filing number written beside), Unsupported, Missing,
Not in filings. Errors = Wrong + Unsupported.

## Table 1 — WFCF, Week 4, in-window report

Report: [`week04/runs/live/WFCF_20261114_144628/report.md` at `16b99e6`](https://github.com/devashishbatra44-design/Equity-Research-Analyst/blob/16b99e624e6ab0ca431716d825550f35bfac3b31/week04/runs/live/WFCF_20261114_144628/report.md).
Filings read: 10-K 0001493152-26-008155 (FY ended Dec 31, 2025); 10-Q 0001493152-26-051355; 8-K 0001493152-26-051832 (Exhibit 99.1, Q3 2026).

**Errors: pending human marks. Missing: pending human marks.** Auditor: pending. Date: pending.

| # | Claim | Report said | Filing says | Proposed mark | Your mark | Where |
|---|---|---|---|---|---|---|
| 1 | Total revenue, FY2025 | $24.892 million | $24,892 thousand | Correct | ⟦⟧ | 10-k.txt:1925 |
| 2 | Revenue growth vs FY2024 | -3.3170% | 24,892 ÷ 25,746 − 1 = −3.3170% | Correct | ⟦⟧ | Computed; 10-k.txt:1925 |
| 3 | Operating income and margin | $1.206 million; 4.8449% | Income from operations $1,206 thousand; 1,206 ÷ 24,892 = 4.8449% | Correct | ⟦⟧ | 10-k.txt:1933 |
| 4 | Net income attributable | $1.536 million | $1,536 thousand | Correct | ⟦⟧ | 10-k.txt:1943 |
| 5 | Diluted EPS, GAAP, FY2025 | $0.30 | $0.30 | Correct | ⟦⟧ | 10-k.txt:1946 |
| 6 | Return on average equity | 15.9684% | 1,536 ÷ avg(9,305; 9,933) = 15.9684% | Correct | ⟦⟧ | Computed; 10-k.txt:1910 |
| 7 | Debt to equity | "not stated … inputs were unavailable" | Finance-lease obligations are present. Apply the course definition: long-term debt including its current portion. Confirm the applicable debt inputs before choosing a ratio or Not in filings | Pending debt-definition review | ⟦⟧ | 10-k.txt:1890-1910 |
| 8 | Free cash flow | $1.452 million | 1,607 − 155 = $1,452 thousand | Correct | ⟦⟧ | 10-k.txt:1977, 1980 |
| 9 | Quarter revenue, Q3 2026 | $7.326 million | $7,326 thousand | Correct | ⟦⟧ | exhibit-99-1.txt:158 |
| 10 | Quarter growth vs Q3 2025 | 4.4334% | 7,326 ÷ 7,015 − 1 = 4.4334% | Correct | ⟦⟧ | Computed; exhibit-99-1.txt:158 |
| 11 | Quarter diluted EPS, GAAP | not stated | $0.17 | Missing | ⟦⟧ | exhibit-99-1.txt:179 |
| — | Q3 operating income (Overview, Future Developments) | $966,000 vs $575,000 | $966 vs $575 thousand | Correct | ⟦⟧ | exhibit-99-1.txt:166 |
| — | Q3 gross margin | 42.1% vs 38.3% | 42.1% vs 38.3% stated; 3,086 ÷ 7,326 = 42.12%, 2,686 ÷ 7,015 = 38.29% | Correct | ⟦⟧ | exhibit-99-1.txt:59, 164 |
| — | FY2025 gross margin | 38.8% vs 41.9% | 38.8% vs 41.9% stated | Correct | ⟦⟧ | 10-k.txt:1431 |
| — | P/E; peers | not scored (no price, no peers supplied) | — | Not in filings | ⟦⟧ | manifest.json; peers.json |
| Template | Five parts present | Overview; Market Positioning and Growth Outlook; Valuation Insights; Future Developments and Strategic Recommendations; Investment Recommendation | All five present | Correct | ⟦⟧ | report.md |
| Recommendation | Names a number; thesis uses correct numbers | Hold; deciding number FY2026 operating income above $2,207,000 | $2,207 thousand FY2024 income from operations | Correct, if the human marks above hold | ⟦⟧ | 10-k.txt:1933 |

Auditor notes:
- Claim 3: an earlier reviewer questioned "966 / 575". Those are the **quarter** figures (exhibit-99-1.txt:166); the annual claim is $1,206 thousand at 10-k.txt:1933, so there is no conflict.
- Claim 7: decide between Missing (the filing states no debt, so D/E is 0.00x, or about 0.003x if finance-lease obligations of 12 + 13 are counted) and Not in filings. The proposed mark is Missing because the balance sheet supports a number.

## Table 2 — SUNE, Week 5, in-window report

Report: [`week05/runs/live/SUNE_20261121_022515/live_report.md` at `92e0adc`](https://github.com/devashishbatra44-design/Equity-Research-Analyst/blob/92e0adc31145b54f1705f4501e2039ce5a5e3efd/week05/runs/live/SUNE_20261121_022515/live_report.md).
Filings read: 10-K 0000022701-26-000003 (FY ended Dec 31, 2025); 10-Q 0000022701-26-000010; 8-K 0001213900-26-122794 (Exhibit 99.1, Q3 2026).
Audit the in-window version above, not the Nov 29 corrected `report.md`.

**Errors: pending human marks. Missing: pending human marks.** Auditor: pending. Date: pending.

| # | Claim | Report said | Filing says | Proposed mark | Your mark | Where |
|---|---|---|---|---|---|---|
| 1 | Total revenue, FY2025 | $71.906 million | $71,905,527 | Correct | ⟦⟧ | 10-k.txt:2817 |
| 2 | Revenue growth vs FY2024 | 26.4568% | 71,905,527 ÷ 56,861,753 − 1 = 26.4568% | Correct | ⟦⟧ | Computed; 10-k.txt:2817 |
| 3 | Operating income and margin | $-1.673 million; -2.3267% | Operating loss $(1,673,037); −1,673,037 ÷ 71,905,527 = −2.3267% | Correct | ⟦⟧ | 10-k.txt:2827 |
| 4 | Net income attributable | $-10.893 million | $(10,892,833) | Correct | ⟦⟧ | 10-k.txt:2845 |
| 5 | Diluted EPS, GAAP, FY2025 | $-4.38 | $(4.38) | Correct | ⟦⟧ | 10-k.txt:2847 |
| 6 | Return on average equity | -66.2331% | −10,892,833 ÷ avg(24,345,006; 8,547,416) = −66.2331% | Correct | ⟦⟧ | Computed; 10-k.txt:2806 |
| 7 | Debt to equity | "not stated … inputs were unavailable" | Loans payable shown on the balance sheet; debt note total $6,643,856 ÷ 24,345,006 = 0.2729x | Pending debt-input reconciliation | ⟦⟧ | 10-k.txt:2785-2791, 3789 |
| 8 | Free cash flow | $906,384 | 954,978 − 48,594 = $906,384 | Correct | ⟦⟧ | 10-k.txt:2936, 2938 |
| 9 | Quarter revenue, Q3 2026 | $11.20 million | $11.20 million | Correct | ⟦⟧ | exhibit-99-1.txt:112 |
| 10 | Quarter growth vs Q3 2025 | not stated (both revenues given, no growth figure) | −41% (11.20 vs 18.99) | Missing | ⟦⟧ | exhibit-99-1.txt:112 |
| 11 | Quarter diluted EPS, GAAP | not stated (net loss given, no per-share figure) | $(1.81) per basic and diluted share | Missing | ⟦⟧ | exhibit-99-1.txt:115 |
| — | Q3 net loss | $11.82 million, cited to exhibit-99-1.txt:114 | $11.82 million, at line 115 | Correct (citation line off by one) | ⟦⟧ | exhibit-99-1.txt:115 |
| — | Q3 impairment charges | $9.82 million, cited to exhibit-99-1.txt:115 | $9.82 million, at line 114 | Correct (citation line off by one) | ⟦⟧ | exhibit-99-1.txt:114 |
| — | Operating cash flow; capex (Valuation Insights) | $954,978; $48,594 | same | Correct | ⟦⟧ | 10-k.txt:2936, 2938 |
| Template | Five parts present | Fourth heading reads "Future Developments and Strategic Risks", not "… Strategic Recommendations" | Required heading missing | Missing required heading (separate structural finding) | ⟦⟧ | live_report.md:34 |
| Recommendation | Buy, Hold or Sell names a number | "does not issue a Buy, Hold, or Sell recommendation" | No recommendation | Missing recommendation (separate structural finding) | ⟦⟧ | live_report.md:42 |

Auditor notes:
- Claim 7: the debt-note total (10-k.txt:3789) and the four loans-payable lines on the balance sheet (which include related interest) differ slightly; confirm which matches the course definition "long-term debt including its current portion" before marking.
- Recommendation row: the raw Investment Advisor output said Sell, but the in-window report was human-edited to issue none (`REPORT_CORRECTION.md`). Audit what was published in the window.

---

This is a learning exercise, not financial advice.

AI assistance: Claude (Anthropic) prepared the original draft. OpenAI Codex revised the review copy and built the number inventories. Human verification and personal judgments remain pending.

Each human auditor must record their own verification after completing the cited checks.

## Complete Financial Analyst number schedules

- [WFCF exhaustive token and citation schedule](week05/evidence/local_completion_20261202/WFCF_financial_number_review.md).
- [SUNE exhaustive token and citation schedule](week05/evidence/local_completion_20261202/SUNE_financial_number_review.md).

Complete these schedules as well as the eleven core rows. Period labels and ordinal scores must be classified separately from financial amounts. Repeated claims remain visible. Compute final errors as Wrong plus Unsupported, and compute Missing separately. Keep template and recommendation findings separate from numerical totals.

The [automated local desk validation](outputs/FIN67110_Fresh_Desk_2026-12-02/FINAL_VALIDATION.json) covers the new NVDA, AMAT and FDXF packets. It does not fill these historical human-audit marks or the independent ready check.
