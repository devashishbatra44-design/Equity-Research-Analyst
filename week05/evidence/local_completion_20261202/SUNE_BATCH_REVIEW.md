# SUNE consolidated human review

Status: Devashish Batra accepted the proposed marks in batch on 2026-12-03, Eastern. The original proposal tables below are retained. C7 Missing is confirmed. A later explicit approval selects the 0.2711x carrying-amount basis with operating leases excluded; see [the later decision](SUNE_C7_BASIS_APPROVAL_20261203.md). The proposal tables below retain their original wording. E17 was subsequently marked Unsupported with replacement approved; S3 was later approved Correct for the closing price with LSEG corroboration; see [the scoped approval](SUNE_S3_APPROVAL_20261203.md). The volume discrepancy remains open separately. See [the later E17 approval](SUNE_E17_APPROVAL_20261203.md). See [the exact confirmation and row decisions](SUNE_BATCH_CONFIRMATION.json).

Scope: the eleven required course claims, every financial-value token in the Financial Analyst section, additional numerical narrative claims, the five required headings and the recommendation. The appended Investor Worksheet is a separate artifact and is not certified by this review. WFCF is already complete for its defined audit scope.

Selected report: [unchanged in-window live report](../../../outputs/FIN67110_Fresh_Desk_2026-12-02/historical_audit_sources/SUNE/live_report.md), source commit `92e0adc31145b54f1705f4501e2039ce5a5e3efd`. Do not substitute the later corrected report.

Source key:

- **K**: [saved 10-K](../../../outputs/FIN67110_Fresh_Desk_2026-12-02/historical_audit_sources/SUNE/10-k.txt), accession **0000022701-26-000003**, fiscal year ended **December 31, 2025**, with FY2024 comparisons. Dollar amounts are **USD**, unless stated per share or in millions.
- **R**: [saved earnings release, Exhibit 99.1](../../../outputs/FIN67110_Fresh_Desk_2026-12-02/historical_audit_sources/SUNE/exhibit-99-1.txt), 8-K accession **0001213900-26-122794**. Quarter means the three months ended **September 30, 2026**, unless stated otherwise. Balance-sheet amounts are at **September 30, 2026**. Release amounts below are **USD millions**, except EPS.
- **M**: [saved manifest](../../../outputs/FIN67110_Fresh_Desk_2026-12-02/historical_audit_sources/SUNE/manifest.json), historical run inputs. This is not a filing.

## Required course claims

| ID | Claim and report value | Filing comparison or calculation | Proposed mark | Source lines |
|---|---|---|---|---|
| C1 | FY2025 revenue: USD71.906m | USD71,905,527 rounds to USD71.906m | **Already confirmed Correct** | K 2817 |
| C2 | FY2025 revenue growth: 26.4568% | (71,905,527 / 56,861,753 − 1) × 100 = 26.4568% | Correct | K 2817 |
| C3 | FY2025 operating income: −USD1.673m; margin: −2.3267% | Operating loss USD1,673,037; −1,673,037 / 71,905,527 × 100 = −2.3267% | Correct | K 2817, 2827 |
| C4 | FY2025 net income attributable: −USD10.893m | Net loss attributable to common shareholders is USD10,892,833 | Correct | K 2841, 2845 |
| C5 | FY2025 GAAP diluted EPS: −USD4.38/share | Diluted net loss is USD4.38/share | Correct | K 2847 |
| C6 | FY2025 return on average equity: −66.2331% | −10,892,833 / ((24,345,006 + 8,547,416) / 2) × 100 = −66.2331% | Correct | K 2806, 2841 |
| C7 | FY2025 debt/equity ratio omitted; report says inputs unavailable | Filed debt and equity inputs exist. Balance-sheet carrying basis gives 0.2711x; principal schedule gives 0.2729x. See basis note below | **Missing; ratio basis remains unresolved** | K 2785–2791, 2806, 3781–3790 |
| C8 | FY2025 free cash flow: USD906,384 | CFO USD954,978 − capex outflow USD48,594 = USD906,384 | Correct | K 2936, 2938 |
| C9 | Q3 2026 revenue: USD11.20m | Release states USD11.20m, versus USD18.99m in Q3 2025 | Correct | R 112 |
| C10 | Q3 year-over-year revenue growth omitted | Release states a 41% decrease. Rounded revenue inputs imply −41.0216%, which rounds to −41% | **Missing** | R 112 |
| C11 | Q3 2026 GAAP diluted EPS omitted | Release states a USD1.81 loss per basic and diluted share | **Missing** | R 115 |

### C7 debt basis requires a separate decision

At December 31, 2025, the four balance-sheet loan rows are USD366,824 + USD1,763,424 + USD1,011,508 + USD3,457,864 = **USD6,599,620**. The noncurrent row labels include related interest. Equity is **USD24,345,006**. This carrying-amount numerator gives **0.2711x**. Operating lease liabilities are excluded from this presented numerator.

The future principal payment schedule totals **USD6,643,856**, which gives **0.2729x** against the same equity. The difference is **USD44,236**. The note discusses a discount and debt issuance costs, but the saved text does not explicitly reconcile this USD44,236 difference. Do not assume that discount explains the difference. See K 3546–3596 and 3781–3790.

The proposed **Missing** mark concerns the absent ratio. It does not approve either numerator as the final course definition. You may approve Missing while holding the exact ratio basis open.

## Other financial numbers and narrative checks

| ID | Claim to check | Filing comparison or qualification | Proposed mark | Source lines |
|---|---|---|---|---|
| E1 | FY2025 exact revenue USD71,905,527 and net loss USD10,892,833, repeated in Financial Analyst prose | Same values as C1 and C4; the word loss supplies the negative sign | Correct | K 2817, 2841 |
| E2 | FY2025 CFO USD954,978 and capex USD48,594 | Same cash-flow rows used in C8; capex is an outflow magnitude | Correct | K 2936, 2938 |
| E3 | FY2025 FCF USD906,384 and USD906,384.00, repeated in prose and audit block | Both displays equal CFO less capex | Correct | K 2936, 2938 |
| E4 | Cash USD2.79m at September 30, 2026 | Release states USD2.79m | Correct | R 124 |
| E5 | Working-capital deficit USD5.35m at September 30, 2026 | Release states a deficit; it is negative working capital | Correct | R 124 |
| E6 | Operating cash used USD6.54m for the nine months ended September 30, 2026 | Release states cash used; it is negative CFO. This is a nine-month period, not FY2025 or Q3 alone | Correct | R 124 |
| E7 | Q3 2026 net loss USD11.82m | Release states USD11.82m. Report jointly cites lines 114 and 115 | Correct | R 115 |
| E8 | Q3 2026 noncash goodwill and intangible impairment USD9.82m | Release states USD9.82m. Report jointly cites lines 114 and 115 | Correct | R 114 |
| E9 | Q3 2026 residential contract revenue fell 52%; commercial revenue rose 20%, year over year | Both changes are stated in the release | Correct | R 57–58, 112 |
| E10 | Commercial and service revenue represented approximately 33% of Q3 2026 revenue versus approximately 18% in Q3 2025 | Preserve approximately and the separate comparison periods | Correct | R 58–59 |
| E11 | Hawaii Energy Connection battery attachment rate increased 13% year over year during Q3 2026 | Release states a 13% increase; do not rewrite this as 13 percentage points | Correct | R 69–71 |
| E12 | Management anticipated the proposed Suniva merger in Q1 2027, subject to required conditions and approvals | A conditional management expectation; completion is not established | Correct as a qualified statement | R 54, 107 |
| E13 | Loans payable and related interest USD4.98m at September 30, 2026 | Release describes aggregate current and long-term carrying amounts, including related parties | Correct | R 125 |
| E14 | Total liabilities USD22.78m and equity USD8.69m at September 30, 2026 | Both amounts are stated in the release | Correct | R 127–129 |
| E15 | Additional capital is required; its amount and terms are not known in the report | Release states the need. This claim does not supply a financing amount or assert that financing is secured | Supported as written | R 79, 132 |
| E16 | Financial Analyst period labels and repeated figures | All 16 financial-value tokens are covered by C1–C6, C8 and E1–E6. The other 9 numeric tokens are year/day labels, not extra financial amounts | Classify 16 financial values and 9 period labels | Report lines 16–30; token map below |
| E17 | Positive FY2025 FCF “did not continue” through the first nine months of 2026 | The report compares annual FCF with nine-month CFO. R124 establishes negative CFO, but does not calculate nine-month FCF | Hold this inference open; amounts and periods remain separately reviewable | Report line 30; R 124 |

The report's statement about positive FY2025 FCF not continuing through the first nine months of 2026 is directional. The annual FCF and nine-month CFO are different measures and periods. The cited release directly establishes the negative nine-month CFO; it does not provide a nine-month FCF calculation in that cited line. Keep that limitation with the review. This does not change the verified amounts in C8 or E6.

### Citation correction

The earlier audit draft described the net-loss and impairment citations as each being off by one line. The selected report cites **both R114 and R115 together**. Those combined references support both amounts. This review corrects the draft note. It does not change the historical report.

### Financial Analyst token map

The [full token schedule](SUNE_financial_number_review.md) retains every occurrence.

| Token IDs | Proposed classification or associated review |
|---|---|
| 2, 4 | E1: exact annual revenue and net loss repetitions |
| 6, 7 | E2: CFO and capex |
| 8, 16 | E3 and C8: FCF repetitions |
| 9 | C1: rounded annual revenue; already confirmed at core-claim level |
| 10 | C2: growth |
| 11, 12 | C3: operating loss and margin |
| 13 | C4: annual net loss |
| 14 | C5: diluted EPS |
| 15 | C6: return on average equity |
| 17, 18, 21 | E4, E5, E6: cash, working-capital deficit and cash used |
| 1, 3, 5, 19, 20, 22, 23, 24, 25 | Nine year/day labels; classify separately from financial values |

## Report structure and recommendation

| ID | Check | Selected report | Proposed finding |
|---|---|---|---|
| S1 | All five required headings | Fourth heading is “Future Developments and Strategic Risks”. Required fourth heading is “Future Developments and Strategic Recommendations” | **Missing required heading**; separate structural finding |
| S2 | Buy/Hold/Sell recommendation with an audited deciding number | Report expressly declines to issue Buy, Hold or Sell | **Missing recommendation**; separate structural finding |
| S3 | Historical price used in recommendation paragraph | Report states USD1.71/share for November 20, 2026. M arguments record the same price/date and identify Nasdaq historical data | Matches saved run inputs. This review does not independently certify the official market close |

Do not add S1 or S2 to numerical error totals. Do not mark S3 as a filing-derived value. No new price export is requested for this historical review.

## How to return your review

Reply **“I agree with all proposed marks; hold the C7 ratio basis, E17 inference and S3 market-source verification open”** if that is your decision. Or list IDs that need a change, such as “C3 needs correction; E10 is correct.”

Agreement with a **Missing** proposal means mark it **Missing**. It does not mean mark every row Correct. Nothing in this packet completes the independent ready check or the separate Investor Worksheet audit.
