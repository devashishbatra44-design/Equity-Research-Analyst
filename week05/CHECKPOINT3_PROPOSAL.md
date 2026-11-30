# Checkpoint 3 proposal — DJS Signal & Source Capital

Submission due date: November 30, 2026, under the instructor announcement posted November 23, 2026, at 8:57 PM EST. The announcement does not state an exact submission time.

## Team

- Devashish Batra
- Kuan-Jie Liao (Jason)
- Shivani Rathi
- Jeenay Vipul Dedhia

## Client

The client is an investment-research user who needs a source-verified U.S. equity desk. The user needs one reproducible command, a visible filing trail, a client-defined view, and a refusal when a financial number fails verification.

## Desk diagram

Status: Pending with Step 3. Devashish Batra deferred this human-only step on November 29, 2026, and will return to it before submission.

Insert a photograph or scan of the team's hand-drawn diagram here before submission.

The drawing must show the user, one command, saved filings, seeker skill, fixed agent team, worksheet skill, numeric hook, verifier, and final report. It must label the pipeline join and guard join. It must label the team-to-worksheet tool join as `not used` because the current graded path does not implement that join.

Each file that passes between boxes must have its own arrow and exact filename. File arrows must not use bundles or wildcards. Branches, file transfers, and code calls must use different line styles. Dashed lines must mean code calls only.

The course states that AI must not draw this diagram.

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

- Add a photograph or scan of the human-drawn desk diagram.

The human-drawn diagram is the only remaining blank section in this page. Jason, Shivani, and Jeenay have confirmed their roles.

Repository-contribution note: Jason must still add his own seeker or filing-provenance review. The team must not represent role confirmation alone as his repository contribution.

## Live record completed so far

- Week 4: WFCF 8-K accession `0001493152-26-051832`; EDGAR Accepted November 13, 2026, at 5:14:42 PM Eastern; report commit `0cce0fe26fbf217a7f56dd5c74c85cc8f7ea31cb` at November 14, 2026, 3:01:03 PM Eastern; within 24 hours.
- Week 5: SUNE 8-K accession `0001213900-26-122794`; EDGAR Accepted November 20, 2026, at 5:26:25 PM Eastern; report commit `f2d0bf4990adacd17c09ba8bdecc26add3e70854` at November 21, 2026, 4:28:07 PM Eastern; within 24 hours.

## Proof of the joined desk

The saved FDXF run is `week05/runs/desk_FDXF_20261124_130000/`.

Its verifier reports 52 checked claims, 0 wrong, 0 unsupported, 0 missing, and 1 correctly marked `Not in filings`.

The partner-test reports are:

- NVIDIA: `week05/runs/desk_NVDA_20261129_154402/report.md`. Its corrected verifier reports 69 checked claims, 0 wrong, 0 unsupported, 0 missing, and 0 not-in-filings marks.
- Applied Materials: `week05/runs/desk_AMAT_20261129_151825/report.md`. Its verifier reports 88 checked claims, 0 wrong, 0 unsupported, 0 missing, and 0 not-in-filings marks.

The partner-test three-column measurement is in `week05/THREE_COLUMN_MEASUREMENT_NVDA.md`. No measured NVIDIA row changed because no prepared, human-frozen NVIDIA investor worksheet was supplied. The joined run changed the workflow controls and packaging, not the measured answer.

The proposal is not ready for Brightspace until the human-drawn diagram is added, the correction disclosures are reviewed, and Jason adds his own repository contribution.
