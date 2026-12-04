# Week 5 Independent Offline Replay — NVDA, AMAT, FDXF

Reviewer: Jeenay Vipul Dedhia (`jeenaydedhia1`), replay and reproducibility reviewer.

Issue: #5

Review date: December 3, 2026, 8:05 PM to 8:16 PM EST (America/Indianapolis, UTC-05:00); 2026-12-04T01:05:09Z to 2026-12-04T01:16:00Z.

Base commit: `main` at `4914ffe706f4c25923bd720f2ea1bdeba30da972`. Review branch `review/week5-jeenay-independent-replay-20261203` was created from that commit.

Evidence commit: `95e7f9a453c04736879d779b7bcf6be620535fc9` on `review/week5-evidence-20261203` ("Prepare exact Week 5 replacement run evidence for independent review"). Its `README.md` names the published code snapshot `8c9d4ab6b9ab4d8df0c3b205d0430bc62df11293`.

Status: **PASS.** All three replacement packets replayed offline from a clean clone and produced byte-identical final reports. This supersedes the blocked Lab 09 status in `JEENAY_REPLAY_REVIEW.md` (November 26) and my November 30 review comment on `daf477a`, both of which were blocked only because the replacement NVDA, AMAT and FDXF run folders did not exist. They exist now.

I did not merge, push to `main`, or change anyone else's work. The only thing I pushed is this review file on my own review branch. I did not edit a source packet at any point, and I verified that afterwards by hash.

## 1. What was asked, and where each item stands

| Requirement from the packet README | Status |
|---|---|
| Replay NVDA, AMAT and FDXF from a clean clone | **Done.** Fresh clone of `95e7f9a`, all three exit 0. |
| Confirm the socket guard blocks a test DNS lookup before replay | **Done.** Three independent layers proved dead before any replay (section 3). |
| Compare final report bytes and hashes | **Done.** All three byte-identical; SHA-256 matches the packet and `PACKET_INDEX.json` (section 5). |
| Compare all source-file hashes before and after | **Done.** 1,065 tracked files and all 120 packet files unchanged; `git status` empty (section 5). |
| Preserve refusals and retry history | **Done.** Section 7. |
| Never edit source packets to make a test pass | **Done.** Planted-error tests ran on copies outside the repo; packet hashes re-verified unchanged afterwards (section 6). |
| Report exact commit, commands, OS/Python/CrewAI versions, time and time zone | **Done.** Sections 2 and 4. |
| Report every help request | None. I asked no teammate for help and received no new input during this review. |

## 2. Environment

| | |
|---|---|
| OS | Ubuntu 22.04.5 LTS, Linux 6.8.0-149-generic, aarch64 |
| Python | 3.12.16 (CPython, installed via `uv python install 3.12`) |
| CrewAI | **1.15.45** |
| `pip check` | `No broken requirements found` (exit 0) |
| Clone | New empty directory, `git clone --branch review/week5-evidence-20261203 --single-branch`, `git status` clean before and after |
| Package tooling | `uv` 0.13.9 created the venv and resolved dependencies; `pip` added afterwards only to run `pip check`. Full `pip freeze` recorded (133 packages). |

Three things to record plainly, because they differ from how the packet was produced:

1. `PACKET_INDEX.json` records the packet's own runtime as **Darwin x86_64, Python 3.12.10, CrewAI 1.9.3**. Mine is **Linux aarch64, Python 3.12.16, CrewAI 1.15.45**. The pins in `week02/requirements.txt` and `pyproject.toml` select 1.9.3 only on Intel macOS and 1.15.45 everywhere else, so this is the pinned result for this platform, not a substitution I chose. The reports are byte-identical across both runtimes, which is stronger evidence than a same-runtime match would be.
2. The root README notes that Devashish waived new current-source Windows/Linux 1.15.45 validation. This review supplies a Linux 1.15.45 result anyway.
3. I resolved dependencies with `uv` rather than `pip` because `pip`'s resolver did not finish inside this workspace's command time limit. The resulting package set is pinned by the same two files; `pip check` is clean.

## 3. Network blocking, proved before replay

Every test and every replay ran inside a Linux network namespace (`unshare -rn`, loopback up, no route out), with shim `curl`, `wget`, `nc` and `ssh` on `PATH` that log and exit 97, and with the repository's own guard active (`DESK_OFFLINE_TESTS=1`, `PYTHONPATH=tools/ci`).

Self-test before any replay:

| Check | Result |
|---|---|
| `curl https://pypi.org/simple/` **outside** the namespace (control) | HTTP 200 — the workspace really does have network |
| `curl https://pypi.org/simple/` **inside** the namespace, real `/usr/bin/curl` | exit 7, no connection |
| `curl` via the shim | exit 97, logged |
| `getent hosts www.sec.gov` inside the namespace | exit 2, no resolution |
| `socket.getaddrinfo`, `gethostbyname`, `create_connection` under `tools/ci/sitecustomize.py` | all raise `RuntimeError: Offline test process attempted a network call` |

**The guard log has exactly 1 line, and it is my own self-test `curl`.** No SEC, model, Nasdaq, LSEG, `curl` or `wget` request was made during any test or replay.

Independent corroboration from the runs themselves: every replay manifest records `"new_fetches": 0` and `"fetch_count_status": "no new fetches"`.

## 4. Commands and exit codes

All commands run from the repository root of the clean clone.

| Command | Result |
|---|---|
| `.venv/bin/python tools/run_offline_tests.py` | **332 passed** in 23.96 s, exit 0 |
| `PYTHONPATH=equity_research_crewai/src .venv/bin/python -m equity_research_crewai.audit_desk_run <NVDA> <AMAT> <FDXF>` | exit 0; all three `ready_for_independent_review: true`, `missing_required: []`, `duplicate_outputs: []`, `unmapped_files: []`, `errors: []` |
| `DESK_OFFLINE_TESTS=1 PYTHONPATH=tools/ci:.:week01:equity_research_crewai/src .venv/bin/python -m equity_research_crewai.one_desk --replay week05/review_packets/20261203/joined_reports/<T> --output-root <outside-repo>/out/<T> --stamp independent` | **exit 0 for NVDA, AMAT and FDXF**, about 1 s each |

Numeric claim counts from the audit: NVDA 11, AMAT 11, FDXF 36. These match `PACKET_INDEX.json`. File counts match the packet README: NVDA 33, AMAT 33, FDXF 34 (FDXF includes `form-10.txt`).

Output roots were outside the repository. The unit tests are control evidence only; they are not the replay acceptance.

## 5. Hash comparisons

### 5a. Final report, packet vs my replay vs `PACKET_INDEX.json`

| Ticker | Bytes | SHA-256 (all three sources agree) | Byte-identical |
|---|---|---|---|
| NVDA | 28,456 | `ae92ec4f251abaf3a4d50935fcd03c2d1e3499000ee743724c6d64295558cc7f` | yes |
| AMAT | 23,152 | `b4b65c08c01dcc9e27ce31bb424ebe8a0eeb136577127e13dfcda90ba3a23cdd` | yes |
| FDXF | 46,566 | `f849005d7c462d85afc6b52c84aab6b0992187007497cb781bff4ba0daa7dd30` | yes |

For each ticker the packet's `report.md`, my replayed `report.md` and the `report_sha256` recorded in `PACKET_INDEX.json` are the same value. No mismatch anywhere.

### 5b. Every file in the run folder, packet vs replay

| Ticker | Files | Identical | Different | Only in one side |
|---|---|---|---|---|
| NVDA | 33 / 33 | 32 | `one_desk_manifest.json` | none |
| AMAT | 33 / 33 | 32 | `one_desk_manifest.json` | none |
| FDXF | 34 / 34 | 33 | `one_desk_manifest.json` | none |

`one_desk_manifest.json` is expected to differ, and I checked why rather than assuming. The differing keys are run metadata only: `command_started_at`, `timings_seconds`, `source_run`, `worksheet_run`, `saved_filings_reused`, `new_fetches`, `fetch_count_status`. The keys that carry content are **identical** in all three: `output_sha256`, `status`, `ticker`, `part_order`, `final_report`, `verified_team_report`, `one_run_folder`.

### 5c. `output_sha256` component check

The replay recomputes and enforces the recorded component hashes. All 5 recorded components matched in each packet, 15 of 15 overall: `report.md`, `verified_report.md`, `worksheet.md`, `worksheet.json`, `persona_output.md`.

### 5d. `PACKET_INDEX.json` claimed hashes vs the committed packets

I recomputed every entry of `original_run_file_sha256` against the files actually committed at `95e7f9a`: **100 of 100 match**, nothing missing, no file on disk left unlisted.

### 5e. Source files unchanged

| Check | Result |
|---|---|
| All 1,065 git-tracked files, SHA-256 before vs after the replays | identical |
| All 120 files under `week05/review_packets/20261203/`, before vs after | identical |
| `git status --short` after all runs | empty |
| `git rev-parse HEAD` after all runs | `95e7f9a453c04736879d779b7bcf6be620535fc9` |

## 6. Negative controls — the check does bite

A replay that passes proves nothing unless the same check fails on a corrupted run. I copied the NVDA packet to two scratch folders **outside the repository** and damaged each copy. The source packet was never touched.

| Planted error | Result |
|---|---|
| Appended one line to `report.md` | **Refused**, exit 1, at part `report-with-view`: `Saved report is inconsistent with its saved parts: saved report.md line 172: output differs from the saved pipeline components` |
| Changed one number in `worksheet.md` (`24514.000000` to `94514.000000`) | **Refused**, exit 1: `ValueError: worksheet.md: output differs from its saved SHA-256; replay refused` |

After both planted-error runs I re-hashed the real packets: all 120 files still unchanged.

## 7. Failures, retries and corrections

Recorded in full, as the packet README requires.

1. **First environment attempt failed.** I built the venv on the system Python 3.10.12. `tools/run_offline_tests.py` aborted with 5 collection errors: `ImportError: cannot import name 'StrEnum' from 'enum'`, raised by `equity_research_crewai/src/equity_research_crewai/spinoff_seeker.py:9`. `enum.StrEnum` requires Python 3.11 or later, but `equity_research_crewai/pyproject.toml:6` declares `requires-python = ">=3.10,<3.14"`. **The declared floor is wrong; the real floor is 3.11.** On 3.10 the install succeeds and then five test modules fail to import. I rebuilt the venv on Python 3.12.16 and re-ran everything from there. Every result in this review is from the 3.12.16 environment.
2. **One test failed on my first guarded run, and it was my fault, not the code's.** `test_offline_startup_guard.py::test_socketpair_is_allowed_but_network_and_direct_loopback_are_blocked` failed with `OSError: [Errno 101] Network is unreachable` because my network namespace left the loopback interface down, and the guard deliberately permits `socket.socketpair()`. I brought loopback up inside the namespace (`ip link set lo up`), which severs external network just the same, and the suite then returned 332 passed, exit 0. I am recording this rather than quietly dropping the first run.
3. **`pip` did not finish resolving** inside this workspace's command time limit; I used `uv` instead, as described in section 2.
4. No other retries. No run was repeated to obtain a better result.

## 8. Code review of the replay path at `95e7f9a`

- **Confirmed.** Replay copies the saved run, then immediately verifies `verified_report.md`, `worksheet.md`, `worksheet.json` and `persona_output.md` against the saved `output_sha256`, and refuses on any difference (`one_desk.py:586-593`).
- **Confirmed.** On replay, `report.md` must equal a deterministic assembly of its saved parts, byte for byte, and must also match its recorded SHA-256 (`one_desk.py:700-716`).
- **Confirmed.** `--replay` cannot be combined with `--rebuild-worksheet` or `--worksheet-run` (`one_desk.py:560-561`, `798-799`), and cannot be combined with a screen (`one_desk.py:808`).
- **Confirmed.** Replay refuses outright if the saved `worksheet.md` or `worksheet.json` is missing; it will not fetch evidence or call the persona (`one_desk.py:647`).
- **Both suggestions from my November 30 review are now addressed.**
  - Stale-output risk: the run folder is now refused if it already exists (`one_desk.py:571-572`, `FileExistsError: Run folder already exists`). I tested this directly: a second replay with the same `--stamp` into the same folder exits 1 and overwrites nothing.
  - `worksheet.json` is now inside `output_sha256` and inside the replay check, so a tampered saved worksheet is caught by hash and not only by the numeric hook. My planted numeric error in section 6 was caught by exactly that check.

## 9. Conclusion

- **NVDA: reproducible.** Replay exit 0, report byte-identical, all component hashes match.
- **AMAT: reproducible.** Replay exit 0, report byte-identical, all component hashes match.
- **FDXF: reproducible.** Replay exit 0, report byte-identical, all component hashes match.
- **Offline: confirmed.** Zero network attempts across 332 tests, one audit and five replays; the guard log holds only my own self-test line.
- **Source integrity: confirmed.** No packet file and no tracked file changed, before or after, including through the planted-error tests.
- **Independent offline replay (Issue #5): I consider this item satisfied** on Linux, Python 3.12.16, CrewAI 1.15.45, at evidence commit `95e7f9a`.

What this does **not** cover, and I am not claiming it does: the filing and numeric review (Shivani's item), the human diagram labels, configuration approval provenance, or any judgment about whether the figures in these reports are correct. Reproducibility is not accuracy. The packet's own audit still lists `filing spot-checks`, `human diagram arrows` and `configuration approval provenance` as manual checks remaining.

This is a learning exercise, not financial advice.

AI assistance: Claude (Anthropic). I verified the sources myself; the judgments are mine.

Any remaining errors are my own.
