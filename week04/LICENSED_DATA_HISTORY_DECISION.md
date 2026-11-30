# Licensed and raw market-data history decision

Checked: November 29, 2026.

## Current tree

The licensed transaction value previously quoted in `runs/seeker_20261119/evidence.md` is removed. The current tree does not reproduce that provider value. The public Nasdaq values remain because they are public market data with dates, units, and source URLs.

Raw licensed exports remain outside the repository and outside model prompts.

## Git history

Earlier public commits contain files that were later deleted from the current tree:

- a licensed-close reader result derived from a local provider export;
- a raw FDXF Nasdaq response;
- a raw WFCF Nasdaq response; and
- a WFCF close list.

Deleting files from the current tree does not remove them from Git history.

## Required human decision

A history rewrite would change commit hashes and require a coordinated force-push. It could invalidate permanent course links and collaborators' branches. It must not occur without explicit authorization from Devashish and a decision on whether the instructor requires removal from history.

Until that decision is made, this repository discloses the history limitation and does not claim that historical blobs were erased.
