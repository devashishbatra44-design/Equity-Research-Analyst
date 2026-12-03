# Exact replacement packets for Week 5 review

Prepared December 3, 2026. This is the evidence handoff for independent **offline replay and filing review**. It does not supply a passing independent review. It is separate from the Week 6 fresh README-only ready check.

The code is the published tested snapshot `8c9d4ab6b9ab4d8df0c3b205d0430bc62df11293`. The 16 validated technical source files have not changed. NVDA and AMAT retain the approved December 1 price cutoff. All run files are byte-identical to final local validation; actual launch-source metadata and earlier failed attempts remain preserved. FDXF contains 34 files because it includes form-10.txt; NVDA and AMAT each contain 33.

After checking out the evidence commit, use the root README to install the environment. The following audit/replay commands are for Week 5 evidence review, not extra instructions for a purported unaided fresh ready check:

```sh
PYTHONPATH=equity_research_crewai/src .venv/bin/python -m equity_research_crewai.audit_desk_run week05/review_packets/20261203/joined_reports/NVDA week05/review_packets/20261203/joined_reports/AMAT week05/review_packets/20261203/joined_reports/FDXF

# Repeat for AMAT and FDXF with a different output folder.
DESK_OFFLINE_TESTS=1 PYTHONPATH=tools/ci:.:week01:equity_research_crewai/src .venv/bin/python -m equity_research_crewai.one_desk --replay week05/review_packets/20261203/joined_reports/NVDA --output-root /PRIVATE/PATH/nvda_replay --stamp independent
```

For Windows, set equivalent environment variables in the runner's own shell; record the actual commands and runtime. No new Windows/Linux matrix is required by Devashish. Do not share credentials. The replay must not call a network or a model. Confirm the socket guard blocks a test DNS lookup before replay. Compare final report bytes/hashes and all source-file hashes before and after. Preserve refusals and retry history. Never edit source packets to make a test pass.

Shivani's filing review must check the first report line, all required core claims, AMAT's separate annual/release valuation bases, and FDXF transaction/registration facts. Required recurring standalone costs remain unknown; normalized spin values remain uncomputed. Inspect the canonical verifier/Manager records, ownership/persona/configuration boundaries, inventories and both planted-error refusals. Saved AI-assisted results are review aids, not the independent reviewer's attestation.

Return your exact source/evidence commit, commands, OS/Python/CrewAI versions, time and time zone, report and file hashes, line-specific findings, every help request, failures/retries and your own conclusion. Do not fabricate a clean result. Keep licensed exports, raw daily observations and credentials outside Git.

Original validation JSON files retain the paths and times of their actual earlier executions. relocated_inventory.json records the new package location. PACKET_INDEX.json lists exact unchanged run hashes and package checks. New local checks do not replace a reviewer's own run.
