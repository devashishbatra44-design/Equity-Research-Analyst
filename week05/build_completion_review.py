"""Build read-only comparison and diagram review schedules from saved packets."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'outputs/FIN67110_Fresh_Desk_2026-12-02'
DEST = ROOT / 'week05/evidence/local_completion_20261202'

def load(path):
    return json.loads(path.read_text())

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def cell(text):
    return str(text).replace('|', '\\|').replace('\n', ' ')

def build_comparison(ticker):
    run = OUT / 'joined_reports' / ticker
    standalone = OUT / 'standalone_worksheets' / ticker
    team = (run / 'verified_report.md').read_text()
    report = (run / 'report.md').read_text()
    marks = load(run / 'verifier_output.json')['code_marks'][:11]
    facts = load(run / 'facts.json')
    filings = load(run / 'manifest.json')['filings']
    worksheet = load(run / 'worksheet_calculations.json')
    alone_ws = load(standalone / 'worksheet_calculations.json')
    claims = load(run / 'worksheet.json')['numeric_claims']
    low_claim = next(x for x in claims if x['id']=='LOW_VALUE')
    rows=[]
    for index, mark in enumerate(marks, 1):
        assert mark['claim'].startswith(str(index)+'.')
        assert mark['mark']=='Correct'
        assert mark['report_said'] in team
        assert mark['report_said'] in report
        source = '10-k' if index<=8 else '8-k'
        annual = facts['reference_fiscal_year']
        period = ('Annual period ending '+str(annual.get('period_end'))) if index<=8 else 'Latest quarter in the saved earnings release; see the cited release columns'
        rows.append({'item':mark['claim'], 'parts_alone':mark['report_said'],
                     'joined_desk':mark['report_said'], 'benchmark':mark['filing_says']+'; '+period+'; accession '+filings[source]['accession_number']+'; '+mark['evidence'],
                     'changed':False, 'automated_mark':mark['mark']})
    def view(w):
        return 'Worksheet price view: '+w['view']+'; conviction: '+w['conviction']
    def deciding(w):
        return 'Low-case value: '+w['low_value_usd_per_share']+' USD/share; low value minus close: '+w['price_against_low_case']+' USD/share'
    rows.append({'item':'12. The view', 'parts_alone':view(alone_ws), 'joined_desk':view(worksheet),
                 'benchmark':'Code judgment under the frozen valuation and liquidity rules; worksheet_calculations.json and HUMAN_WORKSHEET_CONFIG.md. This is separate from the team Buy/Hold/Sell recommendation.',
                 'changed':view(alone_ws)!=view(worksheet)})
    rows.append({'item':'13. The deciding number', 'parts_alone':deciding(alone_ws), 'joined_desk':deciding(worksheet),
                 'benchmark':'LOW_VALUE claim: '+json.dumps(low_claim,ensure_ascii=False)+'; official close source and date: market_summary.json, LSEG, 2026-12-01.',
                 'changed':deciding(alone_ws)!=deciding(worksheet)})
    assert len(rows)==13
    sources={str(p.relative_to(ROOT)):digest(p) for p in [run/'report.md',run/'verified_report.md',run/'role_outputs.json',run/'verifier_output.json',run/'facts.json',run/'worksheet_calculations.json',standalone/'worksheet_calculations.json']}
    record={'ticker':ticker,'scope':'AI-assisted saved-output comparison; not an independent human financial attestation',
            'source_hashes':sources,'rows':rows,'changed_rows':sum(x['changed'] for x in rows),
            'measurement_limit':'The team portion was saved inside the actual joined execution. The separate worksheet was built in a different actual call. This is a saved-output comparison, not a randomized or causal experiment.'}
    (DEST/f'{ticker}_comparison.json').write_text(json.dumps(record,indent=2)+'\n')
    lines=[f'# {ticker} comparison of parts and joined output','',
           'Status: complete AI-assisted comparison of the preferred December 2 local packet. Independent human financial review remains.',
           '', 'Prices use the approved December 1, 2026 cutoff. Amounts and fiscal periods stay as printed in the saved sources. Annual and quarterly figures are separate.',
           '', '| Item | Parts alone | Joined desk | Filing or deterministic benchmark |', '|---|---|---|---|']
    for r in rows:
        benchmark=r['benchmark']
        if r['item'].startswith('13.'):
            benchmark='Approved multiple × audited owner cash flow ÷ annual diluted shares. See LOW_VALUE in the saved worksheet.json, its period, units, filing accessions and printed arithmetic. Compare with the December 1 LSEG close in market_summary.json.'
        lines.append('| '+' | '.join(cell(r[k]) if k!='benchmark' else cell(benchmark) for k in ['item','parts_alone','joined_desk','benchmark'])+' |')
    lines += ['',f"Changed rows: {record['changed_rows']} of 13. No core financial claim was rewritten by the join.",
              '', 'The join adds the saved screen and pick, frozen inputs, checked worksheet, ownership evidence, output guards and one filing-first final report. These controls do not establish a measured improvement in investment accuracy.',
              '',record['measurement_limit'],'',
              f'[Detailed source hashes and row records](evidence/local_completion_20261202/{ticker}_comparison.json).',
              f'[Preferred report](../outputs/FIN67110_Fresh_Desk_2026-12-02/joined_reports/{ticker}/report.md).','']
    (ROOT/f'week05/THREE_COLUMN_MEASUREMENT_{ticker}_20261202.md').write_text('\n'.join(lines))
    return record

def build_diagram():
    # Labels transcribed from the user's saved hand drawing; this is AI visual review.
    explicit = {'10-k.txt','10-q.txt','8-k.txt','exhibit-99-1.txt','filings.json','manifest.json','facts.json','calculations.json','peers.json','node_order.json','node_records.json','role_outputs.json','manager_review.json','verifier_input.json','verifier_output.json','verified_report.md','registry.json','pick.json','HUMAN_INVESTOR_PERSONA.md','HUMAN_WORKSHEET_CONFIG.md','frozen_numeric_config.json','ownership_audit.json','market_summary.json','worksheet_calculations.json','model_input.md','persona_output.md','worksheet.json','worksheet.md','hook_result.json','report.md','one_desk_manifest.json','form-10.txt'}
    # Jeenay's December 4 visual review distinguishes aliases from exact names.
    explicit -= {'HUMAN_INVESTOR_PERSONA.md','filings.json','calculations.json','node_records.json'}
    groups={
      'SEC and team': {'10-k.txt','10-q.txt','8-k.txt','exhibit-99-1.txt','filings.json','manifest.json','facts.json','calculations.json','peers.json','node_order.json','node_records.json','role_outputs.json','manager_review.json','verifier_input.json','verifier_output.json','verified_report.md'},
      'Seeker and pick': {'registry.json','screen.json','screen.md','pick.json'},
      'Human inputs and freezer': {'HUMAN_INVESTOR_PERSONA.md','HUMAN_WORKSHEET_CONFIG.md','frozen_numeric_config.json'},
      'Worksheet': {'ownership_audit.json','market_summary.json','worksheet_calculations.json','model_input.md','persona_output.md','worksheet.json','worksheet.md','form-10.txt'},
      'Hook and final report': {'hook_result.json','report.md','one_desk_manifest.json'},
    }
    mapping=[]
    for ticker in ['NVDA','AMAT','FDXF']:
        inventory=load(OUT/'validation'/ticker/'inventory.json')
        for item in inventory['inventory']:
            name=item['file'];matches=[node for node, names in groups.items() if name in names];assert len(matches)==1,name
            mapping.append({'ticker':ticker,**item,'diagram_node':matches[0],'filename_explicit_in_saved_drawing':name in explicit})
    image=ROOT/'week05/evidence/checkpoint3_hand_drawn_desk_diagram_2026-11-30.jpeg'
    record={'scope':'AI-assisted one-to-one file mapping against the saved drawing; human visual sign-off is not certified',
            'drawing':str(image.relative_to(ROOT)),'drawing_sha256':digest(image),'file_rows':mapping,
            'needed_human_drawing_labels':['screen.json','screen.md'],
            'obsolete_draft_label':'team_report.md is drawn as a draft, but is removed from successful final folders. verified_report.md is canonical.',
            'human_signoff_complete':False}
    completion_path=DEST/'DIAGRAM_AI_UPDATE_COMPLETION_20261204.json'
    if not completion_path.exists():
        completion_path=DEST/'DIAGRAM_AI_UPDATE_COMPLETION_20261203.json'
    completion=load(completion_path) if completion_path.exists() else None
    if completion:
        assert completion['step4_complete'] and completion['user_authorized_AI_edits']
        assert completion['original_drawing_sha256']==digest(image)
        assert digest(ROOT/completion['preferred_current_diagram'])==completion['preferred_current_diagram_sha256']
        record.update(scope='Original human draft with later user-authorized AI file connections; current 100-entry comparison',
                      original_drawing=record['drawing'],original_drawing_sha256=record['drawing_sha256'],
                      current_diagram=completion['preferred_current_diagram'],
                      current_diagram_sha256=completion['preferred_current_diagram_sha256'],
                      current_diagram_preview=completion['PNG_preview'],needed_human_drawing_labels=[],
                      human_hand_edit_required=False,diagram_correction_complete=True,human_signoff_complete=None,
                      human_signoff_scope='Human original draft confirmed and AI improvements authorized; no post-edit human visual signoff claimed.',
                      completion_record=str(completion_path.relative_to(ROOT)))
    current_additions=set(completion.get('verified_canonical_filename_labels',['screen.json','screen.md'])) if completion else set()
    for row in mapping:
        row['filename_explicit_in_current_diagram']=row['filename_explicit_in_saved_drawing'] or row['file'] in current_additions
    (DEST/'diagram_file_mapping.json').write_text(json.dumps(record,indent=2)+'\n')
    lines=['# Saved drawing and actual file comparison','','Status: AI-assisted file-by-file comparison complete. Devashish must confirm the drawing and make any hand correction.','',
           'Every kept file maps to a drawn functional node. The drawing does not explicitly name screen.json or screen.md. Add these two labels by the screen node. The team_report.md draft label does not denote a kept successful-run file. verified_report.md is canonical.','',
           '| File | Node | Filename shown | Kept in |','|---|---|---|---|']
    if completion:
        lines[2]='Status: complete for the user-authorized AI improvement scope. Devashish supplied the human first draft and reported the professor allowed AI improvements after it. All 100 file entries are mapped; the two screen-file connections are added.'
        lines[4]='The current side panel shows screen.json from Step 2 to Step 6, and screen.md from Step 2 branching to Steps 6 and 7. The canonical filename key supplies HUMAN_INVESTOR_PERSONA.md and corrects filings.json, calculations.json and node_records.json. It also prints HUMAN_WORKSHEET_CONFIG.md with exact case. verified_report.md remains canonical; team_report.md is an obsolete draft label, not a retained successful-run output.'
    names=sorted(set(x['file'] for x in mapping))
    for name in names:
        rows=[x for x in mapping if x['file']==name]
        lines.append('| '+name+' | '+rows[0]['diagram_node']+' | '+('Yes' if rows[0]['filename_explicit_in_current_diagram'] else 'Add label')+' | '+', '.join(x['ticker'] for x in rows)+' |')
    lines += ['','The drawing itself is unchanged. The [machine-readable mapping](evidence/local_completion_20261202/diagram_file_mapping.json) retains each file’s writer, reader and source drawing hash.','']
    if completion:
        lines += [f"[Current full-resolution PDF]({completion['preferred_current_diagram'].removeprefix('week05/')}). [Current preview]({completion['PNG_preview'].removeprefix('week05/')}). [Exact authorization and completion]({str(completion_path.relative_to(ROOT)).removeprefix('week05/')}). The PDF embeds the original JPEG byte-identically; the connections and canonical filename key are separate vector annotations. No separate written instructor confirmation or post-edit human inspection is claimed.",'']
    (ROOT/'week05/DIAGRAM_FILE_COMPARISON_20261202.md').write_text('\n'.join(lines))
    return record

def main():
    DEST.mkdir(parents=True,exist_ok=True)
    records=[build_comparison(t) for t in ['NVDA','AMAT']]
    diagram=build_diagram()
    print(json.dumps({'comparison_rows':{r['ticker']:len(r['rows']) for r in records},'changed_rows':{r['ticker']:r['changed_rows'] for r in records},'diagram_file_rows':len(diagram['file_rows'])}))

if __name__=='__main__':
    main()
