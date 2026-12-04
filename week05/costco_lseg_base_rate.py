"""Read a private LSEG export and prepare a separately labelled Costco check.

This does not change the WRDS-only course calculator or certify a human check.
Raw closes and price-containing results stay outside the repository.
"""
from pathlib import Path
from datetime import date, datetime, time, timezone
from decimal import Decimal, getcontext
from fractions import Fraction
from statistics import median
from zoneinfo import ZoneInfo
import argparse
import hashlib
import json
import openpyxl
from openpyxl.utils.datetime import from_excel

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / 'week05/evidence/costco_base_rate_20261203'
getcontext().prec = 45


def load(path):
    return json.loads(path.read_text())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, value):
    path.write_text(json.dumps(value, indent=2) + '\n')


def calculate(input_path, private_dir):
    input_path, private_dir = input_path.resolve(), private_dir.resolve()
    if input_path.is_relative_to(ROOT) or private_dir.is_relative_to(ROOT):
        raise ValueError('Keep the licensed workbook and price-containing outputs outside the repository.')
    before = digest(input_path)
    source = load(EVIDENCE / 'EIGHT_RELEASES.json')
    assert source['all_selected_indices_and_primary_documents_verified']
    assert len(source['events']) == 8
    source_hashes = load(EVIDENCE / 'PUBLIC_SOURCE_MANIFEST.json')
    for path, expected in source_hashes['public_source_files'].items():
        assert digest(ROOT / path) == expected
    assert digest(EVIDENCE / 'EIGHT_RELEASES.json') == source_hashes['events_sha256']

    workbook = openpyxl.load_workbook(input_path, read_only=True, data_only=True)
    sheet = workbook['Sheet 1']
    assert sheet['A4'].value == 'COST.OQ'
    assert sheet['A5'].value == 'Interval: Daily'
    assert sheet['A7'].value == 'Currency Conversion: USD'
    header, columns = None, None
    for row in sheet.iter_rows(min_row=1, max_row=40):
        fields = {c.value.strip(): index for index, c in enumerate(row) if isinstance(c.value, str)}
        if {'Exchange Date', 'Close'} <= fields.keys():
            header, columns = row[0].row, fields
            break
    assert header
    prices, all_rows = {}, {}
    for row in sheet.iter_rows(min_row=header + 1):
        raw = row[columns['Exchange Date']].value
        if raw is None:
            continue
        if isinstance(raw, datetime):
            day = raw.date()
        elif isinstance(raw, date):
            day = raw
        elif isinstance(raw, (int, float)):
            day = from_excel(raw, workbook.epoch).date()
        else:
            day = datetime.fromisoformat(str(raw)).date()
        assert day not in prices, 'Duplicate observation date'
        value = Decimal(str(row[columns['Close']].value))
        assert value.is_finite() and value > 0, 'Invalid close'
        prices[day] = value
        all_rows[day] = row[0].row
    workbook.close()
    assert digest(input_path) == before

    reference = datetime.fromisoformat(source['reference']['accepted_at'])
    eastern = ZoneInfo('America/New_York')
    private_rows, public_rows, exact_abs = [], [], []
    # Only the selected event-window sessions enter the calculation. No later row is used.
    for event in source['events']:
        accepted = datetime.fromisoformat(event['accepted_at'])
        assert accepted < reference
        pre = date.fromisoformat(event['candidate_pre_close_date'])
        post = date.fromisoformat(event['candidate_post_close_date'])
        assert pre in prices and post in prices, 'Missing required event pair'
        assert pre.weekday() == 3 and post.weekday() == 4 and (post - pre).days == 1
        pre_at = datetime.combine(pre, time(16), eastern)
        post_at = datetime.combine(post, time(16), eastern)
        assert pre_at < accepted < post_at < reference
        pre_close, post_close = prices[pre], prices[post]
        reaction = (post_close / pre_close - Decimal(1)) * Decimal(100)
        exact = (Fraction(post_close) / Fraction(pre_close) - 1) * 100
        independent = Decimal(exact.numerator) / Decimal(exact.denominator)
        assert abs(reaction - independent) < Decimal('1e-38')
        exact_abs.append(abs(exact))
        info = {'accession': event['accession'], 'filing_url': event['filing_url'],
                'accepted_at': accepted.isoformat(), 'pre_close_date': pre.isoformat(),
                'post_close_date': post.isoformat(), 'source': 'LSEG Workspace',
                'price_column': 'Close', 'price_units': 'USD/share', 'reaction_units': 'percent',
                'reaction_percent': str(reaction), 'absolute_reaction_percent': str(abs(reaction)),
                'pre_close_cell': f'B{all_rows[pre]}', 'post_close_cell': f'B{all_rows[post]}',
                'worksheet': 'Sheet 1', 'human_hand_check': 'pending'}
        public_rows.append(info)
        private_rows.append({**info, 'pre_close_USD_per_share': str(pre_close),
                             'post_close_USD_per_share': str(post_close)})
    result = median(Decimal(x['absolute_reaction_percent']) for x in public_rows)
    ordered = sorted(exact_abs)
    exact_median = (ordered[3] + ordered[4]) / 2
    independent_median = Decimal(exact_median.numerator) / Decimal(exact_median.denominator)
    assert abs(result - independent_median) < Decimal('1e-38')

    nasdaq_path = Path('/private/tmp/fin67110_costco_wrds_20261203/COST_Nasdaq_historical_20240926_20260529.json')
    crosscheck = {'performed': False}
    if nasdaq_path.exists():
        payload = load(nasdaq_path)
        assert payload['data']['symbol'] == 'COST'
        rows = payload['data']['tradesTable']['rows']
        nasdaq = {datetime.strptime(x['date'], '%m/%d/%Y').date():
                  Decimal(x['close'].replace('$', '').replace(',', '')) for x in rows}
        needed = {date.fromisoformat(row[key]) for row in public_rows for key in ['pre_close_date', 'post_close_date']}
        available = sorted(needed & nasdaq.keys())
        matches = [d for d in available if nasdaq[d] == prices[d]]
        comparisons = []
        ratios = [prices[d] / nasdaq[d] for d in available]
        for event in public_rows:
            pre = date.fromisoformat(event['pre_close_date'])
            post = date.fromisoformat(event['post_close_date'])
            if pre not in nasdaq or post not in nasdaq:
                continue
            other = (nasdaq[post] / nasdaq[pre] - 1) * 100
            own = Decimal(event['reaction_percent'])
            comparisons.append({'release_date': pre.isoformat(),
                'LSEG_reaction_percent': str(own), 'Nasdaq_reaction_percent': str(other),
                'difference_percentage_points': str(own - other),
                'matching_when_rounded_to_4dp': own.quantize(Decimal('.0001')) == other.quantize(Decimal('.0001'))})
        crosscheck = {'performed': True, 'source': 'Saved Nasdaq historical Close/Last response',
                      'source_url': load(EVIDENCE / 'NASDAQ_AVAILABILITY_CHECK_20261203.json')['captures'][0]['source_url'],
                      'raw_response_sha256': digest(nasdaq_path), 'available_required_closes': len(available),
                      'matching_closes': len(matches), 'differing_dates': [d.isoformat() for d in available if d not in matches],
                      'unavailable_dates': [d.isoformat() for d in sorted(needed - nasdaq.keys())],
                      'event_return_comparisons': comparisons,
                      'matching_event_returns_at_4dp': sum(x['matching_when_rounded_to_4dp'] for x in comparisons),
                      'LSEG_to_Nasdaq_price_ratio_min': str(min(ratios)),
                      'LSEG_to_Nasdaq_price_ratio_max': str(max(ratios)),
                      'price_level_basis_reconciliation': 'open; numerical scaling observed, cause not established',
                      'independent_validation_of_all_eight_pairs': False}

    private_dir.mkdir(parents=True, exist_ok=False, mode=0o700)
    private = {'source': 'LSEG Workspace; not WRDS/CRSP', 'input_path': str(input_path),
               'input_sha256': before, 'median_absolute_reaction_percent': str(result),
               'rows': private_rows, 'human_hand_check': 'pending',
               'WRDS_course_requirement_satisfied': False}
    write(private_dir / 'costco_lseg_private_result.json', private)
    selected = public_rows[0]
    handcheck = (f"Costco human hand check: {selected['pre_close_date']} to {selected['post_close_date']}\n\n"
                 f"Open the original workbook: {input_path}\nWorksheet: Sheet 1\n"
                 f"Pre-close: {selected['pre_close_cell']}\nPost-close: {selected['post_close_cell']}\n\n"
                 f"Calculate 100 * ({selected['post_close_cell']} / {selected['pre_close_cell']} - 1).\n"
                 'Report the signed percentage and its absolute value to four decimal places.\n'
                 'Human result: ____________________\nHuman name/date: ____________________\n'
                 'This field is deliberately unfilled. The agent has not performed your human confirmation.\n')
    (private_dir / 'HUMAN_HAND_CHECK.txt').write_text(handcheck)
    for p in private_dir.iterdir():
        p.chmod(0o600)

    public = {'calculated_at_utc': datetime.now(timezone.utc).isoformat(),
              'status': 'LSEG_supplemental_calculation_complete_human_check_and_WRDS_source_acceptance_pending',
              'source': 'LSEG Workspace', 'instrument': 'COST.OQ', 'currency': 'USD',
              'input_path': str(input_path), 'input_sha256': before, 'input_unchanged': digest(input_path) == before,
              'calculation_script': str(Path(__file__).resolve().relative_to(ROOT)),
              'calculation_script_sha256': digest(Path(__file__)),
              'worksheet': 'Sheet 1', 'header_row': header, 'export_observations': len(prices),
              'export_start': min(prices).isoformat(), 'export_end': max(prices).isoformat(),
              'required_pairs': 8, 'complete_required_pairs': len(public_rows),
              'reference_filing_excluded': source['reference']['accession'],
              'reference_filing_accepted_at': reference.isoformat(),
              'formula': '100 * (post regular-session Close / pre regular-session Close - 1)',
              'median_rule': 'Mean of fourth and fifth sorted absolute reactions',
              'rows': public_rows, 'median_absolute_reaction_percent': str(result),
              'median_display_percent_4dp': f'{result:.4f}', 'independent_Fraction_arithmetic_check_passed': True,
              'nasdaq_crosscheck': crosscheck, 'price_basis': 'Close exactly as exported; not a total-return series',
              'adjusted_close_column_present': 'Adjusted Close' in columns,
              'adjustment_treatment_reconciled_to_CRSP': False,
              'attribution_limit': 'Observed close-to-close moves around the release; not a causal estimate of earnings impact or a forecast.',
              'human_event_selection_confirmation': 'pending', 'human_hand_check': 'pending',
              'human_hand_check_row': selected['pre_close_date'], 'private_result_path': str(private_dir / 'costco_lseg_private_result.json'),
              'private_hand_check_path': str(private_dir / 'HUMAN_HAND_CHECK.txt'),
              'WRDS_CRSP_course_requirement_satisfied': False, 'instructor_source_substitution_approval': 'not provided',
              'original_WRDS_calculator_modified': False, 'raw_close_list_in_repository': False,
              'raw_workbook_copied_to_repository': False, 'published': False}
    write(EVIDENCE / 'LSEG_1908_CALCULATION_20261203.json', public)
    lines = ['# Costco eight-release reaction calculation from LSEG', '',
             'Calculated December 3, 2026. This is a separately labelled LSEG-derived calculation. The human hand check and approval of the source substitution remain open. It is not a WRDS/CRSP result.', '',
             f"Median absolute reaction: **{result:.4f}%**, using eight releases strictly before the September 24, 2026 reference release.", '',
             'Formula: 100 × (first regular close after Accepted / last regular close before Accepted − 1). Each selected filing was accepted after the regular close; the pairs are the release-day Thursday and the next Friday.', '',
             '| Release / SEC filing | Pre-close date | Post-close date | Signed price reaction | Absolute reaction |',
             '|---|---|---|---:|---:|']
    for row in public_rows:
        lines.append(f"| [{row['pre_close_date']}]({row['filing_url']}) | {row['pre_close_date']} | {row['post_close_date']} | {Decimal(row['reaction_percent']):+.4f}% | {Decimal(row['absolute_reaction_percent']):.4f}% |")
    lines += ['', 'Source: the user-supplied LSEG Workspace workbook, COST.OQ, Sheet 1, Close column B, USD/share. The exact input hash and cell references are in [the calculation record](LSEG_1908_CALCULATION_20261203.json). The workbook and price-containing result remain outside Git.', '',
              f"The export contains {len(prices)} observations from {min(prices)} through {max(prices)}. Only the sixteen selected closes enter this statistic. Later prices are excluded. Exact-rational arithmetic independently reproduces all eight reactions and the median.", '',
              'The selected basis is the Close field as exported. This file does not contain an Adjusted Close column. It does not establish a total-return basis or reconciliation to CRSP adjustments. The statistic is an observed price change around each filing, not proof that earnings caused the change.', '',
              f"The saved Nasdaq response is a separate cross-check, not a replacement input. {crosscheck.get('matching_closes', 0)} of its {crosscheck.get('available_required_closes', 0)} available price levels match this export exactly. The event returns match to four decimal places in {crosscheck.get('matching_event_returns_at_4dp', 0)} of {len(crosscheck.get('event_return_comparisons', []))} comparable pairs. The price-level ratios are consistent with a common scaling factor across those observations, but its cause is not established. This numerical cancellation does not reconcile the providers' price bases. The oldest required pair remains unavailable from Nasdaq.", '',
              f"Human hand check: open the original workbook and compute `100 * ({selected['post_close_cell']} / {selected['pre_close_cell']} - 1)` on Sheet 1 for {selected['pre_close_date']}–{selected['post_close_date']}. Report the signed percentage and absolute percentage to four decimal places. Human confirmation is still pending.", '',
              'The median is a magnitude statistic. It is not a directional hit rate. The course WRDS/CRSP source requirement remains open unless the instructor approves this substitution. The original strict WRDS calculator, historical reports, and their audit counts remain unchanged. Nothing was published or submitted.', '']
    (EVIDENCE / 'LSEG_DERIVED_BASE_RATE_20261203.md').write_text('\n'.join(lines))
    return public


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--private-output', type=Path, required=True)
    args = parser.parse_args()
    answer = calculate(args.input, args.private_output)
    print(json.dumps({key: answer[key] for key in ['source', 'export_observations', 'export_start', 'export_end',
        'complete_required_pairs', 'median_display_percent_4dp', 'independent_Fraction_arithmetic_check_passed',
        'nasdaq_crosscheck', 'human_hand_check_row', 'human_hand_check', 'private_hand_check_path', 'input_unchanged']}, indent=2))
