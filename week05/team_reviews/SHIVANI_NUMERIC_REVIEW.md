# Week 5 Worksheet and Numeric-Control Review

Reviewer: Shivani Rathi (`shivanirathipurdue`), worksheet and numeric-control reviewer (**Role confirmed: I confirm**)

Issue: #6 (PR #11 — **keep OPEN** pending Jason's fresh CrewAI `1.15.45` `AMAT` and `FDXF` runs on Issue #7)

Review date: November 30, 2026

Commits reviewed:
- Rewritten `main`: `4914ffe`
- Review branch (`review/week5-shivani-numeric`): `14a9d68`
- Partner run branch inspected (`origin/jason-crewai-run-20261130`): `3cdb02d`

Summary status: **COMPLETE for the published Lab 09 `NVDA` and `AMAT` joined-desk runs on `origin/jason-crewai-run-20261130` (`3cdb02d`) and the `SUNE` worksheet/numeric-control scope; PR #11 remains OPEN** pending Jason (`@jasonliao89`) supplying his fresh CrewAI `1.15.45` `AMAT` and `FDXF` runs on Issue #7.

---

## 1. Issue #6 & PR #11 Requirements Status

| Requirement | Status | Notes |
|---|---|---|
| Confirm proposed role (`worksheet and numeric-control reviewer`) | **Confirmed (`I confirm`)** | Replied on Issue #6 and documented here. |
| Audit partner-selected Lab 09 `NVDA` run (`desk_NVDA_20261129_154402`) | **Complete** | Spot-checked against saved filings (`10-k.txt`, `exhibit-99-1.txt`), clean & seeded `numeric_hook` verified (Section 2). |
| Audit partner-selected Lab 09 `AMAT` run (`desk_AMAT_20261129_151825`) | **Complete** | Spot-checked against saved filings (`10-k.txt`, `exhibit-99-1.txt`), `calculations.json` P/E noted, clean & seeded `numeric_hook` verified (Section 3). |
| Scope `SUNE` review strictly & disclose raw run remediation | **Complete** | Signed off **only** on worksheet & numeric-control verification; raw Advisor/Manager failure and human correction explicitly disclosed (Section 4). |
| Evaluate run-folder contract parity & Lab 09 numeric-control gaps | **Complete** | Audited 28-file run structure against `week05/ONE_DESK_FILE_CONTRACT.md` and `numeric_claims: []` behavior (Section 5). |
| Jason's fresh CrewAI `1.15.45` `AMAT` & `FDXF` runs (Issue #7) | **Pending (`@jasonliao89`)** | **Blocking PR #11 merge** — keep PR #11 OPEN until fresh `AMAT` & `FDXF` evidence is posted on Issue #7. |

---

## 2. Lab 09 Audit — `NVDA` (`week05/runs/desk_NVDA_20261129_154402/`)

Run folder inspected on `3cdb02d`: `week05/runs/desk_NVDA_20261129_154402/` (`one_desk_manifest.json` references `source_run: week05/runs/desk_NVDA_20261129_152238`).

- **Report filings header (`report.md` line 1)**:
  `Filings read: 10-K accession 0001045810-26-000021; 10-Q accession 0001045810-26-000075; 8-K accession 0001045810-26-000088.`
- **Non-spinoff & worksheet handling (`worksheet.md`)**:
  - Line 3: `Spin-off registry sections: not applicable.`
  - Line 5: `Owner cash flow: not known because a prepared, human-frozen worksheet was not supplied.`
  - Lines 7, 9, 11: `Liquidity: not computed.`, `Release view: not computed.`, `Deciding number: not computed.`
  - Line 13: `The fixed agent-team report remains available and the desk verifier still controls its financial claims.`

### 2.1 `NVDA` Filing Spot-Checks (Source, Period, Units, Form, Accession, Saved Line)

| Metric | Saved Value | Units | Period | Form & Accession | Saved Filing Line | Verification |
|---|---|---|---|---|---|---|
| Revenue | `215,938` | USD millions | FY ended `2026-01-25` | Form 10-K (`0001045810-26-000021`) | `10-k.txt` line `2123`: `Revenue \| $ \| 215,938 \| $ \| 130,497 \| $ \| 60,922` | **Match** |
| Operating income | `130,387` | USD millions | FY ended `2026-01-25` | Form 10-K (`0001045810-26-000021`) | `10-k.txt` line `2130`: `Operating income \| 130,387 \| 81,453 \| 32,972` | **Match** |
| Net income | `120,067` | USD millions | FY ended `2026-01-25` | Form 10-K (`0001045810-26-000021`) | `10-k.txt` line `2137`: `Net income \| $ \| 120,067 \| $ \| 72,880 \| $ \| 29,760` | **Match** |
| Diluted EPS | `$4.90` | USD / share | FY ended `2026-01-25` | Form 10-K (`0001045810-26-000021`) | `10-k.txt` line `2140`: `Diluted \| $ \| 4.90 \| $ \| 2.94 \| $ \| 1.19` | **Match** |
| Quarterly revenue (Q3) | `115,844` | USD millions | Quarter ended `2026-10-25` | Form 8-K Ex 99.1 (`0001045810-26-000088`) | `exhibit-99-1.txt` line `145`: `Revenue \| $ \| 115,844 \| $ \| 57,006 \| $ \| 293,681 \| $ \| 147,811` | **Match** |
| Quarterly GAAP / non-GAAP diluted EPS (Q3) | `$2.70` / `$2.68` | USD / share | Quarter ended `2026-10-25` | Form 8-K Ex 99.1 (`0001045810-26-000088`) | `exhibit-99-1.txt` line `14`: `GAAP and non-GAAP earnings per diluted share were $2.70 and $2.68, respectively.` | **Match** |

### 2.2 `NVDA` Verifier & Numeric-Hook Results

- **Team report verifier summary**: `Code-checked claims: 69. Wrong: 0. Unsupported: 0. Missing: 0. Not in filings: 0.`
- **Clean `numeric_hook` & saved `hook_result.json`**: `{"ok": true, "errors": []}` (`ok=True`, `errors=()`, `claims_count=0`).
- **Seeded-error refusal test** (temporary copy changing `worksheet.md` line 5 to `Owner cash flow: 123 USD millions; not known`):
  ```text
  ok=False
  errors=("worksheet line 5: unclassified numeric token '123'",)
  ```

---

## 3. Lab 09 Audit — `AMAT` (`week05/runs/desk_AMAT_20261129_151825/`)

Run folder inspected on `3cdb02d`: `week05/runs/desk_AMAT_20261129_151825/`.

- **Manifest provenance observation**: `one_desk_manifest.json` records a machine-local `source_run` path (`/Users/devashish/Desktop/The Boss DB/week02/runs/APPLIED_MATERIALS_INC_DE_AMAT_20261129_151607`), which is non-portable across team machines.
- **Report filings header (`report.md` line 1)**:
  `Filings read: 10-K accession 0001628280-25-056742; 10-Q accession 0001628280-26-058235; 8-K accession 0001628280-26-073360.`
- **Non-spinoff & worksheet handling (`worksheet.md`)**:
  - Line 3: `Spin-off registry sections: not applicable.`
  - Line 5: `Owner cash flow: not known because a prepared, human-frozen worksheet was not supplied.`
  - Lines 7, 9, 11: `Liquidity: not computed.`, `Release view: not computed.`, `Deciding number: not computed.`
  - Line 13: `The fixed agent-team report remains available and the desk verifier still controls its financial claims.`

### 3.1 `AMAT` Filing Spot-Checks (Source, Period, Units, Form, Accession, Saved Line)

| Metric | Saved Value | Units | Period | Form & Accession | Saved Filing Line | Verification |
|---|---|---|---|---|---|---|
| Net revenue | `28,368` | USD millions | FY2025 ended `2025-10-26` | Form 10-K (`0001628280-25-056742`) | `10-k.txt` line `2425`: `Net revenue \| $ \| 28,368 \| $ \| 27,176 \| $ \| 26,517` | **Match** |
| Income from operations | `8,289` | USD millions | FY2025 ended `2025-10-26` | Form 10-K (`0001628280-25-056742`) | `10-k.txt` line `2434`: `Income from operations \| 8,289 \| 7,867 \| 7,654` | **Match** |
| Net income | `6,998` | USD millions | FY2025 ended `2025-10-26` | Form 10-K (`0001628280-25-056742`) | `10-k.txt` line `2439`: `Net income \| $ \| 6,998 \| $ \| 7,177 \| $ \| 6,856` | **Match** |
| Diluted EPS (FY2025) | `$8.66` | USD / share | FY2025 ended `2025-10-26` | Form 10-K (`0001628280-25-056742`) | `10-k.txt` line `2442`: `Diluted \| $ \| 8.66 \| $ \| 8.61 \| $ \| 8.11` | **Match** |
| Q4 / FY26 Revenue | `10,409` (Q4) / `34,446` (FY26) | USD millions | Q4 & FY ended `2026-10-25` | Form 8-K Ex 99.1 (`0001628280-26-073360`) | `exhibit-99-1.txt` line `148`: `Revenue \| $ \| 10,409 \| $ \| 6,800 \| $ \| 34,446 \| $ \| 28,368` | **Match** |
| Q4 / FY26 Diluted EPS | `$3.40` (Q4) / `$12.62` (FY26) | USD / share | Q4 & FY ended `2026-10-25` | Form 8-K Ex 99.1 (`0001628280-26-073360`) | `exhibit-99-1.txt` line `166`: `Diluted \| $ \| 3.40 \| $ \| 2.38 \| $ \| 12.62 \| $ \| 8.66` | **Match** |

*(Derived multiple in `calculations.json`: `price_to_earnings` uses FY2025 diluted EPS `$8.66`: `380.95 / 8.66 = 43.9896`.)*

### 3.2 `AMAT` Verifier & Numeric-Hook Results

- **Team report verifier summary**: `Code-checked claims: 88. Wrong: 0. Unsupported: 0. Missing: 0. Not in filings: 0.`
- **Clean `numeric_hook` & saved `hook_result.json`**: `{"ok": true, "errors": []}` (`ok=True`, `errors=()`, `claims_count=0`).
- **Seeded-error refusal test** (temporary copy changing `worksheet.md` line 5 to `Owner cash flow: 123 USD millions; not known`):
  ```text
  ok=False
  errors=("worksheet line 5: unclassified numeric token '123'",)
  ```

---

## 4. `SUNE` Worksheet & Numeric-Control Verification (Strictly Scoped)

Runs verified: `week05/runs/live/SUNE_20261121_022515/` and `week05/runs/desk_SUNE_20261124_140000/`.

> **Scope & Remediation Disclosure (explicitly required)**: This sign-off on `SUNE` covers **only** worksheet and numeric-control verification (`worksheet.md`, `worksheet.json`, and `numeric_hook`). It does **not** certify an autonomous end-to-end passing agent-team run: per `week05/runs/live/SUNE_20261121_022515/REPORT_CORRECTION.md` and `WORKSHEET_CONFIG_TIMING_DISCLOSURE.md`, in the raw agent records (`node_records.json` / `manager_review.json`), the Advisor recommended `Sell`, the Manager status was `failed_after_one_retry`, the final `live_report.md` / `report.md` is a **human-audited correction** verifying 32 claims, and the worksheet config was recorded **post-run**.

### 4.1 Filing Spot-Checks (`SUNE`, Source, Period, Units, Form, Accession)

| Item | Worksheet Value | Units | Period | Form & Accession | Saved Filing Line & Verification |
|---|---|---|---|---|---|
| Depreciation and amortization | `2.503115` | USD millions | FY ended `2025-12-31` | Form 10-K (`0000022701-26-000003`) | `10-k.txt` line `2909`: `Depreciation and amortization \| 2,503,115` (`USD`) — **Match** |
| Shares outstanding | `6.513108` | million shares | `2026-08-05` | Form 10-Q (`0000022701-26-000010`), cover page | `10-q.txt` line `1205`: `Outstanding at August 5, 2026 \| 6,513,108` — **Match** |
| Quarterly revenue | `11.20` | USD millions | Quarter ended `2026-09-30` | Form 8-K Ex 99.1 (`0001213900-26-122794`) | `exhibit-99-1.txt` line `112`: `Consolidated revenue was $11.20 million` — **Match** |
| Quarterly net loss | `11.82` | USD millions | Quarter ended `2026-09-30` | Form 8-K Ex 99.1 (`0001213900-26-122794`) | `exhibit-99-1.txt` line `115`: `Net loss was $11.82 million` — **Match** |
| Cash | `2.79` | USD millions | `2026-09-30` | Form 8-K Ex 99.1 (`0001213900-26-122794`) | `exhibit-99-1.txt` line `124`: `Cash and cash equivalents were $2.79 million` — **Match** |
| Working-capital deficit | `5.35` | USD millions | `2026-09-30` | Form 8-K Ex 99.1 (`0001213900-26-122794`) | `exhibit-99-1.txt` line `124`: `working capital deficit of $5.35 million` — **Match** |
| Operating cash used | `6.54` | USD millions | Nine months ended `2026-09-30` | Form 8-K Ex 99.1 (`0001213900-26-122794`) | `exhibit-99-1.txt` line `124`: `Net cash used in operating activities ... was $6.54 million` — **Match** |
| Loans payable & related interest | `4.98` | USD millions | `2026-09-30` | Form 8-K Ex 99.1 (`0001213900-26-122794`) | `exhibit-99-1.txt` line `125`: `declined to $4.98 million` — **Match** |
| Total liabilities | `22.78` | USD millions | `2026-09-30` | Form 8-K Ex 99.1 (`0001213900-26-122794`) | `exhibit-99-1.txt` line `127`: `Total liabilities were $22.78 million` — **Match** |
| Stockholders' equity | `8.69` | USD millions | `2026-09-30` | Form 8-K Ex 99.1 (`0001213900-26-122794`) | `exhibit-99-1.txt` line `129`: `Stockholders’ equity was $8.69 million` — **Match** |

*(Owner cash flow arithmetic verified: `-10.892833 + 2.503115 - 0.048594 = -8.438312 USD millions`, matching line 42.)*

### 4.2 `SUNE` Numeric-Hook & Seeded Refusal Verification

- **Clean desk hook (`desk_SUNE_20261124_140000`)**: `ok=True`, `errors=()`, `claims_count=92`.
- **Seeded-error refusal test** (temporary copy changing `-8.438312` to `-7.438312` on line 42):
  ```text
  ok=False
  errors=('L042_T04: token is absent from the saved worksheet line', "worksheet line 42: unclassified numeric token '-7.438312'")
  ```

---

## 5. Run-Folder File Contract Audit & Lab 09 Numeric-Control Gaps (`3cdb02d`)

1. **Contract parity against `week05/ONE_DESK_FILE_CONTRACT.md`**:
   - Both `week05/runs/desk_NVDA_20261129_154402/` and `week05/runs/desk_AMAT_20261129_151825/` contain identical 28-file run directories.
   - **Missing 9 contract files** from both Lab 09 runs:
     - `registry.json`
     - `HUMAN_INVESTOR_PERSONA.md`
     - `HUMAN_WORKSHEET_CONFIG.md`
     - `frozen_numeric_config.json`
     - `ownership_audit.json`
     - `market_summary.json`
     - `worksheet_calculations.json`
     - `model_input.md`
     - `persona_output.md`
   - **Retained 4 legacy files** in both Lab 09 runs:
     - `team_report.md`
     - `team_report_source.md`
     - `verifier_input_team_report.json`
     - `verifier_output_team_report.json`
2. **Lab 09 numeric-control gap (`numeric_claims: []`)**:
   - Because no prepared `HUMAN_WORKSHEET_CONFIG.md` / `frozen_numeric_config.json` was supplied for `NVDA` or `AMAT`, both `worksheet.md` files emit `not known` / `not computed` placeholders and zero numeric tokens.
   - As a result, `worksheet.json` has `numeric_claims: []`, and `numeric_hook` passes trivially (`ok=True`, `claims_count=0`) without guarding any financial numbers on those two Lab 09 runs. Numerical accuracy for the `69` (`NVDA`) and `88` (`AMAT`) claims in `report.md` rests solely on the team report verifier (`verifier.py`), whereas `numeric_hook` actively proves line-and-token enforcement when seeded with a numeric token or tested against a full worksheet (`SUNE`, `92` claims).
3. **Non-portable manifest path on `AMAT`**:
   - `week05/runs/desk_AMAT_20261129_151825/one_desk_manifest.json` records `source_run: /Users/devashish/Desktop/The Boss DB/week02/runs/APPLIED_MATERIALS_INC_DE_AMAT_20261129_151607`, which is not resolvable on other team workstations.

---

## 6. Checks Executed on `3cdb02d` (CrewAI `1.15.45` Environment)

- `PYTHONPATH=equity_research_crewai\src .venv\Scripts\python.exe -m equity_research_crewai.numeric_hook_runner`: **`exit 0`** (silent pass across all `week*/runs/**/worksheet.json`).
- Targeted desk tests (`pytest -q equity_research_crewai/tests/test_one_desk.py`): **`11 passed in 23.71s`**.
- Targeted numeric-hook & provenance tests (`pytest -q equity_research_crewai/tests/test_numeric_hook.py tests/test_report_provenance.py`): **`30 passed in 3.61s`**.

---

## 7. Open Gate Before Merging PR #11

- **Jason (`@jasonliao89`) fresh CrewAI `1.15.45` `AMAT` & `FDXF` runs (Issue #7)**: Not yet supplied on Issue #7 (PR #12 still carries pre-rewrite history and requested changes). **PR #11 should remain OPEN** until Jason supplies fresh CrewAI `1.15.45` evidence for `AMAT` and `FDXF` and Issue #7 is cleared.

This is an academic learning exercise, not financial advice.
