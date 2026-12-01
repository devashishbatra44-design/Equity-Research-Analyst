# Coordinator and acceptance controls

Status: local controls tested. Fresh company reports remain unaccepted.

The fresh command now creates one joined run folder before it starts the fixed team. `one_desk.py` passes that folder and the command-start timestamp through the CrewAI Flow to `week02/desk_steps.py`. The data step refuses to overwrite existing evidence. The coordinator freezes the human input copies before the team starts. Its team timing includes the actual team callback rather than a later copy operation.

Failures retain their folder. `one_desk_failure.json` names the failed part and distinguishes attempted parts from completed parts. A failed Strategy Manager result also blocks completion, even when a separate verifier artifact appears to pass.

New successful manifests hash `report.md`, `verified_report.md`, `worksheet.md`, `worksheet.json` and `persona_output.md`. Replay checks the structured worksheet hash and refuses a changed or missing hashed file. Existing output folders are refused. Historical runs without hashes do not gain retrospective hash evidence.

`audit_desk_run` is a read-only acceptance inventory. It checks required files, duplicate names, unmapped files, numeric claims, Manager/verifier marks, deterministic report assembly, success records and output hashes. Its output maps every file to its writer and reader. A passing inventory still needs human filing checks, diagram comparison, configuration approval and independent replay.

Local verification: **267 passed in 88.23 seconds**, Python **3.12.10**, installed CrewAI **1.9.3**, macOS Intel. The command used both the kernel network sandbox and a startup Python socket guard:

```sh
sandbox-exec -p '(version 1)(allow default)(deny network*)' .venv/bin/python tools/run_offline_tests.py
.venv/bin/python -m equity_research_crewai.numeric_hook_runner
```

The numeric hook returned exit code 0. The targeted auditor/replay/data-folder/coordinator suite passed 25 tests in 6.82 seconds. The startup guard deliberately raises on Python socket attempts; it does not claim to be an operating-system firewall on Windows or Linux.

The GitHub workflow installs CrewAI **1.15.45** on native Windows and Linux, checks dependency consistency and runs the offline tests and numeric hook. The workflow result must be recorded separately. Local 1.9.3 tests cannot prove 1.15.45 compatibility.

A separate bounded model preflight timed out after approximately 24.9 seconds with `APITimeoutError`. No replacement company report was produced. This is an endpoint blocker as well as the local dependency limit. No model response or financial result was invented.

Additional human gate: the default worksheet prose specifies FDXF and its fiscal period. It must be approved for the intended issuer and period before a new run. Copying a file does not establish that approval. No human rates or judgments were changed here.

The historical company folders and the immutable submitted Checkpoint 3 version remain unchanged. See [the acceptance checklist](ACCEPTANCE_CHECKLIST.md) for the remaining work.
