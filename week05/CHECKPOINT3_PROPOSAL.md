# Checkpoint 3 proposal — DJS Signal & Source Capital

Submission due date: November 30, 2026, under the instructor announcement posted November 23, 2026, at 8:57 PM EST. The announcement does not state an exact submission time.

## Team

- Devashish Batra
- Kuan-Jie Liao (Jason)
- Shivani Rathi
- Jeenay Vipul Dedhia

## Client

Client: an investment-research user who needs a source-verified U.S. equity desk with one reproducible command, a visible filing trail, a client-defined view, and a refusal when a financial number fails verification.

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
- Kuan-Jie Liao (Jason): confirmed the seeker and filing-provenance reviewer role in [GitHub issue #7](https://github.com/devashishbatra44-design/Equity-Research-Analyst/issues/7#issuecomment-7261990990) on November 29, 2026, at 3:19:44 PM Eastern.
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

## Proof of the joined desk

Correction recorded after submission on November 30, 2026: the independent audit did not reproduce the saved joined runs. The verifier counts below refer to historical alternate verifier artifacts; they do not establish that the canonical run passes. Canonical NVDA verification contains 2 Wrong and 1 Unsupported mark, and both partner worksheets contain zero numeric claims. Fresh complete runs and a repeated independent review remain required. See [the corrective audit](REPLAY_REMEDIATION_2026-11-30.md). This repository update does not change the immutable submitted commit or the uploaded Markdown file.

The saved FDXF run is `week05/runs/desk_FDXF_20261124_130000/`.

Its team-report verifier, `verifier_output_team_report.json`, reports 52 checked claims: 51 `Correct`, 1 `Not in filings`, and 0 `Wrong`, `Unsupported`, or missing.

The partner-test reports are:

- NVIDIA: `week05/runs/desk_NVDA_20261129_154402/report.md`. Its team-report verifier, `verifier_output_team_report.json`, reports 69 checked claims, all `Correct`.
- Applied Materials: `week05/runs/desk_AMAT_20261129_151825/report.md`. Its team-report verifier, `verifier_output_team_report.json`, reports 88 checked claims, all `Correct`.

The partner-test three-column measurement is in `week05/THREE_COLUMN_MEASUREMENT_NVDA.md`. No measured NVIDIA row changed because no prepared, human-frozen NVIDIA investor worksheet was supplied. The joined run changed the workflow controls and packaging, not the measured answer.

This is a learning exercise, not financial advice.

AI assistance: OpenAI Codex, CrewAI, and Purdue GenAI Studio were used to build, test, and organize the desk and this proposal. I verified the sources myself; the judgments are mine.

Any remaining errors are my own.
