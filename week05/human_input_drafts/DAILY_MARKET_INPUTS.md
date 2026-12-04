# Daily market inputs for fresh NVDA and AMAT worksheets

Status: specification for a separate required input. The existing six-company market-cap export remains retained. Do not request a replacement market-cap export for this step.

Current completion: both correct daily exports are now received. The corrected AMAT `0140` workbook identifies AMAT.OQ. Each correct export contains 63 observations, and the combined project-reader checks accept all 31 requested sessions per issuer through December 1, 2026. See [the completed intake record](DAILY_EXPORTS_COMPLETE_2026-12-02.md). No daily export is currently missing for that saved window; recheck freshness at the actual later execution date.

December 2 intake update: Devashish chose manual export guidance and supplied NVDA's Price History workbook. It contains 63 daily observations from September 2–December 1, including all 31 expected sessions in the requested October 17–December 1 window. The project reader accepts the privately normalized data. The original is unchanged. AMAT remains required. See [the NVDA intake record](NVDA_DAILY_EXPORT_INTAKE_2026-12-02.md). The broader `3 Months` export is sufficient; do not ask for a narrower NVDA replacement.

The current worksheet reads LSEG official daily closes and trading volumes from 45 calendar days before its through-date to that date. It calculates each daily dollar-volume observation as official close times volume, then takes the median. The approved client purchase is compared with 5% of that median. Sources: `full_worksheet.py:_write_market_summary`, `closes_reader.py:build_market_summary`, and [the client approval](CLIENT_PROFILE_APPROVAL.md). The purchase and percentage are human preferences, not SEC filing facts.

For an execution through December 1, 2026, the requested calendar interval is October 17–December 1, 2026, inclusive. Retain actual trading observations only. If execution uses another through-date, recalculate the start date instead of reusing this interval silently. The benchmark market-cap date of November 30 is separate from a fresh run's through-date.

Required for each issuer:

| Column | Meaning |
|---|---|
| `instrument` | Exact ticker expected by the current reader: `NVDA` or `AMAT`. If the source uses a RIC, preserve it and document the mapping before conversion. |
| `pricing_date` | Actual regular-session pricing date, preferably ISO `YYYY-MM-DD`. |
| `official_close` | LSEG official regular-session close, in currency per share. Preserve the provider's adjustment convention. |
| `currency` | Explicit currency code, such as `USD` when supported by the source. Do not infer it from a price magnitude. |
| `volume` | Official trading volume in shares. Document its coverage and adjustment convention. |

The reader accepts a static CSV export through `LSEG_CLOSES_EXPORT` or `--export`. It does not read the existing market-cap workbook as a daily series. Inspect any newly supplied original export before preparing an adapter. Do not invent a historical close from market cap and an annual weighted-average share count. Do not substitute a public market-data site.

Preserve the unmodified original and any documented conversion outside this repository. The established private location is `/Users/devashish/Downloads/Equity_Research_Private_Inputs`. A file path is sufficient for intake. Do not supply credentials in chat. Do not commit prices, volumes, raw licensed exports or close lists.

Acceptance checks: correct instrument mapping, USD or other explicitly reconciled currency, dated observations, duplicate/conflict checks, finite positive closes, finite nonnegative share volumes, requested interval coverage and provider/source conventions. The existing reader's parsing success alone does not prove complete trading-day coverage. Record gaps and do not silently fill them.

Without the required history, affected price and liquidity results, the final view and conviction remain `not computed`. Preserve that actual outcome. It does not establish a complete fresh report with available market inputs.

No daily export or successful fresh run is certified by this specification. Browser control remains stopped under the user's earlier instruction. No new browser action has been taken.
