# WFCF report correction record

Correction date: November 29, 2026.

The November 14 live-report commit remains the historical deadline record. This correction does not change that commit time.

The saved `report.md` is a human-audited correction. It is not an exact reconstruction of `role_outputs.json`. The exact reconstruction is preserved as `raw_model_report.md`, and `report_provenance.json` binds both files by SHA-256.

The saved Strategy Manager status was `failed_after_one_retry`. The original `verifier_output.json` also does not reproduce from the committed verifier code. It is retained as historical evidence and is superseded for current checking by `verifier_output_current.json` and `verified_report_current.md`.

The current code-only verifier checks 82 numerical claims. It marks 81 claims `Correct` and 1 claim `Not in filings`. It reports 0 `Wrong`, 0 `Unsupported`, and 0 `Missing` claims. The `Not in filings` result concerns a debt input that the supplied filings do not support; missing debt is not treated as zero.

The correction adds the latest-quarter GAAP diluted EPS claim. The value is 0.17 USD per diluted share for the quarter reported in the November 13, 2026 earnings release, from Exhibit 99.1 to accession `0001493152-26-051832`, saved line 67.

This is a learning exercise, not financial advice.

AI assistance: OpenAI Codex and CrewAI. I verified the cited sources and deterministic checks; the judgments are mine.

Any remaining errors are my own.
