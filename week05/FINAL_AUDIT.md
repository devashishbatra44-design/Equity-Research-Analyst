# Week 5 remediation audit

Audit date: November 30, 2026.

Status: **PASS for the local deterministic controls listed below.** This status is not a course-grade prediction and is not a claim that human-only or GitHub actions are complete.

This audit supersedes the November 21 pre-push audit retained in Git history. Later review found report-provenance, verifier, licensing, replay, and portability defects. The earlier perfect-score claim is withdrawn.

## Current deterministic results

- Full suite under the currently installed CrewAI 1.9.3 environment before the rewrite: 194 tests passed in 81.90 seconds.
- Full suite from rewritten commit `ff901c0`: 194 tests passed in 82.37 seconds.
- The project now pins CrewAI 1.15.45. Installation and fresh-run validation remain delegated to Jason because the Intel Mac requires a LanceDB source build.
- `./week04/run_numeric_hook.sh`: exit code 0 with no output.
- The hook is executable (`100755`) and uses portable POSIX `sh`.
- WFCF provenance: `PASS WITH CORRECTION`; the raw model reconstruction and correction hashes are preserved.
- SUNE provenance: `PASS WITH CORRECTION`; the raw model reconstruction and correction hashes are preserved.
- WFCF verifier: 82 claims; 81 `Correct`, 1 `Not in filings`, 0 `Wrong`, 0 `Unsupported`, and 0 `Missing`.
- SUNE verifier: 32 claims; all 32 `Correct`.
- SUNE claims 3–6 accept supported negative values, and claims 9–11 are checked.
- SUNE fiscal-year debt-to-equity is 0.2729x for the year ended December 31, 2025. It uses 6,643,856 USD of inclusive `us-gaap:LongTermDebt` divided by 24,345,006 USD of stockholders' equity from Form 10-K accession `0000022701-26-000003`.
- The SUNE live report ends with the three required disclosure lines.
- NVDA and AMAT replay without model or market-data calls. Each replay report is byte-identical to its saved report.
- The licensed transaction value previously quoted in the current tree is removed.
- The six branches and tag `v0.3-checkpoint2` were rewritten and force-pushed on November 30, 2026. A fresh GitHub clone found zero reachable copies of the five removed raw/result files and zero licensed-value pattern hits on those branches and the tag.
- Future live runs default to the LSEG closes reader and fail closed when LSEG is unavailable.
- The retrospective timing of SUNE's worksheet configuration is disclosed and is not represented as pre-registration.
- Devashish Batra supplied the human-drawn desk diagram on November 30, 2026, and it is embedded in `CHECKPOINT3_PROPOSAL.md`.

## Open human-controlled actions

1. **Step 1 — Pending:** Shivani's pull request #10 was reviewed and merged on November 29, 2026. Pull request #11 remains open with changes requested. It can be completed after the NVDA and AMAT run folders are reviewed, committed, and pushed, and Shivani updates her review with the required filing and numeric-control evidence.
2. **Step 2 — Pending:** Jason opened pull request #12 with his independent review, but the branch retains pre-rewrite ancestry and has changes requested. He must recreate the review from rewritten `main`. He must also supply the CrewAI 1.15.45 installation, fresh AMAT and FDXF runs, file lists, offline replays, and current 194-test result. The team must not fabricate this evidence for him.
3. **GitHub Support and fork cleanup — Pending:** GitHub's internal refs for pull requests #8, #9, #10, #11, and #12 retain old history. Submit a Support request with the repository name, the five affected pull requests, and first changed commit `6cc639ac0dba5468c6c819aa39201d1bf1a2675d`. Jason must also replace or remove the old fork branch used by pull request #12.
4. The rewritten remediation and submission-link repairs are committed and pushed to `jason-crewai-run-20261130`. The branch is not merged into `main`. Jason's fresh-run evidence and replacement pull request still require review.
5. Brightspace submission requires Devashish's explicit instruction after the contribution and review evidence are complete.

No file should claim a final `10/10` grade. The repository can prove its controls and disclose its limits; only the instructor assigns the grade. The withdrawn November 21 audit remains available in Git history.
