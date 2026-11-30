# Week 5 three-column measurement

Company: FedEx Freight Holding Company, Inc. (`FDXF`)

Filing benchmark: saved Form 10-K accession `0001628280-26-053359`, Form 10-Q accession `0001628280-26-068246`, and earnings-release lines in saved 8-K accession `0001628280-26-068228`. Units and periods appear in the verified report and worksheet.

| Required item | Parts alone | Joined desk | Filing or deterministic benchmark |
|---|---|---|---|
| 1. Latest-FY revenue | 8.795 USD billion | 8.795 USD billion; correct | 8.795 USD billion; FY ended May 31, 2026; 10-K |
| 2. Revenue growth | -1.0909% | -1.0909%; correct | `(8.795 - 8.892) / 8.892`; FY comparison |
| 3. Operating income and margin | 540.000 USD million; 6.1399% | Same; correct | 540.000 USD million and `540 / 8,795`; FY ended May 31, 2026; 10-K |
| 4. Net income attributable | 655.000 USD million | Same; correct | 655.000 USD million; FY ended May 31, 2026; 10-K |
| 5. Diluted GAAP EPS | 4.38 USD per share | Same; correct | 4.38 USD per share; FY ended May 31, 2026; 10-K line 1756 |
| 6. Return on average equity | 69.0928% | Same; correct | `655 / ((-497 + 2,393) / 2)`; USD millions |
| 7. Debt to equity | Not in filings under the course definition | Same; correctly marked `Not in filings` | The required current-debt input was unavailable; missing debt was not set to zero |
| 8. Free cash flow | -212.000 USD million | Same; correct | 167.000 minus 379.000 USD million; FY ended May 31, 2026; 10-K |
| 9. Latest-quarter revenue | 2.442 USD billion | Same; correct | 2.442 USD billion; three months ended September 30, 2026; release line 437 |
| 10. Quarter revenue growth | 8.1009% | Same; correct | `(2.442 - 2.259) / 2.259`; three-month comparison |
| 11. Quarter diluted GAAP EPS | Missing because the saved extractor treated the table as ambiguous | 0.98 USD per share; correct | 0.98 USD per share; three months ended September 30, 2026; release line 459 |
| Release view | Not computed by the agent team alone | `less`; low conviction | Judgment, not a filing fact |
| One decisive number | -212.000 USD million of free cash flow | 40.04 USD per-share gap below the official close | 86.54 USD low value minus 126.58 USD official close; November 19, 2026 |

## What the join changed

The join raised core-claim completeness from 10 of 11 to 11 of 11. The deterministic table fallback recovered quarter diluted GAAP EPS from release line 459.

The join added a reproducible `less` view. The agent team alone did not own that view.

The join changed the decisive number from a company cash-flow fact to the client-facing 40.04 USD per-share valuation gap. The worksheet supplies the frozen human inputs and the official close.

The joined verifier reports 52 checked claims, 0 wrong, 0 unsupported, 0 missing, and 1 correctly marked `Not in filings`.
