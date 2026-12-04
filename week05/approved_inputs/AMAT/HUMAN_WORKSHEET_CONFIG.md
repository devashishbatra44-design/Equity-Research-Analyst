# AMAT human-approved worksheet configuration

Status: approved and frozen for a new AMAT run. This is a separate issuer configuration. It does not replace a saved run's evidence or certify a successful execution.

## Approval and provenance

Devashish Batra replied exactly `Approve values and rules` after the four numerical values, the lower-peer/25% discount rationale and common worksheet rules were presented. The recording time is December 2, 2026, 03:16:04 UTC, or December 1, 2026, 10:16:04 PM Eastern. This is a recording time, not a claimed message timestamp.

The rule and wording were proposed with OpenAI Codex assistance and explicitly approved by Devashish. Do not call this an unaided human-written original rationale. See [the approval record](../../human_input_drafts/VALUES_AND_RULES_APPROVAL.md). The client, persona scope, annual-period policy and peer/basis approvals remain separately linked there.

## Frozen valuation and client inputs

- Low annual owner-cash-flow multiple: 27.53x.
- Mid annual owner-cash-flow multiple: 36.70x.
- Client: patient family office seeking absolute return, moderate risk tolerance, 3–5 year holding period.
- Intended purchase: USD 500,000. Maximum purchase: 5% of median daily dollar volume. Equality passes.
- Proposed-rule provenance now approved: low = 75% of the lower observed approved peer multiple; mid = that lower peer multiple. Both round down to 0.01x using unrounded observations. The additional 25% discount is a judgment for thin comparison evidence and business/fiscal differences. It is not an empirical risk estimate or a guaranteed valuation floor.

These multiples and client settings are approved assumptions, not SEC filing facts. Source annual metrics remain in the cited public schedule; the licensed snapshot and derived comparison remain private. No raw licensed market value is included here. The November 30 benchmark date is user-confirmed. Field-code, share-type, scale-parameter and provider date-output limitations remain disclosed. Do not describe the benchmark as independently certified.

## Annual calculation basis

For the fresh run, select the latest available audited full fiscal year from the issuer's Form 10-K. Record its actual year end, accession, source and units. Keep all primary cash-flow inputs in that same annual period. Preserve actual 52/53-week calendars. Do not annualize a quarter or silently use a shorter transition period.

Use continuing-operations after-tax earnings where the filing separates discontinued operations. Add nonfinancial depreciation/amortization, including acquired-intangible amortization. Subtract gross investing purchases of productive assets, including separately purchased intangible assets. Do not offset spending with asset-sale proceeds or grants. Exclude business acquisitions and financing-principal payments from this stated investing-cash-spending proxy. Retain financing, grant, investment-gain, stock-compensation, tax, restructuring and other normalization limits. Do not call the course proxy fully normalized recurring earning power or maintenance-capex cash flow.

Keep newer quarters and release-year figures separate as trend or valuation-context evidence. Any newer release EPS comparison must state its denominator, actual period and source. Do not label it TTM without a supported reconciliation. If required annual inputs are unavailable or incompatible, leave the affected calculation unavailable or stop with a named failure.

## Frozen decision rules

- Price passes when the official current close is less than or equal to low-case value per share. Equality passes.
- Liquidity passes when the intended purchase is less than or equal to 5% of median daily dollar volume. Equality passes.
- Conviction is `high` only when all required inputs are computed and both tests pass.
- Conviction is `low` when all required inputs are computed and at least one test fails.
- Missing required price, cash-flow, low-case value or liquidity input leaves affected price-dependent results, view and conviction `not computed`. Do not infer favorable evidence from missing facts.
- Use the low-case value per share as the deciding valuation number. Print the valuation gap as low-case value per share minus official current close when both are available. This retains the existing deciding-number rule.
- Keep the ownership audit, complete worksheet and one bounded qualitative persona call for this issuer. Apply the approved persona amendment. Only genuinely inapplicable spinoff-only sections may say `not applicable`, based on the frozen registry.
- Do not reuse the FDXF supplemental DCF, its company-specific forecasts, debt bridge, shares or discount rate. Preserve the mandatory final Verifier.

## Freeze and change rule

Frozen for this issuer on December 1, 2026, Eastern, after the explicit approval above. Record actual file hashes in the adjacent manifest. New amendments require their actual approval and a new run. Do not rewrite an earlier run. The numeric block is an input serialization; its presence does not prove period enforcement, market-data completeness, model success or financial acceptance. Check those against actual fresh evidence.

```frozen-numeric-config
{
  "owner_cash_flow_method": "after-tax earnings plus depreciation and amortization minus capital expenditures",
  "valuation_method": "multiple",
  "low_multiple": "27.53",
  "mid_multiple": "36.70",
  "intended_purchase_size_usd": "500000",
  "maximum_purchase_fraction": "0.05",
  "high_conviction_requires_valuation_pass": true,
  "high_conviction_requires_liquidity_pass": true,
  "missing_required_input_result": "not computed",
  "human_author": "Devashish Batra",
  "human_frozen_date": "2026-12-01",
  "ticker_scope": "AMAT",
  "wording_and_calculation_assistance": "OpenAI Codex; explicit human approval recorded separately",
  "annual_period_policy": "Latest available audited full fiscal year selected for the fresh run. Same-period annual inputs and consistent units; preserve the actual fiscal calendar; no quarterly annualization.",
  "cash_flow_basis": "Continuing-operations after-tax earnings when separately disclosed; total nonfinancial depreciation/amortization including acquired intangibles; gross investing cash purchases of productive assets including separately purchased intangibles. Retain disclosed limits.",
  "multiple_selection_rule": "Low = 75% of lower observed approved peer multiple; mid = lower observed peer multiple; round each down to 0.01x from unrounded observations.",
  "multiple_rationale": "Human-approved AI proposal: lower-peer anchor avoids reliance on a two-peer average. Additional 25% low-case discount is a judgment for thin evidence and business/fiscal differences, not an empirical risk estimate or guaranteed floor.",
  "benchmark_date": "2026-11-30",
  "benchmark_date_basis": "User-confirmed; provider calendar-date output absent",
  "market_field_limit": "USD-labeled exported column used without added scaling; exact field-code, share-type and scale parameters not retained. This configuration is not a field-parameter certification.",
  "comparison_peers": [
    "LRCX",
    "KLAC"
  ],
  "valuation_equality_passes": true,
  "liquidity_equality_passes": true,
  "low_conviction_rule": "Complete required inputs and at least one failed valuation/liquidity test",
  "missing_input_rule": "Required price/cash-flow/value/liquidity input unavailable: affected price-dependent results, view and conviction are not computed",
  "spinoff_applicability_rule": "Use the frozen registry; only genuinely inapplicable spinoff-only parts may be not applicable; retain ownership audit, one bounded persona call and the full worksheet",
  "fdxf_supplemental_dcf_reused": false,
  "approval_record": "week05/human_input_drafts/VALUES_AND_RULES_APPROVAL.md"
}
```
