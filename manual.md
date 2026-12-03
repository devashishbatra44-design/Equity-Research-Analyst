# DJS Signal and Source Capital product manual

Status: local technical review draft. The NVDA, AMAT and FDXF workflows pass local automated acceptance. The human financial audits, independent ready check and member-written roles remain open.

Original draft: Jeenay Dedhia, commit `75b5eea495eeab99107dcae9f41c825828c97018`. OpenAI Codex revised this copy for Devashish on December 2, 2026. The [unchanged original and provenance](week05/evidence/checkpoint4_original_drafts/PROVENANCE.json) are preserved. This copy does not claim another member's words or human verification.

## 1. Client and decision

The client is a patient, value-oriented family office. Its risk tolerance is moderate. Its holding period is 3–5 years. Its intended purchase is USD 500,000. The approved liquidity limit is 5% of median daily dollar volume. The [client and common-rule approvals](week05/approved_inputs/README.md) control these assumptions.

The desk tests whether the supported low-case value is above or below the supplied closing price. The worksheet supplies the price view, deciding valuation gap and conviction under frozen rules. The fixed team separately supplies its course-required Buy, Hold or Sell recommendation. These are different outputs. A missing required input leaves the affected worksheet result `not computed`.

The owner-cash-flow formula is after-tax earnings plus depreciation and amortization minus capital expenditures. Code computes it from one audited annual period. Code applies the approved multiples and liquidity rule. The model gives qualitative reasons and a next-filing condition. It cannot choose the frozen valuation inputs or calculate new financial values.

## 2. Design, commands and controls

![Devashish's saved hand-drawn desk](week05/evidence/checkpoint3_hand_drawn_desk_diagram_2026-11-30.jpeg)

The [file-by-file drawing comparison](week05/DIAGRAM_FILE_COMPARISON_20261202.md) covers all kept files. The drawing needs explicit labels for `screen.json` and `screen.md`. Devashish must make and confirm any hand correction.

Run the desk from the repository root after following [README setup](README.md):

```bash
.venv/bin/python -m equity_research_crewai.one_desk NVDA --peers AMD,AVGO --persona-file week05/approved_inputs/NVDA/HUMAN_INVESTOR_PERSONA.md --worksheet-config week05/approved_inputs/NVDA/HUMAN_WORKSHEET_CONFIG.md
```

Use the approved AMAT paths and peers `LRCX,KLAC` for AMAT. A new issuer needs suitable human-approved input scope. Do not copy the FDXF-specific valuation rationale into an unrelated issuer. Configure provider credentials and the permitted LSEG export privately, as described in the root README. No key or raw daily price list belongs in a report or commit.

Start the UI:

```bash
.venv/bin/python -m streamlit run equity_research_crewai/src/equity_research_crewai/ui.py
```

The joined-desk control supports a ticker, a saved screen or an offline replay. NVDA, AMAT and FDXF select their own frozen files by default. Other issuers require both suitable human-approved input files; the UI provides both fields. A partial pair is refused before a filing or model call. Screen selection preserves the saved rank order. Optional saved-screen paths retain that screen's original date. They do not refresh its census or prices. An empty screen requires an explicit fallback ticker.

| Join | Implementation | Effect |
|---|---|---|
| Pipeline | The team saves its filings and canonical verified report. The worksheet reads the same folder. | Evidence is reusable and can be replayed without network access. |
| Tool | No tool join between the team and worksheet. One bounded persona call runs inside the worksheet builder. | The persona sees saved evidence and permitted code-result statuses. |
| Guard | Checks cover the screen, persona output, canonical verified team report, structured and rendered worksheet, and final report. | A failed required check stops final acceptance and retains named failure evidence. |

The [file contract](week05/ONE_DESK_FILE_CONTRACT.md) names each writer and reader. `verified_report.md` is canonical. `worksheet.json` registers the numeric claims in `worksheet.md`. `one_desk_manifest.json` records a successful join and output hashes. A failure retains the folder and `one_desk_failure.json`. `hook_result.json` is present when the hook ran; an earlier failure may occur before that step.

### Current local evidence

The preferred [NVDA](outputs/FIN67110_Fresh_Desk_2026-12-02/joined_reports/NVDA/report.md), [AMAT](outputs/FIN67110_Fresh_Desk_2026-12-02/joined_reports/AMAT/report.md) and [FDXF](outputs/FIN67110_Fresh_Desk_2026-12-02/joined_reports/FDXF/report.md) packets ran on CrewAI 1.9.3, Python 3.12.10 and Darwin x86_64. Successful runs used a process-only `gpt-oss:120b` override on the configured service. The global model setting was unchanged.

NVDA and AMAT each use 31 daily sessions from October 19 through the user-approved December 1, 2026 cutoff. Filing selection and ownership checks retain their actual December 2 dates. These are review runs, not retroactive timely filing predictions. FDXF has no supplied daily series. Required recurring annual standalone costs remain unknown. Its affected price-dependent and normalized spinoff results stay unavailable.

| Packet | Checked worksheet claims | Ownership audit | Saved replay | Planted report and arithmetic errors |
|---|---:|---|---|---|
| NVDA | 11 | Complete | Identical report bytes | Refused |
| AMAT | 11 | Complete | Identical report bytes | Refused |
| FDXF | 36 | Complete | Identical report bytes | Refused |

The [final validation record](outputs/FIN67110_Fresh_Desk_2026-12-02/FINAL_VALIDATION.json) contains the actual test result and per-packet evidence. The [source review](outputs/FIN67110_Fresh_Desk_2026-12-02/source_review/SOURCE_STATE.json) records the base and patch hashes. Earlier passing NVDA output and failed attempts are preserved. The [review notes](outputs/FIN67110_Fresh_Desk_2026-12-02/AI_REVIEW_NOTES.json) identify the remaining NVDA perspective-similarity check.

Devashish waived new Windows/Linux validation in this session. Those results are untested for the current patch. Historical 1.15.45 evidence keeps its original source version. The dependency pins remain 1.9.3 on Intel macOS and 1.15.45 elsewhere. The waiver does not establish cross-platform behavior.

Historical joined packets with incomplete worksheets or failing canonical verifier evidence remain historical failures. Their alternate verifier counts do not become accepted results. See [replay remediation](week05/REPLAY_REMEDIATION_2026-11-30.md).

The desk's separate owned factor check remains prospective. Its frozen outcome date is the first close on or after February 17, 2027. No realized comparison is claimed. See [the frozen method](week04/OWNED_FACTOR_CHECK_FROZEN.json).

## 3. Live record

| Week | Issuer | Earnings-release accession | EDGAR Accepted, Eastern | Deadline, Eastern | In-window report commit | Recorded commit time, Eastern |
|---|---|---|---|---|---|---|
| 4 | WFCF | 0001493152-26-051832 | November 13, 2026, 17:14:42 | November 14, 2026, 17:14:42 | [16b99e6](https://github.com/devashishbatra44-design/Equity-Research-Analyst/blob/16b99e624e6ab0ca431716d825550f35bfac3b31/week04/runs/live/WFCF_20261114_144628/report.md) | November 14, 2026, 15:01:03 |
| 5 | SUNE | 0001213900-26-122794 | November 20, 2026, 17:26:25 | November 21, 2026, 17:26:25 | [92e0adc](https://github.com/devashishbatra44-design/Equity-Research-Analyst/blob/92e0adc31145b54f1705f4501e2039ce5a5e3efd/week05/runs/live/SUNE_20261121_022515/live_report.md) | November 21, 2026, 16:28:07 |
| 6 | No qualifying report confirmed | Pending historical check | — | — | — | — |
| 7 | No qualifying report confirmed | Pending | — | — | — | — |

Sources: [live record](week04/LIVE_RECORD.md) and [original/rewrite timestamp audit](week05/LIVE_COMMIT_TIMESTAMP_AUDIT.md). The SUNE commit precedes its deadline by 58 minutes, 18 seconds. A commit timestamp is not a separately preserved network push receipt. Original and rewritten author/committer timestamps remain disclosed.

Two live weeks are recorded. A third qualifying week is not established by the December 2 review runs. Those reports use older earnings releases. Do not backdate a run or treat a later correction as an original in-window result. The [WFCF correction](week04/runs/live/WFCF_20261114_144628/REPORT_CORRECTION.md) and [SUNE correction](week05/runs/live/SUNE_20261121_022515/REPORT_CORRECTION.md) remain attached to their original records.

## 4. Human audits and ready check

| Selected live report | Human errors | Human missing | Auditor and date | Review material |
|---|---|---|---|---|
| WFCF, in-window report at 16b99e6 | Pending | Pending | Pending | [Audit table](audits.md) and [complete number schedule](week05/evidence/local_completion_20261202/WFCF_financial_number_review.md) |
| SUNE, in-window report at 92e0adc | Pending | Pending | Pending | [Audit table](audits.md) and [complete number schedule](week05/evidence/local_completion_20261202/SUNE_financial_number_review.md) |

These two reports supply the recorded live weeks. Their exact selected reports and saved filings are preserved in the local review bundle. The human auditor must check every core claim and every other Financial Analyst number. The proposed notes are review aids. Machine verifier marks do not fill the human column.

WFCF debt treatment requires a decision under the course debt definition and its finance-lease facts. SUNE debt requires reconciliation of balance-sheet borrowings, related interest and debt-note amounts. SUNE's published fourth heading and absent Buy/Hold/Sell recommendation are separate structural findings. Final human error and missing totals remain pending.

The independent ready check is also pending. An eligible person must use a fresh clone, their own permitted credentials, the root README alone and a ticker they choose. Record the exact version, command, time, result and any help on the first line of `audits.md`. This coding session and the local AppTest run do not supply that person's independent result.

## 5. Client comparison and base rate

| Issuer | Filing time, Eastern | View time, Eastern | View | Saved reaction | Scored result |
|---|---|---|---|---:|---|
| WFCF | November 13, 2026, 17:14:42 | November 14, 2026, 14:50:11.918033 | not computed | 1.5951% | Excluded |
| SUNE | November 20, 2026, 17:26:25 | November 21, 2026, 15:57:36 | less | 2.9240% | Disagree |

Sources: [WFCF hit-rate row](week04/HIT_RATE.md) and [SUNE hit-rate row](week05/HIT_RATE.md). These historical reactions use Nasdaq-sourced data. They are not LSEG-contract results. The saved horizon and source remain attached to each historical record.

The combined record has 0 agreements from 1 scored view. The hit rate is 0%. WFCF is excluded because its view is `not computed`. An `after` row is also excluded. One scored view cannot establish skill or distinguish it from chance.

The empirical base rate is not computed. The private eight-release Costco calculator still lacks its licensed inputs and a human hand check. A median absolute reaction and a directional agreement base rate are different statistics. No value from one substitutes for the other. No later return is presented as a forecast made by these review runs.

## 6. Decision log and join measurement

| Finding | How it was found | Implemented response | Evidence |
|---|---|---|---|
| Published verifier totals differed from the canonical records. | Jeenay's clean-clone replay and provenance review. | Assemble from the canonical verifier and refuse inconsistent saved output. | [Replay remediation](week05/REPLAY_REMEDIATION_2026-11-30.md) |
| SUNE's published text differed from failed raw model output. | Report-versus-role provenance comparison. | Preserve the raw evidence and disclose the human correction. | [SUNE correction](week05/runs/live/SUNE_20261121_022515/REPORT_CORRECTION.md) |
| SUNE configuration timing followed the result. | Timing review. | Preserve the disclosure. Freeze new issuer inputs before new calls. | [Timing disclosure](week05/runs/live/SUNE_20261121_022515/WORKSHEET_CONFIG_TIMING_DISCLOSURE.md) |
| Licensed data entered public history. | Publication/history review. | Preserve the rewrite record and keep raw inputs private. The GitHub Support request is drafted, not submitted. | [History decision](week04/LICENSED_DATA_HISTORY_DECISION.md) |
| AMAT annual EPS periods differed between the 10-K and a newer full-year release. | Numeric source review. | Keep annual core claims separate from the selected supported full-year P/E denominator. Do not label either TTM without reconciliation. | [Basis correction](week05/VALUATION_BASIS_FIX_2026-12-01.md) |
| Required recurring FDXF standalone costs remained unknown. | Registration and annual/quarterly filing review. | Keep normalized values uncomputed. Do not estimate the missing cost. | [FDXF review](week05/FDXF_FILING_REVIEW_2026-12-01.md) |
| Real models returned malformed or wrongly cited claims during new runs. | Manager, verifier and numeric/output guards. | Retain failures. Start a new named attempt. Keep the same refusal conditions. | Review bundle execution history |
| Archived source copies were collected as live tests. | Final default test run after packaging. | Restrict default collection to the actual root, Week 1, Week 2 and package test folders. | `tools/run_offline_tests.py` |

The recorded controls keep human valuation assumptions, source definitions, personal audit marks and publication decisions under human responsibility. A member must supply any additional personal commitment in their own words.

The replacement [NVDA measurement](week05/THREE_COLUMN_MEASUREMENT_NVDA_20261202.md) and [AMAT measurement](week05/THREE_COLUMN_MEASUREMENT_AMAT_20261202.md) each cover 11 core claims, the view and the deciding number. All 13 saved-output rows match in each comparison. The join changes evidence packaging and guards. It does not show a measured improvement in the financial answer. The worksheets and team stage are different saved components; this is not a causal experiment.

## 7. Member-written roles

Each member must supply their own paragraph about their role, contribution and unfinished work. The agent has not written or signed any member's account.

| Member | Own paragraph |
|---|---|
| Devashish Batra | Pending member text |
| Kuan-Jie Liao (Jason) | Pending member text |
| Shivani Rathi | Pending member text |
| Jeenay Vipul Dedhia | Pending member text |

## 8. Submission state

The local review bundle contains reports, validation, source changes, approved inputs and retained failures. A local snapshot is not a published immutable repository permalink or a Brightspace receipt. Publication and final integration require Devashish's approval. Brightspace submission remains Devashish's action.

The [project requirements](https://cinderzhang.github.io/FIN67110-Fall2026/project.html), [audit checklist](https://cinderzhang.github.io/FIN67110-Fall2026/reference/audit-checklist.html) and [grading rules](https://cinderzhang.github.io/FIN67110-Fall2026/grading.html) were retrieved on December 2, 2026. Technical completion does not certify the remaining human work or a grade.

This is a learning exercise, not financial advice.

AI assistance: the recorded tools include OpenAI Codex, CrewAI, Purdue GenAI Studio and Claude (Anthropic). Each member must confirm their own tool use. Human source verification and personal judgments remain pending where stated.

## Local screen and UI acceptance record

The actual screen/UI run is complete with a real CLI subprocess and real model. It uses the explicit November 19 FDXF screen and keeps its historical ranking. The new run fetches current SEC evidence, uses frozen FDXF inputs and retains unavailable market results. Its final report passes the saved-output guards and appears in the page across refresh. This does not refresh the seeker census or replace the independent human ready check. See [the screen/UI record](week05/SCREEN_AND_UI_AUDIT.md).
