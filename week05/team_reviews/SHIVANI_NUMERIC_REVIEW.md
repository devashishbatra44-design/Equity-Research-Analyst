# Week 5 Worksheet and Numeric-Control Review

Reviewer: Shivani Rathi (`shivanirathipurdue`), worksheet and numeric-control reviewer (**Role confirmed: I confirm**)

Issue: #6 (PR #11 — **keep OPEN** pending valid fresh replacement `NVDA`, `AMAT`, and `FDXF` runs and final acceptance)

Review date: December 1, 2026

Commits reviewed:
- Rewritten `main`: `4914ffe`
- Review branch (`review/week5-shivani-numeric`): `85da1fc` -> updated here
- Remediation & handoff branch (`origin/jason-crewai-run-20261130`): `0628c0c` through head `b78d802` (`git diff --stat a114706..b78d802 -- week05/runs` is empty; no new `desk_*` run folders were added)

Summary status: **Control, Windows replay-fix, and source-basis review COMPLETE at `0628c0c` / `b78d802` (`308 passed` natively on Windows, `CrewAI 1.15.45`); fresh-run company acceptance BLOCKED** until valid replacement `NVDA`, `AMAT`, and `FDXF` run folders exist.

---

## 1. Status Against PR #11 & Issue #6 Requirements

| Requirement | Status | Notes |
|---|---|---|
| Retest Windows CRLF replay fix (`4080fb8`) & full offline suite at `0628c0c` / `b78d802` on Windows + CrewAI `1.15.45` | **Complete** | `tools/run_offline_tests.py` passed **308 tests in 417.63s** (`exit 0`); `numeric_hook_runner` exited **`0`** (Section 2). |
| Review one-folder coordinator, `worksheet.json` hash, explicit human-input flags, & spinoff unknown-cost refusal (`93d43c8`..`0628c0c`) | **Complete** | Verified in code and offline tests (Section 2.2). |
| Spot-check `FDXF_FILING_REVIEW_2026-12-01.md` & `VALUATION_BASIS_FIX_2026-12-01.md` against saved filings | **Complete** | Confirmed saved lines, non-addback separation expense, unknown recurring cost, full covenant exceptions, and `AMAT` FY2025 vs FY2026 EPS distinction (Section 3). |
| Audit canonical `verified_report.md` AND `verifier_output.json` + contract parity on existing historical folders (`NVDA`, `AMAT`, `FDXF`, `SUNE`) | **Complete** | Recorded in Sections 4–6; historical folders remain refused on offline replay. |
| Repeat numeric review, filing spot-checks, nonempty `numeric_claims`, contract parity & planted-error refusal on replacement `NVDA`, `AMAT`, and `FDXF` folders | **Blocked** | No replacement run folders exist at `0628c0c` or `b78d802`. Keep PR #11 **OPEN**. |
| Checkpoint 4 role/contribution paragraph in own words (`week05/team_roles/SHIVANI.md`) | **Complete** | Added `week05/team_roles/SHIVANI.md` on `review/week5-shivani-numeric` (Refs #6). |

---

## 2. Native Windows Verification at `b78d802` (`0628c0c` code checkpoint)

Environment: clean detached worktree at `b78d802`, Windows, `CPython 3.12.14`, `crewai==1.15.45`, `pytest==9.2.0`.

### 2.1 Commands & Observed Outputs
- `PYTHONPATH=equity_research_crewai\src .venv\Scripts\python.exe tools/run_offline_tests.py`:
  - Startup socket/DNS guard self-tested and active (`DESK_OFFLINE_TESTS=1`).
  - **`308 passed in 417.63s (0:06:57)`**, **`exit=0`**.
  - Confirms both previously failing Windows CRLF replay tests (`test_offline_replay_preserves_report_inputs_and_never_uses_global_inputs` and `test_full_pipeline_replays_identically_without_another_persona_call`) now pass natively on Windows.
- `PYTHONPATH=.;week01;equity_research_crewai\src .venv\Scripts\python.exe -m equity_research_crewai.numeric_hook_runner`:
  - **`exit=0`** (silent pass across all saved `week*/runs/**/worksheet.json`).

### 2.2 Coordinator & Worksheet Control Checks Verified (`4080fb8` .. `0628c0c`)
1. **Cross-platform report byte parity (`4080fb8`, `one_desk.py:685-698`)**:
   - Replay validates LF-normalized bytes against `_build_report_text`, enforces saved `output_sha256` on `report.md`, and writes new `report.md` and `verified_report.md` using `write_bytes` (UTF-8/LF), resolving the Windows CRLF discrepancy found at `a114706`.
2. **One-folder coordinator (`93d43c8`, `one_desk.py:600-618`)**:
   - `_fresh_agent_run` receives `output_run=str(run.resolve())`, asserts `produced.resolve() == run.resolve()`, removes duplicate legacy outputs via `_remove_duplicate_outputs`, and gates completion through `_team_hook_errors` (checking both `manager_review.json` status `pass`/`passed`/`success` and canonical `verifier_output.json` marks / `verified_report.md`).
3. **`worksheet.json` hash integrity (`9eebe61`, `one_desk.py:567-572, 721-725`)**:
   - `one_desk_manifest.json["output_sha256"]` records SHA-256 digests for `report.md`, `verified_report.md`, `worksheet.md`, `worksheet.json`, and `persona_output.md`, and replay refuses any digest mismatch before assembly.
4. **Explicit human-input selection (`8af8fcd`, `full_worksheet.py`, `one_desk.py:546-547, 764-782`)**:
   - `--persona-file` and `--worksheet-config` are accepted only on fresh runs (`source_run is None`) and copied before execution; supplying them with `--source-run` or `--replay` raises an error so saved evidence cannot be overwritten.
5. **Spinoff unknown-cost refusal (`9eebe61`, `full_worksheet.py:254-257`, `45871eb`, `0628c0c`)**:
   - Saves and validates the Form 10 submission (`form-10.txt`), sets `low_value = mid_value = None` when `spin_status.get("applicable")` is true because recurring standalone costs remain unproven, preserves historical owner cash flow, and leaves normalized valuation / `View:` as `not computed`.

---

## 3. Spot-Check of `FDXF_FILING_REVIEW_2026-12-01.md` & `VALUATION_BASIS_FIX_2026-12-01.md`

Spot-checked directly against the saved UTF-8 filing texts in `week05/runs/desk_FDXF_20261124_130000/` and `week05/runs/desk_AMAT_20261129_151825/`:

### 3.1 `FDXF` Extraction & Expense-Classification Spot-Checks
- **Form 10-K (`0001628280-26-053359`, FY ended May 31, 2026, `desk_FDXF_20261124_130000/10-k.txt`)**:
  - Line `2619`: confirms distribution to FedEx stockholders of record at close of business `May 15, 2026`.
  - Line `1396`: `We incurred costs related to the Spin-Off of $492 million in 2026. These costs consisted of fees for professional services, as well as employee incentive plan amounts...` — verified as reported separation expense, **not** an automatic after-tax one-time addback.
  - Line `1135`: indemnification / assumed-liability wording preserved cleanly.
  - Line `2286`: Credit Facilities negative covenants and exceptions preserved in full (verified `0628c0c` removes the `2,000`-char cap in `spinoff_filing_facts.py` so `[^\n]+` captures the full line).
  - Line `1093`: Tax Matters Agreement Section 355 covenants and exceptions preserved in full (`[^\n]+`).
- **Form 10-Q (`0001628280-26-068246`, period ended Sept 30, 2026, `desk_FDXF_20261124_130000/10-q.txt`)**:
  - Lines `750`, `752`: `FedEx Freight Holding Company, Inc.`, `May 15, 2026` record date, completed `June 1, 2026` distribution.
  - Lines `973`, `982`, `983`: debt schedule `(in millions)` shows `Total unsecured debt | 4,166` and `Finance lease liabilities | 255` (liability balance, not lease additions).
  - Line `1102`: net pension liabilities `22` million USD.
  - Lines `1171`, `1174`: transition-services expense `30` million USD (`Four months ended September 30, 2026`).
  - Lines `1298`, `1300`: transition services / standalone public-company cost disclosure remains qualitative; recurring annual standalone cost stays **not known** and four-month expenses are not annualized.
  - Line `1411`: transition-period separation and other costs `$127 million` (four months ended Sept 30, 2026; `$105 million` Q3).
  - Line `1422`: `Cash totaled $388 million as of September 30, 2026`.
  - Line `1483`: `$4.3 billion` indebtedness (`$3.7 billion` senior notes, `$0.6 billion` term loan; `~$4.1 billion` paid to parent at closing).

### 3.2 `AMAT` Valuation-Period Basis Spot-Checks (`VALUATION_BASIS_FIX_2026-12-01.md`)
- **`desk_AMAT_20261129_151825/exhibit-99-1.txt`** (Form 8-K `0001628280-26-073360`):
  - Line `45`: `Q4 FY2026 | Q4 FY2025 | FY2026 | FY2025`
  - Line `51` & line `166`: `Diluted earnings per share | $ | 3.40 | $ | 2.38 | $ | 12.62 | $ | 8.66`
- **Confirmed distinction**: `FY2025` 10-K (`0001628280-25-056742`) GAAP diluted EPS is `$8.66` (`10-k.txt` line `2442`, giving `43.99x` at the saved price input), while the newer `FY2026` release reports GAAP diluted EPS of `$12.62` (`30.19x` at the same price input). Preserving the eight annual 10-K core claims while explicitly labeling `price_to_earnings_10k` separately from `price_to_earnings` resolves the earlier silent period mismatch.

---

## 4. Canonical Verifier Audit & Offline Replay Refusals on Historical Runs (`a114706` / `b78d802`)

*(Historical run folders are unchanged in `a114706..b78d802`; canonical `verified_report.md` and `verifier_output.json` results checked at `a114706` are preserved below. `0` replacement runs exist yet.)*

| Run Folder | Canonical `verified_report.md` Summary | Canonical `verifier_output.json` Marks | Legacy `team_report.md` (not canonical) | `worksheet.json` `numeric_claims` | Offline Replay Outcome |
|---|---|---|---|---|---|
| `desk_NVDA_20261129_154402` | `69. Wrong: 2. Unsupported: 1. Missing: 0. Not in filings: 0.` | `Correct: 66, Wrong: 2, Unsupported: 1` (**3 non-passing**) | `69. Wrong: 0. Unsupported: 0.` | `0` | **Refused (`exit 1`)** at `hook`: wrong=2, unsupported=1; no numeric claims; 9 files missing |
| `desk_AMAT_20261129_151825` | `88. Wrong: 0. Unsupported: 0. Missing: 0. Not in filings: 0.` | `Correct: 88` (0 non-passing) | `88. Wrong: 0. Unsupported: 0.` | `0` | **Refused (`exit 1`)** at `hook`: no numeric claims; 9 files missing |
| `desk_FDXF_20261124_130000` | `55. Wrong: 0. Unsupported: 8. Missing: 0. Not in filings: 1.` | `Correct: 46, Not in filings: 1, Unsupported: 8` (**8 non-passing**) | `52. Wrong: 0. Unsupported: 0.` | `143` | **Refused (`exit 1`)** at `hook`: wrong=0, unsupported=8; missing `registry.json`, `worksheet_calculations.json` |
| `desk_SUNE_20261124_140000` | *(Missing `verified_report.md`)* | `Correct: 37, Unsupported: 19, Not in filings: 1, Wrong: 1` (**20 non-passing**) | `29. Wrong: 0. Unsupported: 0.` | `92` | **Refused (`exit 1`)** at `hook`: 20 non-passing marks; missing `registry.json` |

---

## 5. Historical Filing Spot-Checks & Strictly Scoped `SUNE` Record

- **`NVDA` (`desk_NVDA_20261129_154402/`)**: `report.md` line 1 cites `10-K` `0001045810-26-000021`, `10-Q` `0001045810-26-000075`, `8-K` `0001045810-26-000088`. `10-k.txt` FY ended `2026-01-25`: Revenue line `2123` (`215,938`), Operating income line `2130` (`130,387`), Net income line `2137` (`120,067`), Diluted EPS line `2140` (`$4.90`). `exhibit-99-1.txt` Q3 ended `2026-10-25`: Revenue line `145` (`115,844`), GAAP/non-GAAP EPS line `14` (`$2.70` / `$2.68`).
- **`AMAT` (`desk_AMAT_20261129_151825/`)**: `report.md` line 1 cites `10-K` `0001628280-25-056742`, `10-Q` `0001628280-26-058235`, `8-K` `0001628280-26-073360`. `10-k.txt` FY2025: Net revenue line `2425` (`28,368`), Operating income line `2434` (`8,289`), Net income line `2439` (`6,998`), Diluted EPS line `2442` (`$8.66`).
- **`SUNE` (`SUNE_20261121_022515/` & `desk_SUNE_20261124_140000/`) — Strictly Scoped**:
  > Sign-off on `SUNE` covers **only** `worksheet.md`, `worksheet.json`, and `numeric_hook`. It does **not** certify an autonomous end-to-end passing run: per `REPORT_CORRECTION.md` and `WORKSHEET_CONFIG_TIMING_DISCLOSURE.md`, the raw Advisor recommended `Sell`, Manager status was `failed_after_one_retry`, canonical `verifier_output.json` in `desk_SUNE_20261124_140000` has `20` non-passing marks, `live_report.md` is a human-audited correction (32 claims), and the worksheet config was recorded post-run.
  - Matched filing lines: 10-K (`0000022701-26-000003`) line `2909` D&A `2.503115` USD millions; 10-Q (`0000022701-26-000010`) line `1205` shares `6.513108`M; 8-K Ex 99.1 (`0001213900-26-122794`) lines `112, 115, 124, 125, 127, 129`; owner cash flow `-8.438312` USD millions (line `42`). Clean `desk_SUNE_20261124_140000` hook `ok=True` (`92` claims); seeded `-7.438312` line `42` refused (`L042_T04: token is absent from the saved worksheet line`, `worksheet line 42: unclassified numeric token '-7.438312'`).

---

## 6. Run-Folder Contract (`ONE_DESK_FILE_CONTRACT.md`) & Diagram Alignment

- `desk_NVDA_20261129_154402` and `desk_AMAT_20261129_151825` (`28` top-level files): missing `9` required contract files (`registry.json`, `HUMAN_INVESTOR_PERSONA.md`, `HUMAN_WORKSHEET_CONFIG.md`, `frozen_numeric_config.json`, `ownership_audit.json`, `market_summary.json`, `worksheet_calculations.json`, `model_input.md`, `persona_output.md`) and retain `4` legacy files (`team_report.md`, `team_report_source.md`, `verifier_input_team_report.json`, `verifier_output_team_report.json`).
- `desk_FDXF_20261124_130000` (`49` top-level files): missing `registry.json`, `worksheet_calculations.json` plus `18` extra legacy/correction files.
- `desk_SUNE_20261124_140000` (`42` top-level files): missing `verified_report.md`, `registry.json` plus `11` extra legacy files.
- New runs produced under `b78d802` will strip the duplicate files via `_remove_duplicate_outputs`, write all `33` contract files cleanly into one run folder, and match the pipeline + guard architecture in `CHECKPOINT3_PROPOSAL.md`.

---

## 7. Remaining Blocker Before Closing PR #11

- **Fresh replacement `NVDA`, `AMAT`, and `FDXF` runs**: Still not published on `jason-crewai-run-20261130` or `main`. Final filing spot-checks, nonempty `numeric_claims` confirmation, 33-file inventory check, and planted final-report refusal on those exact replacement run folders must pass before PR #11 can be approved and merged.

This is an academic learning exercise, not financial advice.
