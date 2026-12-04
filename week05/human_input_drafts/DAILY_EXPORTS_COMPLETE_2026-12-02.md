# Daily export intake complete for the saved December 1 window

Status: both NVDA and AMAT daily exports are received, normalized privately and accepted by the project reader for the requested October 17–December 1, 2026 window. No fresh complete desk run or native CrewAI 1.15.45 acceptance is claimed.

## Source identity and preservation

| Issuer | Correct original | Worksheet | Header row | Data fields |
|---|---|---|---:|---|
| NVDA | `LSEG Data/Price History_20261202_0126.xlsx` | Sheet 1 | 28 | Exchange Date A28; Close B28; Volume I28 |
| AMAT | `/Users/devashish/Downloads/Price History_20261202_0140.xlsx` | Sheet 1 | 27 | Exchange Date A27; Close B27; Volume I27 |

The NVDA original was moved from its initially supplied Downloads path to the workspace's `LSEG Data` folder. Its hash still matches the original intake. The agent did not move it. The corrected AMAT export identifies `AMAT.OQ` in A4, A18 and A26 and contains Applied Materials text. The earlier `0132` candidate identifies NVIDIA and remains excluded from the AMAT input. It was not relabeled.

Source SHA-256 values:

- NVDA: `4c3df4b49323295d72efb84920b580b52cf94c6ff74df93cc7903300b5d61201`.
- Correct AMAT: `597c10e4a608cf770fa62390c7e5d9af2605305d48459b10385e47625b99678b`.

Both correct originals remain unchanged. The known workspace `.xlsx` inputs are ignored by Git. No licensed export or observation list was added to repository evidence.

## Conversion and checks

Each original contains 63 daily observations from September 2 through December 1, 2026. Both have numeric Close and Volume fields, no formulas, no error cells and no duplicate dates. Close observations are finite and positive. Volumes are finite, nonnegative integers. The conversion uses `Close`, not `Adjusted Close`, and retains the original typed values. Source-to-CSV round trips and aggregate reconciliation checks match. No missing observation was filled.

The requested October 17–December 1 window has 31 expected sessions per issuer. Both normalized histories cover that set exactly. The date check uses the [Nasdaq 2026 holiday schedule](https://www.nasdaq.com/market-activity/stock-market-holiday-schedule): November 26 is a closed session, while November 27 remains a trading session with an early close. There are no missing or unexpected requested-window dates.

The exact NASDAQ RICs map to the current reader's `NVDA` and `AMAT` tickers. USD mapping follows the supplied instrument evidence and requested original-USD/no-conversion settings. Close and Volume remain as exported. The static files do not independently certify every provider currency/adjustment flag or venue-coverage convention. No extra currency or corporate-action adjustment was applied. Preserve those source-convention limits.

The combined CSV contains 126 rows with unique instrument/date keys. It is kept outside the repository at `/private/tmp/peer_reconciliation_20261201/daily_intake/LSEG_NVDA_AMAT_daily_20260902_20261201.csv`. Its SHA-256 is `f8e1f4156b2b5b7721d080e11d3e408c891d6e00ed74f1a4fae499b29ba92b63`. It is temporary private staging; keep the original workbooks so it can be rebuilt if that staging directory is cleared.

The actual project reader returns `available` with exactly 31 observations for NVDA and exactly 31 for AMAT, with correct issuer filtering and USD currency. The requested window's first session is October 19 and its final session is December 1. Private derived market summaries were saved outside the repository. No close, volume, turnover, close list or derived market-summary amount was printed or copied here. No global `.env` export pointer was changed during validation.

## Remaining execution work

The daily-data intake requirement is now complete for this saved as-of date. Revalidate the required latest session when a later fresh run actually occurs; this does not establish indefinite data freshness. The approved issuer input files and their hashes are unchanged.

Devashish explicitly approved local CrewAI 1.9.3 execution on December 2, with 1.15.45 retained for Windows/Linux checks. The earlier Intel Mac wheels-only install failure is no longer a local execution blocker. Actual fresh runs, date-freshness checks, acceptance controls and independent financial review remain pending. Record the actual runtime for each result; a 1.9.3 result does not establish a 1.15.45 result. See [current execution instructions](../approved_inputs/README.md).
