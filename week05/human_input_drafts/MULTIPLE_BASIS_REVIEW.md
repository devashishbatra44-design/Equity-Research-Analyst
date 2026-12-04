# NVDA and AMAT owner-cash-flow multiple review

Status: peer groups, calculation basis, four numerical low/mid assumptions, their rationale and the remaining common worksheet rules are now approved. Separate issuer inputs are frozen in [approved inputs](../approved_inputs/README.md). The private comparison retains its field/date qualifications. The client, persona scope and annual-period policies have separate approvals. See [peer/basis approval](PEER_AND_BASIS_APPROVAL.md), [values/rules approval](VALUES_AND_RULES_APPROVAL.md) and [current status](../evidence/peer_annual_20261130/COMPARISON_STATUS.md). No fresh-run acceptance is claimed.

Resumed-session technical work: [the six-company annual schedule](../evidence/peer_annual_20261130/REVIEW.md) supplies checked public inputs and the cash-flow calculations under the subsequently approved scope. It checks the November 30 cutoff and retains AMD's annual amendment. The offline rebuild is byte-identical; changed-source, wrong-period and future-cutoff seeds are refused. Devashish then replied `Approve Peers and basis`. The six-company private comparison was calculated afterward. No statistic or four-multiple selection is adopted by that approval. The original schedule's draft flags remain as the historical pre-approval snapshot; use the separate approval record for the later decision.

Continuation record: Devashish replied `Okay confirm and next` after the comparison route and data requirements were presented. Recorded December 1, 2026, at 18:48:49 UTC (1:48:49 PM Eastern). This records permission to continue the evidence work, not a choice of any numerical multiple. He subsequently reported access to both LSEG and Capital IQ and supplied a private six-company LSEG export; see [the access record](LICENSED_ACCESS_RECORD.md). Its date is user-confirmed. Final benchmark acceptance remains pending.

## Approved valuation assumptions

| Issuer | Low multiple | Mid multiple | Human rationale |
|---|---|---|---|
| NVDA | 37.28x | 49.71x | Human-approved AI proposal: lower-peer mid anchor; additional 25% low-case discount for thin evidence and business/fiscal differences; round down to 0.01x |
| AMAT | 27.53x | 36.70x | Same approved rule; discount is a judgment, not an empirical risk estimate or guaranteed floor |

Devashish replied exactly `Approve values and rules` after the exact proposal and common rules were presented. The earlier peer/basis approval did not itself select these values; this later decision did. Preserve that sequence. The original private proposal remains a pre-approval snapshot. The separate issuer freeze records contain the actual adopted choices.

The canonical historical `peers.json` files in `week05/runs/desk_NVDA_20261129_154402` and `week05/runs/desk_AMAT_20261129_151825` each contain zero peer rows. Their presence does not establish a benchmark. The FDXF configuration's LTL multiple rationale does not establish semiconductor-company assumptions. AMAT's release P/E comparison is a different measure from an owner-cash-flow multiple.

## Approved comparison candidates and retained limits

Devashish approved these groups: AMD/AVGO for NVDA and LRCX/KLAC for AMAT. Competition supports the comparison; it does not prove identical economics or a fair-value multiple. The caveats below remain analytical judgments and limits. Two observations per subject do not establish a broad industry valuation distribution.

| Subject | Candidate | Filed basis for investigating it | Comparison limitation |
|---|---|---|---|
| NVDA | AMD | AMD's annual competition discussion identifies NVIDIA in its data-center markets. [AMD 10-K, accession 0000002488-26-000018, Business—Competition](https://ir.amd.com/financial-information/sec-filings/content/0000002488-26-000018/amd-20251227.htm) | Review its product mix, profitability and cash-flow adjustments before comparing consolidated multiples |
| NVDA | Broadcom (AVGO) | Broadcom reports semiconductor activities as well as infrastructure software. [Broadcom 10-K, accession 0001730168-25-000121, Business](https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/avgo-20251102.htm) | Its software operations make consolidated earning power different; do not call it a pure GPU comparison |
| AMAT | Lam Research (LRCX) | Lam names Applied Materials as a competitor in deposition and etch. [Lam 10-K, accession 0000707549-26-000037, Business—Competition](https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm) | Check equipment mix, cyclicality and the actual annual periods |
| AMAT | KLA (KLAC) | KLA describes process-control activities and names Applied Materials in its competition discussion. [KLA 10-K, accession 0000319201-26-000027, Business—Competition](https://www.sec.gov/Archives/edgar/data/319201/000031920126000027/klac-20260630.htm) | Process control differs from broader equipment exposure; review margins, reinvestment and service mix |

The linked filings were checked December 1, 2026 for these business descriptions. This is not certification that each is the latest annual filing or that its financial inputs are already extracted. Any benchmark calculation must check the available filings at its own stated cutoff. No external news story or public price website supplies a valuation input here.

## Proposed evidence process

1. Decide the peer set and eligibility rules before viewing the resulting valuation distribution. Keep missing or nonpositive owner-cash-flow cases visible with their reason; do not quietly remove unfavorable comparisons.
2. Use each company's audited annual net income, depreciation/amortization and capital expenditures under the approved formula. Record units, period, accession, filing section and saved source reference. Do not substitute operating cash flow or EBITDA and call it the same measure.
3. Obtain authorized LSEG market inputs for a stated common valuation date. Reconcile equity value, share class, share count, currency and corporate actions before comparing multiples. Keep raw licensed inputs outside Git and logs.
4. Compute the equity-market-value / annual-owner-cash-flow multiple in code. Record differences in fiscal calendars and business mix. Do not use P/E or EV/EBITDA as an unlabeled substitute.
5. Present the valid observations and limitations to Devashish. He chooses and explains the low/mid assumptions and any selection rule. No median, quartile or discount is selected automatically by this proposal. Do not change a rule to obtain a preferred report result.
6. Record the actual human choice before the fresh runs. Final approval must include the four numeric values, their rationale and the remaining configuration rules. Only then prepare the numeric freeze blocks.

## Data availability and alternative input

The local configuration check on December 1 found no configured `LSEG_CLOSES_EXPORT` and no installed `lseg-data` SDK. No export path, credential or market value was printed. This does not prove that Devashish or a teammate lacks licensed access elsewhere. It does mean this check did not obtain a usable LSEG comparison dataset.

Devashish has now reported LSEG and Capital IQ access. Use LSEG as the primary market source and Capital IQ as an explicitly labeled supplemental cross-check. The later private export passed the recorded research-snapshot checks. Its date confirmation does not remove the provider date-output limitation or establish final benchmark acceptance. The approved-basis comparison uses the selected USD-labeled column without additional scaling and retains the unpreserved field-code/share-type/scale parameters as limits. SEC inputs are traceable to the saved annual schedule. The ratios and proposal remain in the private comparison folder, outside the repository. No raw market values were printed or copied into repository evidence.

The concrete [input request](LSEG_INPUT_REQUEST.md) separates benchmark equity-value inputs from the daily close/volume data used by a fresh desk run. It states the fields and limits without requesting passwords or keys. A copy is saved in Downloads as `LSEG_Benchmark_Input_Request.txt`.

If Devashish already has justified course assumptions, he can provide the four multiples and their rationale instead of deriving new ones from this proposed comparison. Record them as human assumptions, with their actual basis; do not describe them as peer-derived unless supporting observations exist. A general confirmation of this review does not choose any numeric value.

AI assistance: OpenAI Codex prepared the evidence review. Candidate eligibility, valuation judgment and the four multiples remain human decisions.
