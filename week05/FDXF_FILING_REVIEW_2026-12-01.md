# FDXF saved-filing extraction review

Status: bounded extraction implemented; independent financial review and a fresh desk run remain pending. This is an AI-assisted source review, not a human audit attestation.

## Sources and scope

The source folder is `week05/runs/desk_FDXF_20261124_130000`. All line references below refer to its UTF-8 saved text. The implementation uses the run's manifest and saved annual/quarterly SEC documents. It does not copy a new price series, infer an annual cost, or alter the historical run.

- Annual: Form 10-K, fiscal year ended May 31, 2026, accession `0001628280-26-053359`. [SEC annual filing](https://www.sec.gov/Archives/edgar/data/2082247/000162828026053359/fdxf-20260531.htm).
- Quarterly/transition: Form 10-Q, period ended September 30, 2026, accession `0001628280-26-068246`. [SEC quarterly filing](https://www.sec.gov/Archives/edgar/data/2082247/000162828026068246/fdxf-20260930.htm).
- Distribution cross-check: `filings/final_information_statement_000110465926060223.normalized.txt`, registration information statement accession `0001104659-26-060223`. Lines 47–48 describe the ratio, record date and planned effective time. Line 515 describes the expected financing and payment. The subsequent 10-Q confirms completion and use of proceeds. Preserve the distinction between a plan and a completed event. [SEC submission](https://www.sec.gov/Archives/edgar/data/2082247/000110465926060223/0001104659-26-060223.txt).

## Checked extraction

| Fact | Amount or description | Scope and saved source |
|---|---|---|
| Parent | FedEx Corporation | Pre-distribution relationship; `10-q.txt:750` |
| Distribution ratio | One child share for every two FedEx shares | Transaction terms; `10-k.txt:2619`; information statement line 47 agrees |
| Record date | May 15, 2026 | Transaction; `10-q.txt:752`; information statement line 47 agrees |
| Completed distribution date | June 1, 2026 | Completed event; `10-q.txt:750`; compare planned effective date at information statement line 48 |
| Senior notes issued | 3.7 billion USD | Transaction financing, not current carrying value; `10-q.txt:1483` |
| Term loan issued | 0.6 billion USD | Transaction financing; `10-q.txt:1483` |
| Cash paid to parent | Approximately 4.1 billion USD | Payment at closing; `10-q.txt:1483` |
| Transition services | Generally not longer than 24 months after the spin-off | Qualified term, not a guaranteed termination date; `10-q.txt:1298` |
| Transition-services expense | 30 million USD | Four months ended September 30, 2026; `10-q.txt:1171`–1175, amount at 1174. The separate three-month amount is not substituted |
| Reported annual separation costs | 492 million USD | Fiscal year ended May 31, 2026; `10-k.txt:1396`. This disclosure does not independently establish an after-tax one-time addback |
| Reported transition-period separation and other costs | 127 million USD | Four months ended September 30, 2026; `10-q.txt:1411`. The separate third-quarter figure is not substituted |
| Funded debt carrying amount | 4,166 million USD | September 30, 2026, excluding finance leases; debt-table units/header at `10-q.txt:973`–975, amount at 982 |
| Finance-lease liabilities | 255 million USD | September 30, 2026; `10-q.txt:983`. This is a liability balance, not new right-of-use asset additions |
| Cash | 388 million USD | September 30, 2026; `10-q.txt:1422` |
| Net pension liabilities | 22 million USD | September 30, 2026; `10-q.txt:1101`–1103, amount at 1102 |
| Incremental standalone costs | Qualitative disclosure; annual recurring amount not established | `10-q.txt:1300`; historical allocations may differ from future standalone expense |
| Assumed liabilities | Preserve the filed qualification and indemnification wording | `10-k.txt:1135`; no invented aggregate amount |
| Credit restrictions | Preserve the filed negative covenants and exceptions | `10-k.txt:2286`; no unconditional prohibition inferred |
| Tax restrictions | Preserve the Tax Matters Agreement conditions | `10-k.txt:1093`; no unconditional prohibition inferred |

The recurring annual standalone-cost input remains **not known**. Historical transition-services expense does not prove the recurring incremental annual cost or a permissible one-time addback. Do not multiply the four-month amount into a full year. The existing frozen rules require unavailable required inputs to leave normalized spinoff values **not computed**. Current funded debt carrying value is not a substitute for the frozen DCF fair-value bridge. This change does not implement or certify that DCF.

## Implementation and file contract

`spinoff_filing_facts.py` extracts bounded matches with filing form, accession, URL, period, saved filename, source line and source quote. Conflicting matched values remain unknown. Balance-table extraction requires a millions label and the current reporting date in the first date column. The transition expense requires a matching period. Sources require an HTTPS SEC URL and an accession. USD amounts require explicit USD currency evidence; a dollar sign alone is insufficient.

`full_worksheet.py` writes these facts into the existing `worksheet_calculations.json`, prints the cited facts in `worksheet.md`, and registers their numeric tokens in `worksheet.json`. The persona wrapper reads the facts from the calculations file. It omits raw market-reader data and retains the restriction against model arithmetic. No additional run-folder file is introduced. The worksheet's unknown list now names the actual missing facts.

This bounded reader does not claim universal document extraction. The complete Form 10 is still retained and accession-checked. The extracted operational facts here come from later saved annual/quarterly filings, with the registration cross-check recorded above. A different layout may remain unknown and require review.

## Validation

A temporary saved-SEC-only worksheet check found **19 facts**, left the recurring annual cost unknown, registered **36 entries**, passed the numeric hook, and printed `View: not computed`. Changing the senior-notes amount in the temporary worksheet produced a refusal at worksheet line 8. Market, ownership and persona calls were stubbed. This was not a fresh desk run, live record, ownership audit or model acceptance. Hashes of the original manifest, facts, annual/quarterly text, report and worksheet JSON were unchanged.

Synthetic regressions cover conflicting amounts, date context, untrusted source rejection, transition-period mismatch, currency, current balance-column selection, lease additions versus liabilities, complete covenant exceptions, no close/volume data in the persona handoff, and refusal of a changed worksheet amount. Final code `0628c0cb6681e7952c1ff593b200520c53e634e4` passed **308 tests** on each native Windows/Linux CrewAI **1.15.45** platform, with clean dependency checks and passing numeric hooks. [CI result](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46684852881). See `FINAL_AUDIT.md` for timings and the separately labeled local results.

Still required: independent filing spot-checks; approved interpretation of required recurring-cost evidence; a genuine fresh FDXF command; canonical verifier/Manager acceptance; planted final-report refusal; and independent network-off replay.
