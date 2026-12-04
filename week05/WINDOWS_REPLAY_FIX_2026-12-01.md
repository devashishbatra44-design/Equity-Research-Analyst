# Windows replay line-ending correction

Date: December 1, 2026.

Later automated retest: Windows and Linux each pass 286 tests on CrewAI 1.15.45 at `9eebe61`. Dependency checks and numeric hooks also pass. [CI evidence](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46603342984). The historical local results below remain scoped to their earlier code. Shivani's independent review update and replacement company evidence are still required.

Shivani reported two failing replay tests on Windows with CrewAI 1.15.45 at `a114706`. Her finding is recorded in [PR #11](https://github.com/devashishbatra44-design/Equity-Research-Analyst/pull/11#issuecomment-7296069822).

## Cause and correction

The final report writer used `Path.write_text` with platform-default newlines. Windows could write CRLF bytes even though replay compared the saved bytes with UTF-8/LF assembly. Text equality passed, but byte equality failed.

New joined reports now use explicit UTF-8/LF bytes. The verified team report is copied byte-for-byte instead of being decoded and rewritten with the host's default newline convention. A valid legacy CRLF final report is checked against deterministic assembly with CRLF-to-LF normalization, then copied using its exact original bytes. Any saved final-report SHA-256 must still match. Changed amounts, extra content and invalid hashes remain refusals.

The new `.gitattributes` disables Git text conversion only for saved run snapshots under Weeks 2 through 5. This prevents `core.autocrlf` from changing hash-checked evidence. Existing artifacts have not been renormalized or rewritten.

## Verification

The full suite passed **255 tests in 92.49 seconds** with network access blocked by the macOS kernel sandbox under installed CrewAI 1.9.3. This is local regression evidence, not native Windows acceptance.

Two new tests failed before the fix: simulated Windows-default text writes and a legacy CRLF report replay. Both pass after the correction. Additional tests confirm that CRLF does not hide a changed amount, changed newline bytes with an inconsistent saved hash are refused, and Git's `core.autocrlf=true` leaves LF and CRLF run-snapshot content unchanged.

The targeted replay, full-worksheet and coordinator suite passed **28 tests in 11.42 seconds** under installed CrewAI 1.9.3. The numeric hook returned exit code 0. Git attributes report `text: unset` for the saved run paths. Native Windows validation of this corrected commit remains pending.

Native retest command from the repository root:

```bash
python -m pytest equity_research_crewai/tests/test_replay_regressions.py equity_research_crewai/tests/test_full_worksheet.py equity_research_crewai/tests/test_one_desk.py -q
```

Record the exact commit and installed CrewAI version with the Windows result. The previously failing tests are `test_offline_replay_preserves_report_inputs_and_never_uses_global_inputs` and `test_full_pipeline_replays_identically_without_another_persona_call`.

## Review status

Jeenay has independently confirmed 236 tests at `daf477a` on macOS with CrewAI 1.15.45 and network blocked. That result predates this correction and the screen/UI changes; it does not prove this commit passes on Windows.

Shivani's updated review at `85da1fc` is substantive contribution evidence. Her two Windows failures are tracked here rather than being treated as missing work from her. The complete replacement NVDA/AMAT runs, additional FDXF regression run, and final independent acceptance remain pending.

This is a learning exercise, not financial advice.

AI assistance: OpenAI Codex. I verified the sources myself; the judgments are mine.

Any remaining errors are my own.
