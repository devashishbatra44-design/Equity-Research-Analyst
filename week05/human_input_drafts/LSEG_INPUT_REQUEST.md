# LSEG data needed for the comparison

Status: a six-company private export has been received and checked as a research snapshot. Its November 30, 2026 valuation date is user-confirmed; a provider calendar-date output is absent. Final benchmark acceptance, candidate-peer approval and numerical multiples remain unresolved. See [the recovered access record](LICENSED_ACCESS_RECORD.md#recovered-continuation-after-the-export).

Devashish has reported access to both LSEG and Capital IQ and confirmed LSEG browser access on this Mac; see [the access record](LICENSED_ACCESS_RECORD.md). The saved export is `GridExport_December_1_2026_18_35_28.xlsx`. No replacement export is requested now. Do not send passwords, API keys or account credentials.

## Browser route

1. In the existing LSEG Workspace browser session, search for `Screener` and open that app. LSEG documents searching for Screener in Workspace and an Excel export control in [its screening guide](https://developers.lseg.com/en/article-catalog/article/ai-de-universe-screening). This session's automation tools cannot inspect the user's actual layout or entitlement.
2. Prepare a research list containing the subjects NVDA/AMAT and the prospective comparison companies AMD/AVGO/LRCX/KLAC. Match each company and exchange. This is an intake universe, not an approved final peer set.
3. Include company name, instrument identifier, company equity market capitalization, currency, scale and the actual as-of date. Use a consistent valuation date. Preserve the source definition and retrieval time. Enterprise value is a different measure.
4. If the available export permits it, save a static Excel or CSV table with its original headings. Do not rely on live formulas that require a different user's account to refresh. If the menu provides only formula export or the app is unavailable, record the exact available options before assuming another route works.
5. Save the permitted export under `/Users/devashish/Downloads/Equity_Research_Private_Inputs`, for example `LSEG_Peer_Snapshot.xlsx`, then provide its local path. Do not paste the table or values into chat or GitHub. No valuation multiple will be calculated from the file until definitions, periods, eligibility and the peer set are settled.

These steps describe the documented workflow and our requested fields. They do not certify that a particular button or data entitlement was observed in the user's session. The later export and its limitations are recorded in the recovered access record.

## Requested benchmark date and date output

For this comparison, request the common valuation date **November 30, 2026** (`2026-11-30`; `30/11/2026` in a day/month/year picker). This is a fixed comparison cutoff proposed in response to Devashish asking which date to use. It is not a claim that the current displayed values already use that date, and it is not the latest-price requirement for a later fresh live run.

The associated date-output code is `TR.CompanyMarketCap.Date`. LSEG support documents this as the date output for `TR.CompanyMarketCap`: [field-date guidance](https://community.developers.lseg.com/discussion/comment/55362). It also documents historical market-cap selection through the field's `SDate` parameter: [historical screener parameter guidance](https://community.developers.lseg.com/discussion/comment/76226/).

Set the value field and its date output to the same requested date/parameters. Adding a date column alone does not establish that the values use the requested historical cutoff. Check the actual returned date for every observation. `TR.DivDate` is a dividend field and does not provide this valuation date. If the Screener search does not expose the date-output code directly, inspect the market-cap field's available output/parameter options before inventing a replacement field.

## Benchmark inputs

For each candidate under review, obtain the following from authorized LSEG access:

- Company name and an unambiguous instrument identifier, such as ticker plus exchange or RIC.
- A common valuation date that is an actual trading date.
- Equity market value, with currency and scale explicitly stated. Identify the coverage of share classes and the provider's definition. Enterprise value is a different measure.
- Source/provider label and export/retrieval time.
- Any share-class, corporate-action or currency qualifications needed to interpret the figure.

The current research universe is NVDA and AMAT as the subjects, with AMD/AVGO and LRCX/KLAC as prospective comparisons. These candidates are not yet a human-approved final peer set. Do not calculate or inspect a resulting valuation-multiple distribution before the peer set and eligibility rules are settled.

If equity market value is unavailable, dated regular-session closes and a documented, compatible share-count basis may support a separate calculation. They are not interchangeable with market value without reconciliation. Do not use annual weighted-average diluted shares as an unlabeled current outstanding share count.

The annual owner-cash-flow inputs come from cited SEC filings under the approved period policy. Do not substitute a vendor P/E, EV/EBITDA or operating-cash-flow multiple and label it the required owner-cash-flow multiple.

These are semantic field requirements, not a claim that an arbitrary export already works with the existing code. The current `closes_reader.py` reads daily close/volume observations; it does not import a benchmark equity-market-value dataset. Inspect the actual export schema and validate any adapter before calculation.

## Separate data for fresh desk runs

The worksheet currently requests daily official closes and volumes from 45 calendar days before its through-date to that date. See `full_worksheet.py:_write_market_summary`. A benchmark market-value snapshot alone cannot supply that liquidity history.

For that separate use, the existing reader accepts instrument, pricing date, official close, currency and trading volume. Volume is measured in shares. Record the actual source and adjustment conventions. Missing close/volume data leaves the affected price, liquidity, view and conviction results unavailable; a snapshot does not establish a complete daily series.

## Optional Capital IQ cross-check

Capital IQ can support peer discovery and cross-checks. If exporting its annual financial fields, retain the company identifier, exact fiscal period, currency, scale and metric definitions for net income, depreciation/amortization and capital expenditures. Reconcile these with the SEC filing before using them. A standardized or adjusted vendor figure is not automatically the same as the filed amount. A vendor free-cash-flow metric is not automatically the course's owner-cash-flow formula.

Keep Capital IQ data labeled separately from LSEG data. It does not replace the required LSEG close/volume source. The public repository must not receive raw licensed exports or price lists from either provider.

## Handling and next action

Keep any raw export outside `/Users/devashish/Desktop/The Boss DB`. Do not add it, any close list, or credentials to Git. Do not paste the values into GitHub comments or logs. Only authorized, appropriately disclosed derived results may enter repository evidence after review.

A private intake folder is prepared at `/Users/devashish/Downloads/Equity_Research_Private_Inputs`. It now contains the saved export, a private intake check and the public SEC peer-source files. Retain provider labels and original column headings. Keep raw licensed values outside Git and logs.

If an export already exists locally, provide its path. Otherwise, identify the machine or teammate with authorized LSEG access. If none is available, record that limitation and discuss human valuation assumptions with their actual rationale. Do not manufacture a peer-derived benchmark or substitute a public price website.
