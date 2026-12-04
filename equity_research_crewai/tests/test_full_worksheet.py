"""Exercise the full worksheet with synthetic filings and bounded model input."""

import json
from datetime import date

import pytest

from equity_research_crewai import full_worksheet as worksheet
from equity_research_crewai.numeric_hook import verify_file
from equity_research_crewai.worksheet_persona_call import build_handoff
from equity_research_crewai import worksheet_persona_call
from equity_research_crewai.one_desk import run_prepared_desk, verify_saved_outputs
from test_one_desk import prepared_run, registry


@pytest.mark.parametrize("spinoff", [False, True])
@pytest.mark.parametrize("fractional", [False, True])
def test_full_worksheet_has_checked_values_without_market_data(tmp_path, monkeypatch, spinoff, fractional):
    accession = "0000000001-26-000001"
    def fact(value):
        return {"current": {"value": value, "period_end": "2026-01-31", "source_url": "https://example.test/filing", "filing_form": "10-K", "accession_number": accession, "xbrl_tag": "test"}}
    (tmp_path / "manifest.json").write_text(json.dumps({"filings": {"10-k": {"form": "10-K", "accession_number": accession}}}))
    net, capex = (100400000, 20600000) if fractional else (100000000, 20000000)
    (tmp_path / "facts.json").write_text(json.dumps({"concepts": {"net_income": fact(net), "property_equipment_additions": fact(capex)}}, indent=2))
    (tmp_path / "10-k.txt").write_text("CONSOLIDATED STATEMENTS OF CASH FLOWS\nDepreciation and amortization | 10\nWeighted average shares\nDiluted | 50\n")
    monkeypatch.setattr(worksheet, "_write_market_summary", lambda *a: {"status": "not available", "source": "LSEG"})
    monkeypatch.setattr(worksheet, "_write_ownership_audit", lambda *a: {"complete": False, "officer_or_director_code_p_purchases": []})
    def persona(run):
        (run / "persona_output.md").write_text("Synthetic qualitative response.\n")
    monkeypatch.setattr(worksheet, "run_persona", persona)
    status = {"applicable": spinoff}
    if spinoff:
        status.update(form10_accession=accession, form10_url="https://www.sec.gov/Archives/" + accession + ".txt")
        (tmp_path / "form-10.txt").write_text(f"ACCESSION NUMBER: {accession}\n<TYPE>10-12B\nSynthetic registration filing.")
    worksheet.build_full_worksheet(tmp_path, "TEST", status, through_date=date(2026, 11, 30))
    numeric = verify_file(tmp_path / "worksheet.json")
    assert numeric.ok, numeric.errors
    claims = json.loads((tmp_path / "worksheet.json").read_text())["numeric_claims"]
    assert len(claims) >= (5 if spinoff else 9)
    text = (tmp_path / "worksheet.md").read_text()
    assert ("100.4 + 10 - 20.6 = 89.8" if fractional else "100 + 10 - 20 = 90") in text
    assert "View: not computed" in text
    assert "Form 4 purchases: not known" in text
    if spinoff:
        assert "recurring standalone costs are not verified" in text
        assert "Distribution ratio: not known." in text
    (tmp_path / "ownership_audit.json").write_text('{"complete": false}')
    handoff = build_handoff(tmp_path)
    assert set(handoff["code_results"]) == {"C1", "C2", "C3"}
    assert "latest_close" not in json.dumps(handoff)
    assert "median_daily_dollar_volume" not in json.dumps(handoff)


def test_spinoff_filing_is_saved_once_and_has_manifest_provenance(tmp_path, monkeypatch):
    accession = "0000000001-30-000001"
    status = {"applicable": True, "form10_accession": accession, "form10_url": f"https://www.sec.gov/Archives/{accession}.txt"}
    (tmp_path / "manifest.json").write_text('{"filings": {}}')
    calls = []
    class Client:
        def get_text(self, url):
            calls.append(url)
            return f"ACCESSION NUMBER: {accession}\n<TYPE>10-12B/A\nSynthetic information statement.\n"
    monkeypatch.setattr(worksheet, "SecClient", lambda *a: Client())
    monkeypatch.setattr(worksheet, "_sec_user_agent_from_env_file", lambda *a: "Synthetic test")
    worksheet._save_spinoff_filing(tmp_path, status)
    worksheet._save_spinoff_filing(tmp_path, status)
    assert calls == [status["form10_url"]]
    assert json.loads((tmp_path / "manifest.json").read_text())["filings"]["form10"]["form"] == "10-12B/A"


def test_mismatched_spinoff_registration_is_refused(tmp_path):
    accession = "0000000001-30-000001"
    (tmp_path / "form-10.txt").write_text("Wrong registration submission")
    with pytest.raises(ValueError, match="does not match"):
        worksheet._save_spinoff_filing(tmp_path, {"applicable": True, "form10_accession": accession, "form10_url": f"https://www.sec.gov/Archives/{accession}.txt"})


def test_non_lseg_market_snapshot_is_not_reused_for_new_worksheet(tmp_path):
    (tmp_path / "market_summary.json").write_text('{"source": "Nasdaq official historical endpoint", "status": "available"}')
    with pytest.raises(ValueError, match="not from LSEG"):
        worksheet._write_market_summary(tmp_path, "TEST", date(2026, 11, 30))


def test_full_pipeline_replays_identically_without_another_persona_call(tmp_path, monkeypatch):
    import socket
    source = prepared_run(tmp_path)
    accession = "0000000001-26-000001"
    def fact(value):
        return {"current": {"value": value, "period_end": "2026-01-31", "source_url": "https://example.test/filing", "filing_form": "10-K", "accession_number": accession, "xbrl_tag": "test"}}
    (source / "facts.json").write_text(json.dumps({"concepts": {"net_income": fact(100000000), "property_equipment_additions": fact(20000000)}}, indent=2))
    (source / "10-k.txt").write_text("CONSOLIDATED STATEMENTS OF CASH FLOWS\nDepreciation and amortization | 10\nWeighted average shares\nDiluted | 50\n")
    def save_market(run, *args):
        result = {"status": "not available", "source": "LSEG"}
        (run / "market_summary.json").write_text(json.dumps(result))
        return result
    def save_ownership(run, *args):
        result = {"complete": True, "officer_or_director_code_p_purchases": []}
        (run / "ownership_audit.json").write_text(json.dumps(result))
        return result
    calls = []
    def model(*args, **kwargs):
        calls.append(args)
        return "# Why the security may be cheap\nCited earning power may support value.\n# Why the security may not be cheap\nThe market comparison is unavailable.\n# What would change my view\nThe next filing must establish durable earning power."
    monkeypatch.setattr(worksheet, "_write_market_summary", save_market)
    monkeypatch.setattr(worksheet, "_write_ownership_audit", save_ownership)
    monkeypatch.setattr(worksheet_persona_call, "run_role", model)
    first = run_prepared_desk(ticker="TEST", source_run=source, output_root=tmp_path / "first", registry_path=registry(tmp_path), rebuild_worksheet=True)
    def refuse(*args, **kwargs):
        raise AssertionError("Replay tried a network, model, or evidence call")
    monkeypatch.setattr(socket.socket, "connect", refuse)
    monkeypatch.setattr(socket, "getaddrinfo", refuse)
    monkeypatch.setattr(worksheet_persona_call, "run_role", refuse)
    monkeypatch.setattr(worksheet, "_write_market_summary", refuse)
    monkeypatch.setattr(worksheet, "_write_ownership_audit", refuse)
    replay = run_prepared_desk(ticker="TEST", source_run=first.run_folder, output_root=tmp_path / "replay", registry_path=tmp_path / "absent", replay=True)
    assert first.report_path.read_bytes() == replay.report_path.read_bytes()
    assert len(calls) == 1
    assert verify_file(replay.run_folder / "worksheet.json").ok
    changed = tmp_path / "changed.md"
    changed.write_text(first.report_path.read_text().replace("100 + 10 - 20 = 90", "100 + 10 - 20 = 91"))
    assert any("report.md line" in e for e in verify_saved_outputs(first.run_folder, report_path=changed).errors)


def test_persona_numeric_response_stops_before_saving_an_output(tmp_path, monkeypatch):
    monkeypatch.setattr(worksheet_persona_call, "build_handoff", lambda run: {"facts": {}, "code_results": {}})
    monkeypatch.setattr(worksheet_persona_call, "run_role", lambda *a, **k: "# Why the security may be cheap\nValue is $123.\n# Why the security may not be cheap\nUnknown.\n# What would change my view\nNew filing.")
    with pytest.raises(RuntimeError, match="repeated or calculated a number"):
        worksheet_persona_call.run_persona(tmp_path)
    assert (tmp_path / "model_input.md").exists()
    assert not (tmp_path / "persona_output.md").exists()
    refused = json.loads((tmp_path / "persona_refusal.json").read_text())
    assert refused["status"] == "refused"
    assert "$123" in refused["unaccepted_output"]


@pytest.mark.parametrize("known", [True, False])
def test_persona_accepts_only_supplied_accession_identifiers(tmp_path, monkeypatch, known):
    supplied = "0000000001-26-000001"
    cited = supplied if known else "0000000001-26-000002"
    monkeypatch.setattr(worksheet_persona_call, "build_handoff", lambda run: {"facts": {"F1": supplied}, "code_results": {}})
    response = (
        "# Why the security may be cheap\nSee accession " + cited.replace("-", "‑") + " in the saved 10‑Q.\n"
        "# Why the security may not be cheap\nThe source remains uncertain.\n"
        "# What would change my view\nA new filing could resolve that uncertainty."
    )
    monkeypatch.setattr(worksheet_persona_call, "run_role", lambda *a, **k: response)
    if known:
        worksheet_persona_call.run_persona(tmp_path)
        assert (tmp_path / "persona_output.md").read_text(encoding="utf-8").strip() == response
    else:
        with pytest.raises(RuntimeError, match="repeated or calculated a number"):
            worksheet_persona_call.run_persona(tmp_path)
        assert not (tmp_path / "persona_output.md").exists()
