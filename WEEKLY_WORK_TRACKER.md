# Weekly work tracker

Updated: December 4, 2026. This is the main index of known remaining work. It is not a completion certificate or grade prediction.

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
| W4-04 | Track retained-history cleanup and approved team membership separately. | Devashish / Jason / GitHub as applicable | Team membership is complete under A-01. Repository-history items A-02 and A-03 remain open |

The historical Nasdaq-source deviation cannot be made into a timely LSEG result after the fact. Preserve its disclosure. New runs require LSEG or explicit unavailable price-dependent results. The verified WFCF commit timestamps are preserved; that does not certify financial accuracy or reconstruct a push receipt. See [the timestamp audit](week05/LIVE_COMMIT_TIMESTAMP_AUDIT.md).

## Week 5 — complete for the agreed scope

All W5 acceptance tasks are complete. [Final merged-state evidence](week05/evidence/week5_closeout_20261204/README.md). Later weeks and repository hygiene remain separate.

Detailed acceptance criteria: [Week 5 checklist](week05/ACCEPTANCE_CHECKLIST.md). Source findings: [Jeenay review response](week05/REVIEW_RESPONSE_2026-12-01.md).

| ID | Remaining work | Owner | Status / dependency |
|---|---|---|---|
| W5-01 | Supply suitable human-approved NVDA/AMAT persona, worksheet rules and fiscal periods before each new run. | Devashish | Done for NVDA/AMAT issuer approvals and freezes. Both fresh local packets retain the approved inputs. All 13 original input and approval hashes match. Both daily exports are validated through the approved December 1 cutoff. See [approved inputs](week05/approved_inputs/README.md). The November 30 peer-market basis and disclosed market-field limits remain unchanged. Local execution used CrewAI 1.9.3; Windows/Linux checks retain 1.15.45 |
| W5-02 | Resolve AMAT's valuation-period basis in new evidence while preserving separate annual 10-K core claims. State the EPS denominator and any limitation. | Devashish / code work / Shivani review | Fresh AMAT evidence is complete locally on CrewAI 1.9.3. Annual 10-K core claims and the newer full-year release denominator remain separate; the saved hook and offline replay pass. Shivani reviewed the separate valuation bases at 95e7f9a and the coordinator spot-checks pass. Integrated through PR #16 at 407b045. Historical code `c4545cb` passed 299 tests on both native CI platforms under 1.15.45; the current native CI result is separately recorded in W5-13 |
| W5-03 | Review FDXF's actual transaction facts and recurring standalone costs. Add checked extraction if the frozen rules require it. | Devashish / code work / Shivani review | Fresh FDXF local regression is complete on CrewAI 1.9.3: 36 checked numeric claims, complete ownership audit, clean hook and identical offline replay. Required annual recurring standalone cost remains unknown; normalized spinoff values stay uncomputed. No FDXF daily series was supplied. Shivani's source review is returned and audited; unknown recurring costs remain unknown. Historical native 1.15.45 evidence at `0628c0c` remains separate |
| W5-04 | Preserve Jason's historical review on clean history and complete the current seeker/filing-provenance review. | Devashish / OpenAI Codex, reassigned by user | Done and merged through PR #16 after user reported Jason's laptop problem. All 100 run-file hashes and 174 first-line accessions checked; 120 packet files unchanged. Historical review blob preserved and old PR #12 ancestry excluded. New work is explicitly AI-assisted coordinator review. Published and merged at 407b045; old PR #12 closed without merge. [Scope](week05/evidence/local_completion_20261202/COORDINATOR_REVIEW_TAKEOVER_20261204.json) |
| W5-05 | Produce complete replacement NVDA and AMAT partner runs and an FDXF spinoff regression through the fresh one command, with each runtime recorded separately. | Jason / Devashish local execution | Done for all three local joined workflows on CrewAI 1.9.3 / Python 3.12.10 / Darwin x86_64. NVDA and AMAT use the approved December 1 price cutoff, with 31 sessions each. FDXF explicitly retains unavailable price-dependent results. Preferred runs used process-only `gpt-oss:120b`; global configuration was unchanged. Earlier passing NVDA evidence and all failed attempts are retained. See [final validation](week05/evidence/FRESH_LOCAL_VALIDATION_20261202.json) and [local review folder](week05/review_packets/20261203). A new platform matrix was waived. Jeenay later supplied Linux aarch64 / Python 3.12.16 / CrewAI 1.15.45 offline replay and 332-test evidence at 95e7f9a; the review is coordinator-audited. Later native CI passes 332 tests on both Windows/Linux at 166cc095; no live model equivalence is inferred |
| W5-06 | Supply full relative file lists and writer/reader inventories; check nonempty worksheet claims, frozen human inputs, ownership/persona evidence, canonical verifier/Manager outcomes, filing-first reports and model-input boundaries. | Jason; Devashish reviews | Done for local automated inventories and checks for all three preferred packets. Checked worksheet claims: NVDA 11, AMAT 11, FDXF 36. Ownership, bounded persona, canonical Manager/verifier, frozen inputs and file contracts pass. Every guarded offline replay is byte-identical. Changed report copies and one-unit arithmetic seeds are refused; source folders remain unchanged. Shivani's disclosed AI-assisted review under her direction is returned and audited; Jeenay's own replay at 95e7f9a is returned and coordinator-audited; it remains distinct from financial accuracy review |
| W5-07 | Complete a real-model `screen` run and verify that the UI runs and displays a successful joined report. | Devashish / Jason; confirm runner | Done locally: actual Streamlit AppTest starts the real screen subprocess, selects FDXF from the explicit November 19 saved screen, fetches current SEC evidence, uses the real model and displays the successful final report across refresh. The screen date is historical, not a current census. Refused attempts remain retained |
| W5-08 | Review replacement financial evidence, filing spot-checks and planted-error refusals by line. | Shivani | Done for returned review at 26a0653 and bounded coordinator audit of 95e7f9a packets. Her first Windows CRLF checkout failure is preserved; exact-blob retest passes. Missing review-packet .gitattributes rule is fixed, locally tested and published at a93e50c with approval; both reviewers notified. [Audit](week05/evidence/local_completion_20261202/SHIVANI_REVIEW_COORDINATOR_AUDIT_20261203.md). PR #11 is merged through PR #16 |
| W5-09 | Repeat clean-clone, network-off NVDA/AMAT replay and the FDXF regression. Record commands, environment, exit codes, report byte/hash comparisons and unchanged source folders. | Jeenay | Done: authored review at 06e70e8, tested evidence 95e7f9a. Reported Linux aarch64 / Python 3.12.16 / CrewAI 1.15.45; 332 tests pass; all three replays exit 0 with identical reports. Attachment matches GitHub; coordinator checks all 100 packet hashes, report hashes/sizes and committed file counts. Failures and Claude assistance preserved. [Audit](week05/evidence/local_completion_20261202/JEENAY_REPLAY_COORDINATOR_AUDIT_20261204.md). Week 6 fresh ready check remains separate |
| W5-10 | Rebuild the thirteen-row partner comparison: eleven core claims, the view and the deciding number. Source every marked difference. | Team; Devashish coordinates | Done for both AI-assisted thirteen-row comparisons. All 13 saved-output rows match in each issuer. Source hashes and measurement limits are recorded. Human financial review remains separate |
| W5-11 | Compare every kept run file with the diagram and add the missing screen-file connections. | Devashish supplied original; Codex added authorized improvements | Done: all 100 file entries checked. Devashish explicitly authorized AI improvements and reported the professor permitted them after the human draft. screen.json reaches the hook; screen.md branches to hook and final report. [Updated full-resolution PDF](week05/evidence/checkpoint3_desk_diagram_ai_update_20261204.pdf). Original retained unchanged; AI additions identified |
| W5-12 | Complete Costco's eight-release base rate and human check on the selected source basis. | Devashish | Done for Devashish-approved LSEG scope: median 2.3277%; row arithmetic, median, all eight events and source choice confirmed. Devashish reports instructor approval of LSEG during the lecture; the source exception is accepted and closed on that reported classroom permission. LSEG attribution and remaining price-basis limits stay explicit. The provider price-level factor remains unexplained; seven overlapping event returns match to four decimals. [Approval](week05/evidence/costco_base_rate_20261203/SELECTION_AND_LSEG_APPROVAL_20261203.json) |
| W5-13 | Integrate accepted work, verify the actual merged state and close completed records. | Devashish / coordinator | Done. [PR #16](https://github.com/devashishbatra44-design/Equity-Research-Analyst/pull/16) merged at 407b045. Actual merged-state Intel macOS / Python 3.12.10 / CrewAI 1.9.3: 332 passed in 95.14 seconds; dependencies clean; all three guarded replays byte-identical. Reviewed-head Linux / Python 3.12.16 / CrewAI 1.15.45: 332 passed in 61.87 seconds. Windows / Python 3.12.10 / CrewAI 1.15.45: 332 passed in 66.18 seconds. Week 5 issues closed; superseded PR #12 closed without merge. [Evidence](week05/evidence/week5_closeout_20261204/README.md) |
| W5-14 | Check the actual Checkpoint 3 Brightspace receipt and timestamp against the saved extension. | Devashish | Done: user screenshot verifies submission 24038859 with CHECKPOINT3_PROPOSAL.md attached, November 30, 2026 at 3:33 AM as displayed. Time zone is not shown. It is on the extended due date; Devashish confirms on-time submission. See CHECKPOINT3_RECEIPT_VERIFICATION_20261203.json |

Use LSEG or explicit unavailable results throughout new runs. A model preflight response is not a completed desk run. The submitted Checkpoint 3 snapshot does not change when a branch changes.

## Week 6 — work carried forward

Week 6 was November 23–29, 2026. Its live window is closed. Check for an existing qualifying record before deciding it was missed; a new run cannot repair that window retroactively.

| ID | Remaining work | Owner | Status / dependency |
|---|---|---|---|
| W6-01 | Complete the ready check: a teammate who did not write the README, or another team, runs a fresh clone from the root README alone, on their own machine/key and a company they choose. Record the actual report and any help. | Jeenay has volunteered and states he did not write the README | Devashish requested Jeenay on December 3; [GitHub request](https://github.com/devashishbatra44-design/Equity-Research-Analyst/issues/5#issuecomment-7391236889). Eligibility/availability confirmation and actual run evidence are pending. Devashish approved publication. Latest tested technical snapshot `8c9d4ab6b9ab4d8df0c3b205d0430bc62df11293` is published on `review/local-completion-20261202`; [exact source handoff](https://github.com/devashishbatra44-design/Equity-Research-Analyst/issues/5#issuecomment-7391444078) sent to Jeenay. His reply and actual run evidence remain pending. Earlier ready-check references and actual results, if any, must remain separate. CI and saved replay do not establish this check |
| W6-02 | Locate and review Jeenay's manual/decision-log and audit drafts. | Jeenay authored; Codex reviewed for Devashish | Done for availability/initial review: branch `jeenay/checkpoint4-docs` at `75b5eea`; Downloads attachments match. See the draft review. Human completion and integration remain pending |
| W6-03 | Check whether an existing Week 6 report meets the filing-week and 24-hour commit/push rules. Record the result honestly. | Devashish / team | Pending historical check; do not backdate or invent a report |

## Week 7 — Checkpoint 4 and live record

Detailed scope: [Checkpoint 4 backlog](week05/CHECKPOINT4_BACKLOG.md). The first draft is due December 3, 2026, 11:59 PM Eastern.

| ID | Remaining work | Owner | Status / dependency |
|---|---|---|---|
| W7-01 | Complete `manual.md`: absolute-return client, design/joins, live record, audit counts, client comparison with hit rate/base rate, decision log/join comparison and member-written roles. Claim only supported results. | Jeenay drafted; team supplies remaining decisions | Root manual.md incorporates local evidence and the completed defined historical audits: WFCF 0 errors/2 Missing; SUNE 1 Unsupported narrative error/3 numerical Missing, with 2 structural findings separate. Jeenay original is preserved. Member role text, independent ready check and other explicitly uncertified records remain pending. SUNE's volume discrepancy stays open separately |
| W7-02 | Complete `audits.md` with the actual ready-check line first and two genuine WFCF/SUNE hand-audit tables. Put error and missing counts at each table's top and cite filing evidence. | Jeenay prefilled; Devashish completed guided human decisions | Both defined historical report audits are complete from Devashish's recorded confirmations. Schedules cover 41 WFCF and 25 SUNE non-citation tokens with financial values and labels classified. C7 basis, E17 mark/replacement and scoped S3 closing-price corroboration are approved. The independent ready check remains pending; historical liquidity and the full SUNE worksheet are not certified |
| W7-03 | Write each member's role/contribution paragraph in their own words and preserve genuine authorship. | Each member individually | Shivani's genuine paragraph is located and copied verbatim with provenance. Devashish, Jason and Jeenay text remains pending; another member or agent must not supply their attestations |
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
| A-01 | Record approved four-person Team 1 membership. | Devashish / official Brightspace roster | Done. Official roster accepted with Devashish's confirmation that Professor Zhang posted the teams after approval. No separate email is required. Published presentation/peer-evaluation rules apply unless changed by the instructor. [Acceptance](week05/evidence/local_completion_20261202/FOUR_PERSON_TEAM_ACCEPTANCE_20261204.json) |
| A-02 | Replace/remove the old fork branch after preserving Jason's work, without restoring removed history. | Jason | Waiting for clean contribution handling |
| A-03 | Follow up with GitHub Support on retained PR refs/cached old licensed content and verify the actual outcome. | Repository owner / GitHub | Open. Historical records say a draft was prepared, but the recorded Downloads draft path was not found on December 4. No submission or server-side cleanup is confirmed. Eligibility and outcome are GitHub's decision |
| U-10 | Preserve the unidentified earlier “Step 10” as an unscoped coordination note. | Original task record if located | Not an established Week 5 requirement or blocker. No unknown task is marked completed. Distinct from the genuine Week 6 / Session 10 README-only ready check |

## Completed work retained for reference

- **Done:** 286 control tests passed on Windows and Linux with CrewAI 1.15.45, with clean dependency checks and passing numeric hooks at code commit `9eebe61`. [CI evidence](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46603342984). This Mac remains at 1.9.3; it also passed 286 tests.
- **Done:** AMAT valuation-basis controls at `c4545cb` passed 299 tests on each native CrewAI 1.15.45 platform, clean dependency checks and saved numeric hooks. [CI evidence](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46667920897).
- **Done:** final FDXF extraction/control code at `0628c0c` passed 308 tests on each native CrewAI 1.15.45 platform, clean dependency checks and saved numeric hooks. [CI evidence](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46684852881). Local full suite before the final covenant-preservation follow-up: 308 passed under 1.9.3; follow-up targeted suite: 18 passed. No accepted replacement company run is claimed.
- **Done:** one-folder fresh execution, actual part timing, preserved frozen replay inputs, structured worksheet hashes, Manager/verifier refusals, file inventory and explicit fresh human input selection. Company-run acceptance remains separate.
- **Done:** synthetic screen/UI controls and the spinoff registration/private base-rate calculation paths. Real runs, checked transaction facts and licensed inputs remain separate.
- **Done:** human-drawn diagram saved and embedded. Comparison against final actual files is W5-11.
- **Done:** contradictory proposal proof claims removed, client wording corrected, Claude review work credited and both rewritten live-commit timestamp pairs verified. [Review response](week05/REVIEW_RESPONSE_2026-12-01.md).
- **Done for initial review:** Jeenay's two Checkpoint 4 drafts located and byte-matched to his branch. Root placement and clean ancestry checked. [Draft review](week05/CHECKPOINT4_DOCS_REVIEW_2026-12-01.md). No human financial marks or merge completed.
- **Done for technical source preparation:** six-company annual SEC input schedule for the NVDA/AMAT comparison, including AMD's annual amendment. The offline schedule rebuild is byte-identical; modified-source, wrong-period and after-cutoff seeds refuse completion. [Evidence and limits](week05/evidence/peer_annual_20261130/REVIEW.md). This does not approve the peer set, calculation scope, four valuation multiples or complete issuer inputs. No private market-value ratios or fresh company runs were produced.
- **Done for the later approval and freeze:** Devashish approved peers/basis and then the four exact numerical values, rationale and common rules. Separate NVDA/AMAT configs and amended personas are frozen with hashes. The private comparison is calculated and checked; both saved-filing valuation preflights pass quiet clean hooks, one-unit seeded refusals and overwrite protection. The 39 targeted tests pass under CrewAI 1.9.3. [Approved input evidence](week05/approved_inputs/README.md). Both daily exports are ready through December 1. All three local 1.9.3 workflows and their automated checks are now complete; the earlier waiver is preserved; later actual native Windows/Linux CI passed 332 tests on each platform at 166cc095. No local result may be relabeled.
- **Done:** December 2 runtime policy approved: local Intel macOS 1.9.3; Windows/Linux checks retain 1.15.45. Matching platform pins are in both dependency files. Full local suite: 308 passed in 90.89 seconds; dependency check and saved numeric hook passed. [Historical policy validation](week05/evidence/runtime_policy_20261202.json). The later current-source suite passed 332 tests in 83.99 seconds. Fresh local workflow evidence is recorded separately in [final validation](week05/evidence/FRESH_LOCAL_VALIDATION_20261202.json).
- **Reported submitted:** Checkpoint 3. Receipt verification is W5-14; no automated resubmission was performed.

This is an AI-assisted coordination record. It does not replace human roles, financial hand audits, a ready check, or evidence of a submission. Update it in future work sessions; no background monitoring or reminders are implied.
