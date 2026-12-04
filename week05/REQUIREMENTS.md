# Week 5 requirement trace

Historical trace checked: November 30, 2026. Current summary updated: December 4, 2026.

Current acceptance status: replacement runs, controls and teammate reviews are complete and coordinator-audited. The user-reassigned coordinator provenance review is also complete. Final publication and approved integration remain pending. [December 3 current status](CURRENT_STATUS_20261203.md) supersedes the older technical pending labels in the historical trace below. The historical failures remain preserved in [the corrective audit](REPLAY_REMEDIATION_2026-11-30.md).

## Current replacement evidence

The historical tables below retain their November 30 findings. These later results supersede their replacement-pending labels without changing any old run.

| Requirement | Current result | Evidence |
|---|---|---|
| D10: real saved-screen workflow and UI | Complete locally; the screen is an explicitly dated historical snapshot | `evidence/FRESH_LOCAL_VALIDATION_20261202.json` |
| D11 / P06A: offline partner replay and FDXF regression | Complete; Jeenay's authored Linux replay review is returned and audited at evidence commit 95e7f9a | `team_reviews/JEENAY_INDEPENDENT_REPLAY_20261203.md` |
| D14: verified core claims and controls | Complete for the accepted replacement packets; old refusals remain historical | `review_packets/20261203/PACKET_INDEX.json`; Shivani's source review |
| P03 / P04: replacement NVDA and AMAT runs | Complete on Intel Mac / Python 3.12.10 / CrewAI 1.9.3, with separate Linux / Python 3.12.16 / CrewAI 1.15.45 offline review | `review_packets/20261203/README.md` |
| P06: partner measurements | Both thirteen-row comparisons complete; filing review is separately audited | `THREE_COLUMN_MEASUREMENT_NVDA_20261202.md`; `THREE_COLUMN_MEASUREMENT_AMAT_20261202.md` |
| Diagram file connections | Complete under Devashish's authorized AI improvement scope after his human first draft | `evidence/checkpoint3_desk_diagram_ai_update_20261203.pdf` |
| Costco base rate | Complete for the user-approved LSEG scope; instructor classroom permission for LSEG is recorded from Devashish and the source exception is closed | `evidence/costco_base_rate_20261203/SELECTION_AND_LSEG_APPROVAL_20261203.json` |

No new full Windows matrix, live model equivalence, Week 6 ready check or main merge is inferred. See [current status](CURRENT_STATUS_20261203.md).

## Lab 08: one desk

| ID | Requirement | State | Evidence |
|---|---|---|---|
| D01 | One command accepts a U.S. ticker. | Complete | `one_desk TICKER`; a fresh ticker delegates to the existing fixed CrewAI Flow |
| D02 | Code fixes the order. | Complete | `screen`, `pick`, `team`, `worksheet`, `hook`, `report-with-view` in `PART_ORDER` |
| D03 | Use one run folder. | Complete | `runs/desk_FDXF_20261124_130000/` |
| D04 | Reuse saved filings and avoid a duplicate fetch. | Complete | Manifest records saved-file reuse and zero new fetches |
| D05 | Print seconds for each part. | Complete | The real run printed all six part timings; the team part took 9.851 seconds |
| D06 | Keep non-spin sections `not applicable` while the rest runs. | Complete | Real `runs/desk_SUNE_20261124_140000/` run and automated non-registry test |
| D07 | Stop on failure and retain the folder. | Complete | Automated hook-failure test |
| D08 | Name every filing read on the first report line. | Complete | `runs/desk_FDXF_20261124_130000/report.md` |
| D09 | Run the Lab 07 worksheet name. | Complete | FDXF joined run |
| D10 | Run a name from the saved screen. | Route implemented; synthetic workflow tested; live acceptance pending | `one_desk screen` preserves the saved rank order, resolves its top ticker, and records selection provenance in `pick.json`; see `SCREEN_AND_UI_AUDIT.md`. |
| D11 | Replay with no network and produce the same report. | Failed on historical evidence; code regression tests pass | Independent replay refused FDXF and SUNE; fresh valid runs and independent confirmation remain required |
| D12 | Change one worksheet amount by one and refuse completion by claim and line. | Complete | `test_numeric_error_by_one_is_refused_with_claim_and_line` |
| D13 | Print stable order. | Complete | `test_joined_desk_uses_fixed_order_one_folder_and_filing_first_line` |
| D14 | Verify all eleven core claims. | Not accepted on historical FDXF evidence | Canonical verifier contains 8 Unsupported marks; resolve claims and rerun verifier |

## Lab 09: prove it together

| ID | Requirement | State | Evidence or required action |
|---|---|---|---|
| P01 | Another team chooses two U.S. companies that reported in the prior 30 days. | Complete | Group 7 chose NVIDIA and Applied Materials; both reporting 8-K filings are recorded in `PARTNER_TEST_INPUT.md` |
| P02 | At least one choice is from the Week 4 build-out set. | Complete | NVIDIA appears in the course's Week 4 AI build-out starting set |
| P03 | Run both choices with one command. | Incomplete historical runs; replacements required | Replace NVDA and AMAT partner runs. FDXF is the additional spinoff regression run. Use CrewAI 1.15.45 and report the exact commit and commands. |
| P04 | Keep two folders and two reports. | Historical folders retained; accepted replacements pending | The old folders exist but fail acceptance. Supply complete replacement NVDA/AMAT folders and reports, plus FDXF regression evidence. |
| P05 | Spot-check the first filing line. | Complete | NVDA lists 10-K `0001045810-26-000021`, 10-Q `0001045810-26-000075`, and 8-K `0001045810-26-000088`; AMAT lists 10-K `0001628280-25-056742`, 10-Q `0001628280-26-058235`, and 8-K `0001628280-26-073360` |
| P06 | Complete the three-column measurement. | Historical table exists; full remeasurement required | Historical NVDA worksheet has no numeric claims; measure a complete replacement workflow against the filing |
| P06A | Replay both partner runs without network or model calls. | Failed independent check | Jeenay found NVDA refused and AMAT changed; repeat on complete replacement NVDA and AMAT runs |
| P07 | Finish the Checkpoint 3 proposal. | Diagram complete; team evidence pending | The human-drawn diagram is embedded in `CHECKPOINT3_PROPOSAL.md`; obtain Jason's own repository contribution; Jeenay, Jason, and Shivani have confirmed roles. |
| P08 | Save a Week 5 live report in the live folder. | Complete and pushed within 24 hours | `STEP7_LIVE_REPORT_AUDIT.md`; rewritten SUNE commit `92e0adc31145b54f1705f4501e2039ce5a5e3efd` reached `origin/main` 23 hours, 1 minute, and 42 seconds after EDGAR acceptance |
| P09 | Update the README with the join and owned thing. | Present on the handoff branch; final merge pending | Root README places the join directly below the owned feature and names canonical `verified_report.md`; see `STEP8_README_AUDIT.md`. |

## Pre-session work

| Item | State | Evidence or limit |
|---|---|---|
| Retain hit-rate and Lab 07 runs | Complete | Week 4 and Week 5 records remain saved; `STEP9_HIT_RATE_AUDIT.md` records the completed SUNE reaction |
| Write one join line after reading skills and subagents | Complete | `JOIN_AND_READINGS.md` |
| Step 3 pending bundle | Diagram complete; contribution pending | The human-drawn desk diagram is saved; all requested role confirmations are complete; Jason's own repository contribution remains pending. |
| Unidentified Step 10 | Unscoped coordination note, outside established Week 5 requirements | No original task scope was located. Not a Week 5 completion blocker; no unknown work is marked completed |
| Costco eight-release WRDS/CRSP base rate | Licensed-data input required | `COSTCO_BASE_RATE_INPUT.md`; no licensed result is invented |
| Select the Week 5 live release and runner | Complete | SUNE; Devashish Batra; pushed within 24 hours |

## Checkpoint 3

Devashish supplied the Brightspace screenshot on December 3. It verifies submission 24038859 with the proposal attached, on November 30 at 3:33 AM as displayed; the time zone is unshown. Devashish confirms successful on-time submission. The immutable submitted version remains unchanged. Repository acceptance work is still incomplete.

The original schedule stated November 19, 2026, at 11:59 PM Eastern. An instructor announcement posted on November 23, 2026, at 8:57 PM EST extended the due date to November 30, 2026. The announcement does not state an exact submission time.

Evidence: `INSTRUCTOR_ANNOUNCEMENT_2026-11-23.md` and `evidence/checkpoint3_extension_announcement_2026-11-23.png`.

Devashish owns any later Brightspace resubmission. Repository changes do not update an uploaded file or immutable commit link.
