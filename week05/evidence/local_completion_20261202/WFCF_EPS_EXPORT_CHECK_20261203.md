# WFCF EPS export check

Prepared December 3, 2026, with OpenAI Codex assistance. This is a read-only comparison of the new export with the already saved filings. It does not record a new human confirmation or change the historical audit.

User-supplied file: `Where Food Comes From Inc NasdaqCM WFCF Financials.xls`, kept in Downloads. The `Income Statement` sheet identifies **Capital IQ & Proprietary Data** as the source. Amounts are in millions except per-share items. EPS values below are **USD per share**, not USD millions.

| Measure | Period | USD/share | Source |
|---|---|---:|---|
| Annual diluted EPS | Year ended December 31, 2025 | 0.30 | Export Income Statement!F67; period in F15. Matches 10-K accession 0001493152-26-008155, saved line 1946 |
| LTM diluted EPS | Twelve months ended September 30, 2026 | 0.22 | Export Income Statement!G67; LTM label in G15. This is not Q3 EPS |
| Q3 GAAP diluted EPS | Three months ended September 30, 2026 | 0.17 | Exhibit 99.1 to 8-K accession 0001493152-26-051832, saved line 179; period header at lines 152–153 |

The exported EPS column is annual/LTM. It does not supply a separate Q3 2026 diluted EPS column. Do not substitute the LTM value or subtract rounded annual/LTM EPS figures to estimate the quarter.

The quarter's reported net income is **USD825 thousand** and its weighted-average diluted share count is **4,986 thousand shares**. Dividing gives approximately **USD0.16546/share**, which rounds to the filed **USD0.17/share**. The filed per-share row is the controlling figure. Sources: Exhibit 99.1, lines 176, 179 and 182.

## Effect on the missing claim

No additional export is needed to fill the WFCF Q3 EPS addition. The [dated addendum](HISTORICAL_MISSING_ITEMS_ADDENDUM_20261203.md) already states **USD0.17/share** with the correct filing and period. The original selected historical report omitted that claim, so its Missing mark remains. This later evidence cannot alter what the original report contained.

The export's `Diluted EPS Excl. Extra Items` and `Normalized Diluted EPS` rows use other labels. They do not replace the filed GAAP diluted EPS row.

[Saved release](../../../outputs/FIN67110_Fresh_Desk_2026-12-02/historical_audit_sources/WFCF/exhibit-99-1.txt). [Saved annual filing](../../../outputs/FIN67110_Fresh_Desk_2026-12-02/historical_audit_sources/WFCF/10-k.txt). [Source hash and typed-cell record](WFCF_EPS_EXPORT_CHECK_20261203.json).
