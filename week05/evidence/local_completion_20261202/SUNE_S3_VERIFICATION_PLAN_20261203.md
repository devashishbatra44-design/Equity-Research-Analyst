# SUNE S3: historical closing-price verification

Status: **open**. This is a verification plan and source-consistency check, not a human approval or independent market-source certification.

## What the existing evidence establishes

The historical report states **USD1.71/share on November 20, 2026**. Its saved manifest identifies a Nasdaq historical endpoint as the source. This is a market-data claim, not a filing value; no SEC accession verifies it.

The saved normalized file `.tmp/sune_nasdaq_normalized.json` contains exactly one matching session: instrument SUNE, pricing date 2026-11-20, close USD1.71/share. Recomputing the summary from all its normalized observations reproduces `week05/runs/live/SUNE_20261121_022515/market_summary.json` exactly. This verifies internal consistency only.

Normalized file SHA-256: `a49ceeabc9c14010de48fb8f2e77a8b4cb8a8657d07f26113d6623f6d312277a`.

Saved summary SHA-256: `c9a7fab37183759857b4f3f247e2ee25b779028ef8edf0d69acb61667489ab5a`.

Both files cite raw-response SHA-256 `5fc46a243669fc6b199cf34f216e59e3ef58a98e28b179a51ec94df24f359476`. The matching raw provider response was not located in the targeted local searches. A stored hash without the matching original bytes does not independently verify the provider response.

Source URL recorded in the run: `https://api.nasdaq.com/api/quote/SUNE/historical?assetclass=stocks&fromdate=10/09/2026&todate=11/20/2026&limit=5000`.

On December 3, 2026, the web tool could not access that endpoint. A direct HTTP/2 request failed with a stream error. A protocol-specific HTTP/1.1 retry timed out after 20 seconds with no response bytes. These attempts supplied no independent price observation. No earlier source or market result was overwritten.

## Recommended next evidence

Obtain a new user-permitted historical daily-price export for **SUNE** covering **November 19 through November 23, 2026**. The target observation is **November 20, 2026**. Use the U.S. Nasdaq ordinary share, USD, daily interval and **Close**, with **Adjusted Close** kept separate. Preserve provider identity, instrument identifier, dates, currency and export settings. Volume is useful for identifying the session but is not required to verify the closing-price claim.

The LSEG Price History view used earlier in this session is a suitable route if the user has permitted access. A Capital IQ historical daily-price export can also supply a separate comparison. A financial-statements or ratios export is not a historical daily-price export.

## Decision after the export

- If the exact instrument, date, USD units and closing-price definition agree and the close is USD1.71/share, propose **Correct — independently corroborated with the newly supplied source**. Preserve the original Nasdaq attribution and identify the new provider as later corroboration.
- If they disagree, first check price adjustments, corporate actions, exchange, currency and session date. Do not force a match or overwrite the original price. Present the supported finding for human review.
- If the required session or price definition is unavailable, retain S3 as open.

Keep the raw daily series private and outside the review archive. Record the new input's hash and only the necessary observation and reconciliation in the review evidence. A new export will not establish that the original market-source bytes were preserved or available at the original report time.

The separately approved C7 basis and E17 decision remain unchanged. S3 remains the only outstanding decision hold in this defined historical audit. The USD44,236 principal-versus-carrying discrepancy remains a disclosed accounting-source difference, not an undecided ratio basis.
