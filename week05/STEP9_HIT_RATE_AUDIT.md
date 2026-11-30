# Step 9 hit-rate audit

Status: Complete locally.

Ticker: SUNation Energy, Inc. (`SUNE`).

The source filing is Form 8-K accession `0001213900-26-122794`, accepted on November 20, 2026, at 5:26:25 PM Eastern. The filing was accepted after the regular market close.

The frozen view was `less`. It was saved on November 21, 2026, at 3:57:36 PM Eastern, before the first eligible post-filing regular close. The hit-rate audit does not rewrite that historical view.

Market source: Nasdaq official historical endpoint, `https://api.nasdaq.com/api/quote/SUNE/historical?assetclass=stocks&fromdate=2026-11-19&todate=2026-11-24&limit=5000`.

- Pre-filing regular close: 1.71 USD per share on November 20, 2026.
- First post-filing regular close: 1.76 USD per share on November 23, 2026.
- Reaction: `1.76 / 1.71 - 1 = 2.9239766082%`, displayed as `2.9240%`.
- Result: `disagree`, because the frozen `less` direction was negative and the measured reaction was positive.
- After flag: `no`, because the view preceded the first post-filing regular close.

The Week 5 hit-rate table now has 1 scored row, 0 agreements, 1 disagreement, and a hit rate of `0.0000`.

The repository saves the two-close summary and source URL in `hit_rate_view.json`. It does not save the raw Nasdaq close list.
