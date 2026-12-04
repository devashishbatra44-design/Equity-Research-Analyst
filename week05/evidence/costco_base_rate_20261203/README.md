# Costco eight-release base-rate preparation

Updated December 3, 2026. SEC event preparation and the supplemental LSEG eight-event calculation are complete. The LSEG-derived median absolute reaction is 2.3277%. Devashish has confirmed the shown one-row arithmetic and median. Devashish has explicitly approved all eight events and LSEG as the chosen source. The work is complete for his approved LSEG scope. Devashish now reports that the instructor approved LSEG during the lecture. The source exception is accepted and closed on that reported classroom permission; the calculation remains labelled LSEG. [Classroom approval record](LSEG_CLASSROOM_APPROVAL_20261204.json). [Calculation and source-basis limits](LSEG_DERIVED_BASE_RATE_20261203.md). The earlier access/preparation records below remain historical.

Reference earnings release: [Form 8-K 0000909832-26-000084](https://www.sec.gov/Archives/edgar/data/909832/000090983226000084/0000909832-26-000084-index.html), accepted 2026-09-24T16:17:37-04:00. It is excluded. The eight immediately preceding Item 2.02 operating-results releases were checked against both their SEC indexes and primary documents.

| Release / SEC source | Accepted time, Eastern | Pre-close date | Post-close date |
|---|---|---|---|
| [2024-09-26](https://www.sec.gov/Archives/edgar/data/909832/000090983224000043/0000909832-24-000043-index.html) | 2024-09-26T16:17:15-04:00 | 2024-09-26 | 2024-09-27 |
| [2024-12-12](https://www.sec.gov/Archives/edgar/data/909832/000090983224000075/0000909832-24-000075-index.html) | 2024-12-12T16:18:05-05:00 | 2024-12-12 | 2024-12-13 |
| [2025-03-06](https://www.sec.gov/Archives/edgar/data/909832/000090983225000012/0000909832-25-000012-index.html) | 2025-03-06T16:21:08-05:00 | 2025-03-06 | 2025-03-07 |
| [2025-05-29](https://www.sec.gov/Archives/edgar/data/909832/000090983225000031/0000909832-25-000031-index.html) | 2025-05-29T16:24:57-04:00 | 2025-05-29 | 2025-05-30 |
| [2025-09-25](https://www.sec.gov/Archives/edgar/data/909832/000090983225000093/0000909832-25-000093-index.html) | 2025-09-25T16:16:57-04:00 | 2025-09-25 | 2025-09-26 |
| [2025-12-11](https://www.sec.gov/Archives/edgar/data/909832/000090983225000164/0000909832-25-000164-index.html) | 2025-12-11T16:22:04-05:00 | 2025-12-11 | 2025-12-12 |
| [2026-03-05](https://www.sec.gov/Archives/edgar/data/909832/000090983226000025/0000909832-26-000025-index.html) | 2026-03-05T16:19:07-05:00 | 2026-03-05 | 2026-03-06 |
| [2026-05-28](https://www.sec.gov/Archives/edgar/data/909832/000090983226000046/0000909832-26-000046-index.html) | 2026-05-28T16:17:32-04:00 | 2026-05-28 | 2026-05-29 |

All eight accepted times are after the normal 4:00 PM Eastern close. The listed Thursday/Friday pairs do not fall on the reviewed scheduled holidays or early closes. Confirm these rows and the security identity against the actual WRDS export before accepting the result. An absent row is not a zero reaction.

## Original WRDS export route (retained for course trace)

- Source: licensed WRDS/CRSP **daily** stock prices, with coverage through May 29, 2026.
- Company: Costco Wholesale Corporation, ticker COST. Include PERMNO and identifying name/ticker fields so the correct security and name dates can be verified.
- Date range: September 26, 2024 through May 29, 2026, inclusive. Export all available daily observations in that range.
- Legacy fields: observation DATE, PERMNO, PRC and CFACPR; include TICKER and COMNAM if offered.
- If the portal presents the CIZ/version-2 schema instead, retain its original headers and dataset label. Include its daily date, security identifier, daily price and cumulative price-adjustment factor. Verify the mapping from the actual dictionary before using it.
- Save CSV or Excel locally outside this repository. Do not paste the licensed price list into chat or commit it.
- If the selected WRDS dataset ends in 2025, it cannot supply the final two event pairs. Report the coverage limit and check a licensed update with 2026 coverage. Do not replace those rows with a public source.

The direct PostgreSQL connection timed out after the sandbox retry. No database price rows were retrieved. This is a connection result, not proof that the account or subscription is invalid.

## Calculation and hand check

Use [the price-free input template](PRICE_FREE_INPUT_TEMPLATE.json) only as a starting point. Its PERMNO is unset, observations are empty and coverage is false, so it is deliberately not acceptable calculation input. Create the completed private input outside the repository after checking the actual data.

The existing calculator computes `100 × (post regular close / pre regular close − 1)` in percent, takes each absolute reaction and takes the median of all eight. The even-sample median is the mean of the fourth and fifth sorted absolute reactions. The result stays private until permitted derived course output is prepared.

Devashish must recompute one selected row from its actual two closes and confirm the arithmetic. The agent must not fill the human confirmation. Negative PRC values denote bid/ask proxies and are refused by the current calculator; a change in CFACPR is also refused pending separately reviewed adjustment.

[Exact event records](EIGHT_RELEASES.json). [Public source hashes and reference-run identity](PUBLIC_SOURCE_MANIFEST.json). [Original input/calculation contract](../../COSTCO_BASE_RATE_INPUT.md).

AI assistance: OpenAI Codex verified the public sources and prepared this schedule. Devashish subsequently explicitly approved the eight-event selection and LSEG source choice. Devashish subsequently confirmed the shown arithmetic; the exact reply and its scope are recorded separately. No new financial recommendation is made.

## Later Nasdaq availability check

Devashish authorized trying Nasdaq, with LSEG as the fallback. The two actual endpoint requests returned seven of the eight required date pairs. The full-range response starts December 2, 2024; the separate September 26–27, 2024 request returned zero rows. This does not establish that all Nasdaq products lack older data. [Exact availability record and request URLs](NASDAQ_AVAILABILITY_CHECK_20261203.json). Raw responses remain outside the repository.

No seven-event median is substituted for the required eight-event statistic. Request one consistent LSEG COST.OQ daily series covering September 26, 2024 through May 29, 2026, with Exchange Date, Close and Adjusted Close retained for basis checks. A resulting LSEG calculation would remain explicitly supplemental; the course WRDS/CRSP source requirement is still open without instructor approval of a substitution.

[December 3 arithmetic confirmation](HUMAN_ARITHMETIC_CONFIRMATION_20261203.json) records Devashish's exact reply. It does not approve a source substitution, certify every event or resolve the price-level factor.

## User-approved completion

Devashish approved the eight-event selection and the LSEG source choice. Together with his earlier arithmetic confirmation, this completes the requested LSEG calculation scope. [Exact approval](SELECTION_AND_LSEG_APPROVAL_20261203.json). The original WRDS instructions above remain as course provenance. Instructor acceptance of the source substitution and the cause of the provider price-level factor are not established. No additional raw export is requested for the approved scope.
