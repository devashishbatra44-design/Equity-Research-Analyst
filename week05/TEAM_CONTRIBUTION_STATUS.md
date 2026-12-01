# Team contribution status

Checked: December 1, 2026.

| Member | Confirmed role | Repository evidence | Current status |
|---|---|---|---|
| Devashish Batra | Joined-desk coordinator, verifier integration, factor method, live-record runner | Local implementation and existing repository commits | Present |
| Jeenay Vipul Dedhia | Replay and reproducibility reviewer | Merged PRs #8 and #9; independent audit and follow-up in issue #5; `manual.md` and `audits.md` drafts at `75b5eea` on `jeenay/checkpoint4-docs` | Confirmed replay controls and 236 offline tests at `daf477a` on CrewAI 1.15.45/macOS; draft documents are located and reviewed. Human audit marks, ready check and document integration remain pending; company-run acceptance awaits valid replacements |
| Shivani Rathi | Worksheet and numeric-control reviewer | PR #10 merged; PR #11 updated at `85da1fc`; role confirmation in issue #6 | Reviewed through `a114706` on CrewAI 1.15.45/Windows; found two CRLF replay-test failures; native retest of the correction and fresh company evidence remain pending |
| Kuan-Jie Liao (Jason) | Seeker and filing-provenance reviewer | Role confirmation in issue #7; review file proposed in pull request #12 | Contribution file present in an unsafe old-history PR; recreate it from rewritten `main`, then supply the CrewAI 1.15.45 run evidence |

The course requires each member to be named beside work that exists in the repository. A confirmation comment is not a substitute for Jason's own contribution. The team must not fabricate or author that contribution for him.

Shivani's pull request #10 is merged. Pull request #11 remains open with changes requested. Jason opened pull request #12 with his review, but its branch retains the pre-rewrite ancestry and cannot be merged. Pull request #12 has changes requested. Jason must recreate the branch from rewritten `main` and must still run the fresh AMAT and FDXF desks with CrewAI 1.15.45.

The actual Lab 09 partner choices remain NVDA and AMAT. Both need complete replacement acceptance evidence. FDXF is the additional spinoff regression run. See [the acceptance checklist](ACCEPTANCE_CHECKLIST.md). Review work that finds a defect counts as a contribution; it does not establish that the desk passes.

Current automation evidence: Windows and Linux each pass 308 tests on CrewAI 1.15.45 at `0628c0cb6681e7952c1ff593b200520c53e634e4`, with clean dependency checks and passing numeric hooks. [CI result](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46684852881). The AMAT period correction and bounded FDXF extraction are included. This resolves automated compatibility testing. It does not replace Shivani's own review or Jason's fresh company evidence. Integration PR #13 remains a draft. NVDA/AMAT human input drafts still require approval.

Jeenay's new document branch adds only the two root drafts and descends from `97995cb`. The Downloads copies match it exactly. See [the document review](CHECKPOINT4_DOCS_REVIEW_2026-12-01.md). Proposed audit counts are not accepted human results. Each member's personal role paragraph remains their own task.
