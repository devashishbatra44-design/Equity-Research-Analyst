# DJS Signal & Source Capital: product manual

> **DRAFT for team review (Checkpoint 4 first draft).** Prepared by Jeenay Dedhia on branch
> `jeenay/checkpoint4-docs` (`75b5eea`, based on `97995cb`). **Committed and pushed for review; not merged into
> `jason-crewai-run-20261130` or `main`, and not submitted.** Every number below cites a file in this repository.
> ⟦Brackets⟧ mark what only the team can supply. Devashish to review before any merge.

## 1. The question and the client

**The question** (the same for every team): can an AI research desk our team built read any company's
filings and its earnings release correctly, serve one client's decision, and prove it live?

**The client.** ⟦PROPOSED wording. Awaiting Devashish and team approval; not yet team-approved.⟧

Our client is an investor seeking absolute return who needs to decide whether a U.S. security is worth more
or less than its price after a filing. The desk is designed to combine cited filing facts, deterministic
valuation and liquidity calculations, and human-frozen client rules. Missing required inputs must remain not
computed, and failed checks must stop an accepted report. The current record has no accepted fresh joined run,
so this is the service we are building and testing, not a claim of established performance.

For each release the desk is designed to give that client one report: the filings it read (named on the
report's first line), the eleven core claims with their filing lines, a worksheet view (`more` or `less` than
the price) with the one number that decides it, and a refusal instead of a report when a number fails
verification. The desk does not forecast the price, does not tell the client what to buy, and is never scored
on returns.

We chose this client because an absolute-return investor asks the one question a filing can actually answer:
is this security worth more or less than its price. There is no benchmark to beat and no portfolio to fit the
answer into, so we never need data the filing does not contain. This client is also better served by a refusal
than by a guess, which is exactly what the desk does when a number fails verification. And because the client
is never scored on returns, the project cannot drift into price forecasting, which we have no licensed data to
validate and no honest way to test.

## 2. How the desk works

**One diagram** (hand-drawn by Devashish Batra for Checkpoint 3):

![Hand-drawn one-desk diagram](https://raw.githubusercontent.com/devashishbatra44-design/Equity-Research-Analyst/21d4d8b033085cba9e22aba32ed1f7358af4f7b3/week05/evidence/checkpoint3_hand_drawn_desk_diagram_2026-11-30.jpeg)

It shows the user, the one command, the saved filings, the seeker skill, the fixed agent team with its
verifier, the worksheet skill, the numeric hook and the final report.

**The one command** (`week05/README.md:22`):

```bash
PYTHONPATH=equity_research_crewai/src .venv/bin/python -m equity_research_crewai.one_desk TICKER --peers PEER1,PEER2
```

**The UI** (`README.md:97`): `.venv/bin/python -m streamlit run equity_research_crewai/src/equity_research_crewai/ui.py`,
then the `Run joined desk` control (`README.md:100`).

**Joins, and where** (`week05/CHECKPOINT3_PROPOSAL.md:30-34`):

| Join | Used? | Where |
|---|---|---|
| Pipeline | Yes | The agent team finishes and saves its verified run; the worksheet then reads the saved run folder. Saved files are the contract, which allows offline replay. |
| Tool | No | The persona step is a code call inside the worksheet, not a file loop between the team and the worksheet. |
| Guard | Yes | Two deterministic guards plus the joined-output guard. The team verifier checks the canonical team report; the numeric hook checks the saved worksheet claims; the joined-output guard checks the screen, the required persona output and the final report. Any refusal stops the final report and keeps the run folder with its named failure evidence. See the table below for all five guarded outputs. |

**What the guards check, by output.** Sources: `equity_research_crewai/src/equity_research_crewai/joined_output_hook.py`,
`one_desk.py:454-506` (`verify_saved_outputs`), `numeric_hook.py`, and `week05/REPLAY_REMEDIATION_2026-11-30.md`.

| Output | Guard | What it checks |
|---|---|---|
| `screen.md` | joined-output guard | Line by line against the deterministic screen text rebuilt from `screen.json` (`one_desk.py:466-468`) |
| `persona_output.md` (required persona output) | joined-output guard | SHA-256 against `one_desk_manifest.json` `output_sha256`; byte comparison against the source run's copy; refuses an empty output (`one_desk.py:470-493`) |
| `verified_report.md` (canonical team report) | team verifier | The verifier's own marks in `verifier_output.json`, and structured `code_marks` as well as the report summary. Either can refuse completion. |
| `worksheet.json` / `worksheet.md` | numeric hook | Every saved numeric claim: allowed kind, required fields, recomputed arithmetic; refuses a financial run with zero numeric claims or missing required worksheet files (`numeric_hook.py:19-80`) |
| `report.md` (final report) | joined-output guard | Line by line against an assembly of the run's saved parts around the canonical team report; a saved final report that differs is refused rather than silently substituted (`one_desk.py:495-504`) |

**Named failure evidence stays in the run folder.** A refusal does not delete the run. The numeric hook names
the failing claim id and worksheet line. `week05/runs/desk_SUNE_20261124_140000/NUMERIC_HOOK_TEST.md` records
claim `L042_T04` at worksheet line 42 on a deliberately seeded copy, exit code 2, refusal on standard error.
The joined-output guard names the output and the first differing line number (`joined_output_hook.py:34-36`).
`hook_result.json` records only the numeric hook's own outcome: in `desk_SUNE_20261124_140000` it reads
`{"ok": true, "errors": []}`, so that run's 20 non-passing marks live in its canonical `verifier_output.json`,
not in `hook_result.json` (`week05/REPLAY_REMEDIATION_2026-11-30.md`).

**The thing we own.** A pre-registered spinoff factor-validation check. Status today: the method is frozen
(`week04/OWNED_FACTOR_CHECK_FROZEN.json`); the baseline read 0 returns
(`week04/OWNED_FACTOR_CHECK_BASELINE.md:11`); the outcome date is the first close on or after 2027-02-17
(`week04/OWNED_FACTOR_CHECK_FROZEN.json:14`). No comparison has been computed yet, so this manual makes no
claim about its result.

**Status of the joined desk (honest reading).** We have no accepted fresh joined-desk run yet. The four saved
joined runs in `week05/runs/desk_*` all record a Strategy Manager status of `failed_after_one_retry`
(`manager_review.json` in each). Three of them have a canonical `verified_report.md`; their counts are below. The
fourth, `desk_SUNE_20261124_140000`, has no `verified_report.md`, and the offline replay reported 20 non-passing
verifier marks for it (issue #5).

| Run | Canonical verifier (`verified_report.md:5`) | What its `report.md` header printed |
|---|---|---|
| NVDA `desk_NVDA_20261129_154402` | 69 checked, 2 Wrong, 1 Unsupported | 0 Wrong, 0 Unsupported (`report.md:25`) |
| FDXF `desk_FDXF_20261124_130000` | 55 checked, 8 Unsupported, 1 Not in filings | 52 checked, 0 Unsupported (`report.md:27`) |
| AMAT `desk_AMAT_20261129_151825` | 88 checked, 0 Wrong, 0 Unsupported (worksheet has no numeric claims) | same |

The "all Correct" counts in the Checkpoint 3 page came from a second verifier pass, not the canonical one; we
withdrew them (`week05/CHECKPOINT3_PROPOSAL.md:66`, `week05/REPLAY_REMEDIATION_2026-11-30.md`). An independent
clean-clone, network-off replay refused all four runs under the current hook (issue #5). What the evidence does
support: this branch's base records 286 offline tests passing on CrewAI 1.15.45 on Windows and Linux at `9eebe61`
(`README.md:37`, CI run 46603342984). The team additionally reports 308 offline controls passing natively on
Windows and on Linux at `0628c0c` on `jason-crewai-run-20261130`, with clean dependency checks and saved numeric
hooks (CI run 46684852881); that newer count is not verified from this branch and is recorded here as reported.
Either way these are control tests. They are not proof that a run is correct, and CI results do not establish
the ready check.

## 3. The live record

| Week | Company | Release read (8-K accession) | EDGAR Accepted (ET) | 24-hour deadline (ET) | Report commit | Commit time (ET) | Inside window? |
|---|---|---|---|---|---|---|---|
| 4 | WFCF | 0001493152-26-051832 | Nov 13, 2026, 5:14:42 PM | Nov 14, 2026, 5:14:42 PM | [16b99e6](https://github.com/devashishbatra44-design/Equity-Research-Analyst/blob/16b99e624e6ab0ca431716d825550f35bfac3b31/week04/runs/live/WFCF_20261114_144628/report.md) | Nov 14, 2026, 3:01:03 PM | Yes |
| 5 | SUNE | 0001213900-26-122794 | Nov 20, 2026, 5:26:25 PM | Nov 21, 2026, 5:26:25 PM | [92e0adc](https://github.com/devashishbatra44-design/Equity-Research-Analyst/blob/92e0adc31145b54f1705f4501e2039ce5a5e3efd/week05/runs/live/SUNE_20261121_022515/live_report.md) | Nov 21, 2026, 4:28:07 PM | Yes |
| 6 | none | n/a | n/a | n/a | n/a | n/a | Missed (one missed week costs nothing) |
| 7 | ⟦ticker⟧ | ⟦accession⟧ | ⟦Accepted⟧ | ⟦Accepted + 24 h⟧ | ⟦sha⟧ | ⟦time⟧ | ⟦Yes/No⟧ |

Source: `week04/LIVE_RECORD.md:7-10`.

**Recomputed by hand for one row (SUNE):** Accepted Nov 20, 2026, 17:26:25 ET + 24 h = deadline Nov 21, 2026,
17:26:25 ET. Committer time Nov 21, 2026, 16:28:07 ET. Margin = 17:26:25 − 16:28:07 = **58 minutes, 18 seconds**
before the deadline. Inside the window. The deadline test uses the committer time; for `92e0adc` the rewritten
history preserves both stamps (author 16:15:12 ET, committer 16:28:07 ET), and both match the pre-rewrite
commit.

**Disclosures.** The commit hashes are post-rewrite (Nov 30 licensed-data history rewrite,
`week04/LICENSED_DATA_HISTORY_DECISION.md`); committer dates were kept. Both in-window reports were later
corrected by a human on Nov 29 (`week04/runs/live/WFCF_20261114_144628/REPORT_CORRECTION.md`,
`week05/runs/live/SUNE_20261121_022515/REPORT_CORRECTION.md`). The linked commits are the in-window versions.

Qualifying weeks so far: 2 of the 3 the top-tier gate needs. The Week 7 filing window is November 30 to
December 6, 2026, and the report must be committed and pushed within 24 hours of the EDGAR Accepted time. The
Week 7 runner is not confirmed, because Devashish has been asked to choose, so this manual claims neither the
Week 7 assignment nor a third qualifying week. Three qualifying weeks would establish top-tier *eligibility*,
not a guaranteed top ranking. ⟦Update after Week 7, once the evidence exists.⟧

## 4. The audits

| Report | Errors (Wrong + Unsupported) | Missing | Auditor | Table |
|---|---|---|---|---|
| WFCF, Week 4, in-window (`16b99e6`) | 0 | 2 | Jeenay Vipul Dedhia | `audits.md` table 1 |
| SUNE, Week 5, in-window (`92e0adc`) | 0 | 3 | Jeenay Vipul Dedhia | `audits.md` table 2 |

The counts above now follow human marks, not proposed ones. All 29 rows across the two tables in `audits.md`
carry a mark initialled JVD, recorded by Jeenay Vipul Dedhia on 2026-12-01 with each cited filing line checked
against the claim it supports. The counts are final for the claims those tables enumerate. One item keeps them
from being final for the reports as a whole: neither table yet lists every Financial Analyst number, which
`audits.md` records as an open row.

The marks break down as 25 Correct, 5 Missing, 1 Not in filings, and the two SUNE structural failures S1 and
S2 reported separately. The two debt-definition questions are settled: for WFCF, finance lease obligations
are in scope and operating lease obligations are not, giving 25 over 9,305 thousand, or 0.0027x, so claim 7 is
Missing; for SUNE, the debt-note maturity total of $6,643,856 over equity of $24,345,006 gives 0.2729x, so
claim 7 is Missing. The absence of a long-term-debt caption was not treated as evidence of zero debt in either
case. The two SUNE rows whose values are right but whose line citations are swapped are marked Correct, with
the slip disclosed rather than folded into the error count. What still has to finish before the numbers freeze:
every remaining Financial Analyst number in each report, and the rest of the "Your mark" column.

**Structural findings are separate from the missing count.** The SUNE in-window report also fails two
structural requirements that are not arithmetic and are not included in the "Missing" number:

| Structural finding | What the report shows | Where |
|---|---|---|
| Required fourth heading absent | Heading reads "Future Developments and Strategic Risks" instead of the required "Future Developments and Strategic Recommendations" | `live_report.md:39` |
| No Buy/Hold/Sell recommendation | The report states it "does not issue a Buy, Hold, or Sell recommendation" | `live_report.md:47` |

Both are recorded in `audits.md` table 2 and carried into the final audit result as named structural failures
alongside the error and missing counts. A reader must not read SUNE's proposed "Missing: 3" as a complete
report with three gaps: the numerical count covers claim-level marks only.

**Why these two:** they are the only two live reports committed inside their windows so far (section 3).
⟦If the Week 7 report is audited instead, say why.⟧

**What I recomputed by hand.** The SUNE 24-hour margin in section 3 (58 minutes, 18 seconds) and the arithmetic
restatements in the "Filing says" column of both `audits.md` tables (the growth rates, margins, return on
average equity, free cash flow and the debt-to-equity candidates) were recomputed by hand from the saved
filing lines. Everything else in the audit tables is a pre-filled proposal awaiting a human mark. I did not
recompute the team verifier's 69/55/88 claim counts by hand; those are read from `verified_report.md:5` in each
run folder.

**Ready check:** see the first line of `audits.md`. It is not complete, and no CI result establishes it.

## 5. What the desk told the client

| Ticker | Filing time | View time | View | Reaction | Result | After? |
|---|---|---|---|---:|---|---|
| WFCF | 2026-11-13 17:14:42 ET | 2026-11-14 14:50 ET | not computed | 1.5951% (deviation) | not scored | no |
| SUNE | 2026-11-20 17:26:25 ET | 2026-11-21 15:57 ET | less | 2.9240% (deviation) | disagree | no |
| ⟦Week 7⟧ | | | | | | |

Sources: `week04/HIT_RATE.md:5`, `week05/HIT_RATE.md:5`.

**Deviation disclosure on the Reaction column.** Both reaction figures are derived from the Nasdaq official
historical endpoint, not from LSEG. The endpoint URL, the two closes behind the SUNE figure and the arithmetic
are recorded in `week05/STEP9_HIT_RATE_AUDIT.md` and are not restated here. `README.md:65`
requires LSEG for Week 4 and Week 5 market inputs and says not to substitute a public market-data source.
These reactions are therefore recorded as a **deviation from the LSEG requirement**, not as LSEG results. They
are not relabelled, and they must not be presented as satisfying the market-data rule.

**Hit rate so far:** 0 of 1 scored view agreed (`week05/HIT_RATE.md:7`).

**Base rate under it: not computed.** The baseline must be defined before any hit rate is compared against it,
and it is not defined yet. The Costco eight-release figure specified in the prework is a **median absolute
reaction** (`week05/COSTCO_BASE_RATE_INPUT.md:5`) computed from a licensed WRDS/CRSP extract
(`release_base_rate.py:1`), which is a magnitude statistic. The hit rate above is a **directional agreement
rate**. They are not the same statistic, so the Costco median cannot serve as the comparator for the hit rate
without a separate, stated definition. The licensed Costco input, the human event selection and the hand-check
row are all still outstanding (`week05/ACCEPTANCE_CHECKLIST.md:70`).

**What happened afterward:** ⟦one sentence per report, from closes we are licensed to use⟧.

**What four weeks can and cannot show:** one scored view cannot tell skill from chance. This record shows that the
desk ran on releases inside the window and what it told the client, nothing wider.

## 6. Decision log

⟦DRAFT. Seeded only with incidents already recorded in this repository. The team edits the "will not delegate" column.⟧

| # | What the AI or the desk got wrong | How we caught it | What we will not delegate again | Evidence |
|---|---|---|---|---|
| 1 | The final NVDA report printed "Wrong: 0. Unsupported: 0" while the canonical verifier marked 2 Wrong and 1 Unsupported. FDXF printed 0 Unsupported against a canonical 8. The assembly embedded a second verifier pass, not the canonical one. | Jeenay's clean-clone, network-off replay (issue #5, at `3cdb02d`) | Copying verifier counts into a report without a code cross-check against `verifier_output.json` | `desk_NVDA_20261129_154402/report.md:25` vs `verified_report.md:5`; `desk_FDXF_20261124_130000/report.md:27` vs `verified_report.md:5` |
| 2 | The Strategy Manager returned `failed_after_one_retry` on the SUNE live run. The raw Investment Advisor said Sell; the published in-window report said it issued no recommendation. The published text was a human edit, not disclosed at first. | Provenance review on Nov 29 comparing `role_outputs.json` with `report.md` | Publishing a report after a Manager failure without labeling it human-edited | `week05/runs/live/SUNE_20261121_022515/REPORT_CORRECTION.md` |
| 3 | The SUNE worksheet configuration was written after the run result was known. | Timing self-review | Setting worksheet parameters after seeing the result | `week05/runs/live/SUNE_20261121_022515/WORKSHEET_CONFIG_TIMING_DISCLOSURE.md` |
| 4 | Licensed close data was committed to the public repository. The history rewrite is done for the controlled branch histories. The GitHub Support purge request is drafted but has not been submitted. Old-fork and retained-ref cleanup remain unresolved, and the old quotation remains reachable. GitHub's eligibility decision and cleanup outcome are not assured. | ⟦who⟧, during the publication audit | Letting an agent commit data files without a licensed-data check | `week04/LICENSED_DATA_HISTORY_DECISION.md` |
| 5 | The Checkpoint 3 proof printed "all Correct" counts that did not reproduce. | Same replay as row 1 | Writing proof sections from alternate artifacts | `week05/CHECKPOINT3_PROPOSAL.md:66` |
| 6 | AMAT P/E 43.99 divides a $380.95 price by FY2025 diluted EPS of $8.66, while the same earnings release reports FY2026 diluted EPS of $12.62. The saved formula reads "Latest fiscal-year diluted EPS" but the recorded `diluted_eps_period_end` is 2025-10-26. | Teammate numeric review | ⟦PROPOSED, awaiting team approval:⟧ Choosing the valuation's fiscal-period basis, silently substituting newer or older EPS, or accepting a multiple without checking its definition and period. | `desk_AMAT_20261129_151825/calculations.json` (`price_to_earnings`); `exhibit-99-1.txt:166` |
| 7 | ⟦attack results, if the team ran attacks⟧ | | | |

**Three-column table (what the join changed):** `week05/THREE_COLUMN_MEASUREMENT_NVDA.md`. It is historical: its
source run has a failing canonical verifier and a worksheet with zero numeric claims, so it does not show a
measured change. ⟦Replace with a fresh accepted run if one exists.⟧

## 7. Roles

Each member writes and commits their own paragraph, in their own words: their role, what they built,
and what they did not finish. Nothing in this section has been drafted for anyone else, and nothing here is
AI-written. Jason and Shivani owe this in addition to their current Week 5 work.

### Devashish Batra
⟦written and committed by Devashish⟧

### Kuan-Jie Liao (Jason)
⟦written and committed by Jason⟧

### Shivani Rathi
⟦written and committed by Shivani⟧

### Jeenay Vipul Dedhia

My role was verification. The main thing I contributed was an independent replay: I took a fresh clone of
commit `3cdb02d`, ran it on CrewAI 1.15.45 with the network off, and found that the committed desk runs did not
reproduce. The NVDA report header printed no Wrong and no Unsupported claims while the canonical verifier had
marked 2 Wrong and 1 Unsupported. FDXF printed none against a canonical 8. SUNE carried 20 non-passing marks
underneath a passing summary. The cause was that the assembly step had embedded a second verifier pass instead
of the canonical one. I filed the evidence as issue #5, and the team withdrew the Checkpoint 3 "all Correct"
counts (`week05/REPLAY_REMEDIATION_2026-11-30.md`).

I kept that role on the numbers rather than the code. I wrote this manual and `audits.md`, audited both
in-window live reports against the filings saved in their own run folders, and recomputed by hand the SUNE
24-hour margin of 58 minutes 18 seconds along with the growth rates, margins, return on average equity and
free cash flow in the audit tables. I settled the two debt-to-equity definition questions, and I recorded a
human mark on all 33 claim rows across the two tables after checking each cited filing line against the claim
it supports. Both reports came out with zero errors: WFCF with 2 missing claims, SUNE with 3 missing claims
and two structural failures. I also found that the two SUNE structural findings had been citing blank lines,
34 and 42 instead of 39 and 47, and corrected them.

What I did not finish. The ready check is still outstanding. It has to be run from a fresh clone on the
runner's own machine and key, so it is not mine to close alone. Neither audit table yet enumerates every
Financial Analyst number in its report, so my counts are final for the claims the tables list and not for the
reports as a whole. The repeat independent replay on the corrected commit is assigned to me and is blocked
until the team supplies valid replacement company folders.

---

This is a learning exercise, not financial advice.

AI assistance: OpenAI Codex, CrewAI, Purdue GenAI Studio, and Claude (Anthropic). ⟦Each member confirms any
further tool they used.⟧ I verified the sources myself; the judgments are mine.

Any remaining errors are my own.
