# Week 5 acceptance checklist

Updated: December 4, 2026. The agreed Week 5 scope is complete. See [final Week 5 evidence](evidence/week5_closeout_20261204/README.md). Later course requirements and repository hygiene remain separate. Historical test counts below retain their original source commits.

The [weekly work tracker](../WEEKLY_WORK_TRACKER.md) is the main cross-week index. This file retains the detailed Week 5 acceptance criteria.

Checkpoint 3 submission is verified from Devashish's December 3 Brightspace screenshot: submission 24038859, CHECKPOINT3_PROPOSAL.md, November 30 at 3:33 AM as displayed. The time zone is not shown. Devashish confirms on-time submission. The submitted file and immutable commit do not update when this branch changes. [Receipt verification](evidence/local_completion_20261202/CHECKPOINT3_RECEIPT_VERIFICATION_20261203.json).

## Work we can complete independently

- [x] Correct the replay coordinator and preserve frozen run inputs; code commit `daf477a`.
- [x] Correct the Windows CRLF report-writer defect and protect saved snapshots from Git newline conversion; simulated Windows tests pass. The December 1 record retains its original pending status. Native Windows evidence and exact-byte replay checks are now recorded in the final evidence.
- [x] Test the final controls: 286 passed on Windows and Linux under CrewAI 1.15.45; dependency checks and numeric hook pass. Local macOS result: 286 passed in 85.31 seconds under 1.9.3, with external network access blocked and internal IPC allowed. [CI evidence at `9eebe61`](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46603342984).
- [x] Run the fresh team directly in the coordinator's one folder; retain actual team timing and command-start timestamp. Refuse overwrite and retain named failure evidence.
- [x] Add `worksheet.json` to new saved-output hashes; reject changes during replay. Do not manufacture missing hashes for historical runs.
- [x] Add a read-only acceptance inventory with each file's writer and reader; reject missing files, duplicate outputs, unmapped extras, empty worksheets and failed Manager/verifier evidence.
- [x] Add Windows/Linux CI pinned to CrewAI 1.15.45, including dependency checks, offline Python tests and the numeric hook. A workflow definition is not a passing CI result.
- [x] Allow explicit human persona/configuration files on fresh runs; copy and freeze them before the team. Reject replacement of saved evidence.
- [x] Implement the private eight-release WRDS/CRSP base-rate calculator. Devashish approved the separate LSEG eight-event calculation, event selection and source choice, and confirmed its shown row arithmetic/median. The WRDS-only calculator stays unchanged. The course source difference is disclosed.
- [x] Save and validate the spinoff registration submission once per fresh run. Preserve exact cash-flow amounts in arithmetic instead of rounding inputs before computation. Unverified transaction facts remain explicit unknowns; normalized spinoff values are not computed from unchecked standalone costs.
- [x] Withdraw unsupported historical replay-success claims.
- [x] Remove the remaining contradictory alternate-verifier success claims from the proposal; use canonical counts and refused acceptance. Correct the client and credit Claude's independent review work. See `REVIEW_RESPONSE_2026-12-01.md`.
- [x] Verify original versus rewritten live-commit author/committer timestamps. Both are preserved; see `LIVE_COMMIT_TIMESTAMP_AUDIT.md`.
- [x] Implement explicit selected P/E and separate 10-K comparison, with conservative full-year GAAP release extraction and corrected source displays. Native Windows/Linux CrewAI 1.15.45: 299 tests passed at `c4545cb`. Fresh replacement financial review is now received and audited below; see `VALUATION_BASIS_FIX_2026-12-01.md`.
- [x] Add bounded spinoff filing extraction without adding a run-folder file. Saved FDXF source check: 19 facts, 36 registered entries, hook pass and seeded line-8 refusal. Keep reported separation costs separate from recurring-cost normalization. Final code `0628c0c`: 308 tests passed on Windows and Linux under CrewAI 1.15.45, clean dependencies and numeric hooks. [CI evidence](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46684852881). Replacement fresh runs and bounded independent review are now complete below; see `FDXF_FILING_REVIEW_2026-12-01.md`.
- [x] Freeze separate NVDA/AMAT inputs after Devashish approved the client, persona scope, annual-period policy, peers/basis, four values, rationale and common rules. See [approved inputs](approved_inputs/README.md). The earlier drafts remain historical records.
- [x] Record Shivani's updated review and Jeenay's completed negative audit accurately.
- [x] Align the requirements-file and project CrewAI pins at 1.15.45. The local environment is still 1.9.3.
- [x] Record Devashish's December 2 runtime decision: use 1.9.3 locally on Intel macOS and retain 1.15.45 for Windows/Linux checks. Both dependency files now use matching platform conditions. This supersedes the universal pin above without changing historical test evidence.
- [x] Name canonical `verified_report.md`, `verifier_output.json` and final `report.md` consistently in the current join instructions.
- [x] Record the earlier preparation of a GitHub Support request draft. The named Downloads file was not found on December 4; a current copy would need to be located or recreated before submission. Eligibility, submission and server-side cleanup remain unresolved.
- [x] Implement and test the CLI `screen` route. Selection preserves the saved rank order and records the top ticker and input hash. The later actual real-model screen/UI acceptance is complete in the December 2 validation record.
- [x] Verify with Streamlit AppTest that the page invokes the joined command in all three modes, displays its final report, and clears a stale success on failure. The later actual real-model acceptance is complete. See `SCREEN_AND_UI_AUDIT.md`.
- [x] Check the proposed merge against rewritten `main`: no merge-tree conflicts. [PR #13](https://github.com/devashishbatra44-design/Equity-Research-Analyst/pull/13) was the earlier draft. Its ancestry is now included in merged PR #16; this earlier conflict check alone was not final acceptance.

- [x] Validate the December 2 runtime policy locally: 308 offline tests passed in 90.89 seconds on CrewAI 1.9.3 / Python 3.12.10 / Darwin x86_64; dependency check and saved numeric hook passed. [Environment and sandbox details](evidence/runtime_policy_20261202.json). This does not establish fresh company acceptance.

## Fresh-run acceptance

Record the exact commit, OS, Python and installed CrewAI version with every result. Do not copy the local test count as someone else's result.

Local execution on CrewAI 1.9.3 is authorized. Apply every filing, ownership, persona, numeric, replay and source-review control below to those runs. Record the code commit and any uncommitted source changes. Keep the 1.15.45 evidence row separate; a successful local run does not fill that row.

| Evidence | NVDA: partner choice | AMAT: partner choice | FDXF: spin regression |
|---|---|---|---|
| Fresh local one-command run on Intel macOS / CrewAI 1.9.3 | Done locally | Done locally | Done locally |
| Fresh one-command run on CrewAI 1.15.45 | Waived by user; untested | Waived by user; untested | Waived by user; untested |
| Run-local approved persona and frozen configuration saved before execution | Done | Done | Original FDXF inputs retained |
| Full worksheet with nonzero checked numeric claims | 11 claims | 11 claims | 36 claims |
| Ownership audit and one valid bounded persona output | Done | Done | Done |
| Canonical verifier record and report have no failing marks | Done | Done | Done |
| LSEG input, or explicit unavailable price-dependent results | 31 sessions; Dec 1 cutoff | 31 sessions; Dec 1 cutoff | Unavailable; no daily series supplied |
| Filing-first final report and saved hook checks | Done locally | Done locally | Done locally |
| Complete run file list; writer and reader mapped to file contract | Done | Done | Done |
| Network-off replay has an identical final report | Done locally | Done locally | Done locally |
| Changed final-report copy refused by line; original unchanged | Done | Done | Done |

The [final local validation](evidence/FRESH_LOCAL_VALIDATION_20261202.json) and [review folder](review_packets/20261203) retain the evidence. The final source passed 332 offline tests in 83.99 seconds on CrewAI 1.9.3 / Python 3.12.10 / Darwin x86_64. Each one-unit worksheet arithmetic seed was refused. The preferred NVDA run is `desk_NVDA_20261202_170721`; the earlier passing packet remains preserved. The successful joined runs used process-only `gpt-oss:120b`; the global model setting was unchanged. The exact tested technical snapshot is now published at 8c9d4ab6b9ab4d8df0c3b205d0430bc62df11293 on review/local-completion-20261202 with Devashish's approval. Later December 3 corrections remain separate. Devashish waived new current-source native 1.15.45 validation. That waiver remains recorded. Later replacement-packet financial/control review and Linux offline replay are now received and coordinator-audited, as listed below. Actual final Windows/Linux CI results are recorded separately in the final evidence.

Use `ONE_DESK_FILE_CONTRACT.md` for required files. Compare the full relative file lists, including nested evidence files. Explain every extra file. Do not assume matching top-level file counts prove the contract.

- [x] Receive and audit Shivani's review of the bounded spinoff extraction and registration cross-check in `FDXF_FILING_REVIEW_2026-12-01.md`. The local check does not certify a fresh run or human financial acceptance. Required recurring annual standalone costs remain unknown and normalized spin values remain uncomputed.

The historical NVDA/AMAT runs have incomplete worksheets. NVDA, FDXF and SUNE also have failing canonical verifier evidence. A stronger refusal is a control fix; it does not turn those old records into valid completed runs. Preserve their provenance. See `REPLAY_REMEDIATION_2026-11-30.md`.

## Independent reviews and integration

December 3 handoff: exact replacement packets are now published at `95e7f9a453c04736879d779b7bcf6be620535fc9` on `review/week5-evidence-20261203`. Devashish approved this publication. Both reviewer requests were sent; both independent results are now received and coordinator-audited. Each retains its actual evidence commit and environment. [Publication/message receipt](evidence/local_completion_20261202/WEEK5_PUBLICATION_AND_HANDOFF_RECEIPT_20261203.json).

Jeenay confirmed the earlier control fixes on macOS/CrewAI 1.15.45. Shivani reviewed through `a114706` on Windows/CrewAI 1.15.45 and found the CRLF defect now corrected locally. These reviews count as contributions. They do not substitute for valid replacement company runs.

- [x] Devashish waived new native Windows validation for the current patch. The waiver is preserved historically. Later automatic native Windows/Linux CI completed with 332 tests passing on each platform at 166cc095. Shivani's later replacement-packet financial/control review is returned and coordinator-audited; the packaging fix is published at a93e50c.
- [x] Obtain passing Windows/Linux CrewAI 1.15.45 CI results for code commit `9eebe61`: 286 tests on each system, clean dependency checks and passing numeric hook. This does not replace Shivani's independent review.

- [x] Complete the current provenance review through Devashish/Codex after the user reassigned the task because of Jason's laptop problem. Preserve Jason's historical review byte-identically on clean history. No new Jason attestation is claimed. The five-file contribution is published and merged through PR #16. [Takeover and scope](evidence/local_completion_20261202/COORDINATOR_REVIEW_TAKEOVER_20261204.json).
- [x] Shivani returned replacement-packet financial/control evidence at 26a0653, with source hashes, filing checks and seeded refusals. The bounded coordinator audit passes; her disclosed assistance and original failed checkout are preserved. PR #11 is now merged through the final integration.
- [x] Publish the approved one-line .gitattributes fix at a93e50cb04e82184553513d21ed845f840df0454 and notify Shivani/Jeenay. Local Git conversion test: 100 packet hash mismatches before, zero after. No evidence-file bytes or runtime logic changed. [Publication receipt](evidence/local_completion_20261202/REVIEW_PACKET_NEWLINE_PUBLICATION_RECEIPT_20261204.json).
- [x] Receive and audit Jeenay's independent NVDA/AMAT/FDXF offline replay at 95e7f9a, returned in authored commit 06e70e8. Reported Linux aarch64 / Python 3.12.16 / CrewAI 1.15.45: 332 tests pass and all three reports are byte-identical. All 100 packet hashes and stated committed file counts match coordinator checks. Preserve failures and assistance. [Audit](evidence/local_completion_20261202/JEENAY_REPLAY_COORDINATOR_AUDIT_20261204.md).
- [x] Rebuild both thirteen-row partner measurements from preferred NVDA/AMAT evidence. Each has eleven core claims, the view and the deciding number. All 13 saved-output rows match in each comparison. Source hashes and limits are in the December 2 measurement records.
- [x] Locate and preserve Devashish's completed hand drawing. His December 3 message reconfirms it was already supplied. The AI-assisted mapping covers all 100 file entries.
- [x] Add and verify the screen.json and screen.md file connections in the updated diagram. Devashish explicitly authorized AI improvements and reported the professor permitted them after the human first draft. The original is preserved in a full-resolution PDF with separate vector annotations. [Completion and permission provenance](evidence/local_completion_20261202/DIAGRAM_AI_UPDATE_COMPLETION_20261203.json).
- [x] Confirm and fix the local Python floor from `>=3.10,<3.14` to `>=3.11,<3.14`; recommend Python 3.12 for setup. Metadata boundary checks pass. Runtime logic and CrewAI pins are unchanged.
- [x] Publish the approved two-file Python requirement/setup correction at 721a6d8 and request Jeenay's review-only PR. Exact branch tip and sent message are verified. [Publication receipt](evidence/local_completion_20261202/PYTHON_FLOOR_PUBLICATION_RECEIPT_20261204.json).
- [x] Assemble all available accepted work, including the user-reassigned coordinator provenance review, latest Jeenay note, filename-key diagram, reported LSEG classroom approval and accepted official roster. Check 225 local links and unchanged runtime/test source. No new Jason attestation is claimed.
- [x] Review the approved contributions and merge PR #16 into `main` at `407b04589f599be2564c7cea44a1441cee7282f0`.
- [x] Run final merged-state checks: 332 tests passed on Intel macOS / Python 3.12.10 / CrewAI 1.9.3; dependency check and all three guarded identical replays pass. Record final native CI results separately.
- [x] Verify GitHub state and close completed Week 5 Issues #5, #6 and #7. Close superseded PR #12 without merging. Keep later PR #14 and distinct Week 4 records open.

## Other unresolved records — outside the completed Week 5 scope

The shared administrative and repository-hygiene items below are separate from the Lab 08/09 implementation and review gates. No separate written team-approval email requirement or course task called the unidentified “Step 10” was established by the checked course rules. Historical source/timing findings remain disclosures; they are not erased by later approvals.

- [x] Receive and audit Shivani's independent financial review of AMAT's valuation-period basis at 95e7f9a; both P/E bases and owner-cash-flow arithmetic are preserved. The fresh local packet now preserves annual 10-K core claims and selects a supported newer full-year release denominator separately. Automated checks pass. Do not treat the old division as an arithmetic failure or label either multiple TTM without reconciliation.
- [x] Accept the official four-person Brightspace Team 1 roster as team approval, with Devashish confirming Professor Zhang posted the teams after approval. No separate email is required. No special presentation or peer-evaluation rules are inferred. [Acceptance](evidence/local_completion_20261202/FOUR_PERSON_TEAM_ACCEPTANCE_20261204.json).
- [x] Verify the Checkpoint 3 Brightspace receipt against the November 30 extension. The user screenshot records the attached proposal submission on that date; no unshown time zone or precise extension deadline is inferred.
- [ ] Git history: coordinate removal/replacement of the old fork branch, then request GitHub's eligibility review for retained PR refs/cache cleanup. Preparing a draft does not complete cleanup.
- [x] Record Devashish's explicit eight-event selection and LSEG source choice. The calculation is complete for his approved scope. Keep raw licensed inputs outside Git.
- [x] Record Devashish's report that the instructor approved LSEG in class. Accept and close the source exception on that classroom permission, with LSEG attribution retained. [Approval provenance](evidence/costco_base_rate_20261203/LSEG_CLASSROOM_APPROVAL_20261204.json).
- [x] Compute the separately labelled LSEG eight-event median (2.3277%) and record Devashish's confirmation of the shown September 26–27 row arithmetic and displayed median. The exact reply is preserved; no other approval is inferred.
- [x] Confirm human worksheet configuration scope for NVDA and AMAT. Separate issuer configurations and approved persona amendments were frozen before the fresh runs. The original FDXF inputs remain unchanged. All 13 original input and approval hashes still match.
- [ ] Historical market-data deviation: retain the disclosed Nasdaq provenance. Any replacement LSEG calculation needs its real new date and source. It cannot establish a retroactive timely LSEG run.
- [ ] Historical SUNE configuration timing: retain the post-run disclosure. A new approved configuration applies only to a new run.
- [x] Remove the unidentified “Step 10” from Week 5 acceptance blockers. Preserve U-10 as an unscoped coordination note. This is not a claim that an unknown task was completed and does not close the separate Week 6 ready check.

Checkpoint 4 work is recorded separately in [the later-work backlog](CHECKPOINT4_BACKLOG.md). Week 5 remains the current priority. The Week 7 live filing/24-hour clock does not pause while reviews are pending.

This is a learning exercise, not financial advice.

AI assistance: OpenAI Codex. New source checks in this checklist are AI-assisted. Required human filing review and personal judgments remain pending where stated. Original report disclosures are preserved with those reports.
