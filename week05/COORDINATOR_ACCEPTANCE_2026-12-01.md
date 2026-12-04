# Coordinator and acceptance controls

Status: local and native Windows/Linux controls pass. Fresh company reports remain unaccepted.

Latest code `0628c0cb6681e7952c1ff593b200520c53e634e4`, including AMAT valuation-period handling and bounded FDXF extraction, passes **308 tests** on each native Windows/Linux CrewAI **1.15.45** platform, clean dependency checks and saved numeric hooks. [CI result](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46684852881). The earlier coordinator-only results below are retained as historical validation, not the latest count.

The fresh command now creates one joined run folder before it starts the fixed team. `one_desk.py` passes that folder and the command-start timestamp through the CrewAI Flow to `week02/desk_steps.py`. The data step refuses to overwrite existing evidence. The coordinator freezes the human input copies before the team starts. Its team timing includes the actual team callback rather than a later copy operation.

Failures retain their folder. `one_desk_failure.json` names the failed part and distinguishes attempted parts from completed parts. A failed Strategy Manager result also blocks completion, even when a separate verifier artifact appears to pass.

New successful manifests hash `report.md`, `verified_report.md`, `worksheet.md`, `worksheet.json` and `persona_output.md`. Replay checks the structured worksheet hash and refuses a changed or missing hashed file. Existing output folders are refused. Historical runs without hashes do not gain retrospective hash evidence.

`audit_desk_run` is a read-only acceptance inventory. It checks required files, duplicate names, unmapped files, numeric claims, Manager/verifier marks, deterministic report assembly, success records and output hashes. Its output maps every file to its writer and reader. A passing inventory still needs human filing checks, diagram comparison, configuration approval and independent replay.

Coordinator baseline local verification: **286 passed in 85.31 seconds**, Python **3.12.10**, installed CrewAI **1.9.3**, macOS Intel. Later AMAT/FDXF changes have separate results in `FINAL_AUDIT.md`. The kernel sandbox denied external network access. Its loopback allowance supports the standard-library socket-pair test; the Python guard permits that connection only inside the socket-pair factory and refuses ordinary loopback connections, external connections and DNS:

```sh
sandbox-exec -p '(version 1)(allow default)(deny network*)(allow network* (remote ip "localhost:*"))(allow network* (local ip "localhost:*"))' .venv/bin/python tools/run_offline_tests.py
.venv/bin/python -m equity_research_crewai.numeric_hook_runner
```

The numeric hook returned exit code 0. The targeted auditor/replay/data-folder/coordinator suite passed 25 tests in 6.82 seconds before the later input-selection and registration changes. The startup guard does not claim to be an operating-system firewall on Windows or Linux.

The GitHub workflow installed CrewAI **1.15.45** on native Windows and Linux at `9eebe6155217f5b3a5a5c6d178075c51a95510ab`. Both passed dependency checks, **286 tests** and the numeric hook. Windows took **47.61 seconds**; Linux took **45.17 seconds**. [CI result](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46603342984). An earlier guard blocked Windows' internal event-loop socket pair; that harness defect was corrected without permitting ordinary network calls. These tests establish control compatibility, not company-report accuracy.

The first bounded model preflight timed out after approximately 24.9 seconds with `APITimeoutError`. A later preflight with a 45-second timeout received a response in **14.4 seconds**. Endpoint availability may have recovered. A preflight is not a full desk run. No replacement company report was produced or invented.

Additional human gate: the default worksheet prose specifies FDXF and its fiscal period. It must be approved for the intended issuer and period before a new run. Copying a file does not establish that approval. No human rates or judgments were changed here.

The CLI now accepts `--persona-file` and `--worksheet-config` for fresh runs only. New spinoff worksheets save and validate the complete SEC registration submission once and cite it in the manifest. Bounded transaction extraction now retains cited facts in `worksheet_calculations.json`; ambiguous or missing inputs remain `not known`. See `FDXF_FILING_REVIEW_2026-12-01.md`. It does not certify a recurring annual cost or compute a normalized spin value from unchecked costs. Historical cash-flow arithmetic preserves exact source amounts instead of rounding its inputs. Real filing units, period alignment and transaction facts still require independent review.

The private WRDS/CRSP calculator computes eight prior release reactions and their median from a supplied licensed extract. It refuses repository-local paths, proxy prices, split-factor changes and invalid event coverage. It leaves the human hand check pending. No licensed company result is claimed.

[Integration PR #13](https://github.com/devashishbatra44-design/Equity-Research-Analyst/pull/13) is a draft. The merge-tree check against rewritten `main` reports no conflicts. No merge was performed.

The historical company folders and the immutable submitted Checkpoint 3 version remain unchanged. See [the acceptance checklist](ACCEPTANCE_CHECKLIST.md) for the remaining work.
