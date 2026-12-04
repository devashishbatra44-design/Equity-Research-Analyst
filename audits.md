Ready check: PENDING. No eligible independent README-only fresh-clone run is certified. Record the runner, chosen ticker, exact snapshot, command, environment, time, help and resulting report before marking this complete.

# Audits of our own live reports

> **Guided human review.** Original tables: Jeenay Dedhia, preserved at `week05/evidence/checkpoint4_original_drafts/`. OpenAI Codex prepared the review copy. Human marks below record Devashish Batra's per-claim and batch confirmations in this chat. Both defined historical audits are complete from guided human confirmations. SUNE C7 basis and E17 replacement are approved; E17 is Unsupported and S3's closing-price claim is Correct with later LSEG corroboration. The separate volume discrepancy remains open. AI-assisted source presentation and calculations are disclosed; the independent ready check remains separate.

Method: the course report-audit checklist. Filings = those named on the report's first line, as saved in the
run folder at the in-window commit. Marks: Correct, Wrong (filing number written beside), Unsupported, Missing,
Not in filings. Errors = Wrong + Unsupported.

## Table 1 — WFCF, Week 4, in-window report

Report: [`week04/runs/live/WFCF_20261114_144628/report.md` at `16b99e6`](https://github.com/devashishbatra44-design/Equity-Research-Analyst/blob/16b99e624e6ab0ca431716d825550f35bfac3b31/week04/runs/live/WFCF_20261114_144628/report.md).
Filings read: 10-K 0001493152-26-008155 (FY ended Dec 31, 2025); 10-Q 0001493152-26-051355; 8-K 0001493152-26-051832 (Exhibit 99.1, Q3 2026).

**Errors: 0. Missing: 2.** Auditor: Devashish Batra. Review completed: 2026-12-02, Eastern. Guided per-claim confirmations and AI assistance are recorded in `HUMAN_AUDIT_PROGRESS.json`.

The defined WFCF audit is complete: eleven core claims, all Financial Analyst number tokens and their label classifications, the additional numerical rows below, the template and recommendation. The 27 financial-value tokens were confirmed Correct; 14 nonfinancial labels were classified separately. Debt to equity and quarterly diluted GAAP EPS are Missing. The selected historical report remains unchanged.

| # | Claim | Report said | Filing says | Proposed mark | Your mark | Where |
|---|---|---|---|---|---|---|
| 1 | Total revenue, FY2025 | $24.892 million | $24,892 thousand | Correct | Correct — Devashish confirmed in chat | 10-k.txt:1925 |
| 2 | Revenue growth vs FY2024 | -3.3170% | 24,892 ÷ 25,746 − 1 = −3.3170% | Correct | Correct — Devashish confirmed in chat | Computed; 10-k.txt:1925 |
| 3 | Operating income and margin | $1.206 million; 4.8449% | Income from operations $1,206 thousand; 1,206 ÷ 24,892 = 4.8449% | Correct | Correct — Devashish confirmed in chat | 10-k.txt:1933 |
| 4 | Net income attributable | $1.536 million | $1,536 thousand | Correct | Correct — Devashish confirmed in chat | 10-k.txt:1943 |
| 5 | Diluted EPS, GAAP, FY2025 | $0.30 | $0.30 | Correct | Correct — Devashish confirmed in chat | 10-k.txt:1946 |
| 6 | Return on average equity | 15.9684% | 1,536 ÷ avg(9,305; 9,933) = 15.9684% | Correct | Correct — Devashish confirmed in chat | Computed; 10-k.txt:1910 |
| 7 | Debt to equity | "not stated … inputs were unavailable" | Finance-lease-inclusive basis: (12 + 13) ÷ 9,305 = 0.0027x; balances in USD thousands at December 31, 2025 | Missing | Missing — Devashish confirmed the presented finance-lease-inclusive basis and mark in chat | 10-k.txt:1893, 1896, 1910; lease total at 2774 |
| 8 | Free cash flow | $1.452 million | 1,607 − 155 = $1,452 thousand | Correct | Correct — Devashish confirmed in chat | 10-k.txt:1977, 1980 |
| 9 | Quarter revenue, Q3 2026 | $7.326 million | $7,326 thousand | Correct | Correct — Devashish confirmed in chat | exhibit-99-1.txt:158 |
| 10 | Quarter growth vs Q3 2025 | 4.4334% | 7,326 ÷ 7,015 − 1 = 4.4334% | Correct | Correct — Devashish confirmed in chat | Computed; exhibit-99-1.txt:158 |
| 11 | Quarter diluted EPS, GAAP | not stated | $0.17 | Missing | Missing — Devashish confirmed the omission in chat | exhibit-99-1.txt:179 |
| — | Q3 operating income (Overview, Future Developments) | $966,000 vs $575,000; growth 68% | $966 vs $575 thousand; (966 − 575) ÷ 575 × 100 = 68% | Correct | Correct — Devashish confirmed in chat | exhibit-99-1.txt:166 |
| — | Q3 gross margin | 42.1% vs 38.3%; improvement 380 basis points | 42.1% vs 38.3% stated; 3,086 ÷ 7,326 and 2,686 ÷ 7,015 round to these margins; the displayed margins differ by 380 basis points | Correct | Correct — Devashish confirmed in chat | exhibit-99-1.txt:59, 158, 164 |
| — | FY2025 gross margin | 38.8% vs 41.9%; report does not name the revenue basis | 38.8% vs 41.9% are the company's MD&A verification/certification and product-sales margins. Consolidated gross profit ÷ total revenue gives 38.1970% and 41.0238%, respectively | Correct on the company's MD&A definition; basis note required | Correct — Devashish confirmed the MD&A basis in chat | 10-k.txt:1428-1439, 1920-1931 |
| — | Rounded quarterly revenue statement in Financial Analyst section | Q3 2026 USD 7.3 million vs Q3 2025 USD 7.0 million; growth 4% | Same rounded figures in release; precise figures USD 7.326 million and USD 7.015 million give 4.4334% | Correct at displayed precision | Correct — Devashish confirmed the statement and rounding in chat | report.md:39; exhibit-99-1.txt:13, 152-158 |
| — | Annual numerical repetitions and labels in Financial Analyst section | FY2024/FY2025 revenue USD 25.746/24.892 million; operating income USD 2.207/1.206 million; FY2025 growth −3.3170% and margin 4.8449%; future condition uses FY2024 baseline | Same annual statement figures and previously checked calculations; criterion scores are judgment labels and years/form labels are identifiers | Correct for financial figures; classify nonfinancial labels separately | Correct — Devashish confirmed the figures, periods and label classifications in chat | report.md:31-43; 10-k.txt:1920, 1925, 1933 |
| — | Financial Analyst final Insight | Quarterly revenue USD 7.326 vs 7.015 million increases; annual revenue USD 24.892 vs 25.746 million decreases | Separate quarter-ended September 30, 2026/2025 and year-ended December 31, 2025/2024 comparisons match saved filing rows | Correct | Correct — Devashish confirmed amounts, periods and comparison in chat | report.md:59; exhibit-99-1.txt:158; 10-k.txt:1369 |
| — | P/E; peers | not scored (no price, no peers supplied) | — | Not in filings | Not in filings — Devashish confirmed the missing-input treatment in chat | manifest.json; peers.json |
| Template | Five parts present | Overview; Market Positioning and Growth Outlook; Valuation Insights; Future Developments and Strategic Recommendations; Investment Recommendation | All five present | Correct | Correct — Devashish confirmed all five headings in chat | report.md:4, 10, 27, 61, 70 |
| Recommendation | Names a number; thesis uses correct numbers | Hold; deciding number FY2026 operating income above $2,207,000 | $2,207 thousand FY2024 income from operations; FY2026 threshold is a conditional decision rule | Correct | Correct — Devashish confirmed the recommendation, baseline and conditional wording in chat | report.md:72-93; 10-k.txt:1920, 1933 |

Auditor notes:
- Annual gross margin: the company's MD&A separates verification/certification plus products from professional services. For fiscal years ended December 31, 2025 and 2024, respectively, verification/certification plus product revenue is 23,718 and 24,355 USD thousand; the corresponding costs are 14,515 and 14,162 USD thousand. The resulting margins round to the stated 38.8% and 41.9%. Consolidated gross profit of 9,508 and 10,562 USD thousand divided by consolidated revenue of 24,892 and 25,746 USD thousand gives 38.1970% and 41.0238%. Source: 10-K accession 0001493152-26-008155, lines 1366-1375, 1428-1439 and 1920-1931. Devashish confirmed Correct on the company's MD&A definition in chat. The historical report is unchanged.
- Claim 3: an earlier reviewer questioned "966 / 575". Those are the **quarter** figures (exhibit-99-1.txt:166); the annual claim is $1,206 thousand at 10-k.txt:1933, so there is no conflict.
- Claim 7: Devashish confirmed the presented finance-lease-inclusive basis and Missing mark in chat. Debt is 12 + 13 = 25 USD thousand and equity is 9,305 USD thousand at December 31, 2025. The ratio is 25 / 9,305 = 0.0027x, rounded to four decimal places. Sources: 10-K accession 0001493152-26-008155, lines 1872, 1893, 1896 and 1910; the finance-lease note confirms the 25 USD thousand total at line 2774. Operating leases are not included in this numerator. The report supplies no ratio. This confirmation covers this historical audit claim; it does not rewrite the report or change frozen valuation assumptions.

## Table 2 — SUNE, Week 5, in-window report

Report: [`week05/runs/live/SUNE_20261121_022515/live_report.md` at `92e0adc`](https://github.com/devashishbatra44-design/Equity-Research-Analyst/blob/92e0adc31145b54f1705f4501e2039ce5a5e3efd/week05/runs/live/SUNE_20261121_022515/live_report.md).
Filings read: 10-K 0000022701-26-000003 (FY ended Dec 31, 2025); 10-Q 0000022701-26-000010; 8-K 0001213900-26-122794 (Exhibit 99.1, Q3 2026).
Audit the in-window version above, not the Nov 29 corrected `report.md`.

**Errors across the reviewed core and additional narrative scope: 1. Numerical Missing: 3. Structural Missing: 2 (separate).** Core errors: 0. Auditor: Devashish Batra. Batch review recorded: 2026-12-03, Eastern. All 16 Financial Analyst financial-value tokens are Correct; 9 period labels are classified separately. E17 adds 1 Unsupported narrative finding. Errors across the reviewed core and additional narrative scope total 1; the core error count remains 0. The 2 structural Missing findings remain separate. C7 carrying-amount basis is approved at 0.2711x with operating leases excluded. S3 is Correct for the November 20, 2026 USD1.71 close, corroborated later by LSEG; the volume discrepancy stays open separately.

| # | Claim | Report said | Filing says | Proposed mark | Your mark | Where |
|---|---|---|---|---|---|---|
| 1 | Total revenue, FY2025 | $71.906 million | $71,905,527 | Correct | Correct — Devashish confirmed in chat | 10-k.txt:2817 |
| 2 | Revenue growth vs FY2024 | 26.4568% | 71,905,527 ÷ 56,861,753 − 1 = 26.4568% | Correct | Correct — Devashish confirmed in batch | Computed; 10-k.txt:2817 |
| 3 | Operating income and margin | $-1.673 million; -2.3267% | Operating loss $(1,673,037); −1,673,037 ÷ 71,905,527 = −2.3267% | Correct | Correct — Devashish confirmed in batch | 10-k.txt:2827 |
| 4 | Net income attributable | $-10.893 million | $(10,892,833) | Correct | Correct — Devashish confirmed in batch | 10-k.txt:2845 |
| 5 | Diluted EPS, GAAP, FY2025 | $-4.38 | $(4.38) | Correct | Correct — Devashish confirmed in batch | 10-k.txt:2847 |
| 6 | Return on average equity | -66.2331% | −10,892,833 ÷ avg(24,345,006; 8,547,416) = −66.2331% | Correct | Correct — Devashish confirmed in batch | Computed; 10-k.txt:2806 |
| 7 | Debt to equity | "not stated … inputs were unavailable" | Balance-sheet loan carrying total $6,599,620 ÷ equity $24,345,006 = 0.2711x; principal schedule $6,643,856 ÷ same equity = 0.2729x. Difference $44,236 is not explicitly reconciled | Missing; approved carrying basis 0.2711x, operating leases excluded | Missing — confirmed in batch; Devashish separately approved the carrying-amount basis | 10-k.txt:2785-2791, 2806, 3789 |
| 8 | Free cash flow | $906,384 | 954,978 − 48,594 = $906,384 | Correct | Correct — Devashish confirmed in batch | 10-k.txt:2936, 2938 |
| 9 | Quarter revenue, Q3 2026 | $11.20 million | $11.20 million | Correct | Correct — Devashish confirmed in batch | exhibit-99-1.txt:112 |
| 10 | Quarter growth vs Q3 2025 | not stated (both revenues given, no growth figure) | −41% (11.20 vs 18.99) | Missing | Missing — Devashish confirmed in batch | exhibit-99-1.txt:112 |
| 11 | Quarter diluted EPS, GAAP | not stated (net loss given, no per-share figure) | $(1.81) per basic and diluted share | Missing | Missing — Devashish confirmed in batch | exhibit-99-1.txt:115 |
| — | Q3 net loss | $11.82 million; report jointly cites exhibit-99-1.txt:114 and 115 | $11.82 million, at line 115 | Correct; combined citation supports amount | Correct — Devashish confirmed in batch | exhibit-99-1.txt:115 |
| — | Q3 impairment charges | $9.82 million; report jointly cites exhibit-99-1.txt:114 and 115 | $9.82 million, at line 114 | Correct; combined citation supports amount | Correct — Devashish confirmed in batch | exhibit-99-1.txt:114 |
| — | Operating cash flow; capex (Valuation Insights) | $954,978; $48,594 | same | Correct | Correct — Devashish confirmed in batch | 10-k.txt:2936, 2938 |
| — | Cash and working capital at September 30, 2026 | USD2.79 million cash; USD5.35 million working-capital deficit | same; deficit is negative working capital | Correct | Correct — Devashish confirmed in batch | exhibit-99-1.txt:124 |
| — | Operating cash used for nine months ended September 30, 2026 | USD6.54 million used | same; negative CFO, separate from annual FCF | Correct | Correct — Devashish confirmed in batch | exhibit-99-1.txt:124 |
| S3 | Historical closing price | USD1.71/share on November 20, 2026 | Later LSEG export agrees for SUNE.OQ; original Nasdaq attribution retained | Correct for close only | Correct — Devashish explicitly approved; volume discrepancy open separately | Price History_20261203_1415.xlsx, Sheet 1!A38:B38; S3 approval record |
| E17 | FCF/CFO inference | Positive annual FCF did not continue through nine months of 2026 | Citation gives negative nine-month CFO, without a matching-period FCF calculation | Unsupported inference | Unsupported — Devashish explicitly approved mark and replacement in chat | live_report.md:30; exhibit-99-1.txt:124, 348-351 |
| Template | Five parts present | Fourth heading reads "Future Developments and Strategic Risks", not "… Strategic Recommendations" | Required heading missing | Missing required heading (separate structural finding) | Missing — Devashish confirmed in batch | live_report.md:34 |
| Recommendation | Buy, Hold or Sell names a number | "does not issue a Buy, Hold, or Sell recommendation" | No recommendation | Missing recommendation (separate structural finding) | Missing — Devashish confirmed in batch | live_report.md:42 |

Auditor notes:
- Claim 7: the balance-sheet carrying total is USD6,599,620. The future principal schedule totals USD6,643,856. Both are at December 31, 2025; equity is USD24,345,006. The USD44,236 difference is not explicitly reconciled in the saved text. The report omits a ratio despite filed inputs. Devashish confirmed Missing and separately approved the carrying-amount basis at 0.2711x. Operating lease liabilities are excluded from the presented carrying-amount numerator.
- [Consolidated SUNE batch review](week05/evidence/local_completion_20261202/SUNE_BATCH_REVIEW.md): all proposed marks, additional narrative checks, periods, source lines and the complete Financial Analyst token map. Devashish confirmed the proposed marks in batch. C7 carrying-amount basis is approved. E17 is confirmed Unsupported with replacement approved. S3 is Correct for the November 20, 2026 USD1.71 close, corroborated later by LSEG; the volume discrepancy stays open separately. See `SUNE_BATCH_CONFIRMATION.json`.
- Recommendation row: the raw Investment Advisor output said Sell, but the in-window report was human-edited to issue none (`REPORT_CORRECTION.md`). Audit what was published in the window.

- [C7 basis approval](week05/evidence/local_completion_20261202/SUNE_C7_BASIS_APPROVAL_20261203.md): Devashish approved 0.2711x, using carrying amounts and excluding operating leases. The original Missing mark and USD44,236 unreconciled principal difference remain disclosed.
- [S3 approval](week05/evidence/local_completion_20261202/SUNE_S3_APPROVAL_20261203.md): closes the final scoped report-audit decision. Volumes differ across all 14 overlapping sessions and remain a separate data-quality issue. Historical liquidity is not independently certified.
- Devashish approved the fourth-heading correction. It is applied in the [separately dated SUNE correction draft](week05/evidence/local_completion_20261202/corrected_reports_20261203/SUNE_CORRECTED_DRAFT_20261203.md). The historical structural Missing finding remains. Devashish subsequently approved the qualified historical Sell recommendation, which is applied in that dated correction. The original failed Manager run is not represented as passed. See the [recommendation approval](week05/evidence/local_completion_20261202/SUNE_RECOMMENDATION_APPROVAL_20261203.md).
- [E17 approval](week05/evidence/local_completion_20261202/SUNE_E17_APPROVAL_20261203.md): Devashish marked the original annual-FCF/nine-month-CFO inference Unsupported and approved separate factual replacement wording. The amounts remain Correct. S3 is Correct for the November 20, 2026 USD1.71 close with later LSEG corroboration. This does not verify the original raw Nasdaq response, volume or historical liquidity.
- [Dated correction addendum](week05/evidence/local_completion_20261202/HISTORICAL_MISSING_ITEMS_ADDENDUM_20261203.md) supplies sourced additions without changing historical Missing marks.
- New SUNE financials export: the [carrying-amount and lease reconciliation](week05/evidence/local_completion_20261202/SUNE_FINANCIALS_EXPORT_RECONCILIATION_20261203.md) corroborates loan balances and explains the provider's lease-inclusive total. The USD44,236 principal difference remains unreconciled. E17 is confirmed Unsupported with replacement approved. S3 is confirmed Correct for the closing-price claim only; the volume discrepancy remains open separately. A later explicit chat approval, rather than the file upload, confirms the C7 carrying-amount basis.

---

This is a learning exercise, not financial advice.

AI assistance: Claude (Anthropic) prepared the original draft. OpenAI Codex revised the review copy and built the number inventories. Human decisions are recorded where confirmed. Explicit holds, independent checks and personal judgments remain pending where stated.

Each human auditor must record their own verification after completing the cited checks.

## Complete Financial Analyst number schedules

- [WFCF exhaustive token and citation schedule](week05/evidence/local_completion_20261202/WFCF_financial_number_review.md).
- [SUNE exhaustive token and citation schedule](week05/evidence/local_completion_20261202/SUNE_financial_number_review.md).

Both eleven-core-claim tables and number-token schedules now record Devashish's decisions. Period labels and ordinal scores are classified separately from financial amounts. Repeated claims remain visible. Final errors are Wrong plus Unsupported; Missing is counted separately. SUNE E17 is confirmed Unsupported, adding 1 narrative error; S3 is confirmed Correct for the closing-price claim only; the volume discrepancy remains open separately. Template and recommendation findings remain separate from numerical totals.

The [automated local desk validation](week05/evidence/FRESH_LOCAL_VALIDATION_20261202.json) covers the new NVDA, AMAT and FDXF packets. It does not fill these historical human-audit marks or the independent ready check.
