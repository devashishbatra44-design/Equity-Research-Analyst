# SUNE report correction record

Correction date: November 29, 2026.

The November 21 live-report commit remains the historical deadline record. This correction does not change that commit time.

The saved Investment Advisor output recommended `Sell`. The saved Strategy Manager status was `failed_after_one_retry`. The in-window published report instead stated that it issued no Buy, Hold, or Sell recommendation. That provenance difference was not disclosed in the original audit.

The saved `report.md` is now classified as a human-audited correction. It is not represented as exact model output. The exact reconstruction of `role_outputs.json` is preserved as `raw_model_report.md`, and `report_provenance.json` binds both files by SHA-256. The corrected report keeps the worksheet's deterministic `less` view and does not represent the failed raw `Sell` output as a passed Manager decision.

The current code-only verifier checks 32 numerical claims. All 32 are `Correct`. It reports 0 `Wrong`, 0 `Unsupported`, 0 `Missing`, and 0 `Not in filings` claims.

The worksheet configuration was recorded after the run result was available. `WORKSHEET_CONFIG_TIMING_DISCLOSURE.md` records this limitation. The configuration is not represented as pre-registered.

The corrected fiscal-year debt-to-equity result is 0.2729x for the year ended December 31, 2025. It uses 6,643,856 USD of `us-gaap:LongTermDebt`, which includes the current portion, divided by 24,345,006 USD of stockholders' equity. Both facts come from Form 10-K accession `0000022701-26-000003`. The saved balance-sheet text is at lines 2785–2806. The code does not add a separate current portion again.

The correction also records three latest-quarter claims from Exhibit 99.1 to accession `0001213900-26-122794` for the quarter ended September 30, 2026: revenue of 11.20 USD millions at saved line 112, revenue growth of negative 41.0216% versus the same quarter of 2025, and GAAP diluted loss per share of negative 1.81 USD per share at saved line 115.

This is a learning exercise, not financial advice.

AI assistance: OpenAI Codex and CrewAI. I verified the cited sources and deterministic checks; the judgments are mine.

Any remaining errors are my own.
