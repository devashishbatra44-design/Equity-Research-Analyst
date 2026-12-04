# Current peer-comparison status

Status: peer groups, cash-flow basis, the four numerical valuation assumptions and the remaining common rules are approved. Separate issuer configurations and personas are frozen. Six-company comparison remains qualified research. See [values/rules approval](../../human_input_drafts/VALUES_AND_RULES_APPROVAL.md) and [approved inputs](../../approved_inputs/README.md). No fresh complete desk run is claimed.

Devashish replied exactly `Approve Peers and basis`. See [the dated approval record](../../human_input_drafts/PEER_AND_BASIS_APPROVAL.md). It approves AMD/AVGO for NVDA and LRCX/KLAC for AMAT, the stated eligibility rules and the reviewed continuing-operations/nonfinancial-D&A/gross-productive-asset-spending basis. It does not choose a statistic or numerical low/mid multiples.

The source schedule in this folder retains its original pre-approval snapshot. The later approval adopts the stated calculation scope without rewriting that snapshot or any old company run. All six cash-flow inputs remain traceable to their saved annual filings, actual periods, units, inline facts and statement rows. AMD's annual amendment is retained and reviewed.

## Calculation and review

The comparison divides each selected exported company market value by its annual course owner cash flow, using USD on both sides. The source is column L, `Company Market Cap (0D, USD)`, in the retained private export. Use exported numeric USD values without additional scaling. The user confirmed November 30, 2026; a provider calendar-date output is absent. The static file does not preserve exact field-code, share-type or scale parameters. These remain explicit qualifications, not independently verified settings.

All six observations have positive cash-flow denominators under the approved basis. Both approved peers remain in each subject's comparison. No observation was removed for its multiple. Business and annual-period differences remain visible. Two peers do not establish a broad industry distribution or reliable industry quartiles.

The private comparison folder is `/private/tmp/peer_reconciliation_20261201/private_comparison`. It contains the derived comparison, source-cell/hash record, valuation proposal and validation record. Raw market values remain in the original private workbook. No raw market value or closing-price list is included here. The calculation helper is retained in this folder so the comparison can be rebuilt from the original private file.

## Proposal subsequently approved

The AI proposal used the lower observed peer multiple as the mid-case anchor and an additional 25% low-case discount. Both round down to 0.01x from unrounded observations. Devashish subsequently replied exactly `Approve values and rules`. The adopted NVDA assumptions are 37.28x low and 49.71x mid; AMAT uses 27.53x low and 36.70x mid. These are human-approved assumptions, not issuer filing facts. The discount remains a judgment for thin comparison evidence and business/fiscal differences; it is not an estimated risk adjustment or a guaranteed valuation floor.

The same approval covers the explicitly presented common rules: equality passes; high conviction requires both tests to pass with complete inputs; low requires complete inputs with a failed test; missing required inputs produce `not computed`; ownership/persona checks remain; only genuine spinoff-only parts may be inapplicable; no FDXF-specific DCF is reused. Do not request these approvals again. The original private proposal and raw public schedule retain their earlier snapshot status; the later approval and input manifests supply the adopted settings.

## Validation and remaining execution limits

- The public annual schedule rebuilds byte-identically.
- The original licensed workbook hash remains unchanged.
- Direct XLSX XML calculations match all six displayed ratios, independently of the workbook reader's dimension metadata.
- Exact-fraction anchor and round-down calculations match both proposed case pairs.
- No raw market values appear in the result schema. No valuation approval flag was set by a calculation.
- These are standalone comparison checks. They are not full CrewAI desk acceptance tests.

The current Mac environment reports CrewAI 1.9.3 on Python 3.12.10, Darwin x86_64. The isolated pinned-version wheels-only install failed because required LanceDB wheels do not match this Intel Mac. A source build was not attempted; the existing environment is unchanged. No checked container executable was found in PATH. Both frozen issuer inputs passed saved-filing arithmetic preflights, seeded one-unit refusals and overwrite protection. The 39 targeted tests passed under 1.9.3. These do not establish native 1.15.45 fresh-run acceptance. Daily official close/volume history remains separate. See [readiness](../../approved_inputs/EXECUTION_READINESS.json). No fresh report, publication, commit or push is claimed.
