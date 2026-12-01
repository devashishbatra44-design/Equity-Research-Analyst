# Weekly work tracker

Updated: December 1, 2026. This is the main index of known remaining work. It is not a completion certificate or grade prediction.

Maintain this file as work progresses in our sessions. Keep completed items and their evidence. Change a status only when the required evidence exists. Record a failed check as a finding, not as missing effort by its reviewer. Never put keys, raw licensed inputs, close lists or private peer-evaluation scores in this tracker.

Status terms: **Pending** = not completed; **Waiting** = a named input or evidence is missing; **Deferred** = queued after Week 5; **Done** = evidence exists; **Historical** = preserve the record and disclose its limits. An owner names the recorded assignment where one exists; `Team` or `confirm runner` identifies work still needing a specific owner.

## Order and calendar

1. Complete the Week 5 acceptance work. Jason's clean contribution, human issuer inputs and independent control review can proceed in parallel.
2. Complete the carried-forward Week 6 work and Week 7 first draft after Week 5, as Devashish requested.
3. Keep the Week 7 live-report clock visible during that work. A calendar window does not pause for reviews.

| Date or window | Requirement | Status |
|---|---|---|
| December 3, 2026, 11:59 PM Eastern | Checkpoint 4 first draft; one team upload | Pending |
| November 30–December 6, 2026 | Week 7 filing window; commit and push the report within 24 hours of EDGAR Accepted | No qualifying new report confirmed in this review |
| December 8 or 10, 2026 | Presentation in the team's assigned session | Assigned order needs checking in Brightspace |
| December 10, 2026, 11:59 PM Eastern | Individual peer evaluation | Pending; private work |
| December 11, 2026, 11:59 PM Eastern | Final project upload | Pending |

Calendar source: [course schedule](https://cinderzhang.github.io/FIN67110-Fall2026/schedule.html), checked December 1, 2026. The [grading](https://cinderzhang.github.io/FIN67110-Fall2026/grading.html) and [project](https://cinderzhang.github.io/FIN67110-Fall2026/project.html) pages control the requirements.

## Weeks 1–3

No new standalone task was established for these weeks in this review. This is not a fresh certification that all earlier requirements pass. Continue to preserve earlier provenance and corrections. Current defects involving those saved team runs are tracked under Week 5, rather than declared fixed retrospectively.

## Week 4 — retained records and carried-forward limits

| ID | Remaining work | Owner | Status / dependency |
|---|---|---|---|
| W4-01 | Preserve WFCF's original output, later correction and market-data limitations. Carry its genuine hand audit into the final audit file. | Devashish / human auditor | Historical; audit assembly is W7-02 |
| W4-02 | Check spinoff transaction facts and any required recurring-cost extraction against the saved registration submission. | Devashish / Shivani | Bounded saved-filing extraction and registration cross-check prepared; independent financial review remains W5-03 |
| W4-03 | Finish the independent seeker/provenance contribution without restoring old history. | Jason | Waiting for a clean replacement PR; W5-04 |
| W4-04 | Complete retained-history cleanup and obtain written roster clarification. | Devashish / Jason / instructor or GitHub as applicable | Shared items A-01 to A-03 below |

The historical Nasdaq-source deviation cannot be made into a timely LSEG result after the fact. Preserve its disclosure. New runs require LSEG or explicit unavailable price-dependent results. The verified WFCF commit timestamps are preserved; that does not certify financial accuracy or reconstruct a push receipt. See [the timestamp audit](week05/LIVE_COMMIT_TIMESTAMP_AUDIT.md).

## Week 5 — current priority

Detailed acceptance criteria: [Week 5 checklist](week05/ACCEPTANCE_CHECKLIST.md). Source findings: [Jeenay review response](week05/REVIEW_RESPONSE_2026-12-01.md).

| ID | Remaining work | Owner | Status / dependency |
|---|---|---|---|
| W5-01 | Supply suitable human-approved NVDA/AMAT persona, worksheet rules and fiscal periods before each new run. | Devashish | Client profile, persona scope and annual-period policy confirmed December 1 for both issuers; see records in `week05/human_input_drafts/`. Devashish reports LSEG/Capital IQ access and confirms LSEG in a browser on this Mac. Browser/Orca desktop controls are unavailable; documented private browser-export steps prepared. Actual export/validation, candidate peer set, four multiples/rationale, remaining decision rules and full configuration approval remain unresolved; drafts still refuse freezing |
| W5-02 | Resolve AMAT's valuation-period basis in new evidence while preserving separate annual 10-K core claims. State the EPS denominator and any limitation. | Devashish / code work / Shivani review | Code `c4545cb` passed 299 tests on both native CI platforms under CrewAI 1.15.45. Fresh company evidence and independent financial review remain pending; see valuation-basis audit |
| W5-03 | Review FDXF's actual transaction facts and recurring standalone costs. Add checked extraction if the frozen rules require it. | Devashish / code work / Shivani review | Bounded extraction implemented. Saved-SEC-only stubbed check: 19 facts, 36 registered entries, hook pass and seeded line-8 refusal. Native Windows/Linux CrewAI 1.15.45: 308 tests each at `0628c0c`. Independent source review and fresh run remain pending; annual recurring cost remains unknown. See `week05/FDXF_FILING_REVIEW_2026-12-01.md` |
| W5-04 | Recreate Jason's review in his own clean commit and replacement PR. Keep PR #12's pre-rewrite ancestry out of integration. | Jason | Waiting for his contribution |
| W5-05 | Produce complete replacement NVDA and AMAT partner runs and an FDXF spinoff regression through the fresh one command on CrewAI 1.15.45. | Jason | Waiting for W5-01 to W5-03 as applicable; retain each real outcome |
| W5-06 | Supply full relative file lists and writer/reader inventories; check nonempty worksheet claims, frozen human inputs, ownership/persona evidence, canonical verifier/Manager outcomes, filing-first reports and model-input boundaries. | Jason; Devashish reviews | Waiting for W5-05; use the file contract and acceptance auditor |
| W5-07 | Complete a real-model `screen` run and verify that the UI runs and displays a successful joined report. | Devashish / Jason; confirm runner | Pending; synthetic routing/UI tests are already done |
| W5-08 | Update the independent Windows/control review and review replacement financial evidence, filing spot-checks and planted-error refusal by line. | Shivani | Waiting for her review update and W5-05 evidence; PR #11 stays open |
| W5-09 | Repeat clean-clone, network-off NVDA/AMAT replay and the FDXF regression. Record commands, environment, exit codes, report byte/hash comparisons and unchanged source folders. | Jeenay | Waiting for the exact replacement evidence commit; his earlier negative audits are complete and credited |
| W5-10 | Rebuild the thirteen-row partner comparison: eleven core claims, the view and the deciding number. Source every marked difference. | Team; Devashish coordinates | Waiting for valid replacement evidence |
| W5-11 | Compare every kept run file with the hand-drawn diagram one to one. Make any required correction by hand. | Devashish | Waiting for final file lists; the supplied drawing itself is saved |
| W5-12 | Obtain the licensed Costco input for eight prior releases, compute the base rate and recompute one row by hand. | Devashish | Waiting for licensed input and the human check; private calculator exists |
| W5-13 | Review approved contributions, merge the accepted integration into `main`, run merged-state checks, update evidence and close only completed issues. | Devashish / team reviewers | Waiting for acceptance gates; PR #13 remains a draft |
| W5-14 | Check the actual Checkpoint 3 Brightspace receipt and timestamp against the saved extension. | Devashish | Waiting for receipt/submission history; submission was reported complete |

Use LSEG or explicit unavailable results throughout new runs. A model preflight response is not a completed desk run. The submitted Checkpoint 3 snapshot does not change when a branch changes.

## Week 6 — work carried forward

Week 6 was November 23–29, 2026. Its live window is closed. Check for an existing qualifying record before deciding it was missed; a new run cannot repair that window retroactively.

| ID | Remaining work | Owner | Status / dependency |
|---|---|---|---|
| W6-01 | Complete the ready check: a teammate who did not write the README, or another team, runs a fresh clone from the root README alone, on their own machine/key and a company they choose. Record the actual report and any help. | Jeenay has volunteered and states he did not write the README | Waiting for actual run evidence; updated code/root-README reference is `0628c0cb6681e7952c1ff593b200520c53e634e4`. If an earlier check already used the old `5d032c7` reference, retain that exact record and identify any retest separately. CI and saved replay do not establish it |
| W6-02 | Locate and review Jeenay's manual/decision-log and audit drafts. | Jeenay authored; Codex reviewed for Devashish | Done for availability/initial review: branch `jeenay/checkpoint4-docs` at `75b5eea`; Downloads attachments match. See the draft review. Human completion and integration remain pending |
| W6-03 | Check whether an existing Week 6 report meets the filing-week and 24-hour commit/push rules. Record the result honestly. | Devashish / team | Pending historical check; do not backdate or invent a report |

## Week 7 — Checkpoint 4 and live record

Detailed scope: [Checkpoint 4 backlog](week05/CHECKPOINT4_BACKLOG.md). The first draft is due December 3, 2026, 11:59 PM Eastern.

| ID | Remaining work | Owner | Status / dependency |
|---|---|---|---|
| W7-01 | Complete `manual.md`: absolute-return client, design/joins, live record, audit counts, client comparison with hit rate/base rate, decision log/join comparison and member-written roles. Claim only supported results. | Jeenay drafted; team supplies remaining decisions | Draft exists on `jeenay/checkpoint4-docs`; revisions and human approval pending. Not merged |
| W7-02 | Complete `audits.md` with the actual ready-check line first and two genuine WFCF/SUNE hand-audit tables. Put error and missing counts at each table's top and cite filing evidence. | Jeenay prefilled; human auditors complete marks | Draft exists; proposed counts are not accepted. Finish all-number rows, debt/structural decisions, human marks and W6-01. Not merged |
| W7-03 | Write each member's role/contribution paragraph in their own words and preserve genuine authorship. | Each member individually | Pending; another member or agent must not supply an attestation for them |
| W7-04 | Finish the client paragraph and evidence-based decision log, including what failed, how it was found, and what not to delegate again. | Team | Six seeded incidents located in Jeenay's draft. Proposed client/commitment wording is prepared; human decisions remain pending. Purge status is known: not submitted |
| W7-05 | Capture a qualifying Week 7 filing and complete, commit and push its report within 24 hours. Preserve acceptance and publication evidence. | Devashish / Jason; confirm runner | Time-sensitive: November 30–December 6; do not wait past the window for reviews |
| W7-06 | Verify the exact first-draft repository state and prepare the immutable Checkpoint 4 permalink/package. Submit the team upload. | Devashish | Waiting for required first-draft parts; Devashish handles Brightspace |

The joined command is now in the root README. That does not establish the ready check. Three qualifying live weeks establish eligibility for the Top gate, not a guaranteed ranking. A ready check alone does not establish Standard if required project parts are missing.

## Week 8 — presentation and final submission

| ID | Remaining work | Owner | Status / dependency |
|---|---|---|---|
| W8-01 | Confirm the assigned presentation session/order in Brightspace and prepare the eleven-minute presentation with the live UI run and member questions. | All members | Deferred; sessions are December 8 and 10 |
| W8-02 | Rehearse an eligible unfamiliar ticker, filing/source checks and the permitted failure/retry behavior. Each member must explain the desk. | All members | Deferred; needs an accepted working desk |
| W8-03 | Verify all five project parts, their permanent links and the assigned presentation session in the final project upload. | Team; Devashish submits | Deferred; due December 11, 2026, 11:59 PM Eastern |
| W8-04 | Submit the individual peer evaluation with personal comments under the published rules. | Each member alone | Deferred; due December 10, 2026, 11:59 PM Eastern. Do not share or coordinate scores here |

## Shared administrative work and unmapped items

| ID | Remaining work | Owner | Status / dependency |
|---|---|---|---|
| A-01 | Obtain written confirmation of the four-person team and applicable peer-evaluation/presentation arrangements. | Devashish / instructor | Waiting; roster and Devashish's account support the assignment, but the direct written clarification is missing |
| A-02 | Replace/remove the old fork branch after preserving Jason's work, without restoring removed history. | Jason | Waiting for clean contribution handling |
| A-03 | Follow up with GitHub Support on retained PR refs/cached old licensed content and verify the actual outcome. | Repository owner / GitHub | Waiting; draft exists, not submitted. The old quotation remains reachable; eligibility/outcome is GitHub's decision |
| U-10 | Identify the original scope of the user's previously deferred “Step 10.” | Devashish / original task record | Unscoped; do not assign it to a course week or mark it complete by guessing |

## Completed work retained for reference

- **Done:** 286 control tests passed on Windows and Linux with CrewAI 1.15.45, with clean dependency checks and passing numeric hooks at code commit `9eebe61`. [CI evidence](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46603342984). This Mac remains at 1.9.3; it also passed 286 tests.
- **Done:** AMAT valuation-basis controls at `c4545cb` passed 299 tests on each native CrewAI 1.15.45 platform, clean dependency checks and saved numeric hooks. [CI evidence](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46667920897).
- **Done:** final FDXF extraction/control code at `0628c0c` passed 308 tests on each native CrewAI 1.15.45 platform, clean dependency checks and saved numeric hooks. [CI evidence](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46684852881). Local full suite before the final covenant-preservation follow-up: 308 passed under 1.9.3; follow-up targeted suite: 18 passed. No accepted replacement company run is claimed.
- **Done:** one-folder fresh execution, actual part timing, preserved frozen replay inputs, structured worksheet hashes, Manager/verifier refusals, file inventory and explicit fresh human input selection. Company-run acceptance remains separate.
- **Done:** synthetic screen/UI controls and the spinoff registration/private base-rate calculation paths. Real runs, checked transaction facts and licensed inputs remain separate.
- **Done:** human-drawn diagram saved and embedded. Comparison against final actual files is W5-11.
- **Done:** contradictory proposal proof claims removed, client wording corrected, Claude review work credited and both rewritten live-commit timestamp pairs verified. [Review response](week05/REVIEW_RESPONSE_2026-12-01.md).
- **Done for initial review:** Jeenay's two Checkpoint 4 drafts located and byte-matched to his branch. Root placement and clean ancestry checked. [Draft review](week05/CHECKPOINT4_DOCS_REVIEW_2026-12-01.md). No human financial marks or merge completed.
- **Reported submitted:** Checkpoint 3. Receipt verification is W5-14; no automated resubmission was performed.

This is an AI-assisted coordination record. It does not replace human roles, financial hand audits, a ready check, or evidence of a submission. Update it in future work sessions; no background monitoring or reminders are implied.
