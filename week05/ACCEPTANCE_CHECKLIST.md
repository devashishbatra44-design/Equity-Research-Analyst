# Week 5 acceptance checklist

Updated: December 2, 2026. This is a checklist, not a completion certificate.

The [weekly work tracker](../WEEKLY_WORK_TRACKER.md) is the main cross-week index. This file retains the detailed Week 5 acceptance criteria.

Checkpoint 3 submission was reported complete by Devashish. The submitted file and immutable commit do not update when this branch changes.

## Work we can complete independently

- [x] Correct the replay coordinator and preserve frozen run inputs; code commit `daf477a`.
- [x] Correct the Windows CRLF report-writer defect and protect saved snapshots from Git newline conversion; simulated Windows tests pass. Native Windows retest remains pending in `WINDOWS_REPLAY_FIX_2026-12-01.md`.
- [x] Test the final controls: 286 passed on Windows and Linux under CrewAI 1.15.45; dependency checks and numeric hook pass. Local macOS result: 286 passed in 85.31 seconds under 1.9.3, with external network access blocked and internal IPC allowed. [CI evidence at `9eebe61`](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46603342984).
- [x] Run the fresh team directly in the coordinator's one folder; retain actual team timing and command-start timestamp. Refuse overwrite and retain named failure evidence.
- [x] Add `worksheet.json` to new saved-output hashes; reject changes during replay. Do not manufacture missing hashes for historical runs.
- [x] Add a read-only acceptance inventory with each file's writer and reader; reject missing files, duplicate outputs, unmapped extras, empty worksheets and failed Manager/verifier evidence.
- [x] Add Windows/Linux CI pinned to CrewAI 1.15.45, including dependency checks, offline Python tests and the numeric hook. A workflow definition is not a passing CI result.
- [x] Allow explicit human persona/configuration files on fresh runs; copy and freeze them before the team. Reject replacement of saved evidence.
- [x] Implement the private eight-release WRDS/CRSP base-rate calculator. Actual licensed input, human event selection and the hand check remain pending.
- [x] Save and validate the spinoff registration submission once per fresh run. Preserve exact cash-flow amounts in arithmetic instead of rounding inputs before computation. Unverified transaction facts remain explicit unknowns; normalized spinoff values are not computed from unchecked standalone costs.
- [x] Withdraw unsupported historical replay-success claims.
- [x] Remove the remaining contradictory alternate-verifier success claims from the proposal; use canonical counts and refused acceptance. Correct the client and credit Claude's independent review work. See `REVIEW_RESPONSE_2026-12-01.md`.
- [x] Verify original versus rewritten live-commit author/committer timestamps. Both are preserved; see `LIVE_COMMIT_TIMESTAMP_AUDIT.md`.
- [x] Implement explicit selected P/E and separate 10-K comparison, with conservative full-year GAAP release extraction and corrected source displays. Native Windows/Linux CrewAI 1.15.45: 299 tests passed at `c4545cb`. Fresh financial acceptance remains pending; see `VALUATION_BASIS_FIX_2026-12-01.md`.
- [x] Add bounded spinoff filing extraction without adding a run-folder file. Saved FDXF source check: 19 facts, 36 registered entries, hook pass and seeded line-8 refusal. Keep reported separation costs separate from recurring-cost normalization. Final code `0628c0c`: 308 tests passed on Windows and Linux under CrewAI 1.15.45, clean dependencies and numeric hooks. [CI evidence](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46684852881). Independent financial acceptance and fresh runs remain pending; see `FDXF_FILING_REVIEW_2026-12-01.md`.
- [x] Freeze separate NVDA/AMAT inputs after Devashish approved the client, persona scope, annual-period policy, peers/basis, four values, rationale and common rules. See [approved inputs](approved_inputs/README.md). The earlier drafts remain historical records.
- [x] Record Shivani's updated review and Jeenay's completed negative audit accurately.
- [x] Align the requirements-file and project CrewAI pins at 1.15.45. The local environment is still 1.9.3.
- [x] Record Devashish's December 2 runtime decision: use 1.9.3 locally on Intel macOS and retain 1.15.45 for Windows/Linux checks. Both dependency files now use matching platform conditions. This supersedes the universal pin above without changing historical test evidence.
- [x] Name canonical `verified_report.md`, `verifier_output.json` and final `report.md` consistently in the current join instructions.
- [x] Prepare the GitHub Support request draft in Devashish's Downloads. Eligibility and submission remain unresolved.
- [x] Implement and test the CLI `screen` route. Selection preserves the saved rank order and records the top ticker and input hash. Fresh real-model screen-run acceptance remains pending.
- [x] Verify with Streamlit AppTest that the page invokes the joined command in all three modes, displays its final report, and clears a stale success on failure. Real-model acceptance remains pending. See `SCREEN_AND_UI_AUDIT.md`.
- [x] Check the proposed merge against rewritten `main`: no merge-tree conflicts. [PR #13](https://github.com/devashishbatra44-design/Equity-Research-Analyst/pull/13) is a draft. This is not final acceptance or a merge.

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

The [final local validation](evidence/FRESH_LOCAL_VALIDATION_20261202.json) and [review folder](../outputs/FIN67110_Fresh_Desk_2026-12-02/) retain the evidence. The final source passed 332 offline tests in 83.99 seconds on CrewAI 1.9.3 / Python 3.12.10 / Darwin x86_64. Each one-unit worksheet arithmetic seed was refused. The preferred NVDA run is `desk_NVDA_20261202_170721`; the earlier passing packet remains preserved. The successful joined runs used process-only `gpt-oss:120b`; the global model setting was unchanged. The source patch is uncommitted. Devashish waived new current-source native 1.15.45 validation. Those results are untested. Independent human financial review remains pending.

Use `ONE_DESK_FILE_CONTRACT.md` for required files. Compare the full relative file lists, including nested evidence files. Explain every extra file. Do not assume matching top-level file counts prove the contract.

- [ ] Complete independent review of the bounded spinoff extraction and registration cross-check in `FDXF_FILING_REVIEW_2026-12-01.md`. The local check does not certify a fresh run or human financial acceptance. Required recurring annual standalone costs remain unknown and normalized spin values remain uncomputed.

The historical NVDA/AMAT runs have incomplete worksheets. NVDA, FDXF and SUNE also have failing canonical verifier evidence. A stronger refusal is a control fix; it does not turn those old records into valid completed runs. Preserve their provenance. See `REPLAY_REMEDIATION_2026-11-30.md`.

## Independent reviews and integration

Jeenay confirmed the earlier control fixes on macOS/CrewAI 1.15.45. Shivani reviewed through `a114706` on Windows/CrewAI 1.15.45 and found the CRLF defect now corrected locally. These reviews count as contributions. They do not substitute for valid replacement company runs.

- [x] Devashish waived new native Windows validation for the current patch. Those tests remain unperformed. Shivani's independent financial review remains open.
- [x] Obtain passing Windows/Linux CrewAI 1.15.45 CI results for code commit `9eebe61`: 286 tests on each system, clean dependency checks and passing numeric hook. This does not replace Shivani's independent review.

- [ ] Jason supplies his clean contribution and replacement PR; PR #12's old history must not merge.
- [ ] Shivani updates PR #11 against the replacement evidence and records filing spot-checks, actual numeric coverage and seeded-error refusal results.
- [ ] Jeenay independently repeats NVDA/AMAT offline replay from a clean clone of the exact evidence commit. FDXF is the additional regression case.
- [x] Rebuild both thirteen-row partner measurements from preferred NVDA/AMAT evidence. Each has eleven core claims, the view and the deciding number. All 13 saved-output rows match in each comparison. Source hashes and limits are in the December 2 measurement records.
- [ ] Manually compare the human diagram with actual run-folder files one to one. Any new hand-drawn correction belongs to Devashish.
- [ ] Review approved contributions and merge the final integration into `main`.
- [ ] Run final merged-state checks and update audit records with the actual environment and result.
- [ ] Close only genuinely completed issues and verify permanent links.

## Other unresolved records

- [ ] Complete independent financial acceptance of AMAT's valuation-period basis. The fresh local packet now preserves annual 10-K core claims and selects a supported newer full-year release denominator separately. Automated checks pass. Do not treat the old division as an arithmetic failure or label either multiple TTM without reconciliation.
- [ ] Obtain the instructor's written four-person team confirmation and peer-evaluation/presentation clarification. The official roster is supporting evidence, not the missing written exception.
- [ ] Check the actual Checkpoint 3 Brightspace receipt and submission timestamp against the saved extension. No Checkpoint 3 receipt was located in the local submission-receipts folder.
- [ ] Git history: coordinate removal/replacement of the old fork branch, then request GitHub's eligibility review for retained PR refs/cache cleanup. Preparing a draft does not complete cleanup.
- [ ] Costco prework: obtain the licensed WRDS/CRSP results for the eight prior releases, calculate the median absolute reaction, and have Devashish recompute one row by hand. Keep raw licensed inputs outside Git.
- [x] Confirm human worksheet configuration scope for NVDA and AMAT. Separate issuer configurations and approved persona amendments were frozen before the fresh runs. The original FDXF inputs remain unchanged. All 13 original input and approval hashes still match.
- [ ] Historical market-data deviation: retain the disclosed Nasdaq provenance. Any replacement LSEG calculation needs its real new date and source. It cannot establish a retroactive timely LSEG run.
- [ ] Historical SUNE configuration timing: retain the post-run disclosure. A new approved configuration applies only to a new run.
- [ ] Step 10 remains undefined and pending. Do not claim completion until its original scope is identified.

Checkpoint 4 work is recorded separately in [the later-work backlog](CHECKPOINT4_BACKLOG.md). Week 5 remains the current priority. The Week 7 live filing/24-hour clock does not pause while reviews are pending.

This is a learning exercise, not financial advice.

AI assistance: OpenAI Codex. New source checks in this checklist are AI-assisted. Required human filing review and personal judgments remain pending where stated. Original report disclosures are preserved with those reports.
