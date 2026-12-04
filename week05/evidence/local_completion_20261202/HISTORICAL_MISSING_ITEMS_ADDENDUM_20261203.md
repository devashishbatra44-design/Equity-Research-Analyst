# Historical report Missing items: dated correction addendum

Prepared December 3, 2026, with OpenAI Codex assistance. Devashish Batra confirmed the cited historical audit marks in chat. This addendum supplies sourced additions and identifies unfinished decisions. It does not alter the selected historical reports, their commit dates or their original Missing counts. It is not a new timely live report, a fresh model run or an independently certified worksheet.

## WFCF: two numerical additions

Selected original: [WFCF report](../../../outputs/FIN67110_Fresh_Desk_2026-12-02/historical_audit_sources/WFCF/report.md), commit `16b99e624e6ab0ca431716d825550f35bfac3b31`.

| Missing item | Sourced addition | Status |
|---|---|---|
| Annual debt/equity | At December 31, 2025, debt/equity is **0.0027x** on the finance-lease-inclusive basis that Devashish confirmed: current finance leases **12** plus noncurrent finance leases **13**, divided by equity **9,305**. All inputs are **USD thousands**. Operating leases are excluded | Addition prepared; basis already confirmed |
| Quarterly GAAP diluted EPS | For the quarter ended September 30, 2026, GAAP diluted EPS is **USD0.17/share** | Addition prepared; amount already confirmed |

Sources: Form 10-K accession **0001493152-26-008155**, [saved balance sheet](../../../outputs/FIN67110_Fresh_Desk_2026-12-02/historical_audit_sources/WFCF/10-k.txt), lines 1893, 1896 and 1910; lease-note total at line 2774. EPS: Form 8-K accession **0001493152-26-051832**, [Exhibit 99.1](../../../outputs/FIN67110_Fresh_Desk_2026-12-02/historical_audit_sources/WFCF/exhibit-99-1.txt), line 179.

The original WFCF audit remains **0 errors and 2 Missing** for its defined scope.

Supplemental December 3 evidence: the [user-supplied WFCF ratios export reconciliation](WFCF_RATIOS_EXPORT_RECONCILIATION_20261203.md) explains a different lease-inclusive provider ratio. The confirmed audit basis and historical Missing marks are unchanged.

The later [WFCF financials export EPS check](WFCF_EPS_EXPORT_CHECK_20261203.md) distinguishes annual/LTM EPS from the quarter. The filed Q3 2026 GAAP diluted EPS source is already available. No further export is needed for that addition.

## SUNE: two numerical additions and one heading correction ready

Selected original: [SUNE live report](../../../outputs/FIN67110_Fresh_Desk_2026-12-02/historical_audit_sources/SUNE/live_report.md), commit `92e0adc31145b54f1705f4501e2039ce5a5e3efd`.

| Missing item | Sourced addition or correction | Status |
|---|---|---|
| Quarterly revenue growth, C10 | For the quarter ended September 30, 2026, revenue decreased **41% year over year**, as stated by the company. Revenue was **USD11.20 million**, versus **USD18.99 million** in Q3 2025. Those rounded inputs imply **−41.0216%**; use the company's **41% decrease** when avoiding extra precision from rounded inputs | Addition prepared; batch-confirmed |
| Quarterly GAAP diluted EPS, C11 | For the quarter ended September 30, 2026, GAAP diluted EPS is **−USD1.81/share** | Addition prepared; batch-confirmed |
| Required fourth heading, S1 | Replace “Future Developments and Strategic Risks” with **“Future Developments and Strategic Recommendations”** in a separately dated corrected copy | Replacement text prepared; original remains unchanged |

Source: Form 8-K accession **0001213900-26-122794**, [saved Exhibit 99.1](../../../outputs/FIN67110_Fresh_Desk_2026-12-02/historical_audit_sources/SUNE/exhibit-99-1.txt), revenue and change at line 112; basic and diluted loss per share at line 115.

## SUNE: basis decision and remaining open items

| Item | Evidence available | Work still needed |
|---|---|---|
| Annual debt/equity, C7 | At December 31, 2025, the balance-sheet loan carrying rows total **USD6,599,620**. Equity is **USD24,345,006**. Their ratio rounds to **0.2711x**. The future principal schedule totals **USD6,643,856**, which gives **0.2729x**. The **USD44,236** difference is not explicitly reconciled in the saved text | Devashish approved the carrying-amount basis at 0.2711x, excluding operating leases. The USD44,236 principal difference remains disclosed and unreconciled. The original Missing mark remains |
| Recommendation, S2 | The selected report gives no Buy, Hold or Sell. The later correction also declines to give one. The raw Advisor's Sell came from a run whose Manager failed | The team must supply a supported recommendation and its audited deciding number. A failed raw decision cannot be presented as a passed team decision. This addendum does not supply a new recommendation |
| FCF/CFO inference, E17 | FY2025 FCF is **USD906,384**. Nine-month 2026 operating cash used is **USD6.54 million**. These are separate measures and periods | Devashish approved replacing the inference with separately labelled facts and marked the original inference Unsupported. See the E17 approval record |
| Market-source verification, S3 | The saved run input records **USD1.71/share on November 20, 2026**, labelled Nasdaq historical data | Devashish approved S3 as Correct for the close, with the new LSEG export as later corroboration. The original Nasdaq source attribution remains. Volume disagreement stays open separately; this is not a filing value |

Debt sources: Form 10-K accession **0000022701-26-000003**, [saved 10-K](../../../outputs/FIN67110_Fresh_Desk_2026-12-02/historical_audit_sources/SUNE/10-k.txt), lines 2785–2791, 2806 and 3781–3790. Annual FCF sources: lines 2936 and 2938. Nine-month CFO source: Exhibit 99.1 to accession **0001213900-26-122794**, line 124. Market-input source: [saved manifest](../../../outputs/FIN67110_Fresh_Desk_2026-12-02/historical_audit_sources/SUNE/manifest.json), `arguments.price`, `arguments.price_date`, `arguments.price_source`.

Supplemental December 3 evidence: the [SUNE financials export reconciliation](SUNE_FINANCIALS_EXPORT_RECONCILIATION_20261203.md) corroborates the USD6,599,620 loan carrying total and separates USD3,450,718 of operating leases. Devashish subsequently approved the carrying-amount ratio of 0.2711x with operating leases excluded. The source comparison and approval do not reconcile the USD44,236 principal difference. See the [explicit basis approval](SUNE_C7_BASIS_APPROVAL_20261203.md).

Replacement wording approved for a future corrected copy; the historical inference is marked Unsupported:

> FY2025 free cash flow was USD906,384, calculated as operating cash flow of USD954,978 less capital expenditures of USD48,594. Separately, the company reported USD6.54 million of cash used in operating activities for the nine months ended September 30, 2026. These measures cover different periods and use different definitions.

The existing November 29 SUNE corrected `report.md` already includes quarterly growth, quarterly EPS and a **0.2729x** debt ratio. That later copy does not erase the original omissions. Its 0.2729x debt ratio uses the principal-schedule basis and differs from the subsequently approved 0.2711x carrying-amount basis. The approved text belongs in a new dated corrected copy; this addendum does not relabel the older correction. It still retains the different fourth heading and absent Buy/Hold/Sell recommendation. It also retains the E17 inference.

The confirmed SUNE core audit is **8 Correct, 0 errors and 3 Missing**. Its **2 structural Missing findings** are separate. E17 adds 1 Unsupported narrative finding. Total errors across the reviewed core and additional narrative scope are 1. S3 is approved Correct for the November 20, 2026 USD1.71 close with later LSEG corroboration; the volume discrepancy remains open separately. See [batch confirmation](SUNE_BATCH_CONFIRMATION.json) and [audit summary](SUNE_HUMAN_AUDIT_SUMMARY.json).

No corrected copy has been published. No new team recommendation or human signature has been invented.

[Explicit E17 decision and exact approved replacement](SUNE_E17_APPROVAL_20261203.md). This later decision supersedes the earlier E17 hold.

[Explicit S3 closing-price approval](SUNE_S3_APPROVAL_20261203.md). The defined historical report audit is complete. Corrected copies, the team recommendation, the separate volume issue and other human deliverables remain separate.
