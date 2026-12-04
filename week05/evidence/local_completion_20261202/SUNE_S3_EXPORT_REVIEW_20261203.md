# SUNE S3 export verification and proposed human mark

Status: **Devashish approved Correct for the closing-price claim, with LSEG as later corroboration**. The volume discrepancy remains open separately. The original proposal below is preserved; see [the exact later approval](SUNE_S3_APPROVAL_20261203.md).

Source: user-supplied LSEG Price History export `Price History_20261203_1415.xlsx`, kept in Downloads. Sheet **Sheet 1**. Export header A1 identifies SUNation and December 3, 2026 at 14:15. A4 identifies **SUNE.OQ**. A5 says **Daily**. A6 says **1 Month**. Its date range is November 3 through December 3, 2026, so the required target session is present. No longer history export is needed for this one closing-price check.

## Verified target observation

| Item | Value | Source cell |
|---|---|---|
| Exchange Date | November 20, 2026 | A38 |
| Close | USD1.71/share | B38 |
| Adjusted Close | Blank; not substituted for Close | C38 |
| Volume | 7,513 shares | I38 |

The preceding user screenshot explicitly displays USD and Currency Conversion None. The export's J29 header identifies Turnover - USD. The price and volume cells are stored numeric values, not workbook formulas. The target session occurs exactly once.

The saved historical manifest and market summary both record **USD1.71/share on November 20, 2026**. The LSEG observation corroborates that specific claim. Market close is not a filing value; no SEC accession supplies this observation.

## Separate unresolved volume issue

The saved Nasdaq-derived observation records **59,280 shares** for the same session. LSEG records **7,513 shares**. The files overlap on **14 sessions**. All **14 closing prices match**; all **14 volumes differ**.

This comparison establishes a disagreement, not its cause. Do not assume that exchange-only versus consolidated volume, rounding, corporate actions or a provider error explains it. Preserve both source definitions and investigate before independently certifying the historical daily-dollar-volume and liquidity calculation. This export contains 22 observations and does not by itself replace a 30-session series.

The exact original raw Nasdaq response has not been independently verified. LSEG is **later corroboration**, not a relabelling of the original Nasdaq input. A Correct S3 price mark must not be extended to the original raw-source chain, volumes, historical liquidity or the whole Investor Worksheet.

## Decision requested

Proposed decision wording: **Approve S3 as Correct for the November 20, 2026 USD1.71 close, with LSEG as later corroboration. Keep the volume discrepancy open separately.**

If approved, the defined report audit can record S3's closing-price claim as Correct. The historical report remains unchanged. Its totals remain **1 Unsupported narrative error and 3 numerical Missing claims**, with **2 structural Missing findings** separate. The approved C7 basis stays 0.2711x with operating leases excluded. The USD44,236 principal-versus-carrying difference remains disclosed and unreconciled. The separate volume issue and full worksheet verification remain outside this S3 price approval.

[Typed-cell checks, source hashes and comparison scope](SUNE_S3_EXPORT_CHECK_20261203.json). [Preceding screenshot check](SUNE_S3_SCREENSHOT_CHECK_20261203.json). [Existing summary](SUNE_HUMAN_AUDIT_SUMMARY.json).

AI assistance: OpenAI Codex read the export, matched periods and compared saved sources. No new human approval is inferred from supplying the export.
