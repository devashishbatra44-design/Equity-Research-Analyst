from pathlib import Path
from decimal import Decimal,ROUND_HALF_UP
from fractions import Fraction
import hashlib
import json
import subprocess
import sys
import tempfile
import zipfile
import xml.etree.ElementTree as ET

root=Path('/Users/devashish/Desktop/The Boss DB')
public=root/'week05/evidence/peer_annual_20261130'
private=Path('/private/tmp/peer_reconciliation_20261201/private_comparison')
d=json.loads((private/'comparison.json').read_text())
p=json.loads((private/'multiple_proposal.json').read_text())
out=Path(tempfile.mkdtemp(prefix='approved_peer_rebuild_',dir='/private/tmp'))
r=subprocess.run([str(root/'.venv/bin/python'),str(public/'rebuild_schedule.py'),
                  '--source-root',str(public),'--output-root',str(out)],capture_output=True,text=True)
if r.returncode or (public/'cash_flow_inputs.json').read_bytes()!=(out/'cash_flow_inputs.json').read_bytes():
    raise ValueError('The audited annual schedule did not rebuild identically.')
book=Path(d['source_workbook'])
if hashlib.sha256(book.read_bytes()).hexdigest()!=d['source_workbook_sha256']:
    raise ValueError('The original licensed export changed.')
with zipfile.ZipFile(book) as z:
    tree=ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
cells={n.attrib['r']:n.find('s:v',ns).text for n in tree.findall('.//s:c',ns) if n.find('s:v',ns) is not None}
for row in d['rows']:
    numerator=Decimal(cells[row['market_value_cell']])
    denominator=Decimal(row['annual_owner_cash_flow_usd'])
    check=(numerator/denominator).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)
    if str(check)+'x'!=row['multiple_2dp']:
        raise ValueError('Direct XLSX XML ratio differs from the reader result.')
rows={r['ticker']:r for r in d['rows']}
for proposed in p['rows']:
    peers=d['group_descriptions'][proposed['subject']]['peers']
    smaller=min((Fraction(Decimal(cells[rows[t]['market_value_cell']]))/Fraction(Decimal(rows[t]['annual_owner_cash_flow_usd'])),t) for t in peers)
    exact,ticker=smaller
    low_cents=(exact*Fraction(3,4)*100).__floor__()
    mid_cents=(exact*100).__floor__()
    if abs(Decimal(low_cents)/100-Decimal(proposed['low_multiple']))>Decimal('.000001') or abs(Decimal(mid_cents)/100-Decimal(proposed['mid_multiple']))>Decimal('.000001') or ticker!=proposed['anchor_peer']:
        raise ValueError('Exact-fraction proposal anchor or rounding differs.')
if d['raw_market_values_included'] or p['valuation_multiples_approved']:
    raise ValueError('A private-value or approval boundary is wrong.')
checks=dict(annual_rebuild_byte_identical=True,original_export_hash_unchanged=True,
    direct_xlsx_xml_ratio_checks=6,exact_fraction_proposal_checks=2,
    raw_market_values_in_result=False,valuation_assumptions_approved=False,
    scope='Peer calculation and proposal only, not fresh CrewAI desk acceptance',all_passed=True)
(private/'validation.json').write_text(json.dumps(checks,indent=2)+'\n')
print(json.dumps(checks,indent=2))
