# Week 5 join and reading note

Join line: The fixed team saves `verified_report.md` and the full worksheet reads that saved run through a pipeline join; the persona step is a code call; and the hook checks the screen, required persona output, team report, worksheet, and final `report.md` before success.

The desk uses a workflow, not an open-ended autonomous agent. The task has a fixed order and a mandatory verifier.

Prompt chaining fits the analyst sequence. Each role reads bounded saved evidence and passes a saved output to the next role.

Routing fits the spinoff branch. A registry match enables the spin sections. A non-match prints `not applicable` and does not stop the other parts.

The orchestrator-worker pattern fits the specialist roles. The coordinator owns order, files, timing, and failure. The specialist roles own bounded analysis.

The worksheet does not use a tool join in the current graded path. The bounded persona call is internal to the worksheet workflow. It is a code call, not a file arrow between the agent team and the worksheet.

The pipeline join is explicit. The fixed agent team finishes first. The worksheet then reads the saved run. For the saved SUNE live workflow, `build_weekly_live_worksheet.py` reads `manifest.json`, `facts.json`, `market_summary.json`, `ownership_audit.json`, `frozen_numeric_config.json`, `10-k.txt`, `10-q.txt`, and `exhibit-99-1.txt`. It writes `worksheet.md`, `worksheet.json`, and `worksheet_calculations.json`. Final assembly reads `report.md` and `worksheet.md` and writes `live_report.md`. It does not read `filings.json`, `node_records.json`, or `role_outputs.json`.

The guard join is explicit. The deterministic output guard checks `screen.md` and the required `persona_output.md`. The team verifier writes canonical `verified_report.md` and `verifier_output.json`; the coordinator checks both before success. The numeric hook checks `worksheet.json` against `worksheet.md` and its cited saved inputs. The deterministic output guard also checks the final `report.md` by line. The joined-desk coordinator writes each result to `hook_result.json`. A refusal stops the run, writes `one_desk_failure.json`, and keeps the dated run folder. A successful Lab 08 or Lab 09 joined run writes the final joined report as `report.md`; `verified_report_rerun_*.md` is not the joined-desk output name.

Offline replay uses the run's saved inputs. It cannot fetch evidence, replace the frozen human configuration, rebuild a worksheet, or call the persona. A new worksheet build is a separate operation with new provenance. See [the corrective audit](REPLAY_REMEDIATION_2026-11-30.md) for the historical run failures.

The diagram must give each transferred file one arrow with its exact filename. It must not use bundles such as `team JSONs`, wildcards such as `verifier_*.json`, or one arrow for several files. `node_order.json` is a team output because `main.py` writes it while the nodes run. Branches, file transfers, and code calls must use different line styles. Dashed lines mean code calls only.

Andrew Ang's agentic-investment discussion supports specialization and challenge between agents. This desk keeps that idea, but it does not let an agent override filing provenance or code-calculated numbers.
