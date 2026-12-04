# Remaining Costco licensed-data input

The calculator is implemented. The licensed extract and the human hand check remain missing. No median or reaction is invented.

The selected saved Costco run is `week03/runs/COSTCO_WHOLESALE_CORP_NEW_COST_20261112_004037`. Its manifest identifies earnings-release Form 8-K accession `0000909832-26-000084`, accepted September 24, 2026 at 16:17:37 as stored. Verify the EDGAR index and its time zone before using this time. Select the eight earnings releases **before that release**; do not include the reference release or later events.

For each of the eight releases, retain its accession, SEC filing URL and exact EDGAR Accepted time with a checked Eastern offset. Obtain the licensed WRDS/CRSP regular-session prices around those events. Retain the verified CRSP PERMNO, PRC, CFACPR and session dates. Confirm regular closing timestamps against the exchange calendar, including early closes. Do not silently substitute LSEG, Nasdaq or another provider for this course exercise.

Use the private JSON contract in [the input instructions](COSTCO_BASE_RATE_INPUT.md). Keep the input and result outside this repository. Set `complete_session_extract` to true only after checking session coverage. The existing calculator refuses negative bid/ask proxy prices, missing close pairs and unreconciled split-factor changes.

After the licensed input is available, calculate all eight reactions and the median absolute reaction. Devashish must independently recompute one row from its pre/post closes. Record `100 * (post close / pre close - 1)` in percent, its absolute value and the source/period/units. A calculator result does not supply that human confirmation.

This request is prepared locally. It has not been sent to another person, and no licensed account access or export is claimed.

December 3 progress: all eight public SEC indexes and primary documents are now checked. [Exact schedule and export specification](evidence/costco_base_rate_20261203/README.md). Export COST daily data for September 26, 2024 through May 29, 2026. The direct saved-login WRDS connection timed out; no licensed price rows were retrieved. The lack of a successful connection does not prove an invalid subscription.

Later December 3 result: the 19:08 LSEG export covers all eight pairs. The separate LSEG-derived median absolute reaction is **2.3277%**. [Result, exact source cells and limits](evidence/costco_base_rate_20261203/LSEG_DERIVED_BASE_RATE_20261203.md). The WRDS-only calculator was not modified and no WRDS source is falsely attributed. Human event selection, one hand check and source-substitution approval remain open.

Current user decision: Devashish explicitly approved all eight events and LSEG instead of WRDS. The LSEG calculation (median 2.3277%) and user arithmetic confirmation are complete. [Exact approval](evidence/costco_base_rate_20261203/SELECTION_AND_LSEG_APPROVAL_20261203.json). Original WRDS instructions are retained for course trace; instructor acceptance of the user-selected source deviation is not claimed.
