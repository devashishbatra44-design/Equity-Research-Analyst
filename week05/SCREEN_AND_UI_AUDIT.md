# Screen route and joined-desk page verification

Checked: November 30, 2026.

Status: local real-model screen/UI acceptance is complete for the explicit saved FDXF screen. The original synthetic check below keeps its November 30 scope.

## Saved-screen route

`one_desk screen` selects the latest saved seeker report by its recorded run timestamp, with the path as a deterministic tie-breaker. `--seeker-report PATH` selects an explicit saved report. Its sibling `registry.json` is used unless `--registry PATH` is supplied.

The command reads the saved Ranked section, preserves its order, excludes unranked rows, and resolves its first ranked company's ticker through the matching registry. It neither recomputes factor points nor asks a model to choose. Missing or ambiguous registry rows are refused. A fallback applies only to an actually empty ranking; it cannot override a missing ticker on the first ranked row.

An empty screen requires an explicit `--fallback-ticker TICKER` before the remaining desk can run. A non-spinoff fallback produces not-applicable spin sections. No company is invented when the screen is empty. `screen` cannot replace a replay's saved ticker or pick.

The existing `pick.json` records the selection method, saved report path/hash and selected company. No new run-folder file is introduced. Replay retains the saved pick and needs no external seeker report.

## Page

The primary page control invokes `equity_research_crewai.one_desk` for ticker, latest saved screen, or offline replay. It parses `Final report:` and displays only a successful joined `report.md` inside the configured Week 5 run root. The separate legacy Week 3 control remains available.

The page preserves the successful output across a Streamlit rerun. A later failed run clears the previous success output. Manual price inputs are not required or passed to the joined command. LSEG remains the joined worksheet's market-data source; missing required market data retains not-computed outputs.

## Verification scope

The full suite passed **250 tests in 105.58 seconds** under installed CrewAI 1.9.3 with the macOS kernel network sandbox. After the final page diagnostic edit, the screen/UI/source-reuse checks passed **16 tests in 8.89 seconds**. The numeric hook returned exit code 0, and `git diff --check` passed. CrewAI 1.15.45 validation is not claimed.

The CLI tests use a synthetic saved seeker report, registry and prepared team. They verify routing to the first saved ranked ticker, pick provenance, empty-screen fallback, malformed-input refusal, and preservation of a replay's saved selection.

Streamlit AppTest tests simulate the subprocess. They exercise all three run modes, successful final-report display, refresh persistence, empty-input rejection, failed-run display, stale-success clearing, and path restrictions. A full-page AppTest also verifies that the joined and legacy controls render together.

The existing saved seeker report was parsed locally without fetching data or running the model. A local Streamlit server returned HTTP 200. These checks establish wiring and rendering behavior; they do not establish successful fresh model output, CrewAI 1.15.45 compatibility, or acceptance of historical run folders.

See `REPLAY_REMEDIATION_2026-11-30.md` and `ACCEPTANCE_CHECKLIST.md` for the remaining real-run and independent-review gates.

This is a learning exercise, not financial advice.

AI assistance: OpenAI Codex. I verified the sources myself; the judgments are mine.

Any remaining errors are my own.

## December 2 actual screen and UI execution

The real Streamlit AppTest starts the actual screen CLI subprocess, with no model or subprocess mock. It selects FDXF from `week04/runs/seeker_20261119/report.md`, using the matching row in the full saved registry. The source screen retains its November 19 date and ranking. This check does not claim a current screen census. The run fetches its own SEC evidence and uses the real configured service with a process-only `gpt-oss:120b` override. The frozen FDXF inputs remain unchanged.

The final report passes the current file inventory, Manager/verifier, ownership, quiet numeric hook, identical guarded replay and both planted-copy refusals. The page displays the report after Streamlit's standard dedent and outer-whitespace trim and preserves it on refresh. A separate actual UI replay also passes. Saved report bytes are unchanged. Earlier refused attempts remain in the execution history. The [UI validation record](../outputs/FIN67110_Fresh_Desk_2026-12-02/validation/UI_SCREEN/validation.json) and execution receipt retain the source paths and hashes.

Final local offline suite: 332 passed in 83.99 seconds. Native Windows/Linux validation is waived by Devashish and remains untested for this patch. This AppTest is not an eligible person's independent README-only ready check or an in-room presentation.
