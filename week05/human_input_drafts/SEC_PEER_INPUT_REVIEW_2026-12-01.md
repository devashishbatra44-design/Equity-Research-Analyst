# Peer SEC input review after session recovery

Status: retained initial public-source extraction. Devashish has subsequently [approved the peer groups, eligibility rules and cash-flow basis](PEER_AND_BASIS_APPROVAL.md). The qualified private comparison is calculated; numerical valuation assumptions remain unapproved. See [current status](../evidence/peer_annual_20261130/COMPARISON_STATUS.md). This earlier note is not itself the approval record.

Follow-up after the instruction to continue: the [six-company annual-input schedule](../evidence/peer_annual_20261130/REVIEW.md) completes the technical source checks for the subsequently approved calculation scope. It includes NVDA and AMAT, original annual selection, AMD's 10-K/A, saved public texts, inline-fact reconciliation and research arithmetic. It supersedes this note's earlier unresolved extraction status. The later private comparison and its export qualifications are recorded in the current-status note. No low/mid valuation assumption or complete issuer configuration has been approved by the peer/basis decision.

## Exact continuation point

The interrupted session's last update said the six-company workbook check had passed for identifiers and static market-cap values. It recorded the user's November 30, 2026 date confirmation and preserved a private copy. The assistant then collected peer annual filings for the cash-flow side of the comparison. Recovery found all four saved filings and their source index. The four source hashes match that index.

Do not repeat the export request. Do not resume browser control without a new instruction. Keep the user's date confirmation separate from the absent provider calendar-date output. This snapshot does not supply daily close/volume history. See [the access record](LICENSED_ACCESS_RECORD.md#recovered-continuation-after-the-export).

## Extracted annual statement inputs

All amounts below are public SEC filing facts. These are statement rows, not approved formula inputs. Parenthesized investing cash outflows are shown as positive spending magnitudes in the last column. Periods and units remain as filed.

| Candidate | Annual period ended; units | Net income | Depreciation/amortization rows | Spending row magnitude | Filing and saved source lines |
|---|---|---:|---|---|---|
| AMD | December 27, 2025; USD millions | 4,335 | 750 depreciation/amortization; 2,254 separate acquisition-intangible amortization | 974 property/equipment in continuing operations; 38 in discontinued operations | [10-K, accession 0000002488-26-000018](https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/amd-20251227.htm), Consolidated Statements of Cash Flows; saved `AMD/10-k.txt` lines 2664–2701 |
| AVGO | November 2, 2025; USD millions | 23,126 | 8,201 amortization of intangible and right-of-use assets; 574 depreciation | 623 property, plant and equipment | [10-K, accession 0001730168-25-000121](https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/avgo-20251102.htm), Consolidated Statements of Cash Flows; saved `AVGO/10-k.txt` lines 2963–2989 |
| LRCX | June 28, 2026; USD thousands | 7,265,396 | 441,533 depreciation/amortization | 966,405 capital expenditures and intangible assets combined | [10-K, accession 0000707549-26-000037](https://www.sec.gov/Archives/edgar/data/707549/000070754926000037/lrcx-20260628.htm), Consolidated Statements of Cash Flows; saved `LRCX/10-k.txt` lines 2373–2394 |
| KLAC | June 30, 2026; USD thousands | 4,830,771 | 393,978 depreciation/amortization | 375,945 capital expenditures | [10-K, accession 0000319201-26-000027](https://www.sec.gov/Archives/edgar/data/319201/000031920126000027/klac-20260630.htm), Consolidated Statements of Cash Flows; saved `KLAC/10-k.txt` lines 3326–3353 |

The saved text files and `source_index.json` are under `/Users/devashish/Downloads/Equity_Research_Private_Inputs/SEC_Peer_Research_20261130`. The index records the requested selection cutoff, filing date, accession, source URL, retrieval time and saved-text SHA-256. The line references above use those exact saved text files. The four filing URLs were also opened during recovery. This extraction does not independently recertify that each selected filing was the latest available at the cutoff.

## Definition checks still required

- AMD separates discontinued operations. Its statement identifies 66 USD million of after-tax discontinued income for the year ended December 27, 2025 and separates the two spending rows. Review a consistent earnings, amortization and spending scope before choosing a denominator. Do not combine consolidated earnings with continuing-only spending silently. Source: the AMD filing above, saved lines 2670–2701.
- AMD reports acquisition-related amortization separately from its depreciation/amortization row. Review both rows before accepting total amortization. Do not assume the first row includes the separate amount. Source: the same filing, saved lines 2673–2674.
- AVGO's amortization row expressly includes right-of-use assets. Reconcile that combined row with the course's depreciation-and-amortization definition before accepting it. Do not relabel the entire row as pure intangible amortization. Source: the AVGO filing above, saved lines 2971–2972.
- LRCX combines capital expenditures and intangible assets. Confirm whether that scope is permitted or find a supported split. Do not call the combined row property/equipment spending alone. Source: the LRCX filing above, saved line 2394.
- KLAC separately reports capital-related government assistance. The table retains gross capital expenditures. Any decision to net assistance needs an explicit, consistent rule. Source: the KLAC filing above, saved lines 3352–3353.
- Preserve each actual annual period. Recheck annual-filing selection at the fixed benchmark cutoff. Confirm eligibility and the final peer set before calculating any multiple distribution. Do not remove a candidate because its resulting multiple is inconvenient.

## Next work

Finish these definition checks and present the candidate eligibility rules for human approval. Then reconcile the permitted private equity values and compute only under the approved rules. Devashish must still choose the NVDA and AMAT low/mid assumptions and their rationale. A general instruction to continue does not select those four values.

Validation: four saved source hashes matched; all listed numeric input rows matched their cited saved lines. No private market values were printed or copied into this note. No owner-cash-flow result, peer valuation distribution, complete issuer configuration or fresh company run was produced.

AI assistance: OpenAI Codex recovered the prior session and prepared this public-source review. Human approval and independent financial review remain separate.
