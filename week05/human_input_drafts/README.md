# Human input review for new NVDA and AMAT runs

Status: client profile, persona scope and annual-period policy approved for both issuers; remaining worksheet decisions are drafts. No complete configuration freeze or new company-run success is claimed.

The existing approved configuration explains an LTL peer range for FDXF. Its May 31, 2026 period and its 14.00x / 18.75x rationale do not establish approval for either semiconductor company. Do not silently reuse those settings.

Review [NVDA](NVDA_WORKSHEET_CONFIG_DRAFT.md) and [AMAT](AMAT_WORKSHEET_CONFIG_DRAFT.md). The unresolved inputs include the low and mid owner-cash-flow multiples, their human rationale and remaining decision rules. These drafts contain no machine-readable freeze block. The freezer must reject them until an approved configuration is prepared.

The [multiple-basis review](MULTIPLE_BASIS_REVIEW.md) records the empty historical peer files, prospective business comparisons, source filings and data needed for a benchmark. No numerical multiple or peer set is approved by that review. Devashish has [reported access to LSEG and Capital IQ](LICENSED_ACCESS_RECORD.md). A working connection or private export is still needed. Use LSEG for the required market inputs and label any supplemental Capital IQ cross-check separately.

Approved client settings, December 1, 2026; see [the explicit approval record](CLIENT_PROFILE_APPROVAL.md):

- Client: an investor seeking absolute return; patient family office, moderate risk tolerance, 3–5 year horizon.
- Intended purchase: 500,000 USD; purchase no greater than 5% of median daily dollar volume.

Approved persona scope, December 1, 2026: apply the existing evidence discipline to both selected U.S. equities with inapplicable spinoff-only parts marked `not applicable`. Preserve qualitative analysis, cited evidence, code-built decisions and the next-filing change condition. See [the scope approval](PERSONA_SCOPE_REVIEW.md). The original FDXF persona file remains unchanged.

Approved annual-period policy, December 1, 2026: calculate owner cash flow from the latest audited full fiscal year selected for the fresh run, with same-period inputs and consistent units. Preserve the fiscal calendar, record the year end and accession, and keep newer quarters and release comparisons separate. Do not annualize a quarter. See [the period approval](ANNUAL_PERIOD_REVIEW.md). The latest filings have not been certified by this approval.

Remaining proposed common rules, for human review:

- Keep the existing missing-input, equality, liquidity and conviction rules. Missing LSEG data leaves price-dependent lines, view and conviction `not computed`.
- Run ownership, the bounded persona call and the complete worksheet for each company. Only genuine spinoff-only sections say `not applicable` when the frozen registry does not include the company.
- Do not carry the FDXF supplemental DCF's company-specific forecasts, debt bridge, share counts or discount-rate evidence into either company.

After approval, preserve the dated decision and exact numeric block in separate issuer files. Freeze each file before its own fresh command. The general instruction to finish the project does not supply the missing investment assumptions or a human approval record.

The worksheet skill requires: “Do not run this skill until the human worksheet configuration and persona are frozen.” See [the skill](../../.agents/skills/fin67110-investor-worksheet/SKILL.md). Treating the old FDXF approval as insufficient for these new issuer scopes is our application of that rule and the original configuration's amendment requirement.
