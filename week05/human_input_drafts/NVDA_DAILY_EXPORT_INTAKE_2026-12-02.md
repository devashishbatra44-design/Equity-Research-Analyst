# NVDA daily-history export intake

Status: NVDA received and validated for the requested saved as-of window. AMAT is still required. This is a data-intake result, not a fresh complete desk run or native CrewAI 1.15.45 acceptance.

Source: Devashish supplied `/Users/devashish/Downloads/Price History_20261202_0126.xlsx`. The original remains unchanged. Its SHA-256 is `4c3df4b49323295d72efb84920b580b52cf94c6ff74df93cc7903300b5d61201`.

Later path update: the original is now at `/Users/devashish/Desktop/The Boss DB/LSEG Data/Price History_20261202_0126.xlsx`. Its hash still matches. The agent did not move it. The earlier Downloads path is retained as the initial supplied path. The current `.xlsx` path is ignored by Git; generated licensed CSV data remain outside the repository.

The export identifies `NVDA.OQ`. Worksheet `Sheet 1` has its table header on row 28: `Exchange Date` in A28, `Close` in B28 and `Volume` in I28. The exported history-period setting is `3 Months` in M23. There are 63 daily observations from September 2 through December 1, 2026. No formula cells, spreadsheet error cells, duplicate dates or incomplete close/volume rows were found. All closes are finite and positive; volumes are finite, nonnegative integers.

The requested October 17–December 1 window contains all 31 expected trading observations. Date coverage was checked against weekdays and the [Nasdaq 2026 holiday schedule](https://www.nasdaq.com/market-activity/stock-market-holiday-schedule). November 26 is excluded as a closed session. The November 27 early-close session is retained. The broader export is usable; no narrower replacement is required. No missing observation was filled.

The conversion uses `Close`; it does not substitute `Adjusted Close`. Original typed close and volume values are retained. `NVDA.OQ` maps explicitly to `NVDA` for the current project reader. USD is supported by the instrument header and `Currency Conversion = None` in the supplied Workspace screen. The static export does not independently specify every adjustment flag or venue-coverage convention. No extra corporate-action or currency adjustment was applied. Retain this source-convention limit rather than claiming an independent provider-field certification.

A normalized CSV and the derived market summary are stored outside the repository under `/private/tmp/peer_reconciliation_20261201/daily_intake`. The CSV has `instrument`, `pricing_date`, `official_close`, `currency` and `volume` columns. Its row-by-row round trip and both close/volume aggregate checks match the typed source. No aggregate market values were printed. The actual project reader accepts all 31 requested observations with USD currency. The original workbook hash still matches after intake.

No price, volume, turnover, close list or licensed raw export appears in this note or repository evidence. The machine-readable intake record contains metadata and validation results only. No global `.env` or `LSEG_CLOSES_EXPORT` setting was changed. Do not point the two-company pipeline at an NVDA-only file and imply that AMAT is covered.

Next: obtain AMAT's daily Price History export with the same `Daily`, `3 Months`, original USD currency and unrounded-volume settings. Preserve the original file and provide its local path. Both originals and any combined normalized CSV must remain outside Git. Revalidate the actual latest required dates before a later fresh run rather than claiming this saved December 1 series is current indefinitely.

The approved issuer inputs are unchanged. No ownership or persona/model call was made. The pinned-runtime limitation remains separate from successful market-data intake.
