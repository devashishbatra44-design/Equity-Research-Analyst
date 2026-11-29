# Week 4 Independent FDXF Investor Worksheet Review

Reviewer: Shivani Rathi (`shivanirathipurdue`)

Issue: #4

Review date: November 29, 2026.

Base commit: `main` at `6f2c30bcd5ea7dc20ae32173b66254f6171553b6` (`Merge pull request #8 from devashishbatra44-design/review/week4-jeenay-reproducibility`).

Review branch: `review/week4-shivani-worksheet`

Conclusion: **Verified with analytical and metadata findings.** All recomputed arithmetic in `worksheet.md`, `calculations.json`, and `worksheet.json` matches the cited rules and saved inputs, the full offline suite (`193 passed`) and clean numeric hook (`exit 0`) pass, and the seeded-copy hook refuses tampered output (`L051_T01`, worksheet line 51). Independent cross-checking against the saved 10-K, 10-Q, 8-K, and audit files identified three substantive analytical notes and four minor provenance/metadata discrepancies documented in Sections 6 and 7.

---

## 1. Scope and Files Reviewed

Run folder reviewed: `week04/runs/worksheet_FDXF_20261120_023851/`

- `worksheet.md` (80 lines) and `worksheet.json` (1,497 lines)
- `worksheet_inputs.json`, `worksheet_input_provenance.json`, `calculations.json`, and `frozen_numeric_config.json`
- `HUMAN_WORKSHEET_CONFIG.md`, `facts.md`, `market_summary.json`, `ownership_audit.json`, `persona_output.md`, and `source_manifest.md`
- `evidence/form4_f3_audit.json` and `evidence/official_close_f1_audit.json`
- Saved normalized SEC filings under `filings/`:
  - Form 10-K (`0001628280-26-053359`): `fdxf_10k_20260531_000162828026053359.normalized.txt`
  - Form 10-Q (`0001628280-26-068246`): `fdxf_10q_20260930_000162828026068246.normalized.txt`
  - Parent completion Form 8-K (`0001104659-26-068519`): `fdx_completion_8k_primary_000110465926068519.normalized.txt`
  - Final Information Statement, 8-K Exhibit 99.1 (`0001104659-26-060223`): `final_information_statement_000110465926060223.normalized.txt`

No API keys, `.env` files, or raw Capital IQ exports were added or accessed. All licensed Capital IQ exports remain outside the repository.

---

## 2. Course Owner Cash Flow Verification (FY 2026 Ended May 31, 2026)

Per `HUMAN_WORKSHEET_CONFIG.md` lines 15–19, the primary course calculation uses the audited fiscal year ended May 31, 2026 with formula `after-tax earnings + depreciation - capital expenditures`:

| Component | Worksheet Value | Unit | Period | Cited Filing Source & Saved Line | Independent Check |
|---|---:|---|---|---|---|
| Reported after-tax earnings (Net income) | `655` | USD millions | FY ended 2026-05-31 | Form 10-K (`0001628280-26-053359`), Consolidated Statements of Income line `1583` (`$ 655`) & Cash Flows line `1625` | **Match** |
| Depreciation and amortization (Cash Flow add-back) | `449` | USD millions | FY ended 2026-05-31 | Form 10-K (`0001628280-26-053359`), Consolidated Statements of Cash Flows line `1632` (`449`) | **Match** *(see Section 6.1 regarding `512` on Income Statement)* |
| Capital expenditures | `379` | USD millions | FY ended 2026-05-31 | Form 10-K (`0001628280-26-053359`), Consolidated Statements of Cash Flows line `1699` (`( 379 )`) | **Match** |
| **Course owner cash flow** | **`725`** | **USD millions** | **FY ended 2026-05-31** | `655 + 449 - 379 = 725` | **Exact** |

---

## 3. Debt-Interest Treatment & Adjusted Sensitivity Verification

`worksheet.md` lines 52–55 compute a separate adjusted valuation owner-cash-flow sensitivity:

| Step / Input | Worksheet Value | Unit | Period | Cited Source & Saved Line | Recomputed Arithmetic |
|---|---:|---|---|---|---|
| One-time separation and other costs | `492` | USD millions | FY ended 2026-05-31 | Form 10-K (`0001628280-26-053359`), MD&A line `866` (`$492 million`) & Income Statement line `1533` | **Match** |
| Effective tax rate | `25.900%` (`0.259`) | decimal rate | FY ended 2026-05-31 | Form 10-K (`0001628280-26-053359`), MD&A Income Taxes line `1038` (`25.9%`) | **Match** |
| After-tax one-time cost add-back | `364.572` | USD millions | FY ended 2026-05-31 | `492 * (1 - 0.259)` | **Exact (`364.572`)** |
| Adjusted OCF before new-debt interest | `1,089.572` | USD millions | FY ended 2026-05-31 | `725 + 364.572` | **Exact (`1,089.572`)** |
| Post-spin quarterly interest expense | `55` | USD millions | Three months ended 2026-09-30 | Form 10-Q (`0001628280-26-068246`), Condensed Consolidated Statements of Income line `322` (`( 55 )`) | **Match** *(4-month col line `326` is `( 73 )`)* |
| Annualized after-tax post-spin interest | `163.020` | USD millions | Annualized (4 quarters) | `55 * 4 * (1 - 0.259) = 220 * 0.741` | **Exact (`163.020`)** |
| **Valuation owner-cash-flow sensitivity** | **`926.552`** | **USD millions** | **Adjusted sensitivity** | `1,089.572 - 163.020` | **Exact (`926.552`)** |

See Sections 6.2 and 6.3 for important analytical observations regarding using `926.552` as the valuation base and unadjusted pre-spin related-party interest income (`351 USD millions`).

---

## 4. Valuation Cases (`10.00x`, `14.00x`, `18.75x`, `28.00x`), Close Comparison, Liquidity & Conviction

Frozen configuration inputs verified against `frozen_numeric_config.json` and `HUMAN_WORKSHEET_CONFIG.md`:
- Valuation multiples: Stress `10.00x`, Low `14.00x`, Mid `18.75x`, High `28.00x`
- Intended purchase size: `500,000 USD` | Maximum fraction: `5.00%` of median daily dollar volume (`>= 10,000,000 USD` required)
- Diluted denominator: `149.9 million shares` (Form 10-Q `0001628280-26-068246`, Condensed Consolidated Statements of Income lines `393` & `395`: `149.9`; consistent with cover-page `149,521,266` actual shares at `2026-10-27`, line `61`, plus ~`0.4 million` dilutive awards per `HUMAN_WORKSHEET_CONFIG.md` line 52).

### 4.1 Valuation Multiples Recomputed on `926.552 USD millions` Sensitivity

| Case | Frozen Multiple | Total Equity Value (`USD millions`) | Exact Per Diluted Share (`USD`) | Worksheet Printed Value (`USD/sh`) | Check |
|---|---:|---:|---:|---:|---|
| Stress | `10.00x` | `9,265.52000` | `61.811341` | `61.81` | **Exact** |
| **Low (Deciding)** | **`14.00x`** | **`12,971.72800`** | **`86.535877`** | **`86.54`** | **Exact** |
| Mid | `18.75x` | `17,372.85000` | `115.896264` | `115.90` | **Exact** |
| High | `28.00x` | `25,943.45600` | `173.071755` | `173.07` | **Exact** |

*(Cross-check: using the `725 USD millions` course OCF at `14.00x / 149.9M` would yield `67.71 USD/sh`, which is lower than `86.54` and leaves the `less` judgment unchanged.)*

### 4.2 Official Close, Market Cap, Liquidity, View, and Conviction

| Metric | Worksheet Value | Unit / Period | Source Verified | Independent Check |
|---|---|---|---|---|
| Official close | `126.58` | USD per share (`2026-11-19`) | `market_summary.json` line `13` (Nasdaq official historical endpoint) | **Match** |
| Point-in-time shares | `149.521266` | million shares (`2026-10-27`) | Form 10-Q (`0001628280-26-068246`), cover page line `61` (`149,521,266`) | **Match** |
| Market value | `18,926.40` | USD millions (`2026-11-19`) | `126.58 * 149.521266 = 18,926.40185` | **Exact** |
| Valuation gap (`Low - Close`) | `-40.04` (`40.04 below`) | USD per share (`2026-11-19`) | `86.535877 - 126.58 = -40.044123` | **Exact** |
| Median daily dollar volume | `149,976,756.72` | USD per day (`2026-10-09`–`2026-11-19`, 30 sessions) | `market_summary.json` lines `8, 11–12, 15` | **Match** |
| Purchase % of median volume | `0.3334%` | percent (`<= 5.00%` limit) | `(500,000 / 149,976,756.72) * 100 = 0.333385%` | **Exact (`passes`)** |
| **Judgment & Conviction** | **`less` / `low`** | — | Per `HUMAN_WORKSHEET_CONFIG.md` lines `57–60`: close (`126.58`) > low (`86.54`) -> fails valuation test -> `less`, conviction `low` | **Rule-compliant** |

---

## 5. Offline Test Suite and Numeric-Hook Verification

Environment: Windows 11, fresh `.venv` using Python `3.12.14`, `crewai 1.9.3`, `openai 1.83.0`, `pytest 8.4.2`, `equity-research-crewai 0.1.0`.

1. **Full offline test suite**:
   ```powershell
   $env:PYTHONPATH=".;week01"
   .venv\Scripts\python.exe -m pytest -q
   ```
   Result: **`193 passed in 324.17s (0:05:24)`**. Zero failures and zero errors.

2. **Clean generic numeric hook**:
   ```powershell
   $env:PYTHONPATH="equity_research_crewai\src"
   .venv\Scripts\python.exe -m equity_research_crewai.numeric_hook_runner
   ```
   Result: **`exit 0`, no output (silent pass)**.

3. **Seeded negative-hook test (pytest + isolated temporary copy)**:
   - Pytest case:
     ```powershell
     $env:PYTHONPATH=".;week01"
     .venv\Scripts\python.exe -m pytest -q equity_research_crewai/tests/test_numeric_hook.py::test_seeded_copy_of_saved_worksheet_is_refused
     ```
     Result: **`1 passed in 1.03s`**.
   - Direct `verify_file()` check on a temporary copy where line 51 `= 725 USD millions` was mutated to `= 726 USD millions`:
     ```text
     ok= False
     L051_T01: token is absent from the saved worksheet line
     worksheet line 51: unclassified numeric token '726'
     ```
   - Original saved files remained untouched (`git status --short` clean).

4. **Secret scan on `week04`**:
   Scanned all tracked files under `week04/` for key/token patterns. Zero actual keys or secrets found (the only two pattern hits are the documented regex example strings in `week04/team_reviews/JEENAY_REPRODUCIBILITY_REVIEW.md`).

---

## 6. Analytical Findings & Calculation Notes

1. **D&A discrepancy between 10-K Cash Flows (`449`) and Income Statement (`512`)**:
   - `worksheet.md` line 49 uses `449 USD millions` from the FY 2026 Consolidated Statements of Cash Flows (saved line `1632`, documented in `facts.md` `F032`).
   - On the FY 2026 Consolidated Statements of Income (`fdxf_10k` line `1521`) and MD&A table (line `907`), "Depreciation and amortization" expense is **`512 USD millions`** (`$63 million` higher). Using `449` from Cash Flows is standard and conservative (`725` vs `788 USD millions`), but the `$63 million` line difference is not disclosed in `worksheet.md`.

2. **Valuation multiples use sensitivity OCF (`926.552`) rather than primary course OCF (`725`)**:
   - `HUMAN_WORKSHEET_CONFIG.md` lines 19–20 designate the audited FY 2026 result (`725 USD millions`) as the primary owner-cash-flow calculation and state to deduct recurring standalone costs only when quantified while disclosing one-time costs separately.
   - `worksheet.md` computes all valuation multiples (`10.00x`–`28.00x`) on the `926.552 USD millions` adjusted sensitivity rather than `725 USD millions`. While `worksheet.md` line 55 clearly discloses *"This is separate from the 725 USD million course result"*, readers should note that applying `14.00x` to `725 USD millions` yields `$67.71/sh` rather than `$86.54/sh`.

3. **Unadjusted pre-spin related-party interest income (`351 USD millions`) in the `926.552` sensitivity**:
   - FY 2026 Net Income (`655 USD millions`, `10-K` line `1583`) includes **`351 USD millions` pre-tax** (`260.091 USD millions` after the `25.9%` effective tax rate) of **Related party interest income** from FedEx (`10-K` line `1550`).
   - Post-spin Form 10-Q (`lines 315–316`) confirms related-party interest income dropped to **`—` (`$0`)** for both the three and four months ended September 30, 2026.
   - The `926.552 USD millions` sensitivity adds back post-tax separation costs (`+364.572`) and deducts annualized post-spin interest expense (`-163.020`), **without removing the non-continuing `260.091 USD millions` after-tax related-party interest income** (and while recurring incremental standalone costs remain `not known`, `F018`). Thus `926.552` is an upper-bound sensitivity; removing related-party interest income would reduce sensitivity OCF to `666.461 USD millions` (`$62.25/sh` at `14.00x`), further reinforcing the `less` view and `low` conviction.

---

## 7. Provenance, Period, Units, and Metadata Discrepancies

Every material financial claim in `worksheet.md` maps cleanly to `worksheet_input_provenance.json`, `worksheet.json`, and `facts.md`, with four minor documentation discrepancies for Devashish to consider:

1. **Ownership-audit date range mismatch (`worksheet.md` lines 43–44 vs `facts.md` `F026–F027`)**:
   - `worksheet.md` lines 43–44 cite `period: 2026-06-01 through 2026-11-22` (matching `ownership_audit.json` lines `4–5`).
   - `facts.md` lines 30–31 cite `period: 2026-06-01 through 2026-08-30` (matching `evidence/form4_f3_audit.json` lines `240–241`). Both windows cover the same `34` filings and `0` code-P purchases, so no numerical impact occurs, though the cited period strings disagree.
2. **Term-loan wording (`worksheet.md` line 26)**:
   - Line 26 reads `Term loan issued: 600 USD millions | period: before 2026-06-01`. Form 10-Q Note 7 (`lines 1218–1222`) describes a `$0.6 billion three-year delayed draw term loan`, and Note 7's debt table (`lines 1170–1174`) shows carrying values of `$599 million` at May 31, 2026 and `$499 million` at September 30, 2026 (reflecting `$100 million` repaid post-spin). Stating `"facility drawn / issued"` and the `$499M` Sep 30 balance would be slightly more exact.
3. **Generic `"cited section"` text in `worksheet.md`**:
   - Lines 15–20, 25–31, 33–34, 42, 48–50, 53, and 59 write `"cited section"` instead of the named filing section, though the exact section names and saved line numbers are recorded in `facts.md` and `worksheet_input_provenance.json`.
4. **Minor unit/period formatting in `worksheet.md` lines 52 & 55**:
   - Line 52 omits an explicit `| period: fiscal year ended 2026-05-31` label on the line itself, and line 55 writes `"725 USD million"` instead of `"725 USD millions"`.

---

## 8. Final Assessment

All core arithmetic, frozen rules, market-data cross-checks, and numeric-hook enforcement for `week04/runs/worksheet_FDXF_20261120_023851/` are **verified**. The `"less"` price view (`$86.54 < $126.58`) and `"low"` conviction rating are solidly supported and hold under both the `$725M` course OCF and the `$926.552M` sensitivity (and become even stronger after accounting for non-continuing related-party interest income).

This is an academic learning exercise, not financial advice.
