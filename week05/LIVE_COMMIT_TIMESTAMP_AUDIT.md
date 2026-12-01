# Live commit timestamp audit

Checked: December 1, 2026. Method: automated metadata comparison by OpenAI Codex. This is not the student ready check or a hand audit of financial claims.

Result: both history rewrites preserved the original author and committer timestamps. The timing concern is resolved at the commit-metadata level.

| Report | Original commit | Rewritten commit | Original and rewritten committer time, Eastern | Elapsed from EDGAR Accepted | Remaining margin |
|---|---|---|---|---|---|
| WFCF | `0cce0fe26fbf217a7f56dd5c74c85cc8f7ea31cb` | `16b99e624e6ab0ca431716d825550f35bfac3b31` | November 14, 2026, 3:01:03 PM | 21:46:21 | 2:13:39 |
| SUNE | `f2d0bf4990adacd17c09ba8bdecc26add3e70854` | `92e0adc31145b54f1705f4501e2039ce5a5e3efd` | November 21, 2026, 4:28:07 PM | 23:01:42 | 0:58:18 |

The accepted times are November 13, 2026, 5:14:42 PM Eastern for WFCF accession `0001493152-26-051832`, and November 20, 2026, 5:26:25 PM Eastern for SUNE accession `0001213900-26-122794`. These are the saved live-record filing times. SUNE's author time was November 21, 2026, 4:15:12 PM Eastern in both histories; the later committer time was used for the margin calculation.

[Sanitized metadata snapshot](evidence/live_commit_timestamps_2026-12-01.json) contains hashes, timestamps and interval calculations only. It contains no old licensed file contents. Original commit metadata was read through `gh api repos/devashishbatra44-design/Equity-Research-Analyst/commits/COMMIT` with output restricted to SHA, author date and committer date. Rewritten metadata was read with `git show -s --format='%H %aI %cI' COMMIT`. UTC normalization establishes equality despite different displayed offsets.

This does not reconstruct a missing GitHub push receipt, prove report correctness, resolve market-data provenance, or validate historical configuration timing. Those checks remain separate. The [course live-record rule](https://cinderzhang.github.io/FIN67110-Fall2026/project.html#the-live-record) requires committing and pushing within the window and uses the commit timestamp as its record.
