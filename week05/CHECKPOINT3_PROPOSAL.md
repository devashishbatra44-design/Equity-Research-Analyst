# Checkpoint 3 proposal — DJS Signal & Source Capital

Submission due date: November 30, 2026, under the instructor announcement posted November 23, 2026, at 8:57 PM EST. The announcement does not state an exact submission time.

## Team

- Devashish Batra
- Kuan-Jie Liao (Jason)
- Shivani Rathi
- Jeenay Vipul Dedhia

## Client

Client: an investor seeking absolute return who needs a source-verified view on whether the security is worth more or less than its price, with one reproducible command, a visible filing trail, and a refusal when a financial number fails verification.

## Desk diagram

Status: Complete. Devashish Batra drew and supplied the diagram on November 30, 2026.

![Human-drawn one-desk diagram showing the pipeline join, guard join, file arrows, fixed team, worksheet, hook, and retained failure folder](https://raw.githubusercontent.com/devashishbatra44-design/Equity-Research-Analyst/21d4d8b033085cba9e22aba32ed1f7358af4f7b3/week05/evidence/checkpoint3_hand_drawn_desk_diagram_2026-11-30.jpeg)

The drawing shows the user, one command, saved filings, seeker skill, fixed agent team, worksheet skill, numeric hook, verifier, and final report. It labels the pipeline join and guard join. It labels the team-to-worksheet tool join as `not used` because the current graded path does not implement that join.

The diagram uses exact filenames for the displayed file transfers and distinguishes the pipeline, code-call, and guard paths.

The course states that AI must not draw this diagram. AI did not draw or alter the submitted image.

## The three joins

Pipeline join: the fixed team completes its saved, verified run first. The worksheet then reads the saved run. Saved files are the contract, and this design supports deterministic replay.

Tool join: the current graded team-to-worksheet path does not claim a tool join. The bounded persona call is internal to the worksheet workflow and must be labeled as a code call, not as a file loop between the team and worksheet.

Guard join: the team verifier checks the team report, and the numeric hook checks the worksheet. Either failure stops final assembly, records the refusal and failing line when applicable, and leaves the run folder.

## Thing we own

We own a pre-registered spinoff factor-validation check that freezes F1-F3 before the test return and reports every comparison and missing observation.

Devashish Batra is the confirmed human owner. The frozen method is in `week04/OWNED_FACTOR_CHECK_FROZEN.json`. The baseline is in `week04/OWNED_FACTOR_CHECK_BASELINE.md`.

## Member roles

- Devashish Batra: joined-desk coordinator, verifier integration, owned-factor method, and live-record runner.
- Kuan-Jie Liao (Jason): seeker and filing-provenance reviewer; role confirmed in [GitHub issue #7](https://github.com/devashishbatra44-design/Equity-Research-Analyst/issues/7#issuecomment-7261990990) on November 29, 2026, at 3:19:44 PM Eastern. His proposed review is in PR #12; a clean replacement contribution is still required before integration.
- Shivani Rathi: confirmed the worksheet and numeric-control reviewer role in [GitHub issue #6](https://github.com/devashishbatra44-design/Equity-Research-Analyst/issues/6#issuecomment-7262730345) on November 29, 2026, at 4:15:25 PM Eastern. Her repository work is in pull requests [#10](https://github.com/devashishbatra44-design/Equity-Research-Analyst/pull/10) and [#11](https://github.com/devashishbatra44-design/Equity-Research-Analyst/pull/11).
- Jeenay Vipul Dedhia: confirmed the replay and reproducibility reviewer role in [GitHub issue #5](https://github.com/devashishbatra44-design/Equity-Research-Analyst/issues/5) on November 26, 2026, at 8:29:20 PM Eastern.

## Step 3 pending items

- The human-drawn diagram is complete.

There is no remaining blank diagram section. Jason, Shivani, and Jeenay have confirmed their roles.

Repository-contribution note: Jason supplied his seeker review in pull request [#12](https://github.com/devashishbatra44-design/Equity-Research-Analyst/pull/12), but that branch retains the pre-rewrite ancestry and cannot be merged. He must recreate the same contribution from rewritten `main`. The team must not represent the unsafe pull request as completed repository evidence.

## Live record completed so far

Permanent live-run folder: [week05/runs/live at the rewritten-record commit](https://github.com/devashishbatra44-design/Equity-Research-Analyst/tree/978a777ab51634f9bcaa9b9117aff7346680cece/week05/runs/live).

- Week 4: WFCF 8-K accession `0001493152-26-051832`; EDGAR Accepted November 13, 2026, at 5:14:42 PM Eastern; rewritten report commit `16b99e624e6ab0ca431716d825550f35bfac3b31` at November 14, 2026, 3:01:03 PM Eastern; within 24 hours.
- Week 5: SUNE 8-K accession `0001213900-26-122794`; EDGAR Accepted November 20, 2026, at 5:26:25 PM Eastern; rewritten report commit `92e0adc31145b54f1705f4501e2039ce5a5e3efd` at November 21, 2026, 4:28:07 PM Eastern; within 24 hours.

The [commit-date audit](LIVE_COMMIT_TIMESTAMP_AUDIT.md) confirms that both rewrites preserved their original author and committer timestamps. WFCF's remaining margin was 2 hours, 13 minutes, 39 seconds. SUNE's was 58 minutes, 18 seconds. This checks commit timing; it does not validate report accuracy, source choice, or independent push-time evidence.

## Proof of the joined desk

The historical joined runs do not establish successful acceptance. Jeenay's independent clean-clone audit did not reproduce them. The earlier success claims based on alternate verifier files are withdrawn. This corrected page uses each run's canonical `verifier_output.json`:

| Historical run | Correct | Not in filings | Wrong | Unsupported | Worksheet numeric claims | Acceptance |
|---|---:|---:|---:|---:|---:|---|
| [FDXF](runs/desk_FDXF_20261124_130000/verifier_output.json) | 46 | 1 | 0 | 8 | 143 | Refused; failing verifier evidence and missing required files |
| [NVDA](runs/desk_NVDA_20261129_154402/verifier_output.json) | 66 | 0 | 2 | 1 | 0 | Refused; failing verifier evidence and incomplete worksheet |
| [AMAT](runs/desk_AMAT_20261129_151825/verifier_output.json) | 88 | 0 | 0 | 0 | 0 | Refused; an all-Correct team verifier does not complete an empty worksheet |

These are counts of saved machine marks, not a new human financial audit. Each worksheet count comes from that run's `worksheet.json`. FDXF's displayed report header conflicts with its canonical verifier. AMAT also has an unresolved valuation-period concern. The historical files remain unchanged so the defects stay inspectable.

The [partner comparison](THREE_COLUMN_MEASUREMENT_NVDA.md) is historical and unaccepted. Rebuild it from complete replacement NVDA/AMAT runs, with FDXF as the additional spinoff regression, then repeat independent network-off replay and filing checks. Passing code tests do not establish those company results. See [the corrective audit](REPLAY_REMEDIATION_2026-11-30.md) and [Jeenay's review follow-up](REVIEW_RESPONSE_2026-12-01.md).

This correction changes the current repository page. It does not change the immutable submitted commit, uploaded Markdown file, or Brightspace submission timestamp.

This is a learning exercise, not financial advice.

AI assistance: OpenAI Codex, CrewAI, Purdue GenAI Studio, and Claude (Anthropic). Claude was used for the independent replay reviews cited here. I verified the sources myself; the judgments are mine.

Any remaining errors are my own.

## Later diagram improvement, December 3, 2026

The original submitted human-drawn diagram and its immutable link above remain the historical submission. Devashish subsequently reported that the professor allowed AI improvements after the human first draft and explicitly authorized adding the two missing screen-file connections. [Updated full-resolution diagram](evidence/checkpoint3_desk_diagram_ai_update_20261203.pdf). [Authorization and completion record](evidence/local_completion_20261202/DIAGRAM_AI_UPDATE_COMPLETION_20261203.json). This dated amendment is not a retroactive change to the Brightspace submission or a claim that the original submitted diagram was AI-drawn.
