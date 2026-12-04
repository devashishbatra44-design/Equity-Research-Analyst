# Costco eight-release base-rate input

Status: licensed WRDS/CRSP input is not present in the repository.

The Week 5 prework requires Costco's eight releases before the run. It requires one row per release, the regular close before each release, the first regular close after each release, the absolute reaction, and the median absolute reaction. It also requires one row recomputed by hand.

Do not commit raw WRDS or CRSP data.

Provide a derived table with these fields after the licensed query:

| Release accession | EDGAR Accepted, Eastern | Pre-release regular-close date | Pre-release close, USD/share | Post-release regular-close date | Post-release close, USD/share | Reaction | Absolute reaction | Hand check? |
|---|---|---|---:|---|---:|---:|---:|---|
| Pending | Pending | Pending | Pending | Pending | Pending | Pending | Pending | Pending |

Formula: `reaction = post-release close / pre-release close - 1`.

Median: the median of the eight absolute reactions.

Every completed value needs the release accession, price dates, USD-per-share units, and the WRDS/CRSP source label.

## Private calculation command

The deterministic calculator is implemented. It does not fetch licensed data, choose release dates or certify a human hand check.

Keep the input and output outside this repository. Run:

```sh
python -m equity_research_crewai.release_base_rate \
  --input /PRIVATE/PATH/costco_wrds_input.json \
  --output /PRIVATE/PATH/costco_base_rate_result.json
```

The input is a JSON object with these fields:

- `source`: exactly `WRDS/CRSP`; `currency`: `USD`; `ticker`: the selected issuer; `permno`: its verified CRSP identifier.
- `reference_run_at`: the original reference run's timestamp with an explicit UTC offset.
- `events`: exactly eight prior releases, each with `accession`, `accepted_at` and the matching HTTPS SEC `filing_url`. The human must verify that these are the required eight earnings releases.
- `regular_closes`: the complete regular-session extract across the event windows. Each observation has `close_at`, positive `prc`, positive `cfacpr`, and `regular_session: true`. Use the actual session closing time, including early closes. A date-only export needs a checked exchange-calendar mapping first.
- `complete_session_extract`: set to `true` only after checking that no intervening regular sessions were omitted. The program cannot prove coverage from a sparse extract alone.

The calculator chooses the last regular close before each accepted time and the first regular close after it, both available before the reference run. It computes each percentage reaction, its absolute value and the median of eight absolute reactions. It rejects duplicate events, missing close pairs, negative or zero prices, non-finite values, unexplained gaps and split-factor changes. It retains the input hash and leaves every hand-check field pending.

Negative CRSP prices can denote bid/ask averages rather than actual closing trades. This calculator refuses them. It also refuses raw-price comparisons across a change in cumulative price-adjustment factor. See [CRSP's stock database guide](https://www.crsp.org/wp-content/uploads/2023/10/crsp_us_stock.pdf) and [the WRDS CRSP query fields](https://wrds-www.wharton.upenn.edu/demo/crsp/form/).

The result contains licensed close values. The command refuses repository-local input or output paths, never prints close values, and refuses to overwrite an earlier result. Do not upload this private result to GitHub. Prepare any course-facing derived table only after checking the course and license requirements.

Still pending: the actual licensed extract, verified eight-release selection, calculated company result, and Devashish's one-row hand check.

December 3 preparation: the eight releases strictly before the September 24, 2026 reference release have been verified against public SEC sources. [Schedule, source hashes and exact export specification](evidence/costco_base_rate_20261203/README.md). Human event selection, CRSP security/session coverage, licensed price input and one human hand check remain pending. No company result is claimed.

Later December 3 result: the 19:08 LSEG export covers all eight pairs. The separate LSEG-derived median absolute reaction is **2.3277%**. [Result, exact source cells and limits](evidence/costco_base_rate_20261203/LSEG_DERIVED_BASE_RATE_20261203.md). The WRDS-only calculator was not modified and no WRDS source is falsely attributed. Human event selection, one hand check and source-substitution approval remain open.

Current decision, updated December 4: Devashish explicitly approved all eight events and LSEG instead of WRDS. The LSEG calculation (median 2.3277%) and user arithmetic confirmation are complete. [Exact approval](evidence/costco_base_rate_20261203/SELECTION_AND_LSEG_APPROVAL_20261203.json). Devashish reports that the instructor approved LSEG during the lecture. The source exception is accepted and closed on that reported classroom permission. [Classroom approval provenance](evidence/costco_base_rate_20261203/LSEG_CLASSROOM_APPROVAL_20261204.json). Original WRDS instructions remain historical; the actual calculation stays labelled LSEG.
