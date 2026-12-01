# LSEG data needed for the comparison

Status: input specification only. No licensed dataset has been received or processed by this request. Candidate peers and numerical multiples remain undecided.

First identify which authorized source is available: an existing private LSEG export, LSEG Workspace on this or another machine, or no access currently. A path to an existing local file is sufficient for inspection. Do not send passwords, API keys or account credentials.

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

## Handling and next action

Keep any raw export outside `/Users/devashish/Desktop/The Boss DB`. Do not add it, any close list, or credentials to Git. Do not paste the values into GitHub comments or logs. Only authorized, appropriately disclosed derived results may enter repository evidence after review.

If an export already exists locally, provide its path. Otherwise, identify the machine or teammate with authorized LSEG access. If none is available, record that limitation and discuss human valuation assumptions with their actual rationale. Do not manufacture a peer-derived benchmark or substitute a public price website.
