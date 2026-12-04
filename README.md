# Mastering AI for Finance — Equity Research Desk

This repository contains the FIN 67110 equity-research desk, its SEC data workflow, company reports, and manual audit records.

The Week 3 desk can save optional Tavily research through `--tavily`.
Tavily results remain a sidecar and are excluded from graded role hand-offs.
SEC filings remain authoritative for every audited claim.

## Course work

Week 5 is complete for the agreed scope. [Final evidence and merged-state checks](week05/evidence/week5_closeout_20261204/README.md). Later course work and repository history cleanup remain separate.

- Main list of pending work by week, owner and dependency: [weekly work tracker](WEEKLY_WORK_TRACKER.md).
- Week 1 setup and learning notes: [week01/README.md](week01/README.md)
- Week 2 desk, readings, run status, and audit notes: [week02/README.md](week02/README.md)
- Week 3 fixed graph, Verifier proofs, personas, and run status: [week03/README.md](week03/README.md)
- Checkpoint 2 submission index: [week03/CHECKPOINT2_SUBMISSION.md](week03/CHECKPOINT2_SUBMISSION.md)
- Professor-provided FAskills course integration: [week03/FASKILLS_INTEGRATION.md](week03/FASKILLS_INTEGRATION.md)
- Week 4 seeker, FDXF worksheet, numeric hook, live record, and full re-audit: [week04/README.md](week04/README.md)
- Week 5 joined desk, partner tests, measurement, SUNE live record, and Checkpoint 3 proposal draft: [week05/README.md](week05/README.md)

Owned feature: We own a pre-registered spinoff factor-validation check that freezes F1-F3 before the test return and reports every comparison and missing observation.

Join line: The fixed team saves `verified_report.md` and the full worksheet reads that saved run through a pipeline join; the persona step is a code call; and the hook checks the screen, required persona output, team report, worksheet, and final `report.md` before success.

## Local setup and verification

Run these commands from this repository. Activating this repository's environment prevents another project's Python environment from being used by mistake.

Use Python 3.11–3.13. Python 3.12 is recommended and is used below. The desk imports `enum.StrEnum`, which requires Python 3.11 or later.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r week02/requirements.txt
python -m pip install -e equity_research_crewai
python -c "from importlib.metadata import version; print('CrewAI:', version('crewai'))"
python tools/run_offline_tests.py
python -m pip check
```

Devashish approved separate runtime versions on December 2, 2026. Both dependency files select CrewAI 1.9.3 on Intel macOS and 1.15.45 on other platforms, including Windows/Linux and Apple Silicon. The existing Intel Mac environment remains at 1.9.3. Windows/Linux CI retains its explicit 1.15.45 assertion. Record the installed version with every validation result. A 1.9.3 result does not establish a 1.15.45 result. Windows and Linux each passed 286 tests on 1.15.45 at `9eebe61`, with clean dependencies and passing numeric hooks. [CI evidence](https://github.com/devashishbatra44-design/Equity-Research-Analyst/actions/runs/46603342984). Fresh company evidence and independent acceptance remain required. See the [Week 5 acceptance checklist](week05/ACCEPTANCE_CHECKLIST.md).

Run the Week 1 environment check with:

```bash
python check_env.py
```

The command prints only a four-character key prefix and the SEC User-Agent. Never paste that output into a public file.

The ASD-STE100 rewrites of the Lab 02 and Lab 03 build requests are in [Prompt Library](Prompt%20Library/).

## Run the desk

For the joined Week 5 desk, first create your local `.env` from `.env.example`. Set `API_KEY` or `GENAI_API_KEY`, `GENAI_BASE_URL`, `GENAI_MODEL`, and `SEC_USER_AGENT`. Keep the key private. Then run from the repository root after completing setup above:

```bash
python -m equity_research_crewai.one_desk TICKER
```

Replace `TICKER` with the U.S. company you choose. The command runs the fixed team, full worksheet and output checks, then prints the new run folder and final report path. A refusal retains the folder and names the failed part; it is not a completed report. For a new issuer, supply suitable human-approved files with `--persona-file PATH --worksheet-config PATH`. The default worksheet prose refers to FDXF and is not issuer-specific approval for another company. See the [current acceptance limits](week05/ACCEPTANCE_CHECKLIST.md). The LSEG requirements below also apply.

The [NVDA/AMAT approved inputs](week05/approved_inputs/README.md) contain the separately frozen issuer configurations and amended personas. Their values and rules are approved. Use their explicit `--persona-file` and `--worksheet-config` paths for each new issuer run. The historical review drafts remain retained. Both daily LSEG exports are validated through December 1; recheck freshness at execution. Local fresh runs can use the approved 1.9.3 environment. Record their actual runtime and outcomes separately from Windows/Linux 1.15.45 evidence. The input freeze and offline preflights do not establish completed company runs.

The December 2 local NVDA, AMAT and FDXF joined workflows are now complete on CrewAI 1.9.3. The [local review packet](week05/review_packets/20261203/PACKET_INDEX.json) links the preferred reports, source patch, inventories and validation records. NVDA and AMAT use Devashish's approved December 1 pricing cutoff. FDXF retains unavailable results where required prices or recurring annual costs are unknown. The final source passed 332 offline tests in 83.99 seconds. All three saved replays produced identical report bytes; planted report and arithmetic errors were refused. The defined historical WFCF/SUNE human audits are complete; the separate independent README-only ready check remains pending. Devashish waived a new current-source platform matrix. Jeenay later supplied Linux aarch64 / Python 3.12.16 / CrewAI 1.15.45 offline evidence at `95e7f9a`: 332 tests passed and all three saved reports replayed byte for byte. The [coordinator audit](week05/evidence/local_completion_20261202/JEENAY_REPLAY_COORDINATOR_AUDIT_20261204.md) records the direct hash checks and the limits of the supplied write-up. No live model equivalence or new full Windows matrix is inferred. With Devashish's approval, tested source commit `8c9d4ab6b9ab4d8df0c3b205d0430bc62df11293` is published on `review/local-completion-20261202`. Later human corrections and full run packets remain separate. No main-branch merge was performed.

Run the seven SEC data steps without model calls:

```bash
python week02/desk_steps.py TICKER --peers T1,T2,T3 --price PRICE --price-date YYYY-MM-DD --price-source SOURCE
```

Run the seven steps and the four model roles:

```bash
python week02/desk_app.py TICKER --peers T1,T2,T3 --price PRICE --price-date YYYY-MM-DD --price-source SOURCE
```

Use a closing price, date, and source that you verified before either command. The program creates a timestamped folder under `week02/runs/`. It saves filing provenance, XBRL facts, calculations, peer facts, role records, the Manager review, the report, and an audit worksheet there. The final reviewed folders also contain the public SEC filing text needed to check line citations. Licensed data remains local.

Week 4 and Week 5 market inputs require LSEG data. Provide a licensed CSV to the closes reader with `--export PATH` or set `LSEG_CLOSES_EXPORT` to a file outside this repository. An active LSEG Workspace session with the optional `lseg-data` package is also valid. If neither source is present, record the market data as `not available`. Do not substitute a public market-data source. Never commit an LSEG export or any list of closes.

In the legacy Week 2 run, `report.md` is desk output reconstructed from `role_outputs.json`. In the joined command, `verified_report.md` is the canonical verified team output. The joined `report.md` assembles the filing inventory, saved screen, verified team report and worksheet. The output hook checks that final report too. Preserve each saved output. Put human additions in `student_notes.md`.

Check legacy Week 2 report provenance with:

```bash
python week02/report_provenance.py week02/runs/RUN_FOLDER
```

## Run the Week 3 agent team

The Week 3 implementation uses a fixed CrewAI Flow:

`Steps → Research Analyst → Financial Analyst → Investment Advisor → Strategy Manager → Verifier`

Code selects every node and the Verifier cannot be skipped.
Run the graph from the repository root:

```bash
PYTHONPATH=equity_research_crewai/src .venv/bin/python -m equity_research_crewai.main TICKER \
  --peers T1,T2,T3 \
  --price PRICE \
  --price-date YYYY-MM-DD \
  --price-source "SOURCE"
```

`--price`, `--price-date`, and `--price-source` are optional. If price is omitted, the desk records P/E as not computed. If date or source is omitted, the manifest records `not supplied`.

Start the browser page with:

```bash
.venv/bin/python -m streamlit run equity_research_crewai/src/equity_research_crewai/ui.py
```

The page's primary `Run joined desk` control launches the Week 5 coordinator. It accepts a ticker, the latest saved seeker screen, or offline replay. It displays the joined final `report.md` after success. The separate `Run agent team` control retains the legacy Week 3 workflow. See the [joined-desk commands and acceptance limits](week05/README.md).

Week 3 verification artifacts:

- [Fresh final-instruction Costco graph report](week03/runs/COSTCO_WHOLESALE_CORP_NEW_COST_20261112_004037/verified_report.md): every saved role and operating-rules hash matches the current files. The report is unchanged after the graph. The mandatory Verifier shows 67 Correct, 0 Wrong, 2 Unsupported, and 0 Missing marks. Both unsupported claims remain visible with filing corrections; the harness does not hide or delete them.
- [Nov. 9 re-audit of the earlier Costco report](week03/runs/COSTCO_WHOLESALE_CORP_NEW_COST_20261109_020525/verified_report_reaudit_20261109_appendix_fix.md): the improved parser recognizes the source appendix, metadata, peer rows, and release excerpts. It shows 110 Correct and 12 Unsupported instead of the misleading earlier 67 Correct and 144 Unsupported. The earlier marks remain available in commit `6f133ee`.
- [Final-persona Netflix graph report](week03/runs/NETFLIX_INC_NFLX_20261109_180226/verified_report.md): the report is unchanged after the graph. The current period-aware Verifier shows 91 Correct, 10 Unsupported, and 0 Wrong marks, and the saved model review is visible.
- [Clean all-number Verifier proof](week03/verification_tests/clean_report/verified_report.md): all 41 report numbers outside the Advisor thesis are checked and Correct.
- [Seeded-EPS Verifier proof](week03/verification_tests/seeded_eps_error/verified_report.md): seeded `$21.76` marked Wrong and corrected to `$20.76`.
- [Web-and-unsourced-number proof](week03/verification_tests/web_and_unsourced_numbers/verified_report.md): three added web or uncited values are marked Unsupported.

The old folders containing `RECONCILED` are retained only as historical post-processing diagnostics. They are not graph output and are not presented as proof. The current code never deletes a failed model line or writes a replacement Insight.

## Company runs

The Week 2 company sequence is recorded as follows: Costco is the professor-assigned baseline, Apple is the professor-assigned in-class transfer run, and Belden is Devashish's selected company. Netflix was chosen by my partner Shivani Rathi, and the saved Netflix desk run is my partner’s-pick report.

| Company | Purpose | Report | Manual audit |
|---|---|---|---|
| Costco (COST) | Professor-assigned Week 2 baseline with peers | [report](week02/runs/COSTCO_WHOLESALE_CORP_NEW_COST_20261102_234708/report.md) | [audit](week02/runs/COSTCO_WHOLESALE_CORP_NEW_COST_20261102_234708/manual_audit.md) |
| Apple (AAPL) | Professor-assigned in-class transfer run | [report](week02/runs/Apple_Inc_AAPL_20261102_184430/report.md) | [audit](week02/runs/Apple_Inc_AAPL_20261102_184430/manual_audit.md) |
| Belden (BDC) | Devashish's selected company | [report](week02/runs/BELDEN_INC_BDC_20261102_233949/report.md) | [audit](week02/runs/BELDEN_INC_BDC_20261102_233949/manual_audit.md) |
| Netflix (NFLX) | Chosen by my partner Shivani Rathi; my partner’s-pick report | [report](week02/runs/NETFLIX_INC_NFLX_20261102_202506/report.md) | [worksheet](week02/runs/NETFLIX_INC_NFLX_20261102_202506/manual_audit.md) |

## Submission and privacy

Checkpoint 1 uses the commit permalink already submitted in Brightspace.
The repository is public for checkpoint review.

Instructor update: Checkpoint 3 is due November 30, 2026. The announcement did not state an exact submission time. The evidence is saved under `week05/`.
The final Week 3 commit permalink is verified through authenticated GitHub access and an unauthenticated HTTP request.
Checkpoint 2 requires a commit permalink containing the agent team and the seeded-error Verifier marks.

Secrets and local environment files must stay out of version control. Do not upload `.env`, API keys, or licensed raw data.

This is a learning exercise, not financial advice.

AI assistance: OpenAI Codex, CrewAI, Purdue GenAI Studio, and Claude (Anthropic) for the independent reviews cited in the repository. I verified the sources myself; the judgments are mine.

Any remaining errors are my own.

The local [product manual](manual.md) and [human audit review copy](audits.md) now include the replacement comparisons and complete number-review schedules. The defined WFCF/SUNE historical human audits are complete, and the later dated corrections include Devashish's qualified SUNE recommendation approval. Member-written roles and the independent README-only ready check remain open. SUNE's historical volume-source discrepancy stays open separately. See [scope and completion records](week05/evidence/local_completion_20261202/).

Fresh CLI and UI runs select the separate frozen NVDA, AMAT or FDXF inputs automatically. For another issuer, supply both suitable human-approved persona and worksheet files. The command refuses missing or partial inputs before fetching filings or calling a model. The UI provides both input fields. These controls prevent silent reuse of FDXF assumptions for another company.
