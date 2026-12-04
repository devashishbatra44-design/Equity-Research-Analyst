"""Read the retained licensed workbook; emit derived ratios only, privately."""
from pathlib import Path
from decimal import Decimal, localcontext, ROUND_HALF_UP
from fractions import Fraction
import hashlib
import json
import math
import openpyxl

ROOT=Path('/Users/devashish/Desktop/The Boss DB')
PRIVATE=Path('/Users/devashish/Downloads/Equity_Research_Private_Inputs')
OUT=Path('/private/tmp/peer_reconciliation_20261201/private_comparison')
OUT.mkdir(parents=True,exist_ok=True)
approval_file=ROOT/'week05/human_input_drafts/PEER_AND_BASIS_APPROVAL.md'
approval=approval_file.read_text()
if 'Approve Peers and basis' not in approval:
    raise ValueError('The explicit peer and basis approval record is missing.')
source_file=ROOT/'week05/evidence/peer_annual_20261130/cash_flow_inputs.json'
source=json.loads(source_file.read_text())
cash={r['ticker']:r for r in source['rows']}
book=PRIVATE/'GridExport_December_1_2026_18_35_28.xlsx'
intake=json.loads((PRIVATE/'GridExport_20261201_Intake_Check.json').read_text())
book_hash=hashlib.sha256(book.read_bytes()).hexdigest()
if book_hash!=intake['source_sha256']:
    raise ValueError('The retained market-data file differs from its checked source hash.')
w=openpyxl.load_workbook(book,read_only=True,data_only=False)
s=w.worksheets[0]
s.reset_dimensions()
raw=list(s.iter_rows())
head=[c.value for c in raw[0]]
if len(raw)!=7 or len(head)!=12 or head[11]!='Company Market Cap\n(0D, USD)':
    raise ValueError('The expected six-row snapshot or market-value column is missing.')
if any(c.data_type in ('f','e') for row in raw for c in row):
    raise ValueError('Formula or error cells require separate review.')
records={}
for row in raw[1:]:
    identifier=str(row[0].value).strip()
    ticker=identifier.split('.')[0]
    if ticker not in cash or ticker in records:
        raise ValueError('Unexpected or duplicate company identifier.')
    if row[6].value!=row[11].value:
        raise ValueError('The selected 0D market cap differs from its checked companion column.')
    numerator=row[11].value
    denominator=Decimal(cash[ticker]['conditional_owner_cash_flow'])
    evidence=cash[ticker]['input_evidence']
    periods={(r['start'],r['end']) for inputs in evidence.values() for r in inputs}
    if periods!={(cash[ticker]['period_start'],cash[ticker]['period_end'])}:
        raise ValueError('Mixed fiscal periods in cash-flow inputs.')
    if cash[ticker]['unit']!='USD':
        raise ValueError('Cash-flow currency differs from the USD market-value heading.')
    if not isinstance(numerator,(int,float)) or not math.isfinite(numerator) or numerator<=0:
        raise ValueError('The selected market-value observation is missing or invalid.')
    numerator=Decimal(str(numerator))
    status='available as qualified research comparison'
    multiple=None
    if denominator<=0:
        status='not computed: nonpositive owner-cash-flow denominator'
    else:
        with localcontext() as context:
            context.prec=60
            multiple=numerator/denominator
            exact=Fraction(numerator)/Fraction(denominator)
            independent=Decimal(exact.numerator)/Decimal(exact.denominator)
            if abs(multiple-independent)>Decimal('1e-50'):
                raise ValueError('Independent ratio arithmetic failed.')
    records[ticker]=dict(ticker=ticker,identifier=identifier,status=status,
        market_value_source='User-supplied LSEG Workspace static export',
        market_value_date='2026-11-30',market_value_date_basis='user confirmed; provider calendar-date output absent',
        market_value_sheet=s.title,market_value_cell=row[11].coordinate,
        market_value_field_label=head[11],market_value_currency='USD, based on column heading',
        market_value_scale_basis='Exported numeric values used as labeled USD; no added scaling; explicit Scale parameter not retained',
        share_type_limit='Exact field code and share-type parameter not preserved in static export',
        fiscal_start=cash[ticker]['period_start'],fiscal_end=cash[ticker]['period_end'],
        annual_owner_cash_flow_usd=str(denominator),
        owner_cash_flow_basis=cash[ticker]['scope'],owner_cash_flow_limitations=cash[ticker]['limitations'],
        annual_source_url=cash[ticker]['source_url'],annual_accession=cash[ticker]['accession'],
        multiple=str(multiple) if multiple is not None else None,
        multiple_2dp=format(multiple.quantize(Decimal('.01'),rounding=ROUND_HALF_UP),'f')+'x' if multiple is not None else 'not computed')
if set(records)!=set(cash):
    raise ValueError('A required comparison company is missing.')
groups={'NVDA':['AMD','AVGO'],'AMAT':['LRCX','KLAC']}
summaries={}
for subject,peers in groups.items():
    values=[Decimal(records[t]['multiple']) for t in peers if records[t]['multiple'] is not None]
    summaries[subject]=dict(peers=peers,available_count=len(values),retained_count=len(peers),
        minimum=str(min(values)) if values else None,maximum=str(max(values)) if values else None,
        arithmetic_mean=str(sum(values)/len(values)) if values else None,
        meaning='Descriptive observations only. No statistic chosen as a valuation assumption.')
payload=dict(status='comparison calculated under approved peer groups and cash-flow basis; final market-field acceptance remains qualified',
    benchmark_date='2026-11-30',formula='exported company equity market value in USD / annual course owner cash flow in USD',
    source_workbook=str(book),source_workbook_sha256=book_hash,
    public_annual_inputs_sha256=hashlib.sha256(source_file.read_bytes()).hexdigest(),
    approval_record=str(approval_file),approval_record_sha256=hashlib.sha256(approval_file.read_bytes()).hexdigest(),
    field_and_date_limits=['Valuation date is user-confirmed; no provider calendar-date output.',
                          'USD comes from the selected column heading; the separate Currency column is blank.',
                          'The exact field code, share-type parameter and explicit scale parameter are not retained.',
                          'No separate reconciliation of the similarly named alternative market-cap measure is claimed.'],
    raw_market_values_included=False,valuation_assumptions_selected=False,
    rows=list(records.values()),group_descriptions=summaries)
(OUT/'comparison.json').write_text(json.dumps(payload,indent=2)+'\n')
lines=['# NVDA and AMAT owner-cash-flow peer comparison','',
       'Peer groups and cash-flow input basis approved by Devashish. Four valuation assumptions remain undecided. This is a qualified research comparison, not a completed fresh worksheet.','',
       'Benchmark market-value date: November 30, 2026, as confirmed by the user. Numerator: the saved LSEG `Company Market Cap (0D, USD)` column, using its exported numeric USD values without additional scaling. Denominator: the approved annual SEC-based course owner-cash-flow calculation. These multiples are dimensionless times (`x`). They are not P/E, EV/EBITDA, TTM cash-flow multiples or price targets.','',
       '| Role | Company | Annual period ended | Course owner cash flow (USD millions) | Market value / annual course cash flow | Annual filing |',
       '|---|---|---|---:|---:|---|']
for ticker in ('NVDA','AMD','AVGO','AMAT','LRCX','KLAC'):
    r=records[ticker]
    role='Subject' if ticker in groups else 'Approved comparison'
    cf=format(Decimal(r['annual_owner_cash_flow_usd'])/Decimal('1000000'),',f')
    link=f'[{r["annual_accession"]}]({r["annual_source_url"]})'
    lines.append(f'| {role} | {ticker} | {r["fiscal_end"]} | {cf} | {r["multiple_2dp"]} | {link} |')
lines+=['','## Review limits','',
        'The export has no provider calendar-date output. Its separate Currency column is blank. Exact field-code, share-type and scale parameters are not preserved. The ratio uses the selected column exactly as labeled; those limits remain open for final benchmark acceptance. No replacement export is requested by this calculation.','',
        'Two observations per subject support a visible comparison, but do not establish a broad industry distribution or reliable industry quartiles. A lower observed peer multiple is not a guaranteed valuation floor. Business mix, margins, growth and fiscal-year age remain material differences.','',
        'AMD uses continuing operations with discontinued income and discontinued spending excluded together. Broadcom adds the supported acquired-intangible amortization rows and depreciation, not its entire combined right-of-use row. Lam uses the disclosed combined productive-asset spending row. NVIDIA excludes separately classified financed-asset principal payments from this investing-cash-spending proxy. KLA uses gross capex without netting government assistance. No additional normalization of investment gains, tax items, restructuring, stock compensation or working capital was made.','',
        'SEC row-level sources, periods, units and formulas are in the public annual-input schedule. Raw licensed market values remain only in the original private workbook and are not repeated here. The source cell for each computed ratio is recorded in `comparison.json`.','',
        'The next human decision is the four low/mid multiples and their rationale. No minimum, mean, median, quartile or discount has been adopted automatically. The separate official close/volume history is still needed for complete fresh worksheets.']
(OUT/'Peer_Comparison_20261130.md').write_text('\n'.join(lines)+'\n')
print('Private comparison built. Raw licensed values were not printed or copied into the result.')
for ticker in ('NVDA','AMD','AVGO','AMAT','LRCX','KLAC'):
    r=records[ticker]
    print(ticker, r['multiple_2dp'], 'annual period ended',r['fiscal_end'],'market-value date 2026-11-30')
print('Four valuation assumptions remain unselected.')
