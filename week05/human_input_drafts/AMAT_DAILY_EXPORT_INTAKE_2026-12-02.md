# AMAT daily-export candidate check

Later completion: Devashish supplied the corrected `Price History_20261202_0140.xlsx`. It identifies AMAT.OQ and passes the requested-window and project-reader checks. Both histories are now combined privately. See [the completed intake record](DAILY_EXPORTS_COMPLETE_2026-12-02.md). The rejected candidate record below is retained as history, not the current AMAT status.

Status: supplied candidate is not accepted for AMAT. It identifies NVIDIA. No AMAT daily series or combined two-company CSV was created from this candidate.

Devashish supplied the path `/Users/devashish/Downloads/Price History_20261202_0132.xlsx`. The file was present at the first metadata check. It was then found at `/Users/devashish/Desktop/The Boss DB/LSEG Data/Price History_20261202_0132.xlsx`. Its SHA-256 is `bc645491e1a6347e6b8ac05c7fb3902cf1b5f4111d6a196922588cda02acf0aa`.

Worksheet `Sheet 1` identifies `NVDA.OQ` in A4, A19 and A27. It contains NVIDIA text and no Applied Materials text. It was not relabeled as AMAT. Normalization stopped at the instrument guard before an AMAT CSV or combined market result was written. No price, volume or other licensed market value was printed.

The earlier valid NVDA original was also found in `LSEG Data`, with its previously checked hash unchanged. Both `.xlsx` paths are ignored by the repository's Git rules. The agent did not move the original workbooks. Earlier intake records retain their original supplied paths; use the current paths for a later read.

Next: open `AMAT.OQ` in Workspace, choose Applied Materials Inc on NASDAQ and confirm that the page header identifies that issuer before returning to Price History and exporting. Retain the same daily history settings and original export. AMAT remains a named missing input; the approved issuer configurations are unchanged.
