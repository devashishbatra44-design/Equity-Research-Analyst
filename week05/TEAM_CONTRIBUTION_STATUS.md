# Team contribution status

Checked: November 30, 2026.

| Member | Confirmed role | Repository evidence | Current status |
|---|---|---|---|
| Devashish Batra | Joined-desk coordinator, verifier integration, factor method, live-record runner | Local implementation and existing repository commits | Present |
| Jeenay Vipul Dedhia | Replay and reproducibility reviewer | Merged pull requests #8 and #9; independent clean-clone audit in issue #5 on November 30 | Review performed and reported failures; acceptance retest awaits valid replacement runs |
| Shivani Rathi | Worksheet and numeric-control reviewer | Pull request #10 merged; updated PR #11 at commit `6379839`; role confirmation in issue #6 | Review performed and found zero-claim worksheets and missing files; PR #11 remains open pending corrected-run evidence and approval |
| Kuan-Jie Liao (Jason) | Seeker and filing-provenance reviewer | Role confirmation in issue #7; review file proposed in pull request #12 | Contribution file present in an unsafe old-history PR; recreate it from rewritten `main`, then supply the CrewAI 1.15.45 run evidence |

The course requires each member to be named beside work that exists in the repository. A confirmation comment is not a substitute for Jason's own contribution. The team must not fabricate or author that contribution for him.

Shivani's pull request #10 is merged. Pull request #11 remains open with changes requested. Jason opened pull request #12 with his review, but its branch retains the pre-rewrite ancestry and cannot be merged. Pull request #12 has changes requested. Jason must recreate the branch from rewritten `main` and must still run the fresh AMAT and FDXF desks with CrewAI 1.15.45.

The actual Lab 09 partner choices remain NVDA and AMAT. Both need complete replacement acceptance evidence. FDXF is the additional spinoff regression run. See [the acceptance checklist](ACCEPTANCE_CHECKLIST.md). Review work that finds a defect counts as a contribution; it does not establish that the desk passes.
