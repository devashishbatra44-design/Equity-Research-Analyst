# Week 5 Worksheet and Numeric-Control Review

Reviewer: Shivani Rathi (`shivanirathipurdue`), worksheet and numeric-control reviewer (**Role confirmed: I confirm**)

Issue: #6 (PR #11 — **keep OPEN** pending Devashish's audit of this returned replacement-packet evidence and final integration)

Review date & time: December 3, 2026, ~20:13–20:19 EST (`UTC-05:00`)

Exact snapshots audited:
- **Evidence packet branch / commit**: `review/week5-evidence-20261203` at `95e7f9a453c04736879d779b7bcf6be620535fc9` (`week05/review_packets/20261203/`)
- **Tested source commit**: `8c9d4ab6b9ab4d8df0c3b205d0430bc62df11293` (original live packet runs executed December 2, 2026 on Darwin `x86_64`, Python `3.12.10`, CrewAI `1.9.3` from `f52d60ac0092a34b9fff6f541980f1c442558e30`, then packaged at `2026-12-03T20:44:32Z` on `8c9d4ab`)
- **Review branch (`review/week5-shivani-numeric`)**: updated from `fc16c72`
- **Rewritten `main` base**: `4914ffe`

Summary status: **Independent financial, filing, replay, and planted-error review COMPLETE on the `95e7f9a` `NVDA`, `AMAT`, and `FDXF` replacement packets on Windows (`CPython 3.12.14`, `crewai==1.15.45`), with one Windows `.gitattributes` CRLF checkout finding (`week05/review_packets/** -text` missing).** PR #11 remains **OPEN** for coordinator audit prior to merge.

---

## 1. Reviewer Environment & Commands Executed (`95e7f9a`)

- **OS / Architecture**: `Windows-11-10.0.26300-SP0`, `AMD64`
- **Python / Packages**: `CPython 3.12.14`, `crewai==1.15.45`, `pytest==9.2.0`
- **Assistance disclosure**: Review executed using Antigravity AI coding assistant under reviewer direction; all outputs, hashes, and saved filing lines were directly inspected in this session. No credentials or raw licensed daily observations are committed.

### 1.1 Default Windows Checkout Finding (`.gitattributes` Refusal)
- `.gitattributes` at `95e7f9a` marks `week02/runs/** -text` through `week05/runs/** -text`, but omits `week05/review_packets/** -text`.
- On a standard Windows checkout (`git config core.autocrlf = true`), packet text files are checked out with `\r\n` (`CRLF`), causing `33` (`NVDA`), `33` (`AMAT`), and `34` (`FDXF`) raw SHA-256 mismatches against `PACKET_INDEX.json` (`0` LF mismatches).
- Under default Windows checkout:
  - `python -m equity_research_crewai.audit_desk_run ...` exited **`1`** (`ready_for_independent_review: false`, SHA-256 errors on `report.md`, `verified_report.md`, `worksheet.md`, `worksheet.json`, `persona_output.md`).
  - `one_desk <T> --replay ...` exited **`1`** for all three (`ValueError: verified_report.md: output differs from its saved SHA-256; replay refused`).
- **Resolution for exact Git-blob verification without altering any packet**: Checked out an exact-blob detached worktree of `95e7f9a` with `git -c core.autocrlf=false checkout --force 95e7f9a453c04736879d779b7bcf6be620535fc9`. On those unmodified Git blob bytes, **all 100 packet files (`33` + `33` + `34`) match `PACKET_INDEX.json` with zero mismatches**. Recommending adding `week05/review_packets/** -text` to `.gitattributes`.

### 1.2 Exact Commands & Results on Exact-Blob `95e7f9a` Checkout

| Command | Outcome | Observed Detail |
|---|---|---|
| `python -m equity_research_crewai.audit_desk_run week05/review_packets/20261203/joined_reports/NVDA ... AMAT ... FDXF` | **`exit=0`** | `ready_for_independent_review: true` for all 3; `missing_required: []`, `duplicate_outputs: []`, `unmapped_files: []`, `errors: []`. Counts: `NVDA` (`33` files, `11` claims), `AMAT` (`33` files, `11` claims), `FDXF` (`34` files incl. `form-10.txt`, `36` claims). |
| `python -m equity_research_crewai.numeric_hook_runner` | **`exit=0`** | Silent pass across all checked worksheets. |
| `DESK_OFFLINE_TESTS=1 python -c "import socket; socket.getaddrinfo('example.test', 443)"` | **`exit=1`** | DNS guard confirmed: `RuntimeError: Offline test process attempted a network call`. |
| `DESK_OFFLINE_TESTS=1 python -m equity_research_crewai.one_desk <T> --replay week05/review_packets/20261203/joined_reports/<T> --output-root <TEMP> --stamp independent` | **`exit=0`** (all 3) | Byte-identical `report.md` and matching SHA-256 for `NVDA`, `AMAT`, and `FDXF`; all source-packet file hashes unchanged before and after replay (`100/100` match `PACKET_INDEX.json`). |
| Planted-error seeds on temporary copies (below) | **Refused (`ok=False`)** | Both worksheet `numeric_hook` (`OWNER_CASH_FLOW` + exact line) and `report.md` (`verify_saved_outputs` + `--replay` at exact line) refused on all 3 packets. |

*(Prior native Windows full-suite offline check on tested coordinator base `b78d802` / `0628c0c` remains `tools/run_offline_tests.py`: **308 passed in 417.63s**, `CrewAI 1.15.45`; new Windows/Linux matrix waived by Devashish.)*

---

## 2. Independent Packet Verification Summary (`NVDA`, `AMAT`, `FDXF`)

| Metric / Control | `NVDA` (`33` files) | `AMAT` (`33` files) | `FDXF` (`34` files, spinoff) |
|---|---|---|---|
| `report.md` SHA-256 (original & replay match) | `ae92ec4f251abaf3a4d50935fcd03c2d1e3499000ee743724c6d64295558cc7f` | `b4b65c08c01dcc9e27ce31bb424ebe8a0eeb136577127e13dfcda90ba3a23cdd` | `f849005d7c462d85afc6b52c84aab6b0992187007497cb781bff4ba0daa7dd30` |
| `manager_review.json` status | `pass` | `pass` | `pass` |
| Canonical `verified_report.md` & `verifier_output.json` | `40` claims: `40 Correct`, `0` Wrong / Unsupported / Missing / Not in filings | `45` claims: `45 Correct`, `0` Wrong / Unsupported / Missing / Not in filings | `36` claims: `36 Correct`, `0` Wrong / Unsupported / Missing / Not in filings |
| `hook_result.json` (`screen.md`, `persona_output.md`, `verified_report.md`, `worksheet.json`, `report.md`) | All 5 `pass`, `errors: []` | All 5 `pass`, `errors: []` | All 5 `pass`, `errors: []` |
| `worksheet.json` `numeric_claims` | `11` | `11` | `36` |
| `market_summary.json` boundary | `available` (`LSEG Workspace export`, `2026-10-19`..`2026-12-01` cutoff, `31` obs) | `available` (`LSEG Workspace export`, `2026-10-19`..`2026-12-01` cutoff, `31` obs) | `not available` (`LSEG`, `2026-10-18`..`2026-12-02`; `latest_close` & `median_daily_dollar_volume` `not computed`) |
| `ownership_audit.json` boundary | `complete: True`, `0` Code P purchases | `complete: True`, `0` Code P purchases | `complete: True`, `0` Code P purchases |
| `model_input.md` / `persona_output.md` boundaries | No `latest_close` / volume fields; all 3 exact persona headings | No `latest_close` / volume fields; all 3 exact persona headings | Excludes market-reader fields; all 3 exact persona headings |
| Original receipt exit / retries | `exit_code: 0`, retries `None` | `exit_code: 0`, retries `None` | `exit_code: 0`, retries `None` |

---

## 3. Line-Specific Filing, Core-Claim, Valuation-Basis & Spinoff Limit Checks

### 3.1 `NVDA` Packet Filing & Core-Claim Spot-Checks
- **`report.md` line 1**: Names `10-K` accession `0001045810-26-000021`, `10-Q` `0001045810-26-000075`, `8-K` `0001045810-26-000088`, and all audited `Form 4/4-A` accessions.
- **Saved `10-k.txt` (`0001045810-26-000021`, FY `2026-01-25`, USD millions except per-share)**:
  - Revenue `215,938` (`10-k.txt:1817, 1884`); Net income `120,067` (`10-k.txt:1821, 2137`); D&A `2,843` (`10-k.txt:2248`); CapEx purchases `6,042` (`10-k.txt:2267`); Diluted weighted-average shares `24,514` million (`10-k.txt:2143, 2531`).
- **Worksheet & Core Calculations**:
  - `worksheet.md` L4: `Owner cash flow: 120067 + 2843 - 6042 = 116868 USD millions.` (`LOW_VALUE` `177.73` at `37.28x`, `MID_VALUE` `236.99` at `49.71x`; `latest_close: 156.67`, `median_daily_dollar_volume: 10755055186.92 USD`, `View: passes`, `Conviction: high`).
  - `calculations.json`: rev growth `0.6547` (`215938M / 130497M`), op margin `0.6038`, ROAE `1.0149`, D/E `0.0538`, FCF `$96,676M`, `price_to_earnings` = `price_to_earnings_10k` (`155.46 / 4.90 = 31.7265x`, `diluted_eps_period_end: 2026-01-25`), Q3 rev growth `1.0321` (`exhibit-99-1.txt:145`). *(Note: `calculations.json` P/E input preserves `share_price: 155.46` while the Dec 1 LSEG worksheet cutoff close is `156.67`.)*

### 3.2 `AMAT` Packet Filing, Core-Claim & Valuation-Basis Spot-Checks
- **`report.md` line 1**: Names `10-K` accession `0001628280-25-056742`, `10-Q` `0001628280-26-058235`, `8-K` `0001628280-26-073360`, and all audited `Form 4/4-A` accessions.
- **Saved `10-k.txt` (`0001628280-25-056742`, FY `2025-10-26`, USD millions except per-share)**:
  - Net revenue `28,368` (`10-k.txt:2089, 2102`); Net income `6,998` (`10-k.txt:2093, 2439`); D&A `435` (`10-k.txt:2539`); CapEx `2,260` (`10-k.txt:2555`); Diluted shares `808` million (`10-k.txt:2445`).
- **Worksheet & Separate Valuation-Period / EPS Basis**:
  - `worksheet.md` L4: `Owner cash flow: 6998 + 435 - 2260 = 5173 USD millions.` (`LOW_VALUE` `176.25` at `27.53x`, `MID_VALUE` `234.96` at `36.70x`; `latest_close: 345.56`, `median_daily_dollar_volume: 1059471407.53 USD`, `View: fails`, `Conviction: low`).
  - `calculations.json` cleanly separates:
    - `price_to_earnings`: `380.95 / 12.62 = 30.1862x` (`newer full-year release GAAP diluted EPS`, `2026-10-25`, `exhibit-99-1.txt:51` & `header_line: 45`).
    - `price_to_earnings_10k`: `380.95 / 8.66 = 43.9896x` (`latest filed 10-K GAAP diluted EPS`, `2025-10-26`, `facts.json:diluted_eps:current`).
  - Eight annual core claims retain FY2025 10-K basis (`rev_growth: 0.0439`, `op_margin: 0.2922`, `ROAE: 0.3551`, `D/E: 0.3211`, `FCF: $5,698M`), plus Q4 rev growth `0.5307` (`exhibit-99-1.txt:148`).

### 3.3 `FDXF` Packet Transaction, Registration, Filing & Missing-Limit Spot-Checks
- **`report.md` line 1**: Names `10-12B/A` accession `0001104659-26-041977` (saved in `form-10.txt`), `10-K` `0001628280-26-053359`, `8-K` `0001628280-26-068228`, `10-Q` `0001628280-26-068246`, and all `Form 4/4-A` accessions.
- **Core & Spinoff Transaction Facts Verified Against Saved Filings**:
  - `10-k.txt` (`0001628280-26-053359`, FY `2026-05-31`): Net income `655` (`10-k.txt:1753`), D&A `449` (`10-k.txt:1771`), CapEx `379` (`10-k.txt:1784`), Diluted shares `149.505248`M (`10-k.txt:1719, 1758`), Owner cash flow `655 + 449 - 379 = 725 USD millions` (`worksheet.md` L25); Distribution ratio `1:2` (`10-k.txt:2619`); Annual separation costs `492` million USD (`10-k.txt:1396`); Assumed/indemnified liabilities (`10-k.txt:1135`); Full Credit Facilities negative covenants (`10-k.txt:2286`) & Tax Matters Agreement Section 355 covenants (`10-k.txt:1093`).
  - `10-q.txt` (`0001628280-26-068246`, period `2026-09-30`): Parent `FedEx Corporation` & distribution date `2026-06-01` (`10-q.txt:750`), record date `2026-05-15` (`10-q.txt:752`), Senior notes `3.7B` / Term loan `0.6B` / `~4.1B` paid to parent (`10-q.txt:1483`), transition expense `30`M (`10-q.txt:1174`, `<=24` months at `10-q.txt:1298`), transition separation costs `127`M (`10-q.txt:1411`), funded debt `4,166`M (`10-q.txt:982`), finance leases `255`M (`10-q.txt:983`), cash `388`M (`10-q.txt:1422`), net pension `22`M (`10-q.txt:1102`), qualitative incremental costs (`10-q.txt:1300`).
- **Missing-Input & Unknown-Cost Limits Confirmed Preserved**:
  - `worksheet.md` L23–34 & `report.md` explicitly preserve: `Verified recurring annual standalone cost: not known`, `One-time separation-cost classification: not known` (no unsupported addback or annualization), `Low value: not computed`, `Mid value: not computed`, `Price against the low case: not computed`, `Median daily dollar volume: not computed`, `View: not computed`, `Conviction: not computed`.
  - `calculations.json` keeps `price_to_earnings` and `price_to_earnings_10k` both `unavailable` (`share_price: None`, `diluted_eps: 4.38`).

---

## 4. Planted-Error Refusals Tested on Temporary Copies (`95e7f9a`)

1. **`NVDA`** (mutating `116868` -> `116869`):
   - **Worksheet seed (`verify_file`)**: `ok=False`, errors: `('OWNER_CASH_FLOW: token is absent from the saved worksheet line', "worksheet line 4: unclassified numeric token '116869'")`.
   - **Final-report seed (`verify_saved_outputs` & `one_desk --replay`)**: `ok=False` / `RuntimeError: Part 'report-with-view' failed: RuntimeError: Saved report is inconsistent with its saved parts: saved report.md line 161: output differs from the saved pipeline components...`.
2. **`AMAT`** (mutating `5173` -> `5174`):
   - **Worksheet seed (`verify_file`)**: `ok=False`, errors: `('OWNER_CASH_FLOW: token is absent from the saved worksheet line', "worksheet line 4: unclassified numeric token '5174'")`.
   - **Final-report seed (`verify_saved_outputs` & `one_desk --replay`)**: `ok=False` / `RuntimeError: Part 'report-with-view' failed: RuntimeError: Saved report is inconsistent with its saved parts: saved report.md line 157: output differs from the saved pipeline components...`.
3. **`FDXF`** (mutating `725` -> `726`):
   - **Worksheet seed (`verify_file`)**: `ok=False`, errors: `('OWNER_CASH_FLOW: token is absent from the saved worksheet line', "worksheet line 25: unclassified numeric token '726'")`.
   - **Final-report seed (`verify_saved_outputs` & `one_desk --replay`)**: `ok=False` / `RuntimeError: Part 'report-with-view' failed: RuntimeError: Saved report is inconsistent with its saved parts: saved report.md line 170: output differs from the saved pipeline components...`.

---

## 5. Strictly Scoped Historical Record (`SUNE` & Pre-Replacement Folders)

- Historical November run folders (`week05/runs/desk_{NVDA,AMAT,FDXF,SUNE}_*` and `week05/runs/live/SUNE_20261121_022515/`) retain their disclosed limitations and earlier offline-replay refusals.
- Sign-off on historical `SUNE` remains strictly scoped to `worksheet.md` (`92` claims), `worksheet.json`, and `numeric_hook` (`REPORT_CORRECTION.md` and `WORKSHEET_CONFIG_TIMING_DISCLOSURE.md` document raw Advisor `Sell`, Manager `failed_after_one_retry`, `20` non-passing canonical `verifier_output.json` marks, human-corrected `live_report.md`, and post-run configuration timing).

---

## 6. Conclusion & PR #11 Status

- All requested independent checks on the published `95e7f9a` (`NVDA`, `AMAT`, `FDXF`) replacement packets **PASS** on unmodified Git-blob bytes under Windows `CPython 3.12.14` / `CrewAI 1.15.45`.
- One repository packaging recommendation is recorded: add `week05/review_packets/** -text` to `.gitattributes` so default Windows checkouts (`core.autocrlf=true`) do not rewrite packet files to CRLF and break SHA-256 verification.
- Keeping **PR #11 OPEN** as requested until Devashish audits this returned evidence and completes final repository integration.

This is an academic learning exercise, not financial advice.
