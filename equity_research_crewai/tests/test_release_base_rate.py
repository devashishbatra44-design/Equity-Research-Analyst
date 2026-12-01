"""Synthetic release data only; no licensed prices or live connections."""

from datetime import datetime, timedelta, timezone

import pytest

from equity_research_crewai.release_base_rate import ROOT, calculate, private_path


def sample():
    start = datetime(2030, 1, 1, tzinfo=timezone.utc)
    events, closes = [], []
    for index in range(8):
        stamp = start + timedelta(days=index * 8, hours=18)
        accession = f"0000000001-30-{index:06}"
        events.append({"accession": accession, "accepted_at": stamp.isoformat(), "filing_url": "https://www.sec.gov/Archives/" + accession.replace("-", "") + "/release.htm"})
        closes.extend([
            {"close_at": (stamp - timedelta(hours=2)).isoformat(), "prc": "100", "cfacpr": "1", "regular_session": True},
            {"close_at": (stamp + timedelta(hours=22)).isoformat(), "prc": str(101 + index), "cfacpr": "1", "regular_session": True},
        ])
    return {"source": "WRDS/CRSP", "currency": "USD", "ticker": "TEST", "permno": "1", "reference_run_at": (start + timedelta(days=70)).isoformat(), "complete_session_extract": True, "events": events, "regular_closes": closes}


def test_eight_reactions_and_even_sample_median():
    result = calculate(sample())
    assert result["median_absolute_reaction_percent"] == "4.50"
    assert [row["reaction_percent"] for row in result["rows"]] == [f"{i}.00" for i in range(1, 9)]
    assert all(row["hand_check"] == "pending" for row in result["rows"])


@pytest.mark.parametrize("change", ["count", "duplicate", "lookahead", "negative", "split", "naive", "coverage", "source"])
def test_invalid_or_unreviewed_input_is_refused(change):
    data = sample()
    if change == "count": data["events"].pop()
    if change == "duplicate": data["events"][1] = data["events"][0]
    if change == "lookahead": data["events"][0]["accepted_at"] = data["reference_run_at"]
    if change == "negative": data["regular_closes"][0]["prc"] = "-100"
    if change == "split": data["regular_closes"][1]["cfacpr"] = "2"
    if change == "naive": data["events"][0]["accepted_at"] = "2030-01-01T18:00:00"
    if change == "coverage": data["complete_session_extract"] = False
    if change == "source": data["source"] = "public market endpoint"
    with pytest.raises(ValueError):
        calculate(data)


def test_licensed_paths_inside_repository_are_refused():
    with pytest.raises(ValueError, match="outside this repository"):
        private_path(ROOT / "private-results.json")
