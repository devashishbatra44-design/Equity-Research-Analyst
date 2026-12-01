from equity_research_crewai.audit_desk_run import audit, file_contract


def test_file_contract_maps_every_required_file():
    contract = file_contract()
    assert len(contract) == 33
    assert contract["worksheet.json"]["reader"] == "Numeric hook"


def test_empty_folder_is_not_accepted_or_modified(tmp_path):
    result = audit(tmp_path)
    assert not result["ready_for_independent_review"]
    assert "persona_output.md" in result["missing_required"]
    assert list(tmp_path.iterdir()) == []


def test_duplicate_outputs_are_reported_without_deleting_them(tmp_path):
    (tmp_path / "facts.csv").write_text("Synthetic duplicate")
    result = audit(tmp_path)
    assert result["duplicate_outputs"] == ["facts.csv"]
    assert (tmp_path / "facts.csv").read_text() == "Synthetic duplicate"
