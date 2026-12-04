# Annual cash-flow inputs for NVDA and AMAT comparison

Status: public-source research schedule. The input scope below is proposed. No peer set, valuation multiple or issuer configuration is approved or frozen. No licensed market values appear here.

Selection cutoff: November 30, 2026. Each selected filing is the latest Form 10-K in the retrieved SEC recent-filings index with a filing date on or before that cutoff. Later cutoff-eligible 10-K/A filings were checked too. AMD has one amendment; the review is below. This is a benchmark snapshot, not a fresh-run filing selection.

Amounts below are USD millions. Python Decimal calculations use unrounded USD inputs. The conditional formula is after-tax earnings plus depreciation/amortization minus the stated gross investing capital spending. It is the course proxy, not operating cash flow or a maintenance-capex estimate.

| Company | Annual period ended | Earnings | D&A | Capital spending | Conditional course cash flow | SEC source |
|---|---|---:|---:|---:|---:|---|
| NVDA | 2026-01-25 | 120,067 | 2,843 | 6,042 | 116,868 | [0001045810-26-000021](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm) |
| AMAT | 2025-10-26 | 6,998 | 435 | 2,260 | 5,173 | [0001628280-25-056742](https://www.sec.gov/Archives/edgar/data/6951/000162828025056742/amat-20251026.htm) |
| AMD | 2025-12-27 | 4,269 | 3,004 | 974 | 6,299 | [0000002488-26-000018](https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/amd-20251227.htm) |
| AVGO | 2025-11-02 | 23,126 | 8,636 | 623 | 31,139 | [0001730168-25-000121](https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/avgo-20251102.htm) |
| LRCX | 2026-06-28 | 7,265.396 | 441.533 | 966.405 | 6,740.524 | [0000707549-26-000037](https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm) |
| KLAC | 2026-06-30 | 4,830.771 | 393.978 | 375.945 | 4,848.804 | [0000319201-26-000027](https://www.sec.gov/Archives/edgar/data/319201/000031920126000027/klac-20260630.htm) |

## Annual amendment review

AMD filed [10-K/A accession 0000002488-26-000021](https://www.sec.gov/Archives/edgar/data/2488/000000248826000021/amd-20251227.htm) on February 4, 2026 for the year ended December 27, 2025. Its explanatory note corrects transposed MD&A unit-shipment and average-selling-price growth disclosures. It states that other disclosures are unchanged. These cash-flow statement inputs remain sourced to the original 10-K. Saved amendment text: [lines 85–86](AMD/amendment_0000002488-26-000021.txt#L85). No other cutoff-eligible amendment followed the selected annual filings in the six retrieved recent-filing lists.

## Proposed scope and source checks

### NVDA

Reported earnings; investing cash purchases of property/equipment and intangibles. Excludes separately reported financed-asset principal payments. No working-capital, stock-compensation or investment-gain normalization.

Annual period: 2025-01-27 to 2026-01-25. Filing accession: `0001045810-26-000021`. Amounts use USD.

- Earnings: [`us-gaap:NetIncomeLoss`](NVDA/10-k.txt#L2245).
- Depreciation/amortization: [`us-gaap:DepreciationDepletionAndAmortization`](NVDA/10-k.txt#L2248).
- Capital spending: [`us-gaap:PaymentsToAcquireProductiveAssets`](NVDA/10-k.txt#L2267).

### AMAT

Reported earnings; gross capital expenditures. Annual FY2025 filing basis. Newer release-year figures remain separate. No investment-gain, tax or restructuring normalization.

Annual period: 2024-10-28 to 2025-10-26. Filing accession: `0001628280-25-056742`. Amounts use USD.

- Earnings: [`us-gaap:NetIncomeLoss`](AMAT/10-k.txt#L2537).
- Depreciation/amortization: [`us-gaap:DepreciationAndAmortization`](AMAT/10-k.txt#L2539).
- Capital spending: [`us-gaap:PaymentsToAcquirePropertyPlantAndEquipment`](AMAT/10-k.txt#L2555).

### AMD

Proposed continuing-operations scope. Includes separately reported acquired-intangible amortization. Requires approval of continuing-operations policy. Discontinued income and discontinued spending are excluded together. No other earnings normalization.

Annual period: 2024-12-29 to 2025-12-27. Filing accession: `0000002488-26-000018`. Amounts use USD.

- Earnings: [`us-gaap:IncomeLossFromContinuingOperations`](AMD/10-k.txt#L2550).
- Depreciation/amortization: [`us-gaap:OtherDepreciationAndAmortization`](AMD/10-k.txt#L2673), [`us-gaap:AdjustmentForAmortization`](AMD/10-k.txt#L2674).
- Capital spending: [`us-gaap:PaymentsToAcquirePropertyPlantAndEquipment`](AMD/10-k.txt#L2690).

### AVGO

Reported earnings; depreciation plus the two acquired-intangible amortization expense rows. Does not add the entire combined intangible/right-of-use row. Software and semiconductor mix remains a comparison limit. No tax or other earnings normalization.

Annual period: 2024-11-04 to 2025-11-02. Filing accession: `0001730168-25-000121`. Amounts use USD.

- Earnings: [`us-gaap:ProfitLoss`](AVGO/10-k.txt#L2969).
- Depreciation/amortization: [`us-gaap:Depreciation`](AVGO/10-k.txt#L2972), [`avgo:Amortizationofacquisitionrelatedintangibleassetscostofproductssold`](AVGO/10-k.txt#L2918), [`avgo:Amortizationofacquisitionrelatedintangibleassetsoperatingexpenses`](AVGO/10-k.txt#L2924).
- Capital spending: [`us-gaap:PaymentsToAcquirePropertyPlantAndEquipment`](AVGO/10-k.txt#L2989).

### LRCX

Reported earnings; gross investing cash purchases including intangible assets. Requires approval of the productive-asset spending definition. Exact property/equipment-only split is not established. Do not set intangible purchases to zero.

Annual period: 2025-06-30 to 2026-06-28. Filing accession: `0000707549-26-000037`. Amounts use USD.

- Earnings: [`us-gaap:NetIncomeLoss`](LRCX/10-k.txt#L2379).
- Depreciation/amortization: [`us-gaap:DepreciationAndAmortization`](LRCX/10-k.txt#L2381).
- Capital spending: [`us-gaap:PaymentsToAcquireProductiveAssets`](LRCX/10-k.txt#L2394).

### KLAC

Reported earnings; gross capital expenditures. Does not net separately disclosed capital-related government assistance. No other earnings normalization.

Annual period: 2025-07-01 to 2026-06-30. Filing accession: `0000319201-26-000027`. Amounts use USD.

- Earnings: [`us-gaap:NetIncomeLoss`](KLAC/10-k.txt#L3331).
- Depreciation/amortization: [`us-gaap:DepreciationDepletionAndAmortization`](KLAC/10-k.txt#L3334).
- Capital spending: [`us-gaap:PaymentsToAcquirePropertyPlantAndEquipment`](KLAC/10-k.txt#L3352).

## Remaining decisions

1. Approve or change the peer candidates and eligibility rules before viewing a valuation distribution. The proposed groups are AMD/AVGO for NVDA and LRCX/KLAC for AMAT. Business differences remain visible. A missing or nonpositive denominator stays in the table with its reason.

2. Approve or change the input scope. Proposed: continuing earnings where the filing separates discontinued operations; total nonfinancial D&A with acquired-intangible amortization included; gross investing cash purchases of productive assets including separately purchased intangibles; no offset for asset sales or grants; no extra adjustment to taxes, investment gains, restructuring or stock compensation. Exclude business acquisitions and financing-principal payments from this investing-cash-spending proxy. Show those limits. Do not describe the result as fully normalized recurring earning power.

3. Confirm the private market-value field basis before final acceptance. The retained 0D column is USD-labeled and matches its undated companion column in all six rows. The separate Currency column is blank. Field-code, share-type and explicit scale parameters are not preserved in the static file. The user confirmed November 30; provider calendar-date output is absent. No replacement export is requested by this schedule.

4. After these decisions, calculate the comparison under the fixed rules. Devashish still chooses the four low/mid multiples and their rationale. Freeze the complete issuer inputs only after the actual choices.

The six-company market-cap snapshot does not supply the separate official daily close/volume history required for new complete worksheets. Missing required observations must remain unavailable.

Validation: six filing-selection checks; six saved-text SHA-256 checks; every selected fact matched a monetary, nondimensional annual inline fact and its specified statement line; same-period input checks; six independent expected-result checks. The original licensed workbook was not read by the public schedule builder.

Machine-readable inputs and formulas: [cash_flow_inputs.json](cash_flow_inputs.json). Each company folder retains its public text and source metadata. No model call, project-code change, fresh worksheet, publish, commit or push was performed.
