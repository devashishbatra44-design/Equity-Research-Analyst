from pathlib import Path
from decimal import Decimal, ROUND_DOWN
import json

base=Path('/private/tmp/peer_reconciliation_20261201/private_comparison')
comparison=json.loads((base/'comparison.json').read_text())
rows={r['ticker']:r for r in comparison['rows']}
proposed=[]
for subject,peers in [('NVDA',['AMD','AVGO']),('AMAT',['LRCX','KLAC'])]:
    available=[(t,Decimal(rows[t]['multiple'])) for t in peers if rows[t]['multiple'] is not None]
    if len(available)!=len(peers):
        raise ValueError('All retained peers need valid observations before this proposal can use a minimum.')
    anchor_ticker,anchor=min(available,key=lambda pair:pair[1])
    low=(anchor*Decimal('.75')).quantize(Decimal('.01'),rounding=ROUND_DOWN)
    mid=anchor.quantize(Decimal('.01'),rounding=ROUND_DOWN)
    proposed.append(dict(subject=subject,low_multiple=str(low),mid_multiple=str(mid),
        anchor_peer=anchor_ticker,anchor_multiple=str(anchor),
        proposed_rule='Low = 75% of lower observed peer multiple; mid = lower observed peer multiple; round both down to 0.01x.',
        rationale='Use the lower observed comparison rather than the two-peer average. Apply an additional 25% low-case discount for thin comparison evidence and business/fiscal differences. The size of the discount is a proposed judgment, not an empirical risk estimate.',
        limitations='Two peers do not establish a broad market distribution. Neither case is a valuation floor or a guaranteed return. Export field/date limits remain. This course proxy is not fully normalized cash flow.',
        approval_status='Proposed by AI for human review; not adopted, approved or frozen'))
proposal=dict(approval_status='awaiting explicit human decision',
    calculation_basis_approved=True,peer_groups_approved=True,
    valuation_multiples_approved=False,rows=proposed,
    benchmark_date=comparison['benchmark_date'],
    market_evidence_status='Qualified research snapshot; field/date parameters remain disclosed limits')
(base/'multiple_proposal.json').write_text(json.dumps(proposal,indent=2)+'\n')
lines=['# Proposed low and mid multiples','',
       'Status: AI proposal for Devashish to accept or change. No value is adopted or frozen.','',
       'Proposed rule: low = 75% of the lower observed peer multiple; mid = that lower peer multiple. Round each down to 0.01x using unrounded observations. These are assumptions expressed as dimensionless multiples, not SEC filing facts.','',
       '| Subject | Proposed low | Proposed mid | Comparison anchor |',
       '|---|---:|---:|---|']
for row in proposed:
    lines.append(f'| {row["subject"]} | {row["low_multiple"]}x | {row["mid_multiple"]}x | {row["anchor_peer"]} |')
lines+=['',
        'Rationale for review: the smaller observed multiple avoids relying on the two-peer average. AMD and Broadcom have a wide observed spread and different business mix. Lam and KLA are closer together but still have different equipment and process-control exposure. An additional 25% low-case discount is proposed for the thin comparison evidence and differences in businesses and annual periods. The discount size is a judgment; it is not fitted from a statistical sample or claimed to be the correct risk adjustment.','',
        'A peer minimum is not a guaranteed floor. Being below that multiple does not itself establish undervaluation or investment suitability. The annual course cash-flow proxy leaves the disclosed normalization limits in place. The export is used as labeled, with a user-confirmed November 30, 2026 date and the unresolved field/date metadata limits. No missing data is filled and no quarterly figure is substituted.','',
        '## Remaining common worksheet rules for approval','',
        '- Keep the previously approved client purchase of USD 500,000 and the 5% maximum share of median daily dollar volume. Equality passes.','',
        '- The price test passes when the official current close is less than or equal to the low-case value per share. The liquidity test passes when the intended purchase is less than or equal to the approved fraction of median daily dollar volume.','',
        '- Set conviction to high only when both tests pass and all required inputs are available. Set it to low when required inputs are available and at least one test fails. Set price-dependent results, view and conviction to not computed when required price, cash-flow, valuation or liquidity inputs are unavailable. Do not infer favorable evidence from missing observations.','',
        '- Keep the approved persona amendment and actual annual fiscal periods. Run the ownership check, bounded qualitative persona call and complete worksheet. Mark only genuinely inapplicable spinoff-only parts not applicable under the frozen registry.','',
        '- Do not reuse the FDXF-specific supplemental DCF or its forecasts, debt bridge, shares or discount rate. Preserve the mandatory final Verifier.','',
        'The user can approve this exact rule, values and rationale or provide four alternatives and their rationale. Approval would record a human-approved AI proposal, not a human-written original rationale or personal authorship attestation. The separate remaining worksheet rules and official daily close/volume input still need completion before a full fresh-run acceptance claim.','',
        'Supporting observations and annual filing references: [peer comparison](Peer_Comparison_20261130.md). Source workbook cell references and hashes: [calculation record](comparison.json).']
(base/'Multiple_Proposal_20261130.md').write_text('\n'.join(lines)+'\n')
print(json.dumps(proposal,indent=2))
