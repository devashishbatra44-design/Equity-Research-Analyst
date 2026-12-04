# Week 5 remediation audit

Audit date: December 1, 2026.

Status: **NOT COMPLETE.** The historical independent clean-clone replay failed. Current controls pass Windows/Linux CI on CrewAI 1.15.45. Fresh company evidence and independent acceptance remain pending. Historical claims below are superseded where they conflict with [the corrective audit](REPLAY_REMEDIATION_2026-11-30.md). This is not a course-grade prediction.

This audit supersedes the November 21 pre-push audit retained in Git history. Later review found report-provenance, verifier, licensing, replay, and portability defects. The earlier perfect-score claim is withdrawn.

## Current deterministic results

- Final FDXF/control code `0628c0cb6681e7952c1ff593b200520c53e634e4`: **308 tests passed** on each native platform under CrewAI **1.15.45**, with clean dependency checks and passing saved numeric hooks. Windows: **50.89 seconds**. Linux: **61.37 seconds**. [CI result](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46684852881). These are automated control results, not accepted fresh company runs or independent human financial review.
- Local suite at `45871eb`, before the final covenant-preservation follow-up: **308 passed in 149.68 seconds**, installed CrewAI **1.9.3**, Python **3.12.10**, macOS Intel. External networking was blocked by the kernel sandbox and Python startup guard; the standard-library local socket-pair allowance remained. The saved numeric hook returned exit code 0. The follow-up targeted worksheet suite passed **18 tests in 7.17 seconds**. Native full-suite evidence for that final code is above.
- AMAT valuation-basis code at `c4545cbe026c815c8fca29e8d1231065e6cc208b`: **299 tests passed** on each native platform under CrewAI **1.15.45**, with clean dependency checks and passing numeric hooks. Linux: **34.40 seconds**. Windows: **40.76 seconds**. [CI result](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46667920897). This is control evidence, not accepted fresh company evidence.
- Earlier coordinator baseline `9eebe6155217f5b3a5a5c6d178075c51a95510ab`: **286 tests passed** on each CI platform under CrewAI **1.15.45**, with clean dependency checks and a passing saved worksheet hook. Windows: **47.61 seconds**. Linux: **45.17 seconds**. [Native CI evidence](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46603342984).
- Earlier local coordinator suite: **286 passed in 85.31 seconds**, installed CrewAI **1.9.3**, Python **3.12.10**, macOS Intel. See `COORDINATOR_ACCEPTANCE_2026-12-01.md`.
- Saved-SEC-only FDXF worksheet check: **19 found facts**, **36 registered entries**, passing hook, `View: not computed`, altered amount refused at worksheet line **8**. Selected historical input/output hashes were unchanged. Market, ownership and persona were stubs. This is not fresh run or model acceptance. See `FDXF_FILING_REVIEW_2026-12-01.md`.
- NVDA/AMAT input review drafts exist. The freezer rejects them because they intentionally have no approved numeric block. No new multiples, rationale, persona scope or approval was invented.
- Screen/UI integration baseline: 250 tests passed in 105.58 seconds with network access blocked under installed CrewAI 1.9.3. Final screen/UI/source-reuse checks: 16 passed in 8.89 seconds. See `SCREEN_AND_UI_AUDIT.md`. Fresh company acceptance remains pending.
- Independent CrewAI 1.15.45 evidence: Jeenay reported 236 passing offline tests at `daf477a` on macOS. Shivani reviewed through `a114706` on Windows and identified the CRLF defect corrected here. Neither result is native acceptance of this corrected commit.

- Full suite under the currently installed CrewAI 1.9.3 environment before the rewrite: 194 tests passed in 81.90 seconds.
- Full suite from rewritten commit `ff901c0`: 194 tests passed in 82.37 seconds.
- The project pins CrewAI 1.15.45. Native Windows/Linux dependency installation and control tests pass. Fresh company-run validation remains assigned to Jason; this Intel Mac's environment remains at 1.9.3.
- `./week04/run_numeric_hook.sh`: exit code 0 with no output.
- The hook is executable (`100755`) and uses portable POSIX `sh`.
- WFCF provenance: `PASS WITH CORRECTION`; the raw model reconstruction and correction hashes are preserved.
- SUNE provenance: `PASS WITH CORRECTION`; the raw model reconstruction and correction hashes are preserved.
- WFCF verifier: 82 claims; 81 `Correct`, 1 `Not in filings`, 0 `Wrong`, 0 `Unsupported`, and 0 `Missing`.
- SUNE alternate correction verifier: 32 claims; all 32 `Correct`. This does not validate canonical `desk_SUNE_20261124_140000/verifier_output.json`, which contains 20 non-passing marks and now blocks the joined desk.
- SUNE claims 3–6 accept supported negative values, and claims 9–11 are checked.
- SUNE fiscal-year debt-to-equity is 0.2729x for the year ended December 31, 2025. It uses 6,643,856 USD of inclusive `us-gaap:LongTermDebt` divided by 24,345,006 USD of stockholders' equity from Form 10-K accession `0000022701-26-000003`.
- The SUNE live report ends with the three required disclosure lines.
- Withdrawn: the claim that saved NVDA and AMAT reports replay byte-identically. Jeenay found NVDA refused and AMAT changed. Both historical partner worksheets contain zero numeric claims. Fresh complete runs and independent replay are required.
- The licensed transaction value previously quoted in the current tree is removed.
- The six branches and tag `v0.3-checkpoint2` were rewritten and force-pushed on November 30, 2026. A fresh GitHub clone found zero reachable copies of the five removed raw/result files and zero licensed-value pattern hits on those branches and the tag.
- Future live runs default to the LSEG closes reader and fail closed when LSEG is unavailable.
- The retrospective timing of SUNE's worksheet configuration is disclosed and is not represented as pre-registration.
- Devashish Batra supplied the human-drawn desk diagram on November 30, 2026, and it is embedded in `CHECKPOINT3_PROPOSAL.md`.

## Open human-controlled actions

1. **Shivani — Review updated; acceptance pending:** PR #10 is merged. PR #11 now contains review commit `85da1fc`, including her Windows/CrewAI 1.15.45 checks through `a114706` and two CRLF replay failures. Retest the Windows correction, then review valid replacement company evidence before final approval.
2. **Jason — Pending:** PR #12 retains pre-rewrite ancestry and has changes requested. Recreate the contribution on a clean branch. Supply actual environment/results, fresh AMAT/FDXF runs and complete replacement NVDA evidence, file lists and offline replay results. Final code `0628c0c` passes 308 native CI tests under 1.15.45. Jason must report his own result and use approved human inputs.
3. **GitHub Support and fork cleanup — Pending:** GitHub's internal refs for pull requests #8, #9, #10, #11, and #12 retain old history. Submit a Support request with the repository name, the five affected pull requests, and first changed commit `6cc639ac0dba5468c6c819aa39201d1bf1a2675d`. Jason must also replace or remove the old fork branch used by pull request #12.
4. The rewritten remediation and submission-link repairs are committed and pushed to `jason-crewai-run-20261130`. [Integration PR #13](https://github.com/devashishbatra44-design/Equity-Research-Analyst/pull/13) is a draft. The merge-tree check against rewritten `main` reports no conflicts. Fresh-run evidence and final review still gate a merge.
5. Devashish reported that he submitted the Checkpoint 3 Markdown page. The immutable submitted version remains unchanged. Fresh-run and review work is still pending.
6. **Jeenay — Independent audit and control review performed; acceptance pending:** His follow-up confirmed the `daf477a` controls and 236 offline tests on CrewAI 1.15.45. Repeat independent replay after valid replacement NVDA/AMAT runs are published; include FDXF as a regression check when available.

No file should claim a final `10/10` grade. The repository can prove its controls and disclose its limits; only the instructor assigns the grade. The withdrawn November 21 audit remains available in Git history.

## December 1 proposal review correction

Jeenay identified contradictory alternate-verifier success claims that remained below the proposal's withdrawal note. Those claims are removed from the current page. It now reports canonical FDXF/NVDA/AMAT marks and unaccepted run status, names an investor seeking absolute return, and credits Claude's independent review work. See [the review response](REVIEW_RESPONSE_2026-12-01.md).

The [commit timestamp audit](LIVE_COMMIT_TIMESTAMP_AUDIT.md) confirms that the WFCF and SUNE rewrites preserved both author and committer timestamps. SUNE's margin remains 58 minutes, 18 seconds. This does not certify financial accuracy or create push-receipt evidence.

Newly explicit pending items are AMAT's valuation-period basis, written four-person team confirmation, the actual Checkpoint 3 submission receipt, and GitHub cleanup of the still-reachable old Capital IQ quotation. [Checkpoint 4 work](CHECKPOINT4_BACKLOG.md) is queued after Week 5. Its December 3 deadline and the Week 7 live-record clock remain calendar constraints. No submitted snapshot or Brightspace upload was changed.

## November 30 replay remediation verification

- Final full suite with the macOS kernel network sandbox: **236 passed in 101.11 seconds** under CrewAI 1.9.3. Command: `sandbox-exec -p '(version 1)(allow default)(deny network*)' .venv/bin/python -m pytest -q -p no:cacheprovider`.
- After the final source-path helper and replay argument check, the targeted coordinator, full-worksheet and replay suite passed **23 tests in 4.97 seconds**. The numeric hook remained silent with exit code 0.
- The expanded full suite passed 235 tests in 133.28 seconds under the installed CrewAI 1.9.3 environment before the final persona-response regression was added.
- The targeted coordinator, full-worksheet and replay regression suite then passed 23 tests in 7.83 seconds, including the persona-response regression.
- The portable numeric hook returned exit code 0.
- All four historical desk source folders were unchanged by the local reproduction and network-blocked replay checks.
- Preserving each original frozen configuration fixes the FDXF and SUNE worksheet numeric refusals. It does not fix their failing team-verifier records.
- A real AMAT rebuild reached the persona call after saving ownership evidence. Its first attempt failed at the model endpoint. Fresh completed real runs and CrewAI 1.15.45 validation remain required.
