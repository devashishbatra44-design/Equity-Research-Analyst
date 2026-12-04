# Lab 08 proof

**SUPERSEDED — November 30, 2026.** The saved FDXF and SUNE joined runs failed independent clean-clone replay. The earlier success statements below are historical claims, not current acceptance evidence. See [the corrective audit](REPLAY_REMEDIATION_2026-11-30.md).

Checked: November 24, 2026

## Real FDXF run

Run folder: `week05/runs/desk_FDXF_20261124_130000/`

Stable part order:

1. `screen`
2. `pick`
3. `team`
4. `worksheet`
5. `hook`
6. `report-with-view`

Saved timing record:

| Part | Seconds |
|---|---:|
| screen | 0.003436 |
| pick | 0.000756 |
| team | 9.850881 |
| worksheet | 0.000270 |
| hook | 0.050769 |
| report-with-view | 0.004509 |

The run reused saved filings. It made 0 new fetches. The clean hook result is `ok: true` with no errors.

The team verifier reports 52 checked claims, 0 wrong, 0 unsupported, 0 missing, and 1 correctly marked `Not in filings`.

## Real non-registry run

Run folder: `week05/runs/desk_SUNE_20261124_140000/`

The saved seeker result marks every spinoff section `not applicable`. The pick, team, worksheet, hook, and report parts still ran.

The SUNE team verifier reports 29 checked claims, 0 wrong, 0 unsupported, 0 missing, and 1 correctly marked `Not in filings`.

## Replay proof

The original and sandboxed replay reports have the same SHA-256:

`385a596ba614f3b96043d25ab99b7152ec07dc93d9aca2002538257225cc7a74`

The replay used the saved joined folder as its input. The replay path has no fetch operation.

## Seeded-error proof

`test_numeric_error_by_one_is_refused_with_claim_and_line` changes a deterministic sum from 5 USD to 6 USD. The hook refuses claim `L001_T01` because the printed arithmetic does not recompute.

`test_hook_failure_stops_and_retains_folder` confirms that a team-verifier failure stops before `report-with-view` and retains the failed folder.

## Full-suite proof

Command:

```bash
.venv/bin/python -m pytest equity_research_crewai/tests tests week01 week02 -q
```

Result after the final verifier and non-registry fixes: 202 tests passed in 182.97 seconds.

The project numeric Stop hook also completed with exit code zero and no output.
