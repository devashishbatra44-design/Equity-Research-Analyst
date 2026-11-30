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
