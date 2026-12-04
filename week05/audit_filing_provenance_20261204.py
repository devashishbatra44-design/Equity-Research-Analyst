"""Bounded, read-only Week 5 packet provenance audit; no model or network calls."""
from __future__ import annotations

import argparse
from datetime import date, datetime, timezone
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlparse

ACCESSION = re.compile(r"\d{10}-\d{2}-\d{6}")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path: Path):
    return json.loads(path.read_text())


def accession_comparison(line: str, expected: set[str]) -> dict:
    observed = ACCESSION.findall(line)
    return {"missing": sorted(expected - set(observed)),
            "extra": sorted(set(observed) - expected),
            "duplicate_accessions": len(observed) != len(set(observed))}


def sec_url_matches(url: str, cik: str, accession: str) -> bool:
    parsed = urlparse(url)
    prefix = f"/Archives/edgar/data/{int(cik)}/{accession.replace('-', '')}/"
    return parsed.scheme == 'https' and parsed.hostname == 'www.sec.gov' and parsed.path.startswith(prefix)


def audit(root: Path, course_page: Path) -> dict:
    packets = root / 'week05/review_packets/20261203'
    index = load(packets / 'PACKET_INDEX.json')
    partner_file = root / 'week05/PARTNER_TEST_INPUT.md'
    partner = partner_file.read_text()
    assert all(s in partner for s in ['Group 7', 'NVIDIA Corporation (`NVDA`)', 'Applied Materials, Inc. (`AMAT`)'])
    # The frozen partner-selection record supplies this date; it is not today's eligibility window.
    selected_on = date(2026, 11, 29)
    course = course_page.read_text()
    assert re.search(r'\bNVIDIA\b', course, re.I)
    factors = root / 'week04/HUMAN_FACTORS.md'
    assert factors.exists()
    before = {str(p.relative_to(packets)): digest(p) for p in packets.rglob('*') if p.is_file()}
    results = {}
    for ticker in ['NVDA', 'AMAT', 'FDXF']:
        folder = packets / 'joined_reports' / ticker
        hashes = {str(p.relative_to(folder)): digest(p) for p in folder.rglob('*') if p.is_file()}
        assert hashes == index['original_run_file_sha256'][ticker], ticker + ': packet hash mismatch'
        manifest = load(folder / 'manifest.json')
        filings = load(folder / 'filings.json')
        ownership = load(folder / 'ownership_audit.json')
        screen = load(folder / 'screen.json')
        pick = load(folder / 'pick.json')
        registry = load(folder / 'registry.json')
        report = (folder / 'report.md').read_text()
        first = report.splitlines()[0]
        assert first.startswith('Filings read:')
        cik = manifest['company']['cik_10_digit']
        assert manifest['company']['ticker'] == ticker == pick['ticker']
        assert ownership['cik'] == cik
        assert pick['selection'] == 'prepared command input' and pick['model_selected_ticker'] is False
        assert registry['run_date'] == registry['index_date'] == '2026-11-19'
        entries = [x for key in ['included_distributions', 'registered_or_future_watch', 'known_past_window_controls']
                   for x in registry[key] if x.get('child_ticker') == ticker]
        assert screen['applicable'] == (ticker == 'FDXF')
        if ticker == 'FDXF':
            assert len(entries) == 1
            entry = entries[0]
            assert entry['child_cik'] == cik
            for key in ['parent', 'ratio', 'record_date', 'distribution_date', 'form10_accession', 'form10_url', 'section']:
                assert screen[key] == entry[key], ticker + ': registry/screen mismatch ' + key
            assert date.fromisoformat(registry['distribution_start_date']) <= date.fromisoformat(entry['distribution_date']) <= date.fromisoformat(registry['distribution_end_date'])
        else:
            assert not entries
            assert pick['spinoff_registry_status'] == 'not applicable'
            assert all(screen[k] == 'not applicable' for k in ['parent', 'ratio', 'record_date', 'distribution_date', 'form10_accession'])
            assert 'not applicable' in (folder / 'screen.md').read_text().lower()
        expected = {x['accession_number'] for x in manifest['filings'].values()}
        expected.update(x['accession'] for x in ownership['reviewed_filings'])
        comparison = accession_comparison(first, expected)
        assert not comparison['missing'] and not comparison['extra'] and not comparison['duplicate_accessions'], ticker + ': first-line accession mismatch'
        assert ownership['complete'] and not ownership['errors']
        assert ownership['form4_filings_found'] == len(ownership['reviewed_filings'])
        assert len({x['accession'] for x in ownership['reviewed_filings']}) == len(ownership['reviewed_filings'])
        for entry in ownership['reviewed_filings']:
            assert sec_url_matches(entry['url'], cik, entry['accession']), ticker + ': ownership URL identity mismatch'
        primary = []
        for kind in ['10-k', '10-q', '8-k']:
            row = manifest['filings'][kind]
            metadata = filings[kind]
            assert row['accession_number'] == metadata['accessionNumber']
            assert row['form'] == metadata['form']
            assert row['filing_date'] == metadata['filingDate']
            assert row['reporting_period'] == metadata['reportDate']
            assert row['index_url'] == metadata['index_url']
            assert metadata['acceptance_timestamp_matches_index'] is True
            assert sec_url_matches(row['index_url'], cik, row['accession_number'])
            document = manifest['documents'][kind]
            assert document['accession_number'] == row['accession_number']
            assert document['local_filename'] == kind + '.txt'
            assert document['retrieval_status'] == 'success'
            assert sec_url_matches(document['source_url'], cik, row['accession_number'])
            text = (folder / document['local_filename']).read_text()
            assert cik in text[:3500], ticker + ': saved document CIK not found in opening text'
            primary.append({'form': row['form'], 'accession': row['accession_number'],
                'filing_date': row['filing_date'], 'reporting_period': row['reporting_period'],
                'source_url': document['source_url'], 'saved_file': document['local_filename'],
                'saved_file_sha256': digest(folder / document['local_filename'])})
        exhibit = manifest['documents']['exhibit-99-1']
        assert exhibit['accession_number'] == manifest['filings']['8-k']['accession_number']
        assert exhibit['local_filename'] == 'exhibit-99-1.txt'
        assert sec_url_matches(exhibit['source_url'], cik, exhibit['accession_number'])
        assert (folder / exhibit['local_filename']).is_file()
        partner_check = None
        if ticker != 'FDXF':
            accepted = datetime.fromisoformat(filings['8-k']['acceptanceDateTime'].replace('Z', '+00:00'))
            age = (selected_on - accepted.date()).days
            assert 0 <= age <= 30 and '2.02' in filings['8-k']['items']
            assert manifest['filings']['8-k']['accession_number'] in partner
            partner_check = {'selection_record_date': str(selected_on), 'release_accepted_at_recorded': filings['8-k']['acceptanceDateTime'],
                'calendar_days_before_selection_record': age, 'within_prior_30_days': True,
                'recorded_partner_choice_matches': True}
        registration = None
        if ticker == 'FDXF':
            form10 = manifest['filings']['form10']
            sgml = (folder / 'form-10.txt').read_text()
            assert form10['accession_number'] == screen['form10_accession']
            assert form10['source_url'] == screen['form10_url']
            assert re.search(r'ACCESSION NUMBER:\s*' + re.escape(form10['accession_number']), sgml[:3000])
            assert re.search(r'CONFORMED SUBMISSION TYPE:\s*10-12B/A', sgml[:3000])
            assert re.search(r'CENTRAL INDEX KEY:\s*' + cik, sgml[:3000])
            assert f'/Archives/edgar/data/{int(cik)}/' in form10['source_url']
            k = (folder / '10-k.txt').read_text().splitlines()
            q = (folder / '10-q.txt').read_text().splitlines()
            assert 'one share' in k[2618].lower() and 'every two shares' in k[2618].lower()
            assert 'June 1, 2026' in q[749] and 'FedEx' in q[749]
            assert 'May 15, 2026' in q[751]
            assert 'not computed because recurring standalone costs are not verified' in report
            registration = {'form': form10['form'], 'accession': form10['accession_number'],
                'source_url': form10['source_url'], 'saved_file': 'form-10.txt',
                'SGML_accession_form_and_CIK_match': True, 'registry_screen_matches': True,
                'supporting_saved_filing_lines': ['10-k.txt:2619', '10-q.txt:750', '10-q.txt:752'],
                'price_and_recurring_cost_limits_preserved': True}
        # Negative controls operate only on strings; no source packet is edited.
        missing = accession_comparison(first.replace(next(iter(expected)), '', 1), expected)
        assert missing['missing']
        assert not sec_url_matches('https://www.sec.gov/Archives/edgar/data/1/' + next(iter(expected)).replace('-', '') + '/wrong.xml', cik, next(iter(expected)))
        results[ticker] = {'status': 'pass_for_bounded_saved_record_provenance_scope',
            'files': len(hashes), 'all_original_hashes_match': True, 'issuer_CIK': cik,
            'pick_selection': pick['selection'], 'spinoff_applicable_in_frozen_registry': screen['applicable'],
            'frozen_registry_date': registry['index_date'], 'registry_sha256': digest(folder / 'registry.json'),
            'first_line_accessions': sorted(expected), 'first_line_accession_count': len(expected),
            'first_line_comparison': comparison, 'reviewed_ownership_metadata_records': len(ownership['reviewed_filings']),
            'ownership_URL_identities_match': True, 'primary_filing_checks': primary,
            'exhibit_source': {'accession': exhibit['accession_number'], 'source_url': exhibit['source_url'],
                'saved_file': exhibit['local_filename'], 'saved_file_sha256': digest(folder / exhibit['local_filename'])},
            'partner_selection_check': partner_check, 'registration_check': registration,
            'negative_controls': {'missing_first_line_accession_detected': True, 'wrong_CIK_URL_rejected': True}}
    assert before == {str(p.relative_to(packets)): digest(p) for p in packets.rglob('*') if p.is_file()}
    return {'checked_at_utc': datetime.now(timezone.utc).isoformat(),
        'reviewer': 'OpenAI Codex working for Devashish Batra', 'assistance': 'AI-assisted code and saved-source inspection',
        'status': 'complete_pass_for_defined_saved_evidence_provenance_review',
        'source_snapshot': '721a6d824a1450f2cd67d13e5f60ec770d277891',
        'original_evidence_commit': '95e7f9a453c04736879d779b7bcf6be620535fc9',
        'partner_record': str(partner_file.relative_to(root)), 'partner_record_sha256': digest(partner_file),
        'course_buildout_source': {'url': 'https://cinderzhang.github.io/FIN67110-Fall2026/week-04/index.html',
            'retrieved_local_date': '2026-12-04', 'snapshot_sha256': digest(course_page), 'NVIDIA_name_found': True},
        'frozen_human_factors_sha256': digest(factors), 'human_factors_or_ranking_changed': False,
        'packet_files_before_after_unchanged': len(before), 'original_run_file_hashes_verified': sum(x['files'] for x in results.values()),
        'results': results, 'new_model_calls': 0, 'new_SEC_fetches': 0,
        'limits': ['Not an independent teammate or human attestation; user authorized coordinator takeover because of Jason laptop problems',
            'Partner communication is the saved user-supplied Group 7 record, not independently witnessed in this session',
            'Form 4 checks compare all saved parsed metadata and URLs with report accessions; the underlying XML files are not in these packets and were not all re-fetched',
            'CIK, accession, form, period and URL checks establish saved-record consistency, not fresh independent verification of all SEC-hosted documents',
            'Non-spinoff applicability means absent from this frozen November 19 registry; no new comprehensive spin census or ranking was built',
            'FDXF recurring annual costs remain unknown and price-dependent results remain unavailable; this audit does not estimate missing values',
            'No new full test suite, live desk run, investment recommendation or financial-accuracy certification is claimed']}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, required=True)
    parser.add_argument('--course-page', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = audit(args.repo.resolve(), args.course_page.resolve())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'status': result['status'], 'original_run_files_verified': result['original_run_file_hashes_verified'],
        'first_line_accessions_checked': sum(x['first_line_accession_count'] for x in result['results'].values()),
        'all_packet_files_unchanged': result['packet_files_before_after_unchanged'],
        'results': {k: v['status'] for k, v in result['results'].items()}}, indent=2))


if __name__ == '__main__':
    main()
