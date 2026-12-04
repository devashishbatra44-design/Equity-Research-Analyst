# SUNE financials export: supplemental debt reconciliation

Prepared December 3, 2026. Read-only review with OpenAI Codex assistance. User-supplied source: `SUNation Energy Inc NasdaqCM SUNE Financials.xls`, kept in Downloads. The raw workbook was not copied into the repository or modified.

The workbook labels its source **Capital IQ & Proprietary Data** and selects **Latest Filings**. `Balance Sheet!F15` is December 31, 2025, `F16` is USD and A7 states amounts in millions. Column G is September 30, 2026. Do not mix those dates.

## December 31, 2025 debt bridge

| Input | USD millions | Workbook cell |
|---|---:|---|
| Current portion of long-term debt | 2.130248 | Balance Sheet!F44 |
| Noncurrent long-term debt | 4.469372 | Balance Sheet!F51 |
| Loans carrying total, computed | 6.599620 | F44 + F51 |
| Current leases | 0.292240 | Balance Sheet!F45 |
| Noncurrent leases | 3.158478 | Balance Sheet!F52 |
| Operating leases, computed | 3.450718 | F45 + F52 |
| Provider total debt | 10.050338 | Balance Sheet!F77 |
| Equity | 24.345006 | Balance Sheet!F67 |

The provider total reconciles exactly: **6.599620 + 3.450718 = 10.050338 USD millions**. The lease amounts match the operating-lease rows of the saved 10-K. The `Capital Structure Details` sheet also labels an Operating Lease Liability as provider type Capital Lease; this classification does not change the filed operating-lease label.

The loan carrying total, including current portions and related-party balances, gives **6.599620 / 24.345006 = 0.2711x**, rounded to four decimal places. This excludes operating leases. The lease-inclusive provider total gives **10.050338 / 24.345006 = 0.4128x**. `Ratios!F49` stores **0.412829**, consistent with that broader total to within 0.000001x.

## What this resolves and what remains open

This export independently corroborates the previously presented **USD6,599,620 carrying total** and explains why the provider's total-debt ratio is higher: its total includes **USD3,450,718 of operating leases**. This is an exact numerical bridge supported by the provider components and filed lease rows.

It does **not** reconcile the filed principal maturity schedule of **USD6,643,856** to the carrying total of **USD6,599,620**. Their difference remains **USD44,236**. Do not label that difference a discount, issuance cost or interest adjustment without direct reconciliation evidence.

Proposed audit-addendum basis: **0.2711x**, labelled *loans payable and related interest, including current portions and related-party balances, divided by equity; operating leases excluded*. This would use carrying amounts and preserve the operating-lease exclusion used in WFCF. It is a proposal, not a newly confirmed human basis decision. The principal-schedule ratio of **0.2729x** remains a separately labelled alternative.

The historical C7 mark stays **Missing**. C7's exact ratio-basis hold stays open. E17's annual-FCF/nine-month-CFO inference and S3's historical-market-source verification also stay open.

## Cash-flow precision and periods

The `Cash Flow` tab presents annual and LTM columns. It does not provide a separate nine-month September 2026 cash-flow column. Its provider levered/unlevered FCF measures cannot replace the course CFO-minus-capex definition. In particular, FY2025 `Cash Flow!F38` stores 0.0 million for Capital Expenditure, while the selected 10-K reports a USD48,594 outflow. Keep the exact filed amount for the course calculation. This file does not close E17.

Filing source: Form 10-K accession **0000022701-26-000003**, [saved 10-K](../../../outputs/FIN67110_Fresh_Desk_2026-12-02/historical_audit_sources/SUNE/10-k.txt). Loan rows: 2785, 2786, 2790 and 2791. Operating leases: 2776 and 2792. Equity: 2806. Principal schedule: 3781–3790. FY2025 capex: 2938. All these filing amounts are full USD, not millions.

[Source hash and typed values](SUNE_FINANCIALS_EXPORT_RECONCILIATION_20261203.json). [Confirmed audit marks and open items](SUNE_HUMAN_AUDIT_SUMMARY.json).
