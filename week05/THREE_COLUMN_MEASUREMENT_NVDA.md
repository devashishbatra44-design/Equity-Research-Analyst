# Week 5 three-column measurement — NVIDIA

**Historical comparison; acceptance pending.** The independent November 30 audit found that this run's worksheet has zero numeric claims and its canonical team verifier has failing marks. This table must be regenerated from a complete replacement run. The earlier zero-error conclusion below is superseded by [the corrective audit](REPLAY_REMEDIATION_2026-11-30.md).

Company: NVIDIA Corporation (`NVDA`)

Run: `runs/desk_NVDA_20261129_154402/`

Filing benchmark: Form 10-K accession `0001045810-26-000021` for the fiscal year ended January 25, 2026, and the earnings-release exhibit to Form 8-K accession `0001045810-26-000088` for the quarter ended October 25, 2026. Annual statement amounts and quarterly statement amounts are in USD millions except per-share data.

| Required item | Parts alone | Joined desk | Filing or deterministic benchmark |
|---|---|---|---|
| 1. Latest-FY revenue | 215.938 USD billion | Same; correct | 215.938 USD billion; fiscal year ended January 25, 2026; 10-K lines 2121–2123 |
| 2. Revenue growth | 65.4735% | Same; correct | `(215,938 - 130,497) / 130,497`; USD millions; 10-K lines 2121–2123 |
| 3. Operating income and margin | 130.387 USD billion; 60.3817% | Same; correct | 130.387 USD billion at 10-K line 2130; margin is `130,387 / 215,938` |
| 4. Net income attributable | 120.067 USD billion | Same; correct | 120.067 USD billion; fiscal year ended January 25, 2026; 10-K line 2137 |
| 5. Diluted GAAP EPS | 4.90 USD per share | Same; correct | 4.90 USD per share; fiscal year ended January 25, 2026; 10-K line 2140 |
| 6. Return on average equity | 101.4851% | Same; correct | `120,067 / ((157,293 + 79,327) / 2)`; USD millions; 10-K lines 2137 and 2200 |
| 7. Debt to equity | 0.0538x | Same; correct | `(7,469 + 999) / 157,293`; USD millions; January 25, 2026; 10-K lines 2187–2189 and 2200 |
| 8. Free cash flow | 96.676 USD billion | Same; correct | 102.718 minus 6.042 USD billion; fiscal year ended January 25, 2026; 10-K lines 2259 and 2267 |
| 9. Latest-quarter revenue | 115.844 USD billion | Same; correct | 115.844 USD billion; three months ended October 25, 2026; Exhibit 99.1 lines 138–145 |
| 10. Quarter revenue growth | 103.2137% | Same; correct | `(115,844 - 57,006) / 57,006`; USD millions; three-month comparison at Exhibit 99.1 lines 142–145 |
| 11. Quarter diluted GAAP EPS | 2.70 USD per share | Same; correct | 2.70 USD per share; three months ended October 25, 2026; Exhibit 99.1 lines 138–159 |
| The view | Agent report: `Buy`; worksheet: `not computed` | Same: the joined report retains `Buy` in the agent section and states `not computed` in the desk header | Judgment, not a filing fact |
| The one number | Agent report: 110% Data Center revenue growth; worksheet: `not computed` | Same: the joined report retains 110% in the agent section and states `not computed` in the desk header | Data Center revenue was 107.6 USD billion, up 110% year over year, for the quarter ended October 25, 2026; Exhibit 99.1 line 10 |

## Marked differences

No row differs between the parts-alone column and the joined-desk column. The joined report preserves the verified agent-team claims and the generic worksheet output without changing them.

## What the join changed

For this NVIDIA run, the join changed the packaging and provenance, but it did not change a measured claim, view, or deciding number.

The reason is specific: no prepared, human-frozen NVIDIA investor worksheet was supplied. The generic worksheet states that the release view and deciding number were not computed.

The joined output still added one run folder, a filing-first line, fixed part order, a saved non-spinoff screen result, and a numeric hook. Those controls changed the workflow. They did not change the measured answer.

The corrected verifier checked 69 claims. It reported 0 wrong, 0 unsupported, 0 missing, and 0 not-in-filings marks.
