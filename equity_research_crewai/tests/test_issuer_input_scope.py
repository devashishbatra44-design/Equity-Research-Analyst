"""Fresh CLI inputs must not silently cross issuer boundaries."""
from pathlib import Path

import pytest

from equity_research_crewai import one_desk


@pytest.mark.parametrize('ticker', ['NVDA', 'AMAT', 'FDXF'])
def test_known_issuer_selects_its_own_approved_files(tmp_path, monkeypatch, ticker):
    monkeypatch.setattr(one_desk, 'REPOSITORY_ROOT', tmp_path)
    folder = tmp_path / ('week04' if ticker=='FDXF' else f'week05/approved_inputs/{ticker}')
    folder.mkdir(parents=True)
    expected = (folder/'HUMAN_INVESTOR_PERSONA.md', folder/'HUMAN_WORKSHEET_CONFIG.md')
    for p in expected:
        p.write_text(ticker+' approved test input')
    assert one_desk.fresh_human_inputs(ticker, None, None)==expected


def test_unknown_fresh_ticker_does_not_fall_back_to_fdxf():
    with pytest.raises(ValueError, match='Do not reuse the FDXF defaults'):
        one_desk.fresh_human_inputs('OTHER', None, None)


def test_explicit_inputs_remain_the_supplied_pair(tmp_path):
    persona=tmp_path/'persona.md';config=tmp_path/'config.md'
    persona.write_text('Synthetic approved persona');config.write_text('Synthetic approved config')
    assert one_desk.fresh_human_inputs('OTHER', persona, config)==(persona,config)
    with pytest.raises(ValueError, match='Supply both'):
        one_desk.fresh_human_inputs('NVDA', persona, None)


def test_missing_approved_file_is_refused_before_a_fresh_call(tmp_path):
    with pytest.raises(ValueError, match='file is missing'):
        one_desk.fresh_human_inputs('OTHER', tmp_path/'missing-persona.md',tmp_path/'missing-config.md')
