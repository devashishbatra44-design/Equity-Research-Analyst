# Independent replay findings and corrective work

Date: November 30, 2026.

Status: coordinator fixes tested locally; fresh real-run validation remains pending.

Jeenay independently tested commit `3cdb02d` with CrewAI 1.15.45 and reported that the committed desk runs did not reproduce. Her evidence is in [issue #5](https://github.com/devashishbatra44-design/Equity-Research-Analyst/issues/5#issuecomment-7282379756). Shivani documented missing worksheet files and zero checked numeric claims in [PR #11](https://github.com/devashishbatra44-design/Equity-Research-Analyst/pull/11#issuecomment-7273569058).

## Reproduced defects

- AMAT: final assembly differed from the saved final report. The saved generic worksheet contained zero numeric claims and lacked the full worksheet evidence.
- NVDA: canonical `verified_report.md` and `verifier_output.json` contained 2 Wrong and 1 Unsupported claim. The saved success record did not establish a valid passing run. Its generic worksheet also contained zero claims.
- FDXF: the canonical team report contained 8 Unsupported claims. Copying the current global human configuration over the saved configuration additionally broke the saved worksheet's numeric checks.
- SUNE: copying the current global configuration broke the saved worksheet's numeric checks. A further check found 20 non-passing marks in canonical `verifier_output.json`, despite the passing summary in `verified_report.md`. A passing header cannot override these marks.

The historical reports, configuration files, and verifier records remain unchanged. Their earlier success/replay claims are withdrawn. A historical correction or a fresh replacement must retain its actual provenance and date.

## Code changes

- Preserve existing run-local human files and frozen configuration.
- Offline replay reads the saved screen, pick, worksheet, and persona. It cannot rebuild a missing worksheet, fetch ownership or market evidence, or call a model.
- Check structured `code_marks` as well as the report summary. Either can refuse completion.
- Refuse a financial run with zero worksheet numeric claims or missing required worksheet files.
- Refuse a saved final report that differs from assembly of its saved parts. Do not silently substitute a changed replay report.
- Save output SHA-256 values for new successful runs. Check saved component hashes during replay and the persona hash during output verification.
- Read `View:` from the full worksheet before its qualitative judgment. Preserve decimals in the deciding value.
- Refuse non-LSEG saved market summaries when building a new worksheet. Report an incomplete ownership audit as `not known`.
- Store repository source paths relative to the repository when possible.
- Refuse a persona response with missing or reordered headings, or a repeated numeric amount instead of evidence IDs. A refusal retains the input and stops the desk.

## Verification

The full suite passed **236 tests in 101.11 seconds** under installed CrewAI 1.9.3 with the macOS kernel network sandbox. The final targeted suite passed **23 tests in 4.97 seconds** after the last coordinator edits. The portable numeric hook returned exit code 0. CrewAI 1.15.45 acceptance is still assigned to Jason.

Regression tests exercise frozen-input preservation, structured verifier refusals, zero-claim refusals, missing-file refusals, network-free replay, stale-report refusal, decimal preservation, and persona integrity.

The full-workflow test uses synthetic filings and a stubbed persona response. It builds the full worksheet, checks its numeric claims, replays with sockets, DNS, evidence calls and model calls refused, and compares final report bytes. It also seeds a changed amount in a final-report copy and confirms a line-specific refusal. This is automated control evidence, not a substitute for real company runs.

The real AMAT worksheet rebuild used saved team evidence. It completed the ownership audit and wrote `model_input.md`, then failed at the configured model endpoint with a DNS/connection error. It retained its failed folder outside the repository at `/tmp/week5-fixed-evidence/desk_AMAT_full_validation`. No successful persona response or completed real run is claimed.

A connectivity recheck later resolved the configured host and received HTTP 200 from the endpoint root. A persona retry still did not return a response and was interrupted while waiting for response headers. Root-page connectivity therefore does not establish that model completion works. The retained handoff contains C1-C3 code results and no close, volume, or P/E fields.

## Remaining acceptance work

1. Validate the corrected commit on CrewAI 1.15.45. This Mac still has 1.9.3 installed.
2. Run fresh AMAT and FDXF desks; also replace the incomplete NVDA partner run. Resolve actual team-verifier failures rather than overriding marks.
3. Use LSEG evidence or explicitly unavailable price inputs. Keep licensed exports and close lists outside Git.
4. Obtain nonempty full worksheets, the bounded persona outputs and complete run-folder file lists.
5. Replay each new saved run with the network off and compare final report bytes.
6. Ask Jeenay to repeat independent replay and Shivani to repeat numeric-control review on the new exact commit.
7. Rebuild the partner three-column measurement and check diagram arrows against the new run files.

Checkpoint 3 submission was reported complete by Devashish. This correction does not alter the immutable submitted commit or claim a grade.
