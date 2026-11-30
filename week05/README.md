# Week 5 — One desk and live record

Instructor update: Checkpoint 3 is due November 30, 2026. The announcement does not state an exact submission time. See [the saved announcement record](INSTRUCTOR_ANNOUNCEMENT_2026-11-23.md).

## Joined desk

The join line is: The fixed team saves the verified report and the worksheet reads that saved run through a pipeline join; the analyst's persona step is a code call; and the hook checks the screen, persona output when produced, team report, worksheet, and final report before success.

Run the saved FDXF proof:

```bash
PYTHONPATH=equity_research_crewai/src .venv/bin/python -m equity_research_crewai.one_desk FDXF \
  --source-run week03/runs/FedEx_Freight_Holding_Company_Inc_FDXF_20261122_213231 \
  --worksheet-run week04/runs/worksheet_FDXF_20261120_023851
```

Run a fresh U.S. ticker:

```bash
PYTHONPATH=equity_research_crewai/src .venv/bin/python -m equity_research_crewai.one_desk TICKER --peers PEER1,PEER2
```

The fresh path uses the fixed CrewAI Flow. It needs the existing SEC and model configuration.

- [Requirement trace](REQUIREMENTS.md)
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
