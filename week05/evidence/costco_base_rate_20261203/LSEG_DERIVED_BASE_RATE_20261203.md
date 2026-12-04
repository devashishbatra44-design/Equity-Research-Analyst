# Costco eight-release reaction calculation from LSEG

Calculated December 3, 2026. This is a separately labelled LSEG-derived calculation. Devashish confirmed the shown row arithmetic and median on December 3. Devashish has now explicitly approved all eight releases and LSEG as the chosen source. The calculation is complete for that user-approved scope. Devashish reports instructor approval of LSEG during the lecture. The source exception is accepted and closed on that reported classroom permission. [Approval record](LSEG_CLASSROOM_APPROVAL_20261204.json). It is not a WRDS/CRSP result.

Median absolute reaction: **2.3277%**, using eight releases strictly before the September 24, 2026 reference release.

Formula: 100 × (first regular close after Accepted / last regular close before Accepted − 1). Each selected filing was accepted after the regular close; the pairs are the release-day Thursday and the next Friday.

| Release / SEC filing | Pre-close date | Post-close date | Signed price reaction | Absolute reaction |
|---|---|---|---:|---:|
| [2024-09-26](https://www.sec.gov/Archives/edgar/data/909832/000090983224000043/0000909832-24-000043-index.html) | 2024-09-26 | 2024-09-27 | -1.7550% | 1.7550% |
| [2024-12-12](https://www.sec.gov/Archives/edgar/data/909832/000090983224000075/0000909832-24-000075-index.html) | 2024-12-12 | 2024-12-13 | +0.0971% | 0.0971% |
| [2025-03-06](https://www.sec.gov/Archives/edgar/data/909832/000090983225000012/0000909832-25-000012-index.html) | 2025-03-06 | 2025-03-07 | -6.0694% | 6.0694% |
| [2025-05-29](https://www.sec.gov/Archives/edgar/data/909832/000090983225000031/0000909832-25-000031-index.html) | 2025-05-29 | 2025-05-30 | +3.1168% | 3.1168% |
| [2025-09-25](https://www.sec.gov/Archives/edgar/data/909832/000090983225000093/0000909832-25-000093-index.html) | 2025-09-25 | 2025-09-26 | -2.9004% | 2.9004% |
| [2025-12-11](https://www.sec.gov/Archives/edgar/data/909832/000090983225000164/0000909832-25-000164-index.html) | 2025-12-11 | 2025-12-12 | -0.0011% | 0.0011% |
| [2026-03-05](https://www.sec.gov/Archives/edgar/data/909832/000090983226000025/0000909832-26-000025-index.html) | 2026-03-05 | 2026-03-06 | +1.5805% | 1.5805% |
| [2026-05-28](https://www.sec.gov/Archives/edgar/data/909832/000090983226000046/0000909832-26-000046-index.html) | 2026-05-28 | 2026-05-29 | -3.9068% | 3.9068% |

Source: the user-supplied LSEG Workspace workbook, COST.OQ, Sheet 1, Close column B, USD/share. The exact input hash and cell references are in [the calculation record](LSEG_1908_CALCULATION_20261203.json). The workbook and price-containing result remain outside Git.

The export contains 610 observations from 2024-07-01 through 2026-12-03. Only the sixteen selected closes enter this statistic. Later prices are excluded. Exact-rational arithmetic independently reproduces all eight reactions and the median.

The selected basis is the Close field as exported. This file does not contain an Adjusted Close column. It does not establish a total-return basis or reconciliation to CRSP adjustments. The statistic is an observed price change around each filing, not proof that earnings caused the change.

The saved Nasdaq response is a separate cross-check, not a replacement input. 0 of its 14 available price levels match this export exactly. The event returns match to four decimal places in 7 of 7 comparable pairs. The price-level ratios are consistent with a common scaling factor across those observations, but its cause is not established. This numerical cancellation does not reconcile the providers' price bases. The oldest required pair remains unavailable from Nasdaq.

Human hand check: open the original workbook and compute `100 * (B578 / B579 - 1)` on Sheet 1 for 2024-09-26–2024-09-27. Report the signed percentage and absolute percentage to four decimal places. Devashish requested the calculation to verify, then replied “Yes that correct”. This confirms his review of the shown arithmetic; his recomputation method was not specified. [Exact human confirmation](HUMAN_ARITHMETIC_CONFIRMATION_20261203.json).

The median is a magnitude statistic. It is not a directional hit rate. Devashish chose LSEG instead of WRDS/CRSP. This is recorded as a user-approved source deviation from the course wording. Instructor permission is recorded as reported by Devashish from class; no separate written instructor message or WRDS retrieval is claimed. The original strict WRDS calculator, historical reports, and their audit counts remain unchanged. Nothing was published or submitted.

[Exact selection and LSEG source approval](SELECTION_AND_LSEG_APPROVAL_20261203.json). No further WRDS export is requested within Devashish's chosen LSEG scope. The LSEG source exception is closed on the user-reported instructor classroom approval. No separate written confirmation is required for this record.
