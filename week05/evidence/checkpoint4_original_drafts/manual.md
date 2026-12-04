# DJS Signal & Source Capital — Product manual

> **DRAFT for team review (Checkpoint 4 first draft).** Prepared by Jeenay Dedhia on a local branch
> (`jeenay/checkpoint4-docs`, based on `97995cb`). Not committed or pushed. Every number below cites a file
> in this repository. ⟦Brackets⟧ mark what only the team can supply. Devashish to review before anything is pushed.

## 1. The question and the client

**The question** (the same for every team): can an AI research desk our team built read any company's
filings and its earnings release correctly, serve one client's decision, and prove it live?

**The client.** ⟦DRAFT — team to rewrite in its own words.⟧ Our client is an investor seeking absolute
return who must decide, after each earnings release, whether a U.S. company's stock is worth more or
less than its price. For each release the desk gives that client one report: the filings it read
(named on the report's first line), the eleven core claims with their filing lines, a worksheet view
(`more` or `less` than the price) with the one number that decides it, and a refusal instead of a
report when a number fails verification. The desk does not forecast the price, does not tell the
client what to buy, and is never scored on returns. ⟦Why this client, in the team's own words.⟧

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
| Guard | Yes | The team verifier checks the team report; the numeric hook checks the worksheet. Either refusal stops the final report and keeps the run folder with `hook_result.json`. |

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
support: 286 offline tests pass on CrewAI 1.15.45 on Windows and Linux (`README.md:37`, CI run 46603342984), and
the hook refuses runs whose verifier or Manager failed. These are control tests, not proof that a run is correct.

## 3. The live record

| Week | Company | Release read (8-K accession) | EDGAR Accepted (ET) | 24-hour deadline (ET) | Report commit | Commit time (ET) | Inside window? |
|---|---|---|---|---|---|---|---|
| 4 | WFCF | 0001493152-26-051832 | Nov 13, 2026, 5:14:42 PM | Nov 14, 2026, 5:14:42 PM | [16b99e6](https://github.com/devashishbatra44-design/Equity-Research-Analyst/blob/16b99e624e6ab0ca431716d825550f35bfac3b31/week04/runs/live/WFCF_20261114_144628/report.md) | Nov 14, 2026, 3:01:03 PM | Yes |
| 5 | SUNE | 0001213900-26-122794 | Nov 20, 2026, 5:26:25 PM | Nov 21, 2026, 5:26:25 PM | [92e0adc](https://github.com/devashishbatra44-design/Equity-Research-Analyst/blob/92e0adc31145b54f1705f4501e2039ce5a5e3efd/week05/runs/live/SUNE_20261121_022515/live_report.md) | Nov 21, 2026, 4:28:07 PM | Yes |
| 6 | none | — | — | — | — | — | Missed (one missed week costs nothing) |
| 7 | ⟦ticker⟧ | ⟦accession⟧ | ⟦Accepted⟧ | ⟦Accepted + 24 h⟧ | ⟦sha⟧ | ⟦time⟧ | ⟦Yes/No⟧ |

Source: `week04/LIVE_RECORD.md:7-10`.

**Recomputed by hand for one row (SUNE):** Accepted Nov 20 17:26:25 ET + 24 h = deadline Nov 21 17:26:25 ET.
Commit Nov 21 16:28:07 ET, which is 58 minutes before the deadline. Inside the window.

**Disclosures.** The commit hashes are post-rewrite (Nov 30 licensed-data history rewrite,
`week04/LICENSED_DATA_HISTORY_DECISION.md`); committer dates were kept. Both in-window reports were later
corrected by a human on Nov 29 (`week04/runs/live/WFCF_20261114_144628/REPORT_CORRECTION.md`,
`week05/runs/live/SUNE_20261121_022515/REPORT_CORRECTION.md`). The linked commits are the in-window versions.

Qualifying weeks so far: 2 of the 3 the top-tier gate needs. ⟦Update after Week 7.⟧

## 4. The audits

| Report | Errors (Wrong + Unsupported) | Missing | Auditor | Table |
|---|---|---|---|---|
| WFCF, Week 4, in-window (`16b99e6`) | ⟦n — proposed 0⟧ | ⟦n — proposed 2⟧ | ⟦name⟧ | `audits.md` table 1 |
| SUNE, Week 5, in-window (`92e0adc`) | ⟦n — proposed 0⟧ | ⟦n — proposed 3⟧ | ⟦name⟧ | `audits.md` table 2 |

Proposed counts come from a pre-filled audit; a human must confirm every mark before they count.

**Why these two:** they are the only two live reports committed inside their windows so far (section 3).
⟦If the Week 7 report is audited instead, say why.⟧

**Ready check:** see the first line of `audits.md`.

## 5. What the desk told the client

| Ticker | Filing time | View time | View | Reaction | Result | After? |
|---|---|---|---|---:|---|---|
| WFCF | 2026-11-13 17:14:42 ET | 2026-11-14 14:50 ET | not computed | 1.5951% | not scored | no |
| SUNE | 2026-11-20 17:26:25 ET | 2026-11-21 15:57 ET | less | 2.9240% | disagree | no |
| ⟦Week 7⟧ | | | | | | |

Sources: `week04/HIT_RATE.md:5`, `week05/HIT_RATE.md:5`.

**Hit rate so far:** 0 of 1 scored view agreed (`week05/HIT_RATE.md:7`).
**Base rate under it:** ⟦not computed yet — write "not computed" until it is⟧.

**What happened afterward:** ⟦one sentence per report, from closes we are licensed to use⟧.

**What four weeks can and cannot show:** one scored view cannot tell skill from chance. This record shows that the
desk ran on releases inside the window and what it told the client, nothing wider.

## 6. Decision log

⟦DRAFT — seeded only with incidents already recorded in this repository. The team edits the "will not delegate" column.⟧

| # | What the AI or the desk got wrong | How we caught it | What we will not delegate again | Evidence |
|---|---|---|---|---|
| 1 | The final NVDA report printed "Wrong: 0. Unsupported: 0" while the canonical verifier marked 2 Wrong and 1 Unsupported. FDXF printed 0 Unsupported against a canonical 8. The assembly embedded a second verifier pass, not the canonical one. | Jeenay's clean-clone, network-off replay (issue #5, at `3cdb02d`) | Copying verifier counts into a report without a code cross-check against `verifier_output.json` | `desk_NVDA_20261129_154402/report.md:25` vs `verified_report.md:5`; `desk_FDXF_20261124_130000/report.md:27` vs `verified_report.md:5` |
| 2 | The Strategy Manager returned `failed_after_one_retry` on the SUNE live run. The raw Investment Advisor said Sell; the published in-window report said it issued no recommendation. The published text was a human edit, not disclosed at first. | Provenance review on Nov 29 comparing `role_outputs.json` with `report.md` | Publishing a report after a Manager failure without labeling it human-edited | `week05/runs/live/SUNE_20261121_022515/REPORT_CORRECTION.md` |
| 3 | The SUNE worksheet configuration was written after the run result was known. | Timing self-review | Setting worksheet parameters after seeing the result | `week05/runs/live/SUNE_20261121_022515/WORKSHEET_CONFIG_TIMING_DISCLOSURE.md` |
| 4 | Licensed close data was committed to the public repository. History was rewritten on Nov 30; ⟦state whether the GitHub Support purge request has been sent⟧. | ⟦who⟧, during the publication audit | Letting an agent commit data files without a licensed-data check | `week04/LICENSED_DATA_HISTORY_DECISION.md` |
| 5 | The Checkpoint 3 proof printed "all Correct" counts that did not reproduce. | Same replay as row 1 | Writing proof sections from alternate artifacts | `week05/CHECKPOINT3_PROPOSAL.md:66` |
| 6 | AMAT P/E 43.99 divides a $380.95 price by FY2025 diluted EPS of $8.66, while the same earnings release reports FY2026 diluted EPS of $12.62. | Teammate numeric review | ⟦decide⟧ | `desk_AMAT_20261129_151825/calculations.json` (`price_to_earnings`); `exhibit-99-1.txt:166` |
| 7 | ⟦attack results, if the team ran attacks⟧ | | | |

**Three-column table (what the join changed):** `week05/THREE_COLUMN_MEASUREMENT_NVDA.md`. It is historical: its
source run has a failing canonical verifier and a worksheet with zero numeric claims, so it does not show a
measured change. ⟦Replace with a fresh accepted run if one exists.⟧

## 7. Roles

Each member writes and commits their own paragraph, in their own words: their role, what they built,
and what they did not finish.

### Devashish Batra
⟦written and committed by Devashish⟧

### Kuan-Jie Liao (Jason)
⟦written and committed by Jason⟧

### Shivani Rathi
⟦written and committed by Shivani⟧

### Jeenay Vipul Dedhia
⟦written and committed by Jeenay⟧

---

This is a learning exercise, not financial advice.

AI assistance: ⟦every tool any member used, e.g. OpenAI Codex, Purdue GenAI Studio, Claude (Anthropic)⟧. I verified the sources myself; the judgments are mine.

Any remaining errors are my own.
