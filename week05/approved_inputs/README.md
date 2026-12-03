# Approved NVDA and AMAT inputs

Status: the presented human-input decisions are approved and separate issuer configurations and personas are frozen. No further approval of these same settings is needed. All three local joined workflows and their automated checks are complete. Independent human financial review remains.

## Completed local execution — December 2, 2026

The [local review folder](../../outputs/FIN67110_Fresh_Desk_2026-12-02/) contains the preferred [NVDA report](../../outputs/FIN67110_Fresh_Desk_2026-12-02/joined_reports/NVDA/report.md), [AMAT report](../../outputs/FIN67110_Fresh_Desk_2026-12-02/joined_reports/AMAT/report.md) and [FDXF regression](../../outputs/FIN67110_Fresh_Desk_2026-12-02/joined_reports/FDXF/report.md). The [final validation record](../evidence/FRESH_LOCAL_VALIDATION_20261202.json) records the exact source folders, source hashes, filings and checks. The runs used CrewAI 1.9.3, Python 3.12.10 and Darwin x86_64. The successful joined runs used a process-only `gpt-oss:120b` override on the configured provider. The global model setting was unchanged.

Devashish approved the December 1 pricing cutoff. NVDA and AMAT each use 31 sessions from October 19 through December 1. Filing selection and ownership checks retain their actual December 2 execution dates. FDXF has no supplied daily series. Its price-dependent outputs and normalized spinoff values remain unavailable where required price or recurring annual cost inputs are unknown.

The final source passed 332 offline tests in 83.99 seconds. Every preferred run passed its file inventory, Manager, canonical verifier, ownership audit and quiet numeric hook. The worksheets have 11, 11 and 36 checked numeric claims for NVDA, AMAT and FDXF, respectively. Each network-off replay produced identical report bytes. Changed report copies and one-unit arithmetic seeds were refused. All 13 original input and approval hashes still match. The earlier passing NVDA packet and failed attempts are preserved separately.

These checks cover local automated acceptance. Independent financial review and the human diagram comparison remain separate. Devashish waived new current-source Windows/Linux 1.15.45 validation. Those results are untested. The review packet includes the uncommitted source patch and runtime records. Nothing was published or merged. The historical preparation checks below keep their original scope and counts.

| Issuer | Approved low | Approved mid | Configuration | Persona |
|---|---:|---:|---|---|
| NVDA | 37.28x | 49.71x | [config](NVDA/HUMAN_WORKSHEET_CONFIG.md) | [persona](NVDA/HUMAN_INVESTOR_PERSONA.md) |
| AMAT | 27.53x | 36.70x | [config](AMAT/HUMAN_WORKSHEET_CONFIG.md) | [persona](AMAT/HUMAN_INVESTOR_PERSONA.md) |

These are human-approved assumptions from an AI proposal, not issuer filing facts. The approved rule uses the lower observed peer multiple for the mid case and applies a 25% judgment-based discount for the low case. Round down to 0.01x from unrounded observations. Preserve the stated business, fiscal-period and market-field limitations. See [the exact approval](../human_input_drafts/VALUES_AND_RULES_APPROVAL.md).

Both configurations retain the approved USD 500,000 purchase, 5% liquidity limit, equality-pass rules, missing-input rules and high/low/not-computed conviction rules. They retain ownership and persona checks and omit the FDXF-specific DCF. The original FDXF files remain unchanged. The amended personas retain the original wording plus the separately approved issuer-scope amendment.

## Freeze and validation evidence

- [Master input hashes and approval provenance](APPROVED_INPUTS_MANIFEST.json).
- [NVDA input manifest](NVDA/input_manifest.json) and [AMAT input manifest](AMAT/input_manifest.json).
- [Offline valuation validation](VALUATION_PREFLIGHT_VALIDATION.json).
- [NVDA saved-filing valuation core](NVDA/valuation_preflight/valuation_core.md) and [AMAT saved-filing valuation core](AMAT/valuation_preflight/valuation_core.md).

Both numeric-config files match parser readback. Both clean numeric-hook CLIs exit 0 without output. Increasing each printed owner-cash-flow result by one USD million causes exit 2 and an arithmetic refusal. Each explicit attempt to replace an existing packet's inputs is refused without changing its frozen file. The preflights use actual saved annual diluted-share rows, not current outstanding shares. Their valuation math does not establish a current-price conclusion or a current-share reconciliation.

The 39 targeted existing freezer, investor-worksheet and numeric-hook tests passed under CrewAI 1.9.3, Python 3.12.10 on this Intel Mac. Command:

```bash
.venv/bin/python tools/run_offline_tests.py -q -p no:cacheprovider equity_research_crewai/tests/test_freeze_numeric_config.py equity_research_crewai/tests/test_investor_worksheet.py equity_research_crewai/tests/test_numeric_hook.py
```

These checks do not establish accepted native CrewAI 1.15.45 company runs. No ownership request or persona/model call was made for these preflights. Their source filings were selected for the saved November 30 benchmark; a fresh run must check its own latest filings and actual annual inputs.

## Execution readiness

After the runtime-policy update, the full offline suite passed 308 tests in 90.89 seconds under CrewAI 1.9.3 / Python 3.12.10 / Darwin x86_64. The saved numeric-hook runner exited 0 without output and `pip check` found no broken requirements. The initial sandbox run passed 307 tests; its one local socketpair bind refusal was resolved by an approved rerun outside the OS sandbox with the runner's external-network guard retained. These are control results, not fresh company-report acceptance. See [the validation record](../evidence/runtime_policy_20261202.json).

Devashish approved continued local execution on CrewAI 1.9.3 on December 2, 2026. Windows/Linux checks retain 1.15.45. Both dependency files now select 1.9.3 on Intel macOS and 1.15.45 elsewhere. Record the actual installed version with every run and validation result. The local runtime no longer needs a 1.15.45 installation before work can continue. Filing, ownership, persona, numeric, replay and independent-review controls still apply.

The earlier isolated wheels-only install of CrewAI 1.15.45 failed because the required `lancedb>=0.33.0` has no wheel matching this Intel Mac's platform tag. The resolver listed Linux, Windows and Apple Silicon wheels. This bounded attempt does not prove that a source build is impossible. No source build was attempted and the existing environment was not changed. No `docker`, `podman`, `colima`, `limactl` or `nerdctl` executable was found in PATH. This historical install result is no longer a local execution blocker. See [the recorded readiness result](EXECUTION_READINESS.json).

At the initial freeze check, no daily LSEG CSV or configured daily-export path was found. Devashish then supplied both correct Price History workbooks. They are validated and privately combined; the project reader accepts all 31 requested sessions for each issuer through December 1. The earlier `0132` candidate was another NVIDIA export and remains excluded from AMAT. See [completed intake](../human_input_drafts/DAILY_EXPORTS_COMPLETE_2026-12-02.md). The combined CSV is in temporary private staging outside the repository. Keep both originals and recheck data freshness when the actual later run occurs. The market-cap workbook is retained and does not need to be exported again. No global daily-export setting was changed during intake. The original input archive remains the earlier freeze snapshot; current data readiness is recorded separately.

## Run locally on Intel macOS

The current base commit is `f52d60ac0092a34b9fff6f541980f1c442558e30`. Record the uncommitted dependency and documentation changes with that commit. Financial runtime logic is unchanged by the runtime-version decision. The existing input archive is an earlier freeze snapshot; it does not include the later runtime policy and daily-data readiness updates.

Check the existing local environment without upgrading it:

```bash
.venv/bin/python -c "from importlib.metadata import version; assert version('crewai') == '1.9.3'; print('CrewAI 1.9.3')"
.venv/bin/python -m pip check
.venv/bin/python tools/run_offline_tests.py
```

Use this repository's `.venv/bin/python` for the fresh one-command runs below. Configure `LSEG_CLOSES_EXPORT` only for the run process to point at the validated private CSV recorded in `EXECUTION_READINESS.json`; no global setting was changed during intake. Verify that file's hash and price-date freshness before execution. Keep credentials private and follow `.env.example`.

## Windows/Linux verification

Apply the current platform-conditioned dependency files to the checkout used for these checks. Installing the old base commit alone retains its old universal pin. The input archive supplies frozen human inputs; it does not supply a complete repository, credentials or a completed company run.

Set up the Windows/Linux environment from the current checkout:

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r week02/requirements.txt
python -m pip install -e equity_research_crewai
python -c "from importlib.metadata import version; assert version('crewai') == '1.15.45'; print('CrewAI 1.15.45')"
python -m pip check
```

Configure the host's own permitted provider credentials and SEC User-Agent privately, following `.env.example`. Do not send keys in chat, include them in an archive or print environment values. Set `LSEG_CLOSES_EXPORT` privately to the permitted daily CSV after intake validation. Preserve the original export and any documented identifier conversion outside the checkout. Do not substitute public market data. If the user explicitly chooses unavailable market inputs, record that choice and retain the unavailable outcome; it does not become a report with available market data.

Run each new company through the fresh one command. The commands below use the activated environment; locally, use `.venv/bin/python`:

```bash
python -m equity_research_crewai.one_desk NVDA --peers AMD,AVGO --persona-file week05/approved_inputs/NVDA/HUMAN_INVESTOR_PERSONA.md --worksheet-config week05/approved_inputs/NVDA/HUMAN_WORKSHEET_CONFIG.md
python -m equity_research_crewai.one_desk AMAT --peers LRCX,KLAC --persona-file week05/approved_inputs/AMAT/HUMAN_INVESTOR_PERSONA.md --worksheet-config week05/approved_inputs/AMAT/HUMAN_WORKSHEET_CONFIG.md
```

Retain the actual run folders, failures, environment/version, file inventories, frozen input hashes, Manager and Verifier outcomes, worksheet claims and model-input boundaries. An exit 0 or printed report path alone does not establish acceptance. Complete the [Week 5 acceptance checks](../ACCEPTANCE_CHECKLIST.md) and independent source review against the new evidence. A local 1.9.3 result does not establish a 1.15.45 result. Do not relabel an old run or the saved-filing preflight as a fresh run. Publishing user work still requires the user's approval.
