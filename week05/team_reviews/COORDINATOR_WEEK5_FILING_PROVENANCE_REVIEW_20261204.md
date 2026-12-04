# Week 5 seeker and filing-provenance review

Prepared December 4, 2026 by OpenAI Codex for Devashish Batra.

Status: **complete; pass for the defined saved-evidence provenance scope**. Devashish authorized coordinator takeover after reporting Jason's laptop problems. This is AI-assisted source inspection. It is not Jason's new review or a new independent human attestation.

Reviewed source snapshot: `721a6d824a1450f2cd67d13e5f60ec770d277891`. Original packet evidence commit: `95e7f9a453c04736879d779b7bcf6be620535fc9`. The packet files retain their original bytes. The contribution branch is based on official `main` at `4914ffe706f4c25923bd720f2ea1bdeba30da972`; the reviewed source is separately pinned because its final integration is pending.

## Method and source boundary

The reviewer inspected the three saved packet folders under `week05/review_packets/20261203/joined_reports/`, the partner-selection record, frozen human factors, captured registry, report accession inventories, filing/document manifests, ownership metadata and cited FDXF filing lines. A deterministic read-only script reproduced the inventory and identity checks. It made no model calls or SEC fetches.

The course's public Week 4 page was retrieved separately on December 4 to check NVIDIA's inclusion in the build-out starting set. Its snapshot hash is recorded in the machine-readable result. This does not independently witness the original in-person partner conversation.

## Findings

| Check | Result | Evidence and limit |
|---|---|---|
| Partner choices | Pass | `week05/PARTNER_TEST_INPUT.md` records Group 7's NVDA and AMAT choices on November 29, 2026. The reporting 8-K acceptances are 12 and 17 calendar days before that recorded selection date. These are checks against the saved human record, not new partner selections. |
| Week 4 build-out set | Pass | NVIDIA is named in the build-out starting set on the [official Week 4 page](https://cinderzhang.github.io/FIN67110-Fall2026/week-04/index.html). |
| NVDA screen/pick applicability | Pass | `pick.json` identifies NVDA as a prepared command input, with `model_selected_ticker: false`. It is absent from the captured registry's child-ticker entries. The screen's spinoff fields are `not applicable`. This is a statement about the frozen registry, not a fresh market-wide census. |
| AMAT screen/pick applicability | Pass | The same checks identify AMAT as a prepared command input with spinoff fields `not applicable`. It is not presented as a model-selected or ranked seeker pick. |
| FDXF registry and pick | Pass | `screen.json` matches the captured FDXF entry for parent, ratio, record/distribution dates, registration accession, URL and section. The distribution date is within the frozen registry window. The packet's pick remains a prepared command input. |
| First report lines | Pass | Exact set equality holds between each first-line accession inventory and its recorded manifest/ownership inputs. Counts: NVDA 82, AMAT 54, FDXF 38. No accession is missing, extra or duplicated. |
| Primary financial filing identities | Pass | All nine 10-K/10-Q/8-K records agree across `filings.json`, `manifest.json` and document records on accession, form, filing date and reporting period. Each saved text has the expected issuer CIK in its opening text. Recorded index/document URLs have the expected SEC host, CIK and accession path. |
| Earnings exhibits | Pass | Each `exhibit-99-1.txt` record points to the same accession as its packet's reporting 8-K. The saved file exists and its hash matches the committed packet index. |
| Ownership accession coverage | Pass within metadata scope | All 79 NVDA, 51 AMAT and 34 FDXF parsed ownership records have distinct accessions, complete/error-free saved audit flags, matching issuer CIKs and SEC URLs with matching CIK/accession paths. All are included in the first report lines. Underlying source XML is not included in these packets and was not all re-fetched. |
| FDXF registration identity | Pass | The saved `form-10.txt` SGML header identifies 10-12B/A accession `0001104659-26-041977` and child CIK `0002082247`. It matches the screen, registry and manifest. |
| FDXF event cross-check | Pass within cited lines | The ratio wording matches `10-k.txt:2619`, accession `0001628280-26-053359`, fiscal year ended May 31, 2026. Parent/distribution and record-date text matches `10-q.txt:750` and `10-q.txt:752`, accession `0001628280-26-068246`, quarter ended September 30, 2026. No recurring annual cost or unavailable price-dependent value is estimated. |
| Packet integrity | Pass | All 100 original run-file hashes match `PACKET_INDEX.json`. All 120 packet files have unchanged before/after hashes. |
| Refusal controls in this audit | Pass | In-memory controls detect a missing first-line accession and reject a source URL with the wrong CIK. No source packet is changed. These controls do not replace earlier numeric/replay negative tests. |

## Main financial filing identities checked

| Packet | Form | Accession | Reporting period |
|---|---|---|---|
| NVDA | 10-K | `0001045810-26-000021` | As recorded in the cited filing metadata and the machine-readable checks |
| NVDA | 10-Q | `0001045810-26-000075` | As recorded in the cited filing metadata and the machine-readable checks |
| NVDA | 8-K | `0001045810-26-000088` | As recorded in the cited filing metadata and the machine-readable checks |
| AMAT | 10-K | `0001628280-25-056742` | As recorded in the cited filing metadata and the machine-readable checks |
| AMAT | 10-Q | `0001628280-26-058235` | As recorded in the cited filing metadata and the machine-readable checks |
| AMAT | 8-K | `0001628280-26-073360` | As recorded in the cited filing metadata and the machine-readable checks |
| FDXF | 10-K | `0001628280-26-053359` | May 31, 2026 |
| FDXF | 10-Q | `0001628280-26-068246` | September 30, 2026 |
| FDXF | 8-K | `0001628280-26-068228` | October 29, 2026 event/report date |

The machine-readable result provides the exact period, filing date, source URL, saved filename and hash for every row. The 8-K report date is an event date; it is not substituted for the fiscal period of the earnings exhibit.

## Historical review preservation

Jason's original [Week 4 seeker review](../../week04/team_reviews/JASON_SEEKER_REVIEW.md) is preserved as an unchanged file. Its original Git blob is `30104a088f9802b3148b6bb850f60f5e80c275c8`, from old PR #12 head `8d5ead25d1690ff120d5d459a0b705f3de89e1b4`. Only the file is recovered. The old branch ancestry is not merged.

That historical review keeps Jason's original authorship, adverse findings, source version, runtime limitations and AI disclosure. Its recorded 30/193 test results and CrewAI 1.15.34 environment remain historical. They are not relabelled as tests of this review snapshot. This preservation does not invent Jason's later role paragraph or personal confirmation.

## Reproduction

Use the pinned published source snapshot above. Run the supplied review script against that checkout, with the separately retrieved course page saved locally:

```bash
python /path/to/audit_filing_provenance_20261204.py \
  --repo /path/to/checkout-at-721a6d8 \
  --course-page /path/to/saved-week04-index.html \
  --output /private/tmp/provenance-review-checks.json
```

Actual audit runtime: Python 3.12.10 on Darwin x86_64. The script uses the standard library. It does not import CrewAI, call a model, fetch a filing, change human factors or build a new rank. No new full test-suite result is claimed.

## Limits and conclusion

The required current saved-record provenance checks are complete. There is no missing or mismatched accession relative to the saved inputs checked. The core identifiers, dates, source URLs and retained filing text are consistent within this scope.

This is not a fresh independent verification of every SEC-hosted document or all Form 4 XML, a comprehensive new spinoff census, an investment recommendation or certification of every financial claim. Historical Week 4 discovery/coverage findings remain historical. FDXF unknown recurring costs and unavailable price results remain explicit. The separate Week 6 fresh README-only ready check remains pending.

[Machine-readable audit](../evidence/provenance_review_20261204/REVIEW_CHECKS.json). [Historical file provenance](../evidence/provenance_review_20261204/HISTORICAL_REVIEW_PROVENANCE.json). [Audit script](../audit_filing_provenance_20261204.py).

AI assistance: OpenAI Codex performed this review for Devashish Batra after his request to complete the remaining work without waiting for Jason's laptop. Jason's historical file retains its own authorship and disclosure. No new human verification is claimed by this document.
