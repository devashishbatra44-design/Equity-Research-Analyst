# Human input approvals for new NVDA and AMAT runs

Status: all presented client, persona-scope, annual-period, peer/basis, four-value/rationale and common-rule decisions are approved. Separate NVDA and AMAT configurations and amended personas are frozen in [approved inputs](../approved_inputs/README.md). Do not request these same approvals again. No fresh company-run success is claimed.

The existing approved configuration explains an LTL peer range for FDXF. Its May 31, 2026 period and its 14.00x / 18.75x rationale do not establish approval for either semiconductor company. Do not silently reuse those settings.

Use the frozen [NVDA configuration](../approved_inputs/NVDA/HUMAN_WORKSHEET_CONFIG.md) and [AMAT configuration](../approved_inputs/AMAT/HUMAN_WORKSHEET_CONFIG.md). The exact approved assumptions are NVDA 37.28x low / 49.71x mid and AMAT 27.53x low / 36.70x mid. They are human-approved assumptions from an AI proposal, not issuer filing facts. See [the actual values/rules approval](VALUES_AND_RULES_APPROVAL.md). The old files named `*_DRAFT.md` remain historical drafts without machine-readable freeze blocks; they are not current command inputs.

The [multiple-basis review](MULTIPLE_BASIS_REVIEW.md) records the historical peer-file limits and current evidence. Devashish explicitly [approved AMD/AVGO for NVDA, LRCX/KLAC for AMAT and the cash-flow basis](PEER_AND_BASIS_APPROVAL.md). He supplied a private six-company LSEG export and confirmed November 30, 2026 as its valuation date. The provider calendar-date output is absent. No replacement market-cap export is requested now. Use LSEG for the required market inputs and label any supplemental Capital IQ cross-check separately.

The resumed session completed a [six-company annual-input schedule](../evidence/peer_annual_20261130/REVIEW.md), including cutoff selection, AMD's amendment review, source hashes, inline facts and research arithmetic. The subsequently approved basis covers continuing operations, acquired-intangible amortization and gross productive-asset spending. The schedule retains its original pre-approval status; the separate approval record supplies the later decision. Four standalone rebuild/refusal checks pass; they do not establish fresh desk-run acceptance. See [validation](../evidence/peer_annual_20261130/validation.json).

The six-company peer comparison is calculated in a private folder. Direct XLSX XML checks agree with all six displayed ratios. Devashish subsequently approved the exact four values, their stated rationale and the remaining common rules. Preserve the separate approval sequence. The original private proposal and public source schedule retain their earlier snapshot status; the dated approval and new input manifests supply the adopted settings. See [current status](../evidence/peer_annual_20261130/COMPARISON_STATUS.md).

The separate [daily-market-input specification](DAILY_MARKET_INPUTS.md) covers the close/volume history needed for complete fresh worksheets. It is not a request to repeat the market-cap export.

Approved client settings, December 1, 2026; see [the explicit approval record](CLIENT_PROFILE_APPROVAL.md):

- Client: an investor seeking absolute return; patient family office, moderate risk tolerance, 3–5 year horizon.
- Intended purchase: 500,000 USD; purchase no greater than 5% of median daily dollar volume.

Approved persona scope, December 1, 2026: apply the existing evidence discipline to both selected U.S. equities with inapplicable spinoff-only parts marked `not applicable`. Preserve qualitative analysis, cited evidence, code-built decisions and the next-filing change condition. See [the scope approval](PERSONA_SCOPE_REVIEW.md). The original FDXF persona file remains unchanged.

Approved annual-period policy, December 1, 2026: calculate owner cash flow from the latest audited full fiscal year selected for the fresh run, with same-period inputs and consistent units. Preserve the fiscal calendar, record the year end and accession, and keep newer quarters and release comparisons separate. Do not annualize a quarter. See [the period approval](ANNUAL_PERIOD_REVIEW.md). The latest filings have not been certified by this approval.

Common rules now approved with the numerical assumptions:

- Keep the existing missing-input, equality, liquidity and conviction rules. Missing LSEG data leaves price-dependent lines, view and conviction `not computed`.
- Run ownership, the bounded persona call and the complete worksheet for each company. Only genuine spinoff-only sections say `not applicable` when the frozen registry does not include the company.
- Do not carry the FDXF supplemental DCF's company-specific forecasts, debt bridge, share counts or discount-rate evidence into either company.

The dated decisions and exact numeric blocks are now preserved in the separate issuer files. Both numeric freezes match parser readback. Both saved-filing preflights pass quiet clean hooks, seeded arithmetic errors of one USD million are refused, and replacing an existing packet's inputs is refused. The 39 targeted existing tests pass under CrewAI 1.9.3. These checks do not establish accepted native 1.15.45 company runs.

The worksheet skill's input-freeze prerequisite is now met by the new issuer bundles. Remaining execution needs are separate daily LSEG history (or an explicit choice to preserve unavailable market results), a compatible pinned CrewAI 1.15.45 environment and actual fresh-run acceptance evidence. The isolated wheels-only install failed on this Intel Mac because of required LanceDB wheels; a source build was not attempted and the existing environment is unchanged. See [readiness and run commands](../approved_inputs/README.md). Browser control remains stopped. Publishing user work still requires permission under AGENTS.md.
