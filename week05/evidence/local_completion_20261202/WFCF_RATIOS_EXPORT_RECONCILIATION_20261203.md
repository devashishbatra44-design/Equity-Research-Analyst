# WFCF ratios export: supplemental reconciliation

Prepared December 3, 2026. Read-only review with OpenAI Codex assistance. No new human ratio-basis approval is inferred from the upload.

Source: user-supplied `Where Food Comes From Inc NasdaqCM WFCF Financials Ratios.xls`, kept in Downloads. Sheet `Ratios`. The export labels its source **Capital IQ & Proprietary Data** and its restatement selection **Latest Filings**. Cell F13 identifies the **12 months ended December 31, 2025**. Cell G13 identifies **LTM through September 30, 2026**, not Q3 alone. The raw workbook was not copied into the repository or modified.

## Debt/equity comparison

The FY2025 `Total Debt/Equity` cell F49 stores **0.101343**, equivalent to **10.1343%** or **0.101343x**. Its percent number format displays approximately **10.1%**. Do not read that as 10.1x.

The saved WFCF 10-K, accession **0001493152-26-008155**, provides these balances at **December 31, 2025**, in **USD thousands**:

| Input | Value | Saved filing line |
|---|---:|---:|
| Current finance lease obligations | 12 | 1893 |
| Noncurrent finance lease obligations | 13 | 1896 |
| Current operating lease obligations | 422 | 1894 |
| Noncurrent operating lease obligations | 496 | 1897 |
| Total equity | 9,305 | 1910 |

The previously confirmed audit basis is **(12 + 13) / 9,305 = 0.0026867276x**, rounded to **0.0027x**. That basis excludes operating leases.

Adding operating leases gives **(12 + 13 + 422 + 496) / 9,305 = 0.1013433638x**. This differs from the export's stored ratio by less than **0.000001x**. It is numerically consistent with a provider basis that includes operating leases. This is a reconciliation inference; the workbook does not supply the underlying debt numerator or a full methodology definition.

The two ratios use different presented debt scopes. The new export does not by itself establish that either is an arithmetic error. It does not authorize a change to Devashish's confirmed finance-lease-inclusive historical audit basis.

## Effect on the Missing items

- WFCF historical debt/equity remains **Missing** because the selected original report omitted it. The addendum already supplies **0.0027x** with the confirmed basis. This export supplies an additional provider comparison.
- This annual/LTM ratios export does not supply the missing quarter-ended September 30, 2026 GAAP diluted EPS amount. EPS-labelled rows in the growth sections are growth measures, not a quarterly EPS statement. The addendum's **USD0.17/share** comes from Exhibit 99.1 to accession **0001493152-26-051832**, saved line 179.
- SUNE's C7 ratio basis, E17 inference and S3 market-source verification remain open. A WFCF export does not resolve those SUNE items.

[Existing audit](../../../audits.md). [Dated Missing-items addendum](HISTORICAL_MISSING_ITEMS_ADDENDUM_20261203.md). [Source hash and calculation record](WFCF_RATIOS_EXPORT_RECONCILIATION_20261203.json).
