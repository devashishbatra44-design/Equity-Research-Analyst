# One-desk file contract

The fresh command writes one joined run folder. The table covers the required, non-optional files. A failed run can also contain `one_desk_failure.json`.

| File | Writer | Reader |
|---|---|---|
| `10-k.txt` | SEC filing step | Team roles, verifier, worksheet builder |
| `10-q.txt` | SEC filing step | Team roles, verifier and spinoff fact extraction |
| `8-k.txt` | SEC filing step | Team roles and verifier |
| `exhibit-99-1.txt` | SEC filing step | Team roles and verifier |
| `filings.json` | SEC filing step | Team context and verifier |
| `manifest.json` | SEC filing step | Team context, screen metadata, ownership audit, worksheet builder |
| `facts.json` | SEC XBRL fact step | Team roles, verifier, worksheet builder, persona handoff |
| `calculations.json` | Deterministic team calculation step | Team roles and verifier |
| `peers.json` | Peer-data step | Team roles and verifier |
| `node_order.json` | CrewAI team flow | Audit review |
| `node_records.json` | CrewAI team flow | Audit review |
| `role_outputs.json` | CrewAI team flow | Strategy Manager, report assembly, audit review |
| `manager_review.json` | Strategy Manager and deterministic checks | Verifier and audit review |
| `verifier_input.json` | Verifier preparation step | Verifier |
| `verifier_output.json` | Verifier | Hook and audit review |
| `verified_report.md` | Verifier | Hook and joined final-report assembly |
| `registry.json` | Joined-desk screen step copies the frozen registry | Screen step and worksheet builder |
| `screen.json` | Joined-desk screen step | Hook and audit review |
| `screen.md` | Joined-desk screen step | Hook and final-report assembly |
| `pick.json` | Joined-desk pick step; screen mode includes saved report path/hash, selected company and selection method | Offline replay and audit review |
| `HUMAN_INVESTOR_PERSONA.md` | Worksheet step copies the frozen human file | Persona call and numeric hook |
| `HUMAN_WORKSHEET_CONFIG.md` | Worksheet step copies the frozen human file | Configuration freezer and audit review |
| `frozen_numeric_config.json` | Deterministic configuration freezer | Worksheet builder and numeric hook |
| `ownership_audit.json` | SEC ownership-audit step | Worksheet builder, persona handoff, final filing inventory |
| `market_summary.json` | LSEG reader or explicit unavailable-result writer | Worksheet builder and numeric hook |
| `worksheet_calculations.json` | Deterministic worksheet builder, including cited spinoff facts when applicable | Persona handoff and audit review |
| `model_input.md` | Persona-call wrapper | Persona model and audit review |
| `persona_output.md` | One bounded persona call | Worksheet reference and output hook |
| `worksheet.json` | Deterministic worksheet builder | Numeric hook |
| `worksheet.md` | Deterministic worksheet builder | Numeric hook and final-report assembly |
| `hook_result.json` | Joined-desk hook | Final audit review |
| `report.md` | Joined final-report assembly | Output hook and submission review |
| `one_desk_manifest.json` | Joined-desk coordinator after success | Replay and audit review |

`facts.csv` and `peers.csv` duplicate the JSON data and are removed from the joined folder. `verifier_input_team_report.json` and `verifier_output_team_report.json` are old duplicate names and are removed. `team_report.md` is not a second verified report. `verified_report.md` is canonical.

Spinoff-only file: `form-10.txt`. The worksheet's SEC registration-filing step writes it. The worksheet reads it to verify the registration form and accession; the manifest and final filing inventory cite it. It contains the complete SEC submission, including its information-statement exhibits. No extra registration file is written for a non-registry ticker. Copying it does not establish checked transaction amounts. Bounded extraction reads the run's manifest and saved annual/quarterly filings, then stores cited facts in `worksheet_calculations.json`. Unknown or ambiguous facts remain `not known`. Reported separation expense is not automatically a one-time addback. The worksheet refuses to compute a normalized spinoff value while required recurring standalone costs remain unverified. See `FDXF_FILING_REVIEW_2026-12-01.md` for the saved-source check and its limits.
