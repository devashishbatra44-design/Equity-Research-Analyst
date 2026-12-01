# Valuation-period basis correction

Status: implementation and offline checks complete locally; fresh company acceptance and independent financial review remain pending.

The data layer now extracts full-year release GAAP diluted EPS only when an explicit completed fiscal-year date, aligned FY table columns, a GAAP results block and matching SEC accession/URL support the value. It does not annualize quarterly EPS or use adjusted EPS. Conflicting or missing newer full-year values leave the selected P/E unavailable. An older 10-K multiple stays separately labeled rather than silently becoming the current release valuation.

`calculations.json:price_to_earnings` records the selected denominator, period, source lines, accession and basis. `price_to_earnings_10k` retains the annual 10-K comparison. The eight annual core claims still use the saved 10-K facts. Neither multiple is labeled TTM. The Financial Analyst handoff and source/audit renderers now use the selected calculation's denominator and period, instead of placing the old EPS beside a new ratio.

Step 6 refreshes these two calculations after extracting the release, before model calls. It preserves other saved calculations. Missing price and zero EPS remain unavailable. Negative EPS arithmetic is labeled economically non-meaningful. A claimed completed year after the filing date is refused.

## Read-only AMAT snapshot check

Input snapshot: `week05/runs/desk_AMAT_20261129_151825`. No saved report, fact or calculation file was changed.

| Basis | GAAP diluted EPS, USD/share | Fiscal year end | Derived P/E using the same saved price input |
|---|---:|---|---:|
| Saved 10-K | 8.66 | October 26, 2025 | 43.99x |
| Newer full-year release | 12.62 | October 25, 2026 | 30.19x |

The annual source is 10-K accession `0001628280-25-056742`, `facts.json:diluted_eps`. The release source is 8-K accession `0001628280-26-073360`, Exhibit 99.1, Results Summary: saved header line 45 and diluted-EPS line 51. The detailed income-statement EPS row at line 166 agrees. [SEC release](https://www.sec.gov/Archives/edgar/data/6951/000162828026073360/exhibit991q42026earningsre.htm).

The share-price input remains in the original saved manifest and is not reproduced here. The old division was arithmetically valid for its older denominator. The correction makes the valuation-period choice explicit and selects the supported newer full-year basis for new runs. This check is not a fresh desk run or an endorsement of the old report.

## Validation and limits

Local environment: Python 3.12.10, installed CrewAI 1.9.3, macOS Intel. Full suite: **299 passed in 159.08 seconds** with external network access blocked and the standard-library local socket-pair allowance. Thirteen targeted valuation tests cover column selection, non-GAAP exclusion, ambiguity, missing provenance, zero/negative EPS, missing price, quarter-only releases, same-period filings, future completed-year refusal, source notes and Step 6 refresh.

Native Windows/Linux CrewAI 1.15.45 CI passed at `c4545cbe026c815c8fca29e8d1231065e6cc208b`: 299 tests on each platform, clean dependency checks and passing saved numeric hooks. Linux: 34.40 seconds. Windows: 40.76 seconds. [CI result](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46667920897). This validates deterministic controls, not fresh company evidence or independent financial acceptance.

The release parser intentionally supports explicit FY tables. Other layouts remain unavailable when the new annual period is known but EPS cannot be verified. It does not claim universal table extraction or a reconciled TTM measure. Fresh NVDA/AMAT/FDXF evidence, human-approved inputs and independent filing/replay checks remain required.
