# Week 5 Worksheet and Numeric-Control Review

Reviewer: Shivani Rathi (`shivanirathipurdue`), worksheet and numeric-control reviewer (**Role confirmed: I confirm**)

Issue: #6 (PR #11 — **keep OPEN** pending valid fresh replacement `NVDA`, `AMAT`, and `FDXF` runs and coordinator integration)

Review date: November 30, 2026

Commits reviewed:
- Rewritten `main`: `4914ffe`
- Review branch (`review/week5-shivani-numeric`): `6379839` -> updated here
- Remediation & handoff branch (`origin/jason-crewai-run-20261130`): `daf477a` (core replay/worksheet-control fixes) through `a114706` (`git diff --stat 3cdb02d..a114706 -- week05/runs` is empty; no new `desk_*` run folders were added)

Summary status: **Control-fix review COMPLETE on `daf477a`..`a114706` (CrewAI `1.15.45` on Windows); fresh-run numeric acceptance BLOCKED** until valid replacement `NVDA`, `AMAT`, and `FDXF` runs are published, and **one Windows CRLF replay-bytes defect (`one_desk.py:645-649`) is open**.

---

## 1. Status Against PR #11 Requirements

| Requirement | Status | Notes |
|---|---|---|
| Review frozen-input, structured-verifier, missing-file, zero-claim & replay fixes (`daf477a`..`a114706`, `week05/REPLAY_REMEDIATION_2026-11-30.md`) | **Complete** | Controls verified; found a cross-platform Windows CRLF byte-comparison bug in `one_desk.py:645-649` (Section 2). |
| Confirm nonempty claims, missing-LSEG `not computed`, bounded persona, and seeded line-error refusal | **Complete (synthetic/code)** | Verified via synthetic `build_full_worksheet`, seeded line mutation, and test suite (Section 2.2). Blocked for live companies until replacement runs exist. |
| Audit canonical `verified_report.md` AND `verifier_output.json` on existing historical folders (`NVDA`, `AMAT`, `FDXF`, `SUNE`) | **Complete** | Documented canonical vs legacy summary discrepancies and `daf477a`/`a114706` offline replay refusals (Section 3). |
| Spot-check saved filing values (`NVDA`, `AMAT`, `SUNE`) | **Complete (historical folders)** | Verified saved filing lines preserved in Section 4; must be repeated on replacement folders. |
| Compare run folders against `week05/ONE_DESK_FILE_CONTRACT.md` & proposal diagram | **Complete (historical folders)** | None of the 4 historical runs match the 33-file contract (Section 5). |
| Repeat numeric review on fresh replacement `NVDA`, `AMAT`, and `FDXF` folders | **Blocked** | No replacement run folders exist at `daf477a` or `a114706` (`git diff --stat 3cdb02d..a114706 -- week05/runs` is empty). Keep PR #11 **OPEN**. |

---

## 2. Review of Remediation Controls (`daf477a` .. `a114706`)

Inspected from a clean detached worktree at `a114706` on Windows (`CPython 3.12.14`, `crewai==1.15.45`, `pytest==9.2.0`).

### 2.1 Code & Control Findings

1. **Frozen-input preservation (`full_worksheet.py`, `one_desk.py`) — Confirmed**:
   - `copy_human_inputs` only copies global `HUMAN_INVESTOR_PERSONA.md`, `HUMAN_WORKSHEET_CONFIG.md`, or regenerates `frozen_numeric_config.json` if absent; `run_prepared_desk(..., replay=True)` skips `copy_human_inputs` and refuses `--replay` combined with `--rebuild-worksheet` or `--worksheet-run`.
2. **Structured verifier precedence (`one_desk.py:_team_hook_errors`) — Confirmed**:
   - Checks canonical `verifier_output.json` (`code_marks` -> `marks` -> `assessments`) even when a passing summary line or alternate legacy file exists, preventing alternate files (`team_report.md` / `verifier_output_team_report.json`) from masking failing canonical marks.
3. **Zero-claim & missing-file enforcement (`one_desk.py:609-620`) — Confirmed**:
   - When `facts.json` is present, requires nonempty `worksheet.json["numeric_claims"]` and all 9 full-worksheet contract files (`registry.json`, `HUMAN_INVESTOR_PERSONA.md`, `HUMAN_WORKSHEET_CONFIG.md`, `frozen_numeric_config.json`, `ownership_audit.json`, `market_summary.json`, `worksheet_calculations.json`, `model_input.md`, `persona_output.md`).
4. **Missing LSEG & non-LSEG refusal (`full_worksheet.py`, `one_desk.py:_extract_view`) — Confirmed**:
   - `_write_market_summary` rejects non-LSEG saved snapshots (`not from LSEG`), sets incomplete ownership to `not known`, leaves median volume and `View:` as `not computed` when LSEG is unavailable, and `_extract_view` prefers `View:` and preserves decimals.
5. **Bounded persona checks (`worksheet_persona_call.py`) — Confirmed**:
   - Enforces the 3 exact headings in order and rejects repeated/calculated numbers before saving `persona_output.md`.
6. **Windows Replay Cross-Platform Defect (`one_desk.py:645-649`) — Defect Found (Blocking Windows Replay)**:
   - On Windows, both replay-byte tests fail at `one_desk.py:648` with `RuntimeError: Saved report is inconsistent with its saved parts: report bytes differ`.
   - Root cause: line `649` writes `path.write_text(expected, encoding="utf-8")` (converting `\n` to `\r\n` on Windows), while line `645` checks `if saved.read_bytes() != expected.encode("utf-8"):` (comparing `\r\n` bytes on disk against `\n` bytes in memory). Using `newline="\n"` or `write_bytes(expected.encode("utf-8"))` is required so replay and `output_sha256` match across platforms.

### 2.2 Synthetic Missing-LSEG & Seeded-Error Verification and Test Results (`a114706`, CrewAI `1.15.45`)

- **Synthetic `build_full_worksheet` with unavailable LSEG and incomplete ownership**:
  - Clean `numeric_hook` (`verify_file`): `ok=True`, `claims=9` (nonempty).
  - Saved lines confirm `Owner cash flow: 100 + 10 - 20 = 90 USD millions` (line `3`), `Median daily dollar volume: not computed because no complete LSEG close-and-volume series is present.` (line `8`), and `View: not computed.` (line `10`).
  - Seeded line `3` mutation (`100 + 10 - 20 = 90` -> `91`): refused cleanly (`ok=False`) with errors `('OWNER_CASH_FLOW: token is absent from the saved worksheet line', "worksheet line 3: unclassified numeric token '91'")`.
- **Commands executed on `a114706`**:
  - `python -m equity_research_crewai.numeric_hook_runner`: **`exit 0`** (silent pass).
  - `pytest -q -p no:cacheprovider equity_research_crewai/tests/test_one_desk.py equity_research_crewai/tests/test_numeric_hook.py tests/test_report_provenance.py`: **`41 passed in 20.62s`**.
  - `pytest -q -p no:cacheprovider equity_research_crewai/tests/test_joined_ui.py equity_research_crewai/tests/test_screen_route.py`: **`14 passed in 24.83s`**.
  - `pytest -q -p no:cacheprovider equity_research_crewai/tests/test_replay_regressions.py`: **`7 passed, 1 failed in 13.08s`** (`test_offline_replay_preserves_report_inputs_and_never_uses_global_inputs` failed at `one_desk.py:648` CRLF mismatch).
  - `pytest -q -p no:cacheprovider equity_research_crewai/tests/test_full_worksheet.py`: **`3 passed, 1 failed in 9.81s`** (`test_full_pipeline_replays_identically_without_another_persona_call` failed at `one_desk.py:648` CRLF mismatch).

---

## 3. Canonical Verifier Audit & Offline Replay Refusals on Historical Runs (`a114706`)

Checked **both** canonical `verified_report.md` and `verifier_output.json` (rather than alternate `team_report.md` / `verifier_output_team_report.json`) and ran `one_desk <TICKER> --replay <FOLDER> --output-root <TMP> --stamp chk`:

| Run Folder | Canonical `verified_report.md` Summary | Canonical `verifier_output.json` Marks | Legacy `team_report.md` (not canonical) | `worksheet.json` `numeric_claims` | `a114706` Replay Outcome |
|---|---|---|---|---|---|
| `desk_NVDA_20261129_154402` | `69. Wrong: 2. Unsupported: 1. Missing: 0. Not in filings: 0.` | `Correct: 66, Wrong: 2, Unsupported: 1` (**3 non-passing**) | `69. Wrong: 0. Unsupported: 0.` | `0` | **Refused (`exit 1`)** at `hook`: wrong=2, unsupported=1; no numeric claims; 9 files missing |
| `desk_AMAT_20261129_151825` | `88. Wrong: 0. Unsupported: 0. Missing: 0. Not in filings: 0.` | `Correct: 88` (0 non-passing) | `88. Wrong: 0. Unsupported: 0.` | `0` | **Refused (`exit 1`)** at `hook`: no numeric claims; 9 files missing |
| `desk_FDXF_20261124_130000` | `55. Wrong: 0. Unsupported: 8. Missing: 0. Not in filings: 1.` | `Correct: 46, Not in filings: 1, Unsupported: 8` (**8 non-passing**) | `52. Wrong: 0. Unsupported: 0.` | `143` | **Refused (`exit 1`)** at `hook`: wrong=0, unsupported=8; missing `registry.json`, `worksheet_calculations.json` |
| `desk_SUNE_20261124_140000` | *(Missing `verified_report.md`)* | `Correct: 37, Unsupported: 19, Not in filings: 1, Wrong: 1` (**20 non-passing**) | `29. Wrong: 0. Unsupported: 0.` | `92` | **Refused (`exit 1`)** at `hook`: 20 non-passing marks; missing `registry.json` |

*(Correction to prior historical note: on `NVDA`, the `69, Wrong: 0` line came from alternate `team_report.md` / `verifier_output_team_report.json`; canonical `verified_report.md` and `verifier_output.json` both show `2 Wrong` and `1 Unsupported`, confirming Devashish's remediation point.)*

---

## 4. Historical Filing Spot-Checks & Strictly Scoped `SUNE` Record

The saved filing spot-checks verified earlier on the historical run folders remain valid evidence of those saved filings, but do **not** validate incomplete/failing runs and must be repeated on fresh replacement runs:

### 4.1 `NVDA` Historical Filing Spot-Checks (`desk_NVDA_20261129_154402/`)
- First line of `report.md`: `Filings read: 10-K accession 0001045810-26-000021; 10-Q accession 0001045810-26-000075; 8-K accession 0001045810-26-000088.`
- `10-k.txt` (`0001045810-26-000021`, FY ended `2026-01-25`, USD millions except EPS): Revenue line `2123` (`215,938`), Operating income line `2130` (`130,387`), Net income line `2137` (`120,067`), Diluted EPS line `2140` (`$4.90`).
- `exhibit-99-1.txt` (`0001045810-26-000088`, Q3 ended `2026-10-25`): Revenue line `145` (`115,844`), GAAP/non-GAAP diluted EPS line `14` (`$2.70` / `$2.68`).
- Generic `worksheet.md` has 0 numeric tokens (`numeric_claims: []`); seeding `123` on line `5` of a temp copy failed with `worksheet line 5: unclassified numeric token '123'`.

### 4.2 `AMAT` Historical Filing Spot-Checks (`desk_AMAT_20261129_151825/`)
- First line of `report.md`: `Filings read: 10-K accession 0001628280-25-056742; 10-Q accession 0001628280-26-058235; 8-K accession 0001628280-26-073360.`
- `10-k.txt` (`0001628280-25-056742`, FY2025 ended `2025-10-26`, USD millions except EPS): Net revenue line `2425` (`28,368`), Income from operations line `2434` (`8,289`), Net income line `2439` (`6,998`), Diluted EPS line `2442` (`$8.66`).
- `exhibit-99-1.txt` (`0001628280-26-073360`, Q4/FY26 ended `2026-10-25`): Revenue line `148` (`10,409` Q4 / `34,446` FY26), Diluted EPS line `166` (`$3.40` / `$12.62`). Derived `calculations.json` P/E: `380.95 / 8.66 = 43.9896`.
- Note: `one_desk_manifest.json` contains a machine-local `source_run` path (`/Users/devashish/Desktop/The Boss DB/week02/runs/APPLIED_MATERIALS_INC_DE_AMAT_20261129_151607`).
- Generic `worksheet.md` has 0 numeric tokens (`numeric_claims: []`); seeding `123` on line `5` of a temp copy failed with `worksheet line 5: unclassified numeric token '123'`.

### 4.3 `SUNE` Worksheet & Numeric-Control Verification (Strictly Scoped)
> **Scope & Remediation Disclosure**: Sign-off on `SUNE` covers **only** `worksheet.md`, `worksheet.json`, and `numeric_hook` (`week05/runs/live/SUNE_20261121_022515/` and `week05/runs/desk_SUNE_20261124_140000/`). It does **not** certify an autonomous end-to-end passing agent-team run: per `REPORT_CORRECTION.md` and `WORKSHEET_CONFIG_TIMING_DISCLOSURE.md`, the raw Advisor recommended `Sell`, Manager status was `failed_after_one_retry`, canonical `verifier_output.json` in `desk_SUNE_20261124_140000` has `20` non-passing marks (`19` Unsupported, `1` Wrong), `live_report.md` is a human-audited correction (32 claims), and the worksheet config was recorded post-run.

- Spot-checks matched saved lines: 10-K (`0000022701-26-000003`) line `2909` D&A `2.503115` USD millions; 10-Q (`0000022701-26-000010`) line `1205` shares `6.513108`M; 8-K Ex 99.1 (`0001213900-26-122794`) lines `112, 115, 124, 125, 127, 129`; owner cash flow `-8.438312` USD millions (line `42`).
- `desk_SUNE_20261124_140000`: clean `numeric_hook` `ok=True`, `claims_count=92`; seeded line `42` mutation (`-8.438312` -> `-7.438312`) refused with `L042_T04: token is absent from the saved worksheet line` and `worksheet line 42: unclassified numeric token '-7.438312'`.

---

## 5. Run-Folder Contract (`ONE_DESK_FILE_CONTRACT.md`) & Diagram Comparison

Compared against the 33 required top-level files in `week05/ONE_DESK_FILE_CONTRACT.md` (and `week05/CHECKPOINT3_PROPOSAL.md` diagram):
- `desk_NVDA_20261129_154402` and `desk_AMAT_20261129_151825` (`28` top-level files each): missing **9** required files (`registry.json`, `HUMAN_INVESTOR_PERSONA.md`, `HUMAN_WORKSHEET_CONFIG.md`, `frozen_numeric_config.json`, `ownership_audit.json`, `market_summary.json`, `worksheet_calculations.json`, `model_input.md`, `persona_output.md`) and retain **4** legacy files (`team_report.md`, `team_report_source.md`, `verifier_input_team_report.json`, `verifier_output_team_report.json`).
- `desk_FDXF_20261124_130000` (`49` top-level files): missing **2** required files (`registry.json`, `worksheet_calculations.json`) and contains **18** extra legacy/correction files (`MARKET_DATA_METHOD.md`, `agent_team_*`, `team_report*`, `verified_report_corrected.md`, `verifier_*_corrected.json`, `verifier_*_team_report.json`, etc.).
- `desk_SUNE_20261124_140000` (`42` top-level files): missing **2** required files (`verified_report.md`, `registry.json`) and contains **11** extra files (`NUMERIC_HOOK_TEST.md`, `hit_rate_view.json`, `live_report.md`, `persona_validation.json`, `team_report*`, `verifier_*_final.json`, etc.).
- **Diagram alignment**: `CHECKPOINT3_PROPOSAL.md` models the fixed team -> full worksheet pipeline join, internal bounded persona code call (`model_input.md` -> `persona_output.md`), and verifier/numeric-hook guard join (`hook_result.json`). Only a new run generating all 33 contract files (without legacy duplicate verifier/report filenames) will satisfy the diagram and file contract 1:1.

---

## 6. Remaining Blockers Before Final Approval & Merge of PR #11

1. **No valid fresh replacement runs (`NVDA`, `AMAT`, `FDXF`)**: Must be generated cleanly with CrewAI `1.15.45` (Issue #7), complete 33-file contract structure, nonempty `numeric_claims`, clean canonical `verified_report.md` & `verifier_output.json`, LSEG or explicit `not computed` price-dependent outputs, and `output_sha256` in `one_desk_manifest.json`.
2. **Windows CRLF replay-bytes mismatch (`one_desk.py:645-649`)**: Coordinator fix needed (`newline="\n"` or `write_bytes`) so cross-platform replay tests pass on Windows.
3. **Keep PR #11 OPEN**: Do not merge until replacement runs are published on an auditable commit and final spot-check, numeric-hook, and seeded-refusal verification passes on those replacement folders.

This is an academic learning exercise, not financial advice.
