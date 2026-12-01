# Licensed and raw market-data history decision

Checked: November 30, 2026.

## Current tree

The licensed transaction value previously quoted in `runs/seeker_20261119/evidence.md` is removed. The current tree does not reproduce that provider value. The public Nasdaq values remain because they are public market data with dates, units, and source URLs.

Raw licensed exports remain outside the repository and outside model prompts.

## Git history rewrite

Devashish authorized the history rewrite on November 30, 2026. The rewrite removed these items from all six branch histories and tag `v0.3-checkpoint2`:

- the licensed-close reader result derived from a local provider export;
- the raw FDXF Nasdaq response;
- the raw WFCF Nasdaq response;
- the WFCF close list;
- the saved official close-and-volume reader result; and
- the Capital IQ line that quoted a licensed dollar value.

The rewrite preserved the source-provenance line that names the external Capital IQ export. The licensed raw export remains outside Git.

A fresh GitHub mirror clone found zero reachable copies of the five removed files and zero occurrences of the licensed-value pattern on every branch and tag. Git object verification passed. The full test suite from rewritten commit `ff901c0` passed: 194 tests in 82.37 seconds.

## Remaining GitHub cleanup

GitHub still retains old history in internal pull-request refs for pull requests #8, #9, #10, and #11. Jason later opened pull request #12 from an old fork branch based on the pre-rewrite history, so pull request #12 and that fork branch also require cleanup. Contributors cannot force-push GitHub's internal pull-request refs. GitHub Support must remove or dereference the affected pull-request refs and cached views. Jason must replace or remove the old fork branch. The first changed commit reported by `git-filter-repo` is `6cc639ac0dba5468c6c819aa39201d1bf1a2675d`.

Every collaborator must use a fresh clone. A merge or push from an old clone can restore removed history.

## Support request preparation

A draft is saved locally in `Downloads/GitHub_History_Cleanup_Request_Draft.txt`. It has not been submitted. Confirm the old fork cleanup before requesting final server-side cleanup. GitHub decides whether the licensed-data exposure qualifies: its policy excludes non-sensitive data from Support removal. See [GitHub's current removal policy](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository). Do not record Support cleanup as complete until GitHub confirms the outcome.

December 1 verification: the old seeker evidence file remains readable through GitHub's contents API at pre-rewrite commit `9d2194ac18eb229c8290ec31de36f35c3f8ee585`. A check confirmed that a Capital IQ reference still appears with a quoted currency amount. The check printed only reachability, reference line numbers and a boolean; it did not print or copy the amount. The named-branch mirror audit above does not establish removal from retained old commits, pull-request refs or cached views. Server-side cleanup remains unresolved.
