# Jason's independent Week 4 seeker review

Reviewer: Kuan-Jie Liao (Jason), GitHub account `jasonliao89`.
Review date: November 29, 2026 (America/Indianapolis).
Draft updated: November 30, 2026, to disclose the test-environment mismatch and current publication status.
Team: DJS Signal & Source Capital.
Base commit: `b4a4faaaf3573bc5dbc775434a466f01085a8936`.
Branch: `review/week4-jason-seeker`.
Assigned work: [GitHub Issue #1](https://github.com/devashishbatra44-design/Equity-Research-Analyst/issues/1).

This is an independent, agent-assisted review prepared for Jason's personal verification. Jason's personal approval is pending. This document does not assert that he has already read or approved it.

## Scope, identity, and preservation

GitHub CLI authenticated as `jasonliao89`; the GitHub user API returned the same login. The separate checkout is `C:\Users\Jason Liao\orca\Equity-Research-Analyst-jason-review`. Its origin is the official repository. The working tree was clean before setup. Fetch succeeded, `git switch main` succeeded, and `git merge --ff-only origin/main` reported "Already up to date." Both HEAD and origin/main equaled the base hash above before branch creation.

The repository-local author is `Kuan-Jie Liao <jasonliao100@gmail.com>`. On November 30, 2026, GitHub again reported pull access true and push access false for the official repository. Direct submission to a shared-repository branch is blocked unless Jason receives and accepts a collaborator invitation with write access. A fork was created under jasonliao89 on November 29; it is an available alternative for a cross-repository pull request, but does not confer write access to the official repository. No other person's identity or credential was used.

Lab-3, its remote, and its .env were not read or changed during this review continuation. Historical Week 4 evidence was not changed. This review is the only intended repository change. No commit, push, or pull request has been performed. The existing Jason-owned fork is https://github.com/jasonliao89/Equity-Research-Analyst. The checkout currently fetches from the official repository and has its push URL set to that fork from the earlier authorized setup; no remote was changed during the November 30 submission check.

`AGENTS.md`, `.agents/skills/fin67110-spinoff-seeker/SKILL.md`, Issue #1, and `week04/README.md` were read completely. `JASON_CODE_AGENT_PROMPT.txt` was not found in either checkout by a filename search. The instructions supplied in the conversation govern this review; an additional unseen file is not verified.

## Files and evidence reviewed

All relative paths below refer to the base commit. Define **R** as `week04/runs/seeker_20261119_full/`, and **S** as `equity_research_crewai/src/equity_research_crewai/`.

- R: `report.md`, `evidence.md`, `registry.json`, `official_close_f1_audit.json`, `f2_filing_evidence.json`, `sec_f2_audit.json`, `form4_f3_audit.json`, `sec_form10_cert_candidates.json`, `form10_text_screen.json`, `zero_weight_rerun.md`, `zero_weight_evidence.md`, and `STATUS.md`.
- `week04/HUMAN_FACTORS.md` and `week04/ZERO_WEIGHT_RERUN_INPUT.md`.
- S: `spinoff_seeker.py`, `build_full_seeker_report.py`, `official_close_f1_audit.py`, and `sec_f2_audit.py`; relevant seeker tests listed below.
- `README.md`, `equity_research_crewai/pyproject.toml`, `equity_research_crewai/tests/conftest.py`, and `week02/requirements.txt` for test setup.
- `week04/runs/worksheet_FDXF_20261120_023851/filings/fdx_completion_8k_primary_000110465926068519.normalized.txt`, Item 2.01, for an independent saved primary-filing check of the FedEx Freight distribution.
- `week04/runs/worksheet_FDXF_20261120_023851/MARKET_DATA_METHOD.md` for the saved-data boundary.
- All 95 existing files under `week04/` were inventoried and checked with credential patterns. This was a security/inventory check, not a substantive review of every other Week 4 report.

The JSON files were loaded completely. The saved reports were compared with complete in-memory renderings. SEC and Nasdaq URLs in the saved evidence were not fetched again. Conclusions below distinguish mechanical consistency from independent verification of underlying source facts.

## Required verification checklist

| Check | Result | Exact evidence or limitation |
|---|---|---|
| Population and bucket counts | Verified within the saved population | R `sec_form10_cert_candidates.json:filings`, `form10_text_screen.json:registrants`, `registry.json`; complete render comparison |
| Reason and cited filing for each classification | Mechanically traced; substantive verification incomplete | Per-name table and dropped-name review below; saved snippets do not prove every decision |
| Every reported close strictly after distribution | Verified against saved dates | All 12 non-null `pricing_date` values in R `official_close_f1_audit.json:results` exceed the corresponding registry distribution date |
| Earliest eligible regular close; no when-issued price | Not verified from saved daily history | Only selected closes and Nasdaq endpoint URLs are saved; full response series are absent |
| Missing inputs remain unranked | Verified mechanically | R report: Atrium, Enviri, BioKey and four undated watch names; S `score_entry`; seeker tests |
| F1, F2, F3 directions and equal weights | Verified mechanically against frozen rules | `week04/HUMAN_FACTORS.md`; S scoring functions; recomputations below |
| Saved zero-weight rerun | Verified mechanically | Saved zero input reproduces R `zero_weight_rerun.md` exactly |
| One zero weight changes only its contribution | Verified in fresh in-memory checks | F1, F2, F3 separately zeroed across all 237 entries; details below |
| Run time present | Verified as printed metadata | R report first line: `2026-11-22T09:30:00-05:00` |
| Adequate source provenance | Partial; requires improvement | Named filing sections and URLs exist for registry/factors; most dropped rows use a generic whole-submission section |
| No raw licensed data or secrets in deliverable folders | No identified material; bounded check | Inventory and credential-pattern scan of all 95 existing Week 4 files; limitations below |
| Relevant seeker tests, then full offline suite | Passed with environment limitation | 30 seeker tests, then 193 full-suite tests under CrewAI 1.15.34; repository pins 1.9.3, which was not tested |
| Personal approval before commit/push | Pending | No approval is inferred or recorded |

## Population and classifications

The saved discovery index contains 5,199 Form 10/CERT filing rows and 237 distinct CIKs with Form 10 filings. The screen has 237 unique registrants, 158 candidate=true, 79 candidate=false, and zero non-null retrieval errors. The rebuilt results have 237 unique child CIKs, exactly the same CIK set as the screen. This verifies the saved census reconciliation, not completeness of all possible U.S. spinoffs outside the discovery method.

The current report has **10 scored + 2 trading-but-unranked + 5 watch + 220 dropped = 237**. Its Ranked section contains the 10 scored names and the 2 explicitly unranked trading names. Section membership does not imply a numeric rank for those two.

The registry contains 15 distributions and four registered/future watch names. Within the 15 distributions, 10 are scored, two trade but lack F1, BioKey is watch, and two merger transactions are dropped. Another 218 screen registrants are appended as dropped by S `build_full_seeker_report.py:build_results`.

The following table traces every registry/watch classification reviewed to its saved filing reference. The exact registry selectors are `included_distributions[child=full name]` and `registered_or_future_watch[child=full name]`. F1/F2/F3 records use `results[child=full name]`; these contain additional source URLs. Short names in the table identify the corresponding full names in those records.

| Name | Classification and saved reason | Form 10 accession; section |
|---|---|---|
| Versant Media Group | Scored 2; F1/F3 match, F2 does not | 0001193125-25-306792; The Separation; Separation and Distribution Agreement |
| Versigent | Scored 0; no factor matches | 0001193125-26-096776; The Spin-Off |
| First Tracks Biotherapeutics | Scored 1; F2 only | 0001193125-26-129178; The Spin-Off |
| FedEx Freight Holding Company | Scored 0; no factor matches | 0001104659-26-041977; The Spin-Off; Questions and Answers About the Spin-Off |
| Honeywell Aerospace | Scored 1; F3 only | 0001628280-26-041399; The Separation and Distribution |
| Mobility Global | Scored 2; F1/F3 match, F2 does not | 0001104659-26-066592; The Separation |
| Midera Food Processing | Scored 0; no factor matches | 0001193125-26-241891; The Separation and Distribution |
| ADI Global Distribution | Scored 0; no factor matches | 0001213900-26-074253; The Separation and Distribution |
| Vylor | Scored 0; no factor matches | 0001193125-26-396054; The Spin-Off |
| MSG Rangers | Scored 1; F2 only | 0001193125-26-409182; The Distribution |
| Atrium Therapeutics | Trading but unranked; same-date official parent close missing, so F1 missing | 0001193125-26-055010; Separation and Distribution |
| Enviri | Trading but unranked; saved audit says parent acquired and no post-distribution public close, so F1 missing | 0002104052-26-000013; Holding Company Merger, Reorganization and Distribution |
| BioKey (Cayman) | Watch; no ticker/trading market at distribution and F1 missing | 0001213900-26-070604; The Spin-Off; final Information Statement |
| Augusta SpinCo | Dropped; immediate merger, no standalone regular security | 0001193125-25-327056; The Transactions; Reverse Morris Trust distribution and merger |
| Platinum SpinCo | Dropped; immediate merger, no standalone regular security | 0001193125-26-335481; The Transactions; Reverse Morris Trust distribution and merger |
| Cortigent | Watch; preliminary filing, completed distribution date not established | 0001753926-25-001532; Preliminary information statement |
| Electrified Materials | Watch; planned spin-off, completed distribution date not established | 0001477932-25-009149; Planned spin-off |
| Axiom Solutions International | Watch; preliminary at index date | 0001193125-26-465664; Preliminary information statement |
| Trinzic | Watch; saved registry says January 4, 2027 target, after index date | 0001140361-26-042809; The Separation and Distribution |

These classifications and scores reproduce the report. Except for the FedEx completion check below, source-level confirmation of the full transaction terms is **not verified** by this saved-only review. A registry assertion and a filing link are traceability, but are not independent proof that the cited section supports it.

For FedEx, the saved completion 8-K, accession `0001104659-26-068519`, Item 2.01, states completion on June 1, 2026, distribution of 80.1%, one child share per two parent shares, May 15 record date, and June 1 regular-way trading. This supports the registry terms. June 2 pricing is consistent with the strict-after rule. It must not be described as the first trading day.

### Dropped-name evidence limits

The report and builder produce these exact dropped groups:

| Count | Saved decision rule | Source reference for each member |
|---:|---|---|
| 79 | candidate=false: no spinoff/parent-distribution evidence found by term screen | R `form10_text_screen.json:registrants[candidate=false]`; each row's accession and filing_url; corresponding R report Dropped line |
| 64 | Remaining candidate=true names match the builder's fund/trust/REIT/BDC/lending name pattern | Same JSON, excluding represented registry/watch CIKs; `build_results` fund_terms rule |
| 75 | Other candidate=true names lack an established completed distribution in the builder inputs | Same JSON, excluding represented CIKs and fund-name matches; `build_results` fallback reason |
| 2 | Immediate merger removes standalone trading | Augusta and Platinum registry rows and filing sections above |

Each of the 218 screen-derived dropped lines has the screen row's filing accession. The section is always "Complete submission; deterministic filing-text screen." No independent, company-specific completion analysis is supplied by the builder for these rows. In particular, lack of an included registry entry is used to generate the fallback exclusion reason. A keyword miss or fund-like name is insufficient by itself to prove a non-spinoff. The substantive exclusion of **each of these 218 names is not verified** here. There is no claim that all are wrong.

There is also an internal reason mismatch for past-window controls. R `registry.json:known_past_window_controls` lists Solstice at 2025-10-30 and Qnity at 2025-11-01, both before the frozen 2025-11-19 start. Yet the report uses "no completed parent share distribution was established" rather than the saved outside-window reason. Their screen rows cite Solstice `0001628280-25-043179`, CIK `0002064953`, and Qnity `0001193125-25-223466`, CIK `0002058873`. Those control dates have no filing citations in the controls array, so the dates themselves are **not independently verified**. Devashish should reconcile the reason and add the supporting completion source rather than silently rewrite historical evidence.

## Price timing and factor treatment

Every non-null saved child price is in USD. The table compares only saved dates and prices from R `official_close_f1_audit.json:results` to R `registry.json:included_distributions`.

| Child | Distribution date | Reported close date | Saved close, USD/share |
|---|---|---|---:|
| Versant | 2026-01-02 | 2026-01-05 | 40.57 |
| Atrium | 2026-02-26 | 2026-02-27 | 14.75 |
| Versigent | 2026-04-01 | 2026-04-02 | 28.10 |
| First Tracks | 2026-04-20 | 2026-04-21 | 17.00 |
| FedEx Freight | 2026-06-01 | 2026-06-02 | 153.34 |
| Enviri | 2026-06-01 | 2026-06-02 | 19.20 |
| Honeywell Aerospace | 2026-06-29 | 2026-06-30 | 221.08 |
| Mobility Global | 2026-07-01 | 2026-07-02 | 19.80 |
| Midera | 2026-07-06 | 2026-07-07 | 36.60 |
| ADI Global | 2026-08-03 | 2026-08-04 | 22.00 |
| Vylor | 2026-10-01 | 2026-10-02 | 67.26 |
| MSG Rangers | 2026-10-26 | 2026-10-27 | 177.61 |

All 12 date comparisons pass strict greater-than. Augusta, Platinum, and BioKey have no selected close; no price was estimated. S `spinoff_seeker.py:first_regular_close_after_distribution` explicitly sorts and filters dates strictly after distribution. The official-close audit uses its parsed regular ticker history and `first_after`. However, the saved selected rows and URLs do not establish the absence of an earlier eligible session, the correctness of the downloaded prices, or exclusion of all when-issued contamination. These remain **not verified** from saved history.

The frozen directions are F1 lower, F2 no, F3 yes. Each weight is 1 and each missing-data rule is unranked. The window is November 19, 2025 through November 19, 2026, inclusive; the post-distribution window is 365 calendar days. Sources: `week04/HUMAN_FACTORS.md` and S `spinoff_seeker.py:parse_human_factor_text`.

- F1: recomputed all 10 available market-cap ratios as (distributed child shares per parent share / fraction of child distributed) * child close / same-date parent close. Each exactly equals the saved Decimal ratio, and each <=0.10 decision agrees. Across all 15 rows: 2 true, 8 false, 5 missing. Source: registry terms and R F1 audit. The underlying share terms and price inputs remain subject to the source limits above.
- F2: rerunning `sec_f2_audit.validate_evidence` on R `f2_filing_evidence.json` produces the saved `sec_f2_audit.json` exactly: 5 true, 10 false, zero missing. The rule treats zero payment as true and positive payment as false. This validates computation and citation structure, not independent legal/financial interpretation of every filing. A saved zero supported by "did not identify" a payment remains a source-review limitation.
- F3: all 15 saved cutoffs equal min(distribution + 90 calendar days, index date). Every listed qualifying purchase is strictly after distribution, no later than cutoff, code P, officer or director, and linked to a reviewed accession. Saved filing counts equal reviewed-accession list lengths. Saved booleans equal whether qualifying purchases exist: 4 true, 11 false, zero missing. Source: R `form4_f3_audit.json:results`. Completeness of SEC submissions and the absence of omitted purchases are **not verified** without the full source tables.
- The scorer consumes precomputed boolean rule matches. It awards the declared weight only for true. It does not apply a second inversion to F2. Atrium and Enviri stay unranked despite other positive factors. BioKey stays unranked/watch. Four undated watch names have no invented dates or numeric score. Sources: R report and S `score_entry`.

### Zero-weight checks

`week04/ZERO_WEIGHT_RERUN_INPUT.md` sets all three weights to zero. With the same saved inputs and its printed run time `2026-11-22T09:35:00-05:00`, it reproduces R `zero_weight_rerun.md` exactly. All 10 scored totals become zero; missing-input names remain unranked. R `zero_weight_evidence.md` is byte-identical to R `evidence.md`.

The saved all-zero rerun alone does not isolate a single factor. Fresh in-memory checks separately set F1, F2, and F3 to zero for all 237 entries: **711 entry comparisons passed**. Each check preserved matched values, other factor contributions, stage, selected price, and ranked/unranked status. Each scored total fell by exactly the prior contribution of that factor. Reordering tied names is an expected result of changed totals, not a changed input fact. The frozen factors and saved files were not edited.

## Run metadata, provenance, and security

R report prints run date, price date, and index date as November 19, 2026, and run time as November 22, 2026 at 09:30 EST. It has all four required sections and the exact final line `screens, not recommendations`. The saved zero rerun prints 09:35 EST. This verifies presence of metadata. It does not authenticate the actual execution time; the builder accepts a supplied run_time. The single header price date is an index/as-of date; the row-level first-close dates differ and must be retained.

R evidence supplies child/parent identities, CIKs, accession/section/SEC links, Nasdaq query URLs, factor outputs, and qualifying Form 4 links. This is useful provenance. It is incomplete for independent primary-filing confirmation of most names and for reconstructing entire daily-price and Form 4 searches. The 218 generic dropped citations are a material source-proof gap.

A path and content-pattern scan covered all 95 existing files under `week04/`. Patterns checked GitHub/OpenAI tokens, AWS access IDs, private-key headers, and long credential assignments; it printed only path/type on a match. **Zero pattern matches** were found. The inventory identified no raw Capital IQ/LSEG/WRDS workbook or raw daily market-data download. The seeker folder contains structured derived audits, filing-index rows, snippets, and rendered reports. The worksheet method file explicitly says raw responses and daily close lists remain outside Git.

This check cannot prove that no secret exists in an unrecognized format, binary image, Git history, or file outside Week 4. No claim is made about those areas. No licensed raw data was obtained or added for this review. Lab-3's .env was excluded throughout.

## Discrepancies, limitations, and proposed actions

1. **Stale status record:** R `STATUS.md`, Final screen counts, says 10 ranked, 9 watch, and 1 dropped, unlike the current 237-name report. It also describes use of the filing-stated regular-way start date, while current code applies strictly after distribution. Preserve this historical record; Devashish should add a dated reconciliation or label its scope/version.
2. **Dropped classification proof:** 218 decisions come from screen flags/name rules/fallback logic. Per-company filing-section proof is not established by those rules. Devashish should document actual exclusion evidence or use a clearly unresolved classification where evidence is insufficient.
3. **Past-window reason mismatch:** Solstice and Qnity controls conflict with the generic report reason. Verify their completion sources and document outside-window treatment if supported.
4. **Price and Form 4 coverage:** Selected values are internally consistent, but earliest regular-close selection and complete insider-filing coverage are not independently established from the saved inputs. Preserve permitted derived validation metadata and exact source sections; keep raw licensed/daily downloads outside Git.
5. **Primary-filing facts:** Most full transaction filings were linked rather than present as reviewed primary text in the seeker folder. Apart from the saved FedEx completion check, underlying classifications, financing interpretations, and missing-parent explanations remain not verified at source level.
6. **Run time:** The printed time is present but is caller-supplied metadata. Historical execution time is not independently authenticated.
7. **Security check scope:** No identified secret/raw licensed data in the scanned Week 4 tree; this is not an exhaustive binary/history security audit.
8. **Publication access and human gate:** Jason lacks direct write access to the official repository as of November 30. A collaborator invitation with write access is needed for the requested direct push. A Jason-owned fork already exists and permits a cross-repository PR if Jason chooses that route; no direct shared-repository push is claimed. Jason must personally read and verify this review, then explicitly approve commit/push. Devashish must independently audit under Issue #3. No approval, publication, or merge is claimed.
9. **Prompt file:** The named JASON_CODE_AGENT_PROMPT.txt was not located. This review followed the supplied conversation controls and all required repository instructions that were available.

10. **Test-environment mismatch:** The November 29 test environment inherited system packages via --system-site-packages. Its CrewAI version is 1.15.34, while both equity_research_crewai/pyproject.toml and week02/requirements.txt pin 1.9.3. The 30-test and 193-test passes are valid observations for the actual environment, but compatibility with the pinned CrewAI 1.9.3 is **not verified**. No pinned-environment rerun has been performed. The agent should have checked this version before reporting the original results.

No proposed correction was applied to an existing Week 4 file. Only this new review draft was updated.

## Exact test commands and results

Commands ran from the separate review repository root on November 29, 2026. Python 3.12.10, pytest 8.4.2, and CrewAI 1.15.34 ran in a temporary environment with inherited installed system dependencies. This was not an isolated installation of the repository-pinned CrewAI 1.9.3. The environment was created outside both repositories. There were no live-company reruns.

PowerShell setup used for both pytest commands:

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
$env:PYTHON_DOTENV_DISABLED='1'
$env:PYTHONPATH='.;week01;equity_research_crewai/src'
```

Relevant seeker tests ran first:

```powershell
& 'C:\Users\Jason Liao\AppData\Local\Temp\jason-seeker-review-20261129-venv\Scripts\python.exe' -B -m pytest -p no:cacheprovider equity_research_crewai/tests/test_spinoff_seeker.py equity_research_crewai/tests/test_sec_spinoff_discovery.py equity_research_crewai/tests/test_sec_form10_text_screen.py equity_research_crewai/tests/test_sec_form4_audit.py equity_research_crewai/tests/test_official_close_f1_audit.py equity_research_crewai/tests/test_sec_f2_audit.py equity_research_crewai/tests/test_build_full_seeker_report.py -q
```

Result: exit 0; **30 passed in 0.45s**, with CrewAI 1.15.34 installed. The pinned 1.9.3 environment is not verified.

Full offline suite ran next:

```powershell
& 'C:\Users\Jason Liao\AppData\Local\Temp\jason-seeker-review-20261129-venv\Scripts\python.exe' -B -m pytest -p no:cacheprovider -q
```

Result: exit 0; **193 passed in 42.08s**, with CrewAI 1.15.34 installed. The pinned 1.9.3 environment is not verified. Passing tests establish the exercised code behavior; they do not cure the source-evidence limitations.

Additional saved-only audit command:

```powershell
& 'C:\Users\Jason Liao\AppData\Local\Temp\jason-seeker-review-20261129-venv\Scripts\python.exe' -B "$env:TEMP\jason-seeker-audit-20261129.py"
```

Result: exit 0. In-memory report/evidence comparisons and F2 rebuild matched; population/CIK reconciliation passed; 12 strict-after comparisons, 10 available F1 ratio calculations, all saved F3 cutoff/purchase checks, and 711 single-weight comparisons passed. The script was temporary review tooling, not a repository deliverable. A separate in-memory `build_results` call with `week04/ZERO_WEIGHT_RERUN_INPUT.md` checked the saved all-zero report exactly. No tests or historical outputs were edited.

## Result-file inventory and submission checkpoint

The only result file created inside this checkout is `week04/team_reviews/JASON_SEEKER_REVIEW.md`. It is the only proposed file for staging after personal verification and explicit approval. No historical report, structured evidence, code, or test file was changed.

Temporary tooling outside the checkout consists of `jason-seeker-audit-20261129.py`, exported `JASON_SEEKER_REVIEW.diff`, and the `jason-seeker-review-20261129-venv` environment in the Windows temporary directory. A pre-update copy of this review was also preserved there as `JASON_SEEKER_REVIEW_before_20261130.md`. These temporary artifacts are excluded from submission, together with .env, credentials, caches, raw licensed data, and raw market-data downloads.

Submission remains pending. No commit hash, remote review branch, or pull-request URL exists for this contribution. The local base and branch remain unchanged. The official repository still denies write access. A direct push therefore needs collaborator access; using the existing fork would instead publish a fork branch and open a PR targeting official main. Neither route will be executed before Jason personally verifies and explicitly approves the final result.

## Conclusion

**Requires correction.** The saved scoring mechanics, missing-input treatment, strict date comparisons, population arithmetic, and zero-weight behavior are supported by the checks performed. The stale status counts, generic dropped-name proof, and past-window reason mismatch need a dated correction or reconciliation. Earliest-close, full source-level coverage, and compatibility with the pinned CrewAI 1.9.3 environment remain not verified. Passing tests under CrewAI 1.15.34 do not make those evidentiary or environment gaps disappear.

This is a screen review, not an investment recommendation. Devashish should decide how to address each proposed correction and conduct the independent Issue #3 audit. Jason's personal verification and explicit commit/push approval remain pending.
