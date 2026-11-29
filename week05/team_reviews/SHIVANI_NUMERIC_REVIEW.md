# Week 5 Worksheet and Numeric-Control Review

Reviewer: Shivani Rathi (`shivanirathipurdue`), worksheet and numeric-control reviewer (**Role confirmed: I confirm**)

Issue: #6

Review date: November 29, 2026.

Base commit: `main` at `6f2c30bcd5ea7dc20ae32173b66254f6171553b6`.

Review branch: `review/week5-shivani-numeric`

Status: **BLOCKED for Lab 09 (`NVDA` and `AMAT`).** Group 7 assigned NVIDIA (`NVDA`) and Applied Materials (`AMAT`) in person for the Lab 09 test, as noted in Issue #6. However, neither run folder exists on `main` at `6f2c30b`, so the `NVDA` and `AMAT` worksheet and numeric-hook reviews cannot be completed or approved yet. Consistent with Issue #5 (`JEENAY_REPLAY_REVIEW.md`), this review documents the verified numeric-control method on the committed Week 5 live run (`SUNE`) and lists the pending requirements for `NVDA` and `AMAT`.

---

## 1. Issue #6 Requirements Status

| Requirement | Status | Notes |
|---|---|---|
| Confirm proposed role (`worksheet and numeric-control reviewer`) | **Confirmed (`I confirm`)** | Also reply on Issue #6 after repository invitation acceptance. |
| Review worksheet & numeric-hook output for `NVDA` | **Blocked** | `NVDA` Lab 09 run folder is not yet committed to `main`. |
| Review worksheet & numeric-hook output for `AMAT` | **Blocked** | `AMAT` Lab 09 run folder is not yet committed to `main`. |
| Spot-check committed Week 5 live run (`SUNE`) and numeric hook | **Complete** | Verified against saved `10-K`, `10-Q`, and `Exhibit 99.1` (Section 2). |

---

## 2. Committed Week 5 Live Run Verification (`SUNE_20261121_022515`)

Run folder: `week05/runs/live/SUNE_20261121_022515/`

### 2.1 Filing Spot-Checks (Source, Period, Units, Form, Accession)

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

### 2.2 Numeric-Hook & Seeded Refusal Verification on `SUNE`

- **Clean generic numeric hook** (`PYTHONPATH=equity_research_crewai\src .venv\Scripts\python.exe -m equity_research_crewai.numeric_hook_runner`): **`exit 0`, no output (silent pass)**.
- **Seeded negative test** on a temporary copy of `SUNE_20261121_022515` changing `-8.438312` to `-7.438312` on line 42:
  ```text
  SUNE seeded ok= False
  L042_T04: token is absent from the saved worksheet line
  worksheet line 42: unclassified numeric token '-7.438312'
  ```
- **Original files unchanged**: `git status --short` clean before creating this review file.

---

## 3. Ready Checklist for Lab 09 (`NVDA` and `AMAT`)

Once both `NVDA` and `AMAT` Lab 09 run folders (including `worksheet.md`, `worksheet.json`, and saved filing text) are committed to `main`, this review will be updated with:
1. Non-spinoff registry handling (`not applicable` on spinoff sections while equity-research and financial sections complete).
2. At least one spot-checked financial value per company (`NVDA` and `AMAT`) traced to its saved filing with **source, period, units, form, accession, and saved line**.
3. Clean generic numeric hook pass (`exit 0`, silent) and seeded-error refusal verification (reporting failing claim ID and line) for both `NVDA` and `AMAT`.

This is an academic learning exercise, not financial advice.
