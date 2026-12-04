# Week 5 — One desk and live record

Instructor update: Checkpoint 3 is due November 30, 2026. The announcement does not state an exact submission time. See [the saved announcement record](INSTRUCTOR_ANNOUNCEMENT_2026-11-23.md).

## Joined desk

Current acceptance status: replacement technical work and both independent reviews are complete and coordinator-audited. Jason's clean contribution and final approved integration remain pending. This local integration candidate is not a main-branch merge. The December 2 NVDA/AMAT/FDXF replacement packets pass local checks on CrewAI 1.9.3, with 332 offline tests passing. Historical invalid runs remain preserved and refused. See [current acceptance](ACCEPTANCE_CHECKLIST.md) and [replacement evidence](evidence/FRESH_LOCAL_VALIDATION_20261202.json). Checkpoint 3 submission is now verified from the user's screenshot.

The join line is: The fixed team saves `verified_report.md`; the worksheet reads that saved run through a pipeline join; the analyst's persona step is a code call; and the hook checks `screen.md`, `persona_output.md`, `verified_report.md`, `worksheet.json`, and the final `report.md` before success.

Historical FDXF command below is retained for provenance. Current controls refuse its incomplete historical evidence; it is not the accepted replacement replay:

```bash
PYTHONPATH=equity_research_crewai/src .venv/bin/python -m equity_research_crewai.one_desk FDXF \
  --source-run week03/runs/FedEx_Freight_Holding_Company_Inc_FDXF_20261122_213231 \
  --worksheet-run week04/runs/worksheet_FDXF_20261120_023851
```

Run a fresh U.S. ticker:

```bash
PYTHONPATH=equity_research_crewai/src .venv/bin/python -m equity_research_crewai.one_desk TICKER --peers PEER1,PEER2
```

Run the first ranked name from the latest saved seeker report:

```bash
PYTHONPATH=equity_research_crewai/src .venv/bin/python -m equity_research_crewai.one_desk screen
```

The latest report is selected by its saved run timestamp, with its path as the tie-breaker. The command preserves the saved rank order and resolves the first ranked company through that report's registry. It does not rerank names or ask a model to choose. Use `--seeker-report PATH` to select a particular saved report. The pick records the source report's SHA-256. An empty screen stops before the team unless you explicitly provide `--fallback-ticker TICKER`; use a non-spinoff ticker to continue with spinoff sections not applicable. A missing ticker or mismatched registry is an error, not a reason to choose another ranked name.

Open the joined desk page:

```bash
.venv/bin/python -m streamlit run equity_research_crewai/src/equity_research_crewai/ui.py
```

Choose `Ticker`, `Latest saved screen`, or `Offline replay`, then select `Run joined desk`. The page invokes the same `one_desk` command and displays its successful final `report.md`. Manual price fields belong to the separate legacy Week 3 controls. They are not required or passed to the joined desk. A failed run clears the previous displayed success report.

The fresh path uses the fixed CrewAI Flow. It needs the existing SEC and model configuration. It also needs either `LSEG_CLOSES_EXPORT` pointing to a licensed export outside the repository or an active LSEG Workspace desktop session. If neither source is present, price, median daily dollar volume, view, and conviction print `not computed`. The desk does not use a public price source as a fallback.

Use `--persona-file PATH --worksheet-config PATH` to supply the human-approved inputs for a fresh issuer. They are copied under the standard run-local names and the numeric configuration is frozen before the team starts. These options cannot replace saved inputs in replay or prepared runs. The default worksheet prose refers to FDXF; do not treat copying it as issuer-specific approval for NVDA or AMAT.

`--replay SAVED_RUN` uses only the saved run's screen, pick, human inputs, configuration, worksheet, and persona output. It cannot fill in missing evidence or call the model. Incomplete historical runs are refused. A new worksheet can be built explicitly with `--source-run SAVED_TEAM_RUN --rebuild-worksheet`; this may fetch ownership evidence and call the persona, and is not an offline replay. Keep the historical source folder unchanged.

`screen.json` is the machine-readable seeker result. `screen.md` is its human-readable rendering. Every run contains both files and a local copy of `registry.json`.

`verifier_input.json` is the structured claim snapshot supplied to the verifier. `verifier_output.json` contains the verifier marks. `verified_report.md` is the only verified team report. The joined final report is `report.md`. The joined desk removes the duplicate `facts.csv`, `peers.csv`, `team_report.md`, `verifier_input_team_report.json`, and `verifier_output_team_report.json` files.

See [the file contract](ONE_DESK_FILE_CONTRACT.md) for each kept file's writer and reader.

Fresh execution now creates the joined folder before the team starts. The team writes into that same folder. The manifest records the command start, actual part timings, and hashes of the five checked outputs, including `worksheet.json`. A failure retains the folder and names the failed part. Fresh network-request counts are recorded as unmeasured rather than inferred from filing counts.

Audit a completed replacement folder without fetching data or calling a model:

```bash
python -m equity_research_crewai.audit_desk_run week05/runs/NEW_RUN
```

The audit prints the relative file list, writer/reader inventory, missing files and acceptance errors. Exit code 0 means ready for independent review. Human filing checks, configuration approval, diagram comparison and independent replay remain separate requirements. See [the coordinator audit](COORDINATOR_ACCEPTANCE_2026-12-01.md).

- [Requirement trace](REQUIREMENTS.md)
- [Remaining acceptance checklist](ACCEPTANCE_CHECKLIST.md)
- [Screen route and page verification](SCREEN_AND_UI_AUDIT.md)
- [Windows replay correction and retest status](WINDOWS_REPLAY_FIX_2026-12-01.md)
- [Full link audit](LINK_AUDIT.md)
- [Join and reading note](JOIN_AND_READINGS.md)
- [FDXF three-column measurement](THREE_COLUMN_MEASUREMENT.md)
- [Partner-chosen NVIDIA three-column measurement](THREE_COLUMN_MEASUREMENT_NVDA.md)
- [Lab 08 proof](LAB08_PROOF.md)
- [Lab 09 offline replay audit](LAB09_REPLAY_AUDIT.md)
- [Checkpoint 3 proposal draft](CHECKPOINT3_PROPOSAL.md)
- [Instructor extension announcement](INSTRUCTOR_ANNOUNCEMENT_2026-11-23.md)
- [Team contribution status](TEAM_CONTRIBUTION_STATUS.md)
- [FDXF joined run](runs/desk_FDXF_20261124_130000/report.md)
- [SUNE non-registry joined run](runs/desk_SUNE_20261124_140000/report.md)
- [NVIDIA partner-test joined run](runs/desk_NVDA_20261129_154402/report.md)
- [Applied Materials partner-test joined run](runs/desk_AMAT_20261129_151825/report.md)

Owned thing: We own a pre-registered spinoff factor-validation check that freezes F1-F3 before the test return and reports every comparison and missing observation.

## Live record

Company: SUNation Energy, Inc. (`SUNE`)

EDGAR Accepted time: November 20, 2026, at 5:26:25 PM Eastern.

Twenty-four-hour deadline: November 21, 2026, at 5:26:25 PM Eastern.

- [Combined live report and investor worksheet](runs/live/SUNE_20261121_022515/live_report.md)
- [SUNE correction and provenance disclosure](runs/live/SUNE_20261121_022515/REPORT_CORRECTION.md)
- [Current SUNE code-only verification](runs/live/SUNE_20261121_022515/verified_report_current.md)
- [Structured worksheet](runs/live/SUNE_20261121_022515/worksheet.json)
- [Human worksheet configuration](runs/live/SUNE_20261121_022515/HUMAN_WORKSHEET_CONFIG.md)
- [Worksheet configuration timing disclosure](runs/live/SUNE_20261121_022515/WORKSHEET_CONFIG_TIMING_DISCLOSURE.md)
- [Human investor persona](runs/live/SUNE_20261121_022515/HUMAN_INVESTOR_PERSONA.md)
- [Numeric hook test](runs/live/SUNE_20261121_022515/NUMERIC_HOOK_TEST.md)
- [Final pre-push audit](FINAL_AUDIT.md)
- [Step 7 live-report audit](STEP7_LIVE_REPORT_AUDIT.md)
- [Step 8 README audit](STEP8_README_AUDIT.md)
- [Step 9 hit-rate audit](STEP9_HIT_RATE_AUDIT.md)
- [Week 5 hit-rate row](HIT_RATE.md)

The historical Week 5 close and 30-session liquidity summary were derived from the Nasdaq official historical endpoint. This is disclosed as a deviation from the Week 4 LSEG closes-reader contract. The raw close list remains outside the repository. Future live runs must use the configured LSEG reader or record the input as unavailable.
