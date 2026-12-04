"""Build the public annual-input review without reading licensed prices."""
from pathlib import Path
from decimal import Decimal
from datetime import date
import hashlib
import json
import shutil
import argparse

ROOT = Path('/Users/devashish/Desktop/The Boss DB')
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--source-root', type=Path, default=Path('/private/tmp/peer_reconciliation_20261201/public_sources'))
parser.add_argument('--output-root', type=Path, default=ROOT / 'week05/evidence/peer_annual_20261130')
args = parser.parse_args()
BASE = args.source_root
DEST = args.output_root
DEST.mkdir(parents=True, exist_ok=True)
filings = json.loads((BASE / 'source_index.json').read_text())
inline = json.loads((BASE / 'inline_selected_facts.json').read_text())

SPECS = {
 'NVDA': dict(earnings=[('us-gaap:NetIncomeLoss',2245)],
              da=[('us-gaap:DepreciationDepletionAndAmortization',2248)],
              spending=[('us-gaap:PaymentsToAcquireProductiveAssets',2267)],
              scope='Reported earnings; investing cash purchases of property/equipment and intangibles.',
              limits='Excludes separately reported financed-asset principal payments. No working-capital, stock-compensation or investment-gain normalization.'),
 'AMAT': dict(earnings=[('us-gaap:NetIncomeLoss',2537)],
              da=[('us-gaap:DepreciationAndAmortization',2539)],
              spending=[('us-gaap:PaymentsToAcquirePropertyPlantAndEquipment',2555)],
              scope='Reported earnings; gross capital expenditures.',
              limits='Annual FY2025 filing basis. Newer release-year figures remain separate. No investment-gain, tax or restructuring normalization.'),
 'AMD': dict(earnings=[('us-gaap:IncomeLossFromContinuingOperations',2550)],
             da=[('us-gaap:OtherDepreciationAndAmortization',2673),('us-gaap:AdjustmentForAmortization',2674)],
             spending=[('us-gaap:PaymentsToAcquirePropertyPlantAndEquipment',2690)],
             scope='Proposed continuing-operations scope. Includes separately reported acquired-intangible amortization.',
             limits='Requires approval of continuing-operations policy. Discontinued income and discontinued spending are excluded together. No other earnings normalization.'),
 'AVGO': dict(earnings=[('us-gaap:ProfitLoss',2969)],
              da=[('us-gaap:Depreciation',2972),('avgo:Amortizationofacquisitionrelatedintangibleassetscostofproductssold',2918),('avgo:Amortizationofacquisitionrelatedintangibleassetsoperatingexpenses',2924)],
              spending=[('us-gaap:PaymentsToAcquirePropertyPlantAndEquipment',2989)],
              scope='Reported earnings; depreciation plus the two acquired-intangible amortization expense rows.',
              limits='Does not add the entire combined intangible/right-of-use row. Software and semiconductor mix remains a comparison limit. No tax or other earnings normalization.'),
 'LRCX': dict(earnings=[('us-gaap:NetIncomeLoss',2379)],
              da=[('us-gaap:DepreciationAndAmortization',2381)],
              spending=[('us-gaap:PaymentsToAcquireProductiveAssets',2394)],
              scope='Reported earnings; gross investing cash purchases including intangible assets.',
              limits='Requires approval of the productive-asset spending definition. Exact property/equipment-only split is not established. Do not set intangible purchases to zero.'),
 'KLAC': dict(earnings=[('us-gaap:NetIncomeLoss',3331)],
              da=[('us-gaap:DepreciationDepletionAndAmortization',3334)],
              spending=[('us-gaap:PaymentsToAcquirePropertyPlantAndEquipment',3352)],
              scope='Reported earnings; gross capital expenditures.',
              limits='Does not net separately disclosed capital-related government assistance. No other earnings normalization.'),
}

def pick(filing, concept, line):
    ticker = filing['ticker']
    matches = [r for r in inline if r['ticker']==ticker and r['concept']==concept
               and r['end']==filing['period_end'] and r['unit_measures']==['iso4217:USD']]
    values = {r['value_usd'] for r in matches}
    assert len(values)==1, (ticker, concept, 'ambiguous/missing monetary annual fact')
    row = matches[0].copy()
    source_lines = (BASE/ticker/'10-k.txt').read_text().splitlines()
    text = source_lines[line-1]
    units = Decimal('1000') if ticker in ('LRCX','KLAC') else Decimal('1000000')
    value = Decimal(row['value_usd'])
    token = f'{int(value/units):,}'
    assert token in text, (ticker,concept,line,'inline value does not match statement row')
    row['saved_text_line'] = line
    row['source_file'] = f'{ticker}/10-k.txt'
    return row

results=[]
for filing in filings:
    ticker=filing['ticker']
    assert filing['filing_date'] <= filing['cutoff']
    source = BASE/ticker/'10-k.txt'
    assert hashlib.sha256(source.read_bytes()).hexdigest()==filing['text_sha256']
    target=DEST/ticker
    target.mkdir(exist_ok=True)
    shutil.copyfile(source,target/'10-k.txt')
    submissions=json.loads((BASE/ticker/'submissions.json').read_text())
    recent=submissions['filings']['recent']
    annual_rows=[{key:recent[key][i] for key in ('form','filingDate','reportDate','accessionNumber','acceptanceDateTime','primaryDocument')}
                 for i,form in enumerate(recent['form']) if form in ('10-K','10-K/A')]
    eligible=[r for r in annual_rows if r['form']=='10-K' and r['filingDate']<=filing['cutoff']]
    assert max(eligible,key=lambda r:(r['filingDate'],r['acceptanceDateTime']))['accessionNumber']==filing['accession']
    amendments=[r for r in annual_rows if r['form']=='10-K/A' and filing['filing_date']<=r['filingDate']<=filing['cutoff']]
    reviewed_amendments=[]
    for amendment in amendments:
        assert ticker=='AMD' and amendment['accessionNumber']=='0000002488-26-000021', (ticker,'unreviewed annual amendment')
        meta=next(r for r in filing.get('amendments',[]) if r['accession']==amendment['accessionNumber'])
        amendment_file=BASE/ticker/meta['filename']
        assert hashlib.sha256(amendment_file.read_bytes()).hexdigest()==meta['text_sha256']
        amendment_lines=amendment_file.read_text().splitlines()
        assert 'average selling price' in amendment_lines[84] and 'unit shipment' in amendment_lines[84]
        assert 'does not amend, update or change any other items or disclosures' in amendment_lines[85]
        shutil.copyfile(amendment_file,target/meta['filename'])
        reviewed_amendments.append(dict(**meta,review='Explanatory note limits the correction to MD&A ASP/unit-shipment growth. Annual statement inputs remain from the original 10-K.',saved_lines='85-86'))
    (target/'annual_selection.json').write_text(json.dumps(dict(cutoff=filing['cutoff'],
        source_url=filing['submission_source_url'],submissions_sha256=hashlib.sha256((BASE/ticker/'submissions.json').read_bytes()).hexdigest(),
        selected_accession=filing['accession'],recent_annual_rows=annual_rows,
        later_cutoff_eligible_amendments=amendments,amendment_reviews=reviewed_amendments),indent=2)+'\n')
    shutil.copyfile(BASE/ticker/'submissions.json',target/'submissions.json')
    (target/'source.json').write_text(json.dumps(filing,indent=2)+'\n')
    spec=SPECS[ticker]
    selected={key:[pick(filing,*pair) for pair in spec[key]] for key in ('earnings','da','spending')}
    periods={(r['start'],r['end']) for facts in selected.values() for r in facts}
    assert len(periods)==1, (ticker,'mismatched periods')
    def total(key): return sum((Decimal(r['value_usd']) for r in selected[key]),Decimal(0))
    earnings,da,spending=total('earnings'),total('da'),total('spending')
    assert da>=0 and spending>=0
    value=earnings+da-spending
    results.append(dict(ticker=ticker, period_start=next(iter(periods))[0],
                        period_end=filing['period_end'], unit='USD',
                        accession=filing['accession'],source_url=filing['source_url'],
                        earnings=str(earnings),depreciation_amortization=str(da),
                        capital_spending=str(spending),conditional_owner_cash_flow=str(value),
                        formula='earnings + depreciation_amortization - capital_spending',
                        status='research calculation under proposed scope; not approved or frozen',
                        scope=spec['scope'],limitations=spec['limits'],input_evidence=selected))

expected={'NVDA':'116868000000','AMAT':'5173000000','AMD':'6299000000',
          'AVGO':'31139000000','LRCX':'6740524000','KLAC':'4848804000'}
for row in results:
    assert Decimal(row['conditional_owner_cash_flow'])==Decimal(expected[row['ticker']])
payload=dict(status='public annual inputs and conditional research arithmetic only',
             cutoff='2026-11-30',peer_set_approved=False,valuation_distribution_calculated=False,
             prices_or_market_caps_present=False,rows=results)
(DEST/'source_index.json').write_text(json.dumps(filings,indent=2)+'\n')
shutil.copyfile(BASE/'inline_selected_facts.json',DEST/'inline_selected_facts.json')
(DEST/'cash_flow_inputs.json').write_text(json.dumps(payload,indent=2)+'\n')

lines=['# Annual cash-flow inputs for NVDA and AMAT comparison','',
       'Status: public-source research schedule. The input scope below is proposed. No peer set, valuation multiple or issuer configuration is approved or frozen. No licensed market values appear here.','',
       'Selection cutoff: November 30, 2026. Each selected filing is the latest Form 10-K in the retrieved SEC recent-filings index with a filing date on or before that cutoff. Later cutoff-eligible 10-K/A filings were checked too. AMD has one amendment; the review is below. This is a benchmark snapshot, not a fresh-run filing selection.','',
       'Amounts below are USD millions. Python Decimal calculations use unrounded USD inputs. The conditional formula is after-tax earnings plus depreciation/amortization minus the stated gross investing capital spending. It is the course proxy, not operating cash flow or a maintenance-capex estimate.','',
       '| Company | Annual period ended | Earnings | D&A | Capital spending | Conditional course cash flow | SEC source |',
       '|---|---|---:|---:|---:|---:|---|']
def million(value): return format(Decimal(value)/Decimal(1000000),',f')
for row in results:
    link=f'[{row["accession"]}]({row["source_url"]})'
    lines.append('| '+ ' | '.join([row['ticker'],row['period_end'],million(row['earnings']),
                  million(row['depreciation_amortization']),million(row['capital_spending']),
                  million(row['conditional_owner_cash_flow']),link])+' |')
lines+=['','## Annual amendment review','',
        'AMD filed [10-K/A accession 0000002488-26-000021](https://www.sec.gov/Archives/edgar/data/2488/000000248826000021/amd-20251227.htm) on February 4, 2026 for the year ended December 27, 2025. Its explanatory note corrects transposed MD&A unit-shipment and average-selling-price growth disclosures. It states that other disclosures are unchanged. These cash-flow statement inputs remain sourced to the original 10-K. Saved amendment text: [lines 85–86](AMD/amendment_0000002488-26-000021.txt#L85). No other cutoff-eligible amendment followed the selected annual filings in the six retrieved recent-filing lists.','',
        '## Proposed scope and source checks','']
for row in results:
    lines += [f'### {row["ticker"]}', '',row['scope']+' '+row['limitations'],'',
              f'Annual period: {row["period_start"]} to {row["period_end"]}. Filing accession: `{row["accession"]}`. Amounts use USD.','']
    for key,label in [('earnings','Earnings'),('da','Depreciation/amortization'),('spending','Capital spending')]:
        facts=row['input_evidence'][key]
        refs=', '.join(f'[`{r["concept"]}`]({r["source_file"]}#L{r["saved_text_line"]})' for r in facts)
        lines.append(f'- {label}: {refs}.')
    lines += ['']
lines+=['## Remaining decisions','',
        '1. Approve or change the peer candidates and eligibility rules before viewing a valuation distribution. The proposed groups are AMD/AVGO for NVDA and LRCX/KLAC for AMAT. Business differences remain visible. A missing or nonpositive denominator stays in the table with its reason.','',
        '2. Approve or change the input scope. Proposed: continuing earnings where the filing separates discontinued operations; total nonfinancial D&A with acquired-intangible amortization included; gross investing cash purchases of productive assets including separately purchased intangibles; no offset for asset sales or grants; no extra adjustment to taxes, investment gains, restructuring or stock compensation. Exclude business acquisitions and financing-principal payments from this investing-cash-spending proxy. Show those limits. Do not describe the result as fully normalized recurring earning power.','',
        '3. Confirm the private market-value field basis before final acceptance. The retained 0D column is USD-labeled and matches its undated companion column in all six rows. The separate Currency column is blank. Field-code, share-type and explicit scale parameters are not preserved in the static file. The user confirmed November 30; provider calendar-date output is absent. No replacement export is requested by this schedule.','',
        '4. After these decisions, calculate the comparison under the fixed rules. Devashish still chooses the four low/mid multiples and their rationale. Freeze the complete issuer inputs only after the actual choices.','',
        'The six-company market-cap snapshot does not supply the separate official daily close/volume history required for new complete worksheets. Missing required observations must remain unavailable.','',
        'Validation: six filing-selection checks; six saved-text SHA-256 checks; every selected fact matched a monetary, nondimensional annual inline fact and its specified statement line; same-period input checks; six independent expected-result checks. The original licensed workbook was not read by the public schedule builder.','',
        'Machine-readable inputs and formulas: [cash_flow_inputs.json](cash_flow_inputs.json). Each company folder retains its public text and source metadata. No model call, project-code change, fresh worksheet, publish, commit or push was performed.']
(DEST/'REVIEW.md').write_text('\n'.join(lines)+'\n')
print('Public schedule built: six companies; source/period/unit/arithmetic checks passed.')
print('No licensed market value read; no valuation multiple calculated; no human approval inferred.')
