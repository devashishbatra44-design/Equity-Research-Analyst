**Ready check: NOT YET RUN.** Reference commit: `0628c0cb6681e7952c1ff593b200520c53e634e4` on
`jason-crewai-run-20261130` (supersedes the earlier `5d032c7`). Conditions: a fresh clone on the runner's own
machine, the runner's own API key, the **root README alone** as the instructions, and a ticker the runner
chooses. The runner must be a member who did not write the README. CI results do not establish this check. A
failed run is useful evidence but does not pass the check. Do not use prepared or corrected files, and do not
put keys, licensed exports or close lists in Git.

Ready check: `⟦exact command, as printed in the root README at 0628c0c⟧`, run ⟦YYYY-MM-DD HH:MM, time zone⟧ by
⟦name⟧ from a fresh clone of `0628c0c` on ⟦ticker they chose⟧; versions: ⟦python / crewai⟧; needed help:
⟦no, or yes with what help⟧; result: ⟦report produced at full run path / refused with: "sanitized error text"⟧.

If an earlier attempt was made against `5d032c7`, keep that attempt's actual commit, result and help record as
it stands and record any retest against `0628c0c` as a separate, newer entry.

# Audits of our own live reports

> **DRAFT for team review.** Prepared by Jeenay Dedhia on branch `jeenay/checkpoint4-docs` (`75b5eea`).
> **Committed and pushed for review; not merged into `jason-crewai-run-20261130` or `main`, and not submitted.**
> The "Report said", "Filing says" and "Proposed mark" columns were pre-filled with AI help (Claude) from the
> saved filings at each report's in-window commit and recomputed by hand. **They do not count until a human
> opens each cited line and fills the "Your mark" column.** The counts at the top of each table follow the
> human marks, not the proposed ones. **The financial human audit is pending** until every "Your mark" cell and
> every remaining Financial Analyst number is complete.
>
> All 29 marks are recorded, initialled JVD, by Jeenay Vipul Dedhia on 2026-12-01. Provenance, so a reader can
> weigh them: the four definitional rows (WFCF claim 7, SUNE claim 7, and the two SUNE off-by-one citation
> rows) were decided on the filing figures quoted in the row and its auditor note. The 23 Correct rows were
> confirmed after each cited filing line was printed beside the claim it supports and checked against it. The
> six rows that could not be Correct were confirmed against the filing text that rules it out, listed below.
> One thing is still open: neither table yet enumerates every Financial Analyst number in its report, so the
> counts are final for the claims listed and not yet final for the report as a whole.

Method: the course report-audit checklist. Filings = those named on the report's first line, as saved in the
run folder at the in-window commit. Marks: Correct, Wrong (filing number written beside), Unsupported, Missing,
Not in filings. Errors = Wrong + Unsupported.

## Table 1: WFCF, Week 4, in-window report

Report: [`week04/runs/live/WFCF_20261114_144628/report.md` at `16b99e6`](https://github.com/devashishbatra44-design/Equity-Research-Analyst/blob/16b99e624e6ab0ca431716d825550f35bfac3b31/week04/runs/live/WFCF_20261114_144628/report.md).
Filings read: 10-K 0001493152-26-008155 (FY ended Dec 31, 2025); 10-Q 0001493152-26-051355; 8-K 0001493152-26-051832 (Exhibit 99.1, Q3 2026).

**Errors: 0. Missing: 2.** Counts cover claim-level marks only, and are final for the 17 rows enumerated
below. They are not yet final for the whole report, because the ⟦every other Financial Analyst number⟧ row is
still open. Auditor: Jeenay Vipul Dedhia. Date: 2026-12-01. All 17 rows carry a human mark: 14 Correct,
2 Missing (claims 7 and 11), 1 Not in filings (P/E and peers).

| # | Claim | Report said | Filing says | Proposed mark | Your mark | Where |
|---|---|---|---|---|---|---|
| 1 | Total revenue, FY2025 | $24.892 million | $24,892 thousand | Correct | **Correct (JVD)** | 10-k.txt:1925 |
| 2 | Revenue growth vs FY2024 | -3.3170% | 24,892 ÷ 25,746 − 1 = −3.3170% | Correct | **Correct (JVD)** | Computed; 10-k.txt:1925 |
| 3 | Operating income and margin | $1.206 million; 4.8449% | Income from operations $1,206 thousand; 1,206 ÷ 24,892 = 4.8449% | Correct | **Correct (JVD)** | 10-k.txt:1933 |
| 4 | Net income attributable | $1.536 million | $1,536 thousand | Correct | **Correct (JVD)** | 10-k.txt:1943 |
| 5 | Diluted EPS, GAAP, FY2025 | $0.30 | $0.30 | Correct | **Correct (JVD)** | 10-k.txt:1946 |
| 6 | Return on average equity | 15.9684% | 1,536 ÷ avg(9,305; 9,933) = 15.9684% | Correct | **Correct (JVD)** | Computed; 10-k.txt:1910 |
| 7 | Debt to equity | "not stated ... inputs were unavailable" | Finance lease obligations are in scope. Current portion 12 plus non-current 13 = 25 thousand, over total equity of 9,305 thousand, gives 0.0027x. The balance sheet supports a figure, so the report omitted a computable number. | Missing | **Missing (JVD)** | 10-k.txt:1890-1910 |
| 8 | Free cash flow | $1.452 million | 1,607 − 155 = $1,452 thousand | Correct | **Correct (JVD)** | 10-k.txt:1977, 1980 |
| 9 | Quarter revenue, Q3 2026 | $7.326 million | $7,326 thousand | Correct | **Correct (JVD)** | exhibit-99-1.txt:158 |
| 10 | Quarter growth vs Q3 2025 | 4.4334% | 7,326 ÷ 7,015 − 1 = 4.4334% | Correct | **Correct (JVD)** | Computed; exhibit-99-1.txt:158 |
| 11 | Quarter diluted EPS, GAAP | not stated | $0.17 | Missing | **Missing (JVD)** | exhibit-99-1.txt:179 |
|  | Q3 operating income (Overview, Future Developments) | $966,000 vs $575,000 | $966 vs $575 thousand | Correct | **Correct (JVD)** | exhibit-99-1.txt:166 |
|  | Q3 gross margin | 42.1% vs 38.3% | 42.1% vs 38.3% stated; 3,086 ÷ 7,326 = 42.12%, 2,686 ÷ 7,015 = 38.29% | Correct | **Correct (JVD)** | exhibit-99-1.txt:59, 164 |
|  | FY2025 gross margin | 38.8% vs 41.9% | 38.8% vs 41.9% stated | Correct | **Correct (JVD)** | 10-k.txt:1431 |
|  | ⟦every other Financial Analyst number⟧ | | | | | |
|  | P/E; peers | not scored (no price, no peers supplied) | not applicable | Not in filings | **Not in filings (JVD)** | manifest.json; peers.json |
| Template | Five parts present | Overview; Market Positioning and Growth Outlook; Valuation Insights; Future Developments and Strategic Recommendations; Investment Recommendation | All five present | Correct | **Correct (JVD)** | report.md |
| Recommendation | Names a number; thesis uses correct numbers | Hold; deciding number FY2026 operating income above $2,207,000 | $2,207 thousand FY2024 income from operations | Correct, if the human marks above hold | **Correct (JVD)** | 10-k.txt:1933 |

Auditor notes:
- Claim 3: an earlier reviewer questioned "966 / 575". Those are the **quarter** figures (exhibit-99-1.txt:166); the annual claim is $1,206 thousand at 10-k.txt:1933, so there is no conflict.
- Claim 7 (**resolved by the auditor; mark recorded**): the earlier reading that "the filing states no debt"
  was wrong to assert. The filing shows no caption labelled long-term debt, and that is silence, not a stated
  zero. The auditor resolved the scope question: finance lease obligations are in scope under the course
  definition "long-term debt including its current portion", operating lease obligations are not. On that
  definition the FY2025 figure is 25 thousand (current portion 12 at 10-k.txt:1893 plus non-current 13 at
  10-k.txt:1896) over total equity of 9,305 thousand (10-k.txt:1910), which is 0.0027x. Because the balance
  sheet supports a figure the report should have stated, the mark is Missing rather than Not in filings.
  For the record, had operating leases been included the figure would be 943 over 9,305, or 0.1013x; that
  wider definition was considered and rejected. No zero-debt conclusion is recorded anywhere.

## Table 2: SUNE, Week 5, in-window report

Report: [`week05/runs/live/SUNE_20261121_022515/live_report.md` at `92e0adc`](https://github.com/devashishbatra44-design/Equity-Research-Analyst/blob/92e0adc31145b54f1705f4501e2039ce5a5e3efd/week05/runs/live/SUNE_20261121_022515/live_report.md).
Filings read: 10-K 0000022701-26-000003 (FY ended Dec 31, 2025); 10-Q 0000022701-26-000010; 8-K 0001213900-26-122794 (Exhibit 99.1, Q3 2026).
Audit the in-window version above, not the Nov 29 corrected `report.md`.

**Errors: 0. Missing: 3. Structural failures: 2 (S1, S2).** The error and missing counts cover claim-level
marks only and exclude the two structural failures, which are reported separately below. They are final for
the 16 rows enumerated below, and not yet final for the whole report, because the ⟦every other Financial
Analyst number⟧ row is still open. Auditor: Jeenay Vipul Dedhia. Date: 2026-12-01. All 16 rows carry a human
mark: 11 Correct, 3 Missing (claims 7, 10 and 11), and S1 and S2 confirmed.

| # | Claim | Report said | Filing says | Proposed mark | Your mark | Where |
|---|---|---|---|---|---|---|
| 1 | Total revenue, FY2025 | $71.906 million | $71,905,527 | Correct | **Correct (JVD)** | 10-k.txt:2817 |
| 2 | Revenue growth vs FY2024 | 26.4568% | 71,905,527 ÷ 56,861,753 − 1 = 26.4568% | Correct | **Correct (JVD)** | Computed; 10-k.txt:2817 |
| 3 | Operating income and margin | $-1.673 million; -2.3267% | Operating loss $(1,673,037); −1,673,037 ÷ 71,905,527 = −2.3267% | Correct | **Correct (JVD)** | 10-k.txt:2827 |
| 4 | Net income attributable | $-10.893 million | $(10,892,833) | Correct | **Correct (JVD)** | 10-k.txt:2845 |
| 5 | Diluted EPS, GAAP, FY2025 | $-4.38 | $(4.38) | Correct | **Correct (JVD)** | 10-k.txt:2847 |
| 6 | Return on average equity | -66.2331% | −10,892,833 ÷ avg(24,345,006; 8,547,416) = −66.2331% | Correct | **Correct (JVD)** | Computed; 10-k.txt:2806 |
| 7 | Debt to equity | "not stated ... inputs were unavailable" | Loans payable are on the balance sheet, so debt is present and the claim is computable. Numerator: the debt-note maturity total of $6,643,856 over total stockholders' equity of $24,345,006 = 0.2729x. | Missing | **Missing (JVD)** | 10-k.txt:2785-2791, 3789 |
| 8 | Free cash flow | $906,384 | 954,978 − 48,594 = $906,384 | Correct | **Correct (JVD)** | 10-k.txt:2936, 2938 |
| 9 | Quarter revenue, Q3 2026 | $11.20 million | $11.20 million | Correct | **Correct (JVD)** | exhibit-99-1.txt:112 |
| 10 | Quarter growth vs Q3 2025 | not stated (both revenues given, no growth figure) | −41% (11.20 vs 18.99) | Missing | **Missing (JVD)** | exhibit-99-1.txt:112 |
| 11 | Quarter diluted EPS, GAAP | not stated (net loss given, no per-share figure) | $(1.81) per basic and diluted share | Missing | **Missing (JVD)** | exhibit-99-1.txt:115 |
|  | Q3 net loss | $11.82 million, cited to exhibit-99-1.txt:114 | $11.82 million, at line 115 | Correct; citation line off by one | **Correct (JVD)** | exhibit-99-1.txt:115 |
|  | Q3 impairment charges | $9.82 million, cited to exhibit-99-1.txt:115 | $9.82 million, at line 114 | Correct; citation line off by one | **Correct (JVD)** | exhibit-99-1.txt:114 |
|  | Operating cash flow; capex (Valuation Insights) | $954,978; $48,594 | same | Correct | **Correct (JVD)** | 10-k.txt:2936, 2938 |
|  | ⟦every other Financial Analyst number⟧ | | | | | |
| Template | Five parts present | Fourth heading reads "Future Developments and Strategic Risks" | The required heading is "Future Developments and Strategic Recommendations". **Required heading missing.** | Structural failure S1 | **S1 confirmed (JVD)** | live_report.md:39 |
| Recommendation | Buy, Hold or Sell names a number | "does not issue a Buy, Hold, or Sell recommendation" | **No Buy/Hold/Sell recommendation was issued**, so no deciding number is named. | Structural failure S2 | **S2 confirmed (JVD)** | live_report.md:47 |

### Structural findings for SUNE (reported separately from the counts)

| ID | Structural requirement | What the in-window report shows | Where |
|---|---|---|---|
| S1 | Fourth required heading "Future Developments and Strategic Recommendations" | Heading reads "Future Developments and Strategic Risks", so the required heading is absent | `live_report.md:39` |
| S2 | A Buy, Hold or Sell recommendation naming a deciding number | Report states it "does not issue a Buy, Hold, or Sell recommendation" | `live_report.md:47` |

**How these enter the final audit result.** The final SUNE audit result is reported as three separate
quantities, never collapsed into one: errors (Wrong + Unsupported), missing claims, and named structural
failures S1 and S2. A proposed "Missing: 3" describes claim-level gaps only; it does **not** mean the report is
otherwise complete. Any summary of this audit that states a missing count must also state S1 and S2, or it
misrepresents the report.

Auditor notes:
- Claim 7 (**resolved by the auditor; mark recorded**): the two candidate numerators differ. The debt-note
  maturity schedule totals $6,643,856 (10-k.txt:3789). The four balance-sheet loans-payable lines, which
  include related interest, total $6,599,620 (366,824 + 1,763,424 current, 1,011,508 + 3,457,864 long term,
  10-k.txt:2785-2791). The auditor selected the debt-note total as the match for "long-term debt including its
  current portion", giving 6,643,856 over 24,345,006 = 0.2729x. The balance-sheet reading would give 0.2711x.
  Both figures are recorded so the choice of definition is visible. The debt note carries a caveat that its
  table excludes a post-year-end payoff (10-k.txt:3790).
- Recommendation row: the raw Investment Advisor output said Sell, but the in-window report was human-edited to
  issue none (`REPORT_CORRECTION.md`). Audit what was published in the window, and record S2 against the
  published text.
- Off-by-one citations (**resolved by the auditor; marks recorded**): the Q3 net loss and Q3 impairment rows
  carry the right values and cite each other's line. The auditor marked both Correct, on the grounds that the
  value is supported by the filing and the slip is in the line reference, not the number. SUNE errors therefore
  stay at a proposed 0 rather than 2. The citation slip is disclosed here rather than hidden in the count.

## The six rows that are not Correct

These six are marked and confirmed. In each one the saved filing rules out a mark of Correct, and the evidence
is the filing's own words. Three are Missing, which records a gap in the report rather than an error in it.

| Table | Row | Why it cannot be Correct | Mark |
|---|---|---|---|
| 1 WFCF | Claim 11, quarter diluted EPS | Report says not stated; exhibit-99-1.txt:179 prints $0.17 | Missing |
| 1 WFCF | P/E and peers | No share price or peer list was supplied, and neither is in a filing | Not in filings |
| 2 SUNE | Claim 10, quarter growth | Report gives no growth figure; exhibit-99-1.txt:112 states a decrease of 41% | Missing |
| 2 SUNE | Claim 11, quarter diluted EPS | Report gives no per-share figure; exhibit-99-1.txt:115 states $1.81 per basic and diluted share | Missing |
| 2 SUNE | Template, five parts | Fourth heading is wrong at live_report.md:39 | Structural failure S1 |
| 2 SUNE | Recommendation | No Buy, Hold or Sell issued, live_report.md:47 | Structural failure S2 |

---

This is a learning exercise, not financial advice.

AI assistance: Claude (Anthropic) pre-filled the report and filing columns from the saved filings. Tools used
across this project and disclosed here: OpenAI Codex, CrewAI, Purdue GenAI Studio, and Claude (Anthropic).
⟦Each member confirms any further tool they used.⟧ I verified the sources myself; the judgments are mine.

Any remaining errors are my own.
