# Lab 09 offline replay audit

**SUPERSEDED — November 30, 2026.** The byte-identical success claims below did not reproduce in Jeenay's independent clean clone. NVDA was refused; AMAT completed with a changed report. Both historical worksheets lack full numeric coverage. See [the corrective audit](REPLAY_REMEDIATION_2026-11-30.md). The earlier commands and results are retained as historical records, not current acceptance evidence.

Checked: November 29, 2026.

## Command

From the repository root, replay each saved joined run without a model call or market-data fetch:

```bash
PYTHONPATH=equity_research_crewai/src .venv/bin/python -m equity_research_crewai.one_desk NVDA \
  --replay week05/runs/desk_NVDA_20261129_154402 \
  --output-root /tmp/lab09-replay --stamp offline

PYTHONPATH=equity_research_crewai/src .venv/bin/python -m equity_research_crewai.one_desk AMAT \
  --replay week05/runs/desk_AMAT_20261129_151825 \
  --output-root /tmp/lab09-replay --stamp offline
```

## Results

| Ticker | Saved report SHA-256 | Replay report SHA-256 | Byte comparison | New fetches |
|---|---|---|---|---:|
| NVDA | `27f8c457c48dd330173621aa83613f6713e01dc0fc7dfa2cdff4933c4f00ede6` | same | identical | 0 |
| AMAT | `a15b7c935c38f5f566d0ce042b6d800c39522801f62ff239c85f8dfdea3e8315` | same | identical | 0 |

The automated replay test blocks Python socket connections and DNS lookups. It fails if the replay attempts network access. The test also confirms that a replay of a saved joined run produces the same final report.

The replay copies saved evidence into separate dated or explicitly stamped folders. It does not alter the source folders. It does not call the CrewAI model path, SEC, Nasdaq, LSEG, `curl`, or `wget`.

## Publication boundary

This proof is local until the Lab 09 folders, filing text, code, and this audit are committed. Jeenay can run the independent clean-clone replay after the team supplies that commit hash.
