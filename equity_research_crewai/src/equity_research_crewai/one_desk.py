"""Join the saved screen, agent team, worksheet, hook, and final report.

The coordinator contains the order.  A model cannot reorder the parts.  Prepared
runs reuse local filings.  A fresh run delegates only the filing and agent-team
work to the existing fixed CrewAI Flow, then returns to this coordinator.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

from equity_research_crewai.full_worksheet import build_full_worksheet, copy_human_inputs
from equity_research_crewai.investor_worksheet import spin_sections_for_ticker
from equity_research_crewai.joined_output_hook import OutputVerification, compare_text
from equity_research_crewai.numeric_hook import verify_file


REPOSITORY_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_REGISTRY = REPOSITORY_ROOT / "week04" / "runs" / "seeker_20261119_full" / "registry.json"
DEFAULT_RUNS_ROOT = REPOSITORY_ROOT / "week05" / "runs"
PART_ORDER = ("screen", "pick", "team", "worksheet", "hook", "report-with-view")
ACCESSION = re.compile(r"\b\d{10}-\d{2}-\d{6}\b")
TICKER = re.compile(r"[A-Z][A-Z0-9.-]{0,14}")


def latest_seeker_report() -> Path:
    reports = list((REPOSITORY_ROOT / "week04" / "runs").glob("seeker_*/report.md"))
    if not reports:
        raise ValueError("No saved seeker report exists; run the seeker or supply a ticker.")
    def saved_time(path: Path) -> tuple[float, str]:
        lines = path.read_text(encoding="utf-8").splitlines()
        first = lines[0] if lines else ""
        match = re.search(r"Run time:\s*([^|]+)", first)
        if match is None:
            match = re.search(r"Run date:\s*([^|]+)", first)
        try:
            stamp = datetime.fromisoformat(match.group(1).strip()) if match else None
            if stamp is not None and stamp.tzinfo is None:
                stamp = stamp.replace(tzinfo=timezone.utc)
        except ValueError:
            stamp = None
        return (stamp.timestamp() if stamp else 0, str(path))
    return max(reports, key=saved_time)


def fresh_human_inputs(ticker: str, persona: Path | None, config: Path | None) -> tuple[Path, Path]:
    """Resolve an approved issuer scope before any fresh filing or model call."""
    if (persona is None) != (config is None):
        raise ValueError("Supply both --persona-file and --worksheet-config; do not mix issuer inputs with a default.")
    if persona is None:
        if ticker in {"NVDA", "AMAT"}:
            folder = REPOSITORY_ROOT / "week05/approved_inputs" / ticker
        elif ticker == "FDXF":
            folder = REPOSITORY_ROOT / "week04"
        else:
            raise ValueError("This fresh issuer needs suitable human-approved --persona-file and --worksheet-config files. Do not reuse the FDXF defaults.")
        persona = folder / "HUMAN_INVESTOR_PERSONA.md"
        config = folder / "HUMAN_WORKSHEET_CONFIG.md"
    assert config is not None
    for path in (persona, config):
        if not path.is_file():
            raise ValueError(f"Approved human input file is missing: {path}")
    return persona, config


def select_screen(report: Path, registry_path: Path, fallback: str = "") -> tuple[str, dict[str, Any]]:
    """Select the first ranked name as saved; never rescore or ask a model."""
    text = report.read_text(encoding="utf-8")
    if not text.rstrip().endswith("screens, not recommendations"):
        raise ValueError("Saved seeker report is incomplete: missing its screen-only closing line.")
    match = re.search(r"^## Ranked\s*\n(.*?)(?=^## |\Z)", text, flags=re.M | re.S)
    if match is None:
        raise ValueError("Saved seeker report has no Ranked section.")
    rows = [line[2:].split(" | ", 1)[0].strip() for line in match.group(1).splitlines()
            if line.startswith("- ") and "unranked:" not in line.casefold()
            and line.strip().casefold() not in {"- none", "- none."}]
    metadata = {
        "selection": "top ranked name from saved seeker report",
        "seeker_report": _source_reference(report),
        "seeker_report_sha256": hashlib.sha256(report.read_bytes()).hexdigest(),
        "screen_empty": not rows,
    }
    if not rows:
        ticker = fallback.strip().upper()
        if not TICKER.fullmatch(ticker):
            raise ValueError("Seeker screen is empty: spinoff selection is not applicable. Supply a ticker or --fallback-ticker to run the remaining desk.")
        metadata["selection"] = "explicit fallback ticker after empty seeker screen"
        return ticker, metadata
    name = rows[0]
    entries = _load_json(registry_path).get("included_distributions", [])
    matches = [row for row in entries if isinstance(row, dict) and row.get("child") == name]
    if len(matches) != 1:
        raise ValueError("Top ranked company does not have one matching registry row; repair the saved seeker inputs.")
    ticker = str(matches[0].get("child_ticker") or "").strip().upper()
    if not TICKER.fullmatch(ticker):
        raise ValueError("Top ranked company has no valid saved ticker; do not substitute a different name.")
    metadata["selected_company"] = name
    return ticker, metadata


@dataclass(frozen=True)
class DeskResult:
    run_folder: Path
    report_path: Path
    part_order: tuple[str, ...]
    timings_seconds: dict[str, float]


def _load_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Expected a JSON object in {path}.")
    return value


def _ticker_from_run(run: Path) -> str:
    for name in ("worksheet_profile.json", "manifest.json", "agent_team_manifest.json"):
        path = run / name
        if not path.exists():
            continue
        payload = _load_json(path)
        ticker = (
            payload.get("ticker")
            or payload.get("main_ticker")
            or payload.get("company", {}).get("ticker")
        )
        if ticker:
            return str(ticker).upper()
    raise ValueError(f"Could not determine a ticker from {run}.")


def _copy_run(source: Path, destination: Path) -> None:
    if not source.is_dir():
        raise FileNotFoundError(f"Prepared run does not exist: {source}")

    def compact_filing_copy(folder: str, names: list[str]) -> set[str]:
        path = Path(folder)
        if path.name != "filings":
            return set()
        return {
            name
            for name in names
            if name.endswith(".htm") or (name.endswith(".txt") and not name.endswith(".normalized.txt"))
        }

    shutil.copytree(source, destination, dirs_exist_ok=True, ignore=compact_filing_copy)


def _copy_worksheet_run(source: Path, destination: Path) -> None:
    protected_team_files = {
        "calculations.json",
        "facts.csv",
        "facts.json",
        "filings.json",
        "manager_review.json",
        "manifest.json",
        "node_order.json",
        "node_records.json",
        "peers.csv",
        "peers.json",
        "report.md",
        "role_outputs.json",
        "verified_report.md",
        "verifier_input.json",
        "verifier_output.json",
    }

    def worksheet_copy_filter(folder: str, names: list[str]) -> set[str]:
        path = Path(folder)
        ignored: set[str] = set()
        if path.resolve() == source.resolve():
            ignored.update(name for name in names if name in protected_team_files)
        if path.name == "filings":
            ignored.update(
                name
                for name in names
                if name.endswith(".htm") or (name.endswith(".txt") and not name.endswith(".normalized.txt"))
            )
        return ignored

    shutil.copytree(source, destination, dirs_exist_ok=True, ignore=worksheet_copy_filter)


def _report_candidate(run: Path) -> Path:
    for name in (
        "verified_report.md",
        "report.md",
    ):
        path = run / name
        if path.exists():
            return path
    raise FileNotFoundError(f"No team report exists in {run}.")


def _raw_report_candidate(run: Path) -> Path | None:
    for name in ("team_report_source.md", "agent_team_report.md", "report.md"):
        path = run / name
        if path.exists():
            return path
    return None


def _refresh_code_built_claims(run: Path, ticker: str) -> str | None:
    raw_path = _raw_report_candidate(run)
    required = ("facts.json", "calculations.json", "manifest.json", "10-k.txt", "exhibit-99-1.txt")
    if raw_path is None or any(not (run / name).exists() for name in required):
        return None

    peers_path = run / "peers.json"
    if not peers_path.exists():
        peers_path.write_text(
            json.dumps(
                {
                    "definition": "No peer tickers were supplied for this prepared run.",
                    "peers": [],
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )

    from equity_research_crewai import main as team
    from equity_research_crewai.verifier import verify_saved_run

    team._save_quarter_revenue_growth_calculation(run)
    report = raw_path.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"^#\s+Valuation Insights\s*$", report, flags=re.I | re.M)
    if not match:
        return None
    next_heading = re.search(r"^#\s+", report[match.end() :], flags=re.M)
    end = match.end() + next_heading.start() if next_heading else len(report)
    section = report[match.start() : end].strip()
    context = team._context(run, team.TeamState(ticker=ticker))
    rebuilt_section = team._attach_quantitative_source_notes(section, context)
    rebuilt = report[: match.start()] + rebuilt_section + "\n\n" + report[end:].lstrip()
    (run / "team_report_source.md").write_text(rebuilt, encoding="utf-8")
    (run / "report.md").write_text(rebuilt, encoding="utf-8")
    verified_path, _, _, _ = verify_saved_run(run, output_name="team_report.md")
    return verified_path.read_text(encoding="utf-8", errors="replace")


def _filing_inventory(run: Path, team_report: str) -> list[tuple[str, str]]:
    found: dict[str, str] = {}

    for name in ("manifest.json", "agent_team_manifest.json"):
        path = run / name
        if not path.exists():
            continue
        filings = _load_json(path).get("filings", {})
        if not isinstance(filings, dict):
            continue
        for key, value in filings.items():
            if not isinstance(value, dict):
                continue
            accession = str(value.get("accession_number") or value.get("accession") or "")
            if ACCESSION.fullmatch(accession):
                found.setdefault(accession, str(value.get("form") or key).upper())

    source_manifest = run / "source_manifest.md"
    if source_manifest.exists():
        for line in source_manifest.read_text(encoding="utf-8", errors="replace").splitlines():
            match = ACCESSION.search(line)
            if not match:
                continue
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            form = cells[1] if len(cells) > 2 else "filing"
            found.setdefault(match.group(0), form)

    for accession in ACCESSION.findall(team_report.splitlines()[0] if team_report else ""):
        prefix = team_report.split(accession, 1)[0].rsplit(";", 1)[-1]
        form_match = re.search(r"(10-K|10-Q|8-K|10-12B(?:/A)?|Form 4)", prefix, flags=re.I)
        found.setdefault(accession, form_match.group(1).upper() if form_match else "filing")

    ownership = run / "ownership_audit.json"
    if ownership.exists():
        reviewed = _load_json(ownership).get("reviewed_filings", [])
        if isinstance(reviewed, list):
            for item in reviewed:
                if not isinstance(item, dict):
                    continue
                accession = str(item.get("accession") or "")
                if ACCESSION.fullmatch(accession):
                    found.setdefault(accession, "Form 4/4-A")

    return sorted(((form, accession) for accession, form in found.items()), key=lambda item: item[1])


def _filings_line(inventory: list[tuple[str, str]]) -> str:
    if not inventory:
        return "Filings read: no accession inventory was available in the prepared run."
    joined = "; ".join(f"{form} accession {accession}" for form, accession in inventory)
    return f"Filings read: {joined}."


def _screen_text(ticker: str, status: dict[str, Any]) -> str:
    if status["applicable"]:
        return (
            f"# Saved seeker result for {ticker}\n\n"
            "Registry status: applicable.\n\n"
            f"Parent: {status['parent']}.\n\n"
            f"Form 10 accession: {status['form10_accession']}.\n\n"
            "This is a screen, not a recommendation.\n"
        )
    return (
        f"# Saved seeker result for {ticker}\n\n"
        "Registry status: not applicable.\n\n"
        "Parent, distribution, Form 10, spin financing, and spin restrictions: not applicable.\n\n"
        "The remaining desk parts still run. This is a screen, not a recommendation.\n"
    )


def _write_screen(run: Path, ticker: str, registry_path: Path) -> dict[str, Any]:
    local_registry = run / "registry.json"
    shutil.copy2(registry_path, local_registry)
    registry = _load_json(local_registry)
    status = spin_sections_for_ticker(registry, ticker)
    (run / "screen.md").write_text(_screen_text(ticker, status), encoding="utf-8")
    (run / "screen.json").write_text(json.dumps(status, indent=2) + "\n", encoding="utf-8")
    return status


def _write_pick(run: Path, ticker: str, status: dict[str, Any], selection: dict[str, Any] | None = None) -> None:
    payload = {
        "ticker": ticker,
        "selection": "prepared command input",
        "spinoff_registry_status": "applicable" if status["applicable"] else "not applicable",
        "model_selected_ticker": False,
    }
    if selection:
        payload.update(selection)
    (run / "pick.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def _write_generic_worksheet(run: Path, ticker: str, status: dict[str, Any]) -> None:
    registry_text = "applicable" if status["applicable"] else "not applicable"
    text = (
        f"# {ticker} joined-desk worksheet\n\n"
        f"Spin-off registry sections: {registry_text}.\n\n"
        "Owner cash flow: not known because a prepared, human-frozen worksheet was not supplied.\n\n"
        "Liquidity: not computed.\n\n"
        "Release view: not computed.\n\n"
        "Deciding number: not computed.\n\n"
        "The fixed agent-team report remains available and the desk verifier still controls its financial claims.\n"
    )
    (run / "worksheet.md").write_text(text, encoding="utf-8")
    (run / "worksheet.json").write_text(
        json.dumps({"worksheet_file": "worksheet.md", "numeric_claims": []}, indent=2) + "\n",
        encoding="utf-8",
    )


def _remove_duplicate_outputs(run: Path) -> None:
    """Keep JSON team data and the one canonical verified report."""

    duplicates = (
        "facts.csv",
        "peers.csv",
        "team_report.md",
        "team_report_source.md",
        "agent_team_report.md",
        "agent_team_verified_report.md",
        "verified_report_corrected.md",
        "verifier_input_team_report.json",
        "verifier_output_team_report.json",
    )
    for name in duplicates:
        (run / name).unlink(missing_ok=True)
    manifest_path = run / "manifest.json"
    if manifest_path.exists():
        manifest = _load_json(manifest_path)
        if isinstance(manifest.get("output_filenames"), list):
            manifest["output_filenames"] = [name for name in manifest["output_filenames"] if name not in duplicates]
            manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def _team_hook_errors(run: Path, team_report: str) -> list[str]:
    manager_errors: list[str] = []
    manager = run / "manager_review.json"
    if manager.exists():
        status = str(_load_json(manager).get("status", "")).lower()
        if status not in {"pass", "passed", "success"}:
            manager_errors.append(f"Strategy Manager did not pass: {status or 'missing status'}")
    header = team_report[:5000]
    summary = re.search(
        r"Wrong:\s*(\d+)\.\s*Unsupported:\s*(\d+)\.\s*Missing:\s*(\d+)",
        header,
        flags=re.I,
    )
    if summary and any(int(value) for value in summary.groups()):
        return manager_errors + [
            "team verifier reports "
            f"wrong={summary.group(1)}, unsupported={summary.group(2)}, missing={summary.group(3)}"
        ]
    verifier_output = run / "verifier_output.json"
    if verifier_output.exists():
        payload = _load_json(verifier_output)
        marks = payload.get("code_marks") or payload.get("marks") or payload.get("assessments") or []
        if isinstance(marks, list):
            bad = [item for item in marks if isinstance(item, dict) and item.get("mark") not in {"Correct", "Not in filings"}]
            if bad:
                return manager_errors + [f"team verifier contains {len(bad)} non-passing marks"]
            if marks or summary:
                return manager_errors
    if summary:
        return manager_errors
    return manager_errors + ["team verifier result was not found in the prepared run"]


def _extract_view(worksheet: str) -> tuple[str, str]:
    # Prefer the code's view over the qualitative Judgment paragraph.
    judgment = re.search(r"^(?:Release view|View):\s*([^\n]+)", worksheet, flags=re.I | re.M)
    if not judgment:
        judgment = re.search(r"^Judgment:\s*([^\n]+)", worksheet, flags=re.I | re.M)
    deciding = re.search(r"(?:deciding (?:number|gap)):\s*([^\n]+)", worksheet, flags=re.I)
    if not deciding:
        deciding = re.search(r"The low value[^\n]+", worksheet, flags=re.I)
    if not deciding:
        deciding = re.search(r"^Low value:\s*([^\n]+)", worksheet, flags=re.I | re.M)
    return (
        judgment.group(1).strip().rstrip(".") if judgment else "not computed",
        (deciding.group(1) if deciding.lastindex else deciding.group(0)).strip().rstrip(".")
        if deciding
        else "not computed",
    )


def _build_report_text(run: Path, ticker: str, team_report: str) -> str:
    worksheet = (run / "worksheet.md").read_text(encoding="utf-8", errors="replace")
    view, deciding = _extract_view(worksheet)
    view_line = view if view.endswith((".", "!", "?")) else view + "."
    deciding_line = deciding if deciding.endswith((".", "!", "?")) else deciding + "."
    inventory = _filing_inventory(run, team_report)
    return (
        _filings_line(inventory)
        + "\n\n"
        + f"# Joined desk report for {ticker}\n\n"
        + f"Release view: {view_line}\n\n"
        + f"Deciding number: {deciding_line}\n\n"
        + "## Saved seeker result\n\n"
        + (run / "screen.md").read_text(encoding="utf-8")
        + "\n## Verified agent-team report\n\n"
        + team_report
        + "\n## Investor worksheet\n\n"
        + worksheet
    )


def _source_run_from_manifest(run: Path, field: str = "source_run") -> Path | None:
    manifest_path = run / "one_desk_manifest.json"
    if not manifest_path.exists():
        return None
    value = _load_json(manifest_path).get(field)
    if not value:
        return None
    source = Path(str(value))
    return source if source.is_absolute() else REPOSITORY_ROOT / source


def _source_reference(source: Path) -> str:
    resolved = source.resolve()
    return str(resolved.relative_to(REPOSITORY_ROOT)) if resolved.is_relative_to(REPOSITORY_ROOT) else str(source)


def verify_saved_outputs(
    run: Path,
    *,
    report_path: Path | None = None,
    screen_path: Path | None = None,
    persona_path: Path | None = None,
    source_run: Path | None = None,
) -> OutputVerification:
    """Verify the saved Markdown outputs that surround the numeric hook."""

    errors: list[str] = []
    ticker = _ticker_from_run(run)
    status = _load_json(run / "screen.json")
    screen_result = compare_text(screen_path or run / "screen.md", _screen_text(ticker, status), "screen.md")
    errors.extend(screen_result.errors)

    persona_candidate = persona_path or run / "persona_output.md"
    if persona_candidate.exists():
        manifest_path = run / "one_desk_manifest.json"
        expected_digest = (
            _load_json(manifest_path).get("output_sha256", {}).get("persona_output.md")
            if manifest_path.exists() else None
        )
        if expected_digest and hashlib.sha256(persona_candidate.read_bytes()).hexdigest() != expected_digest:
            errors.append("persona_output.md: output differs from its saved SHA-256")
        original_run = (
            source_run
            or _source_run_from_manifest(run, "worksheet_run")
            or _source_run_from_manifest(run)
        )
        original_persona = original_run / "persona_output.md" if original_run else None
        if original_persona and original_persona.exists() and original_persona.resolve() != persona_candidate.resolve():
            persona_result = compare_text(
                persona_candidate,
                original_persona.read_text(encoding="utf-8", errors="replace"),
                "persona_output.md",
            )
            errors.extend(persona_result.errors)
        elif not persona_candidate.read_text(encoding="utf-8", errors="replace").strip():
            errors.append("persona_output.md: output is empty")

    team_report_path = run / "verified_report.md"
    should_check_report = report_path is not None or (run / "one_desk_manifest.json").exists()
    if should_check_report and team_report_path.exists() and (report_path or run / "report.md").exists():
        team_report = team_report_path.read_text(encoding="utf-8", errors="replace")
        report_result = compare_text(
            report_path or run / "report.md",
            _build_report_text(run, ticker, team_report),
            "report.md",
        )
        errors.extend(report_result.errors)

    return OutputVerification(not errors, tuple(errors))


def _run_part(name: str, operation: Callable[[], Any], timings: dict[str, float]) -> Any:
    started = time.perf_counter()
    try:
        return operation()
    except Exception as exc:
        raise RuntimeError(f"Part '{name}' failed: {type(exc).__name__}: {exc}") from exc
    finally:
        seconds = time.perf_counter() - started
        timings[name] = seconds
        print(f"Part: {name} | seconds: {seconds:.3f}", flush=True)


def run_prepared_desk(
    *,
    ticker: str,
    source_run: Path | None,
    worksheet_run: Path | None = None,
    output_root: Path = DEFAULT_RUNS_ROOT,
    registry_path: Path = DEFAULT_REGISTRY,
    stamp: str | None = None,
    replay: bool = False,
    rebuild_worksheet: bool = False,
    selection: dict[str, Any] | None = None,
    team_runner: Callable[[Path, str], Path] | None = None,
    started_at: datetime | None = None,
    persona_file: Path | None = None,
    config_file: Path | None = None,
) -> DeskResult:
    clean_ticker = ticker.strip().upper()
    if not clean_ticker:
        raise ValueError("Ticker is required.")
    if replay and (worksheet_run is not None or rebuild_worksheet):
        raise ValueError("Offline replay cannot rebuild a worksheet or replace its saved inputs.")
    if source_run is None and (team_runner is None or replay or worksheet_run):
        raise ValueError("A fresh run requires a team runner and cannot replace replay or worksheet inputs.")
    if source_run is not None and team_runner is not None:
        raise ValueError("A prepared run cannot also start a fresh team.")
    if source_run is not None and (persona_file or config_file):
        raise ValueError("Explicit human inputs are only valid for a fresh run; saved evidence cannot be replaced.")
    command_start = started_at or datetime.now().astimezone()
    stamp = stamp or command_start.strftime("%Y%m%d_%H%M%S")
    run = output_root / f"desk_{clean_ticker}_{stamp}"
    if run.exists():
        raise FileExistsError(f"Run folder already exists: {run}")
    run.mkdir(parents=True)
    timings: dict[str, float] = {}
    hook_checks: dict[str, str] = {}

    def write_hook_record(errors: list[str]) -> None:
        (run / "hook_result.json").write_text(
            json.dumps({"ok": not errors, "checks": hook_checks, "errors": errors}, indent=2) + "\n",
            encoding="utf-8",
        )

    try:
        if replay:
            shutil.copytree(source_run, run, dirs_exist_ok=True)
            saved_manifest = _load_json(source_run / "one_desk_manifest.json") if (source_run / "one_desk_manifest.json").exists() else {}
            for name in ("verified_report.md", "worksheet.md", "worksheet.json", "persona_output.md"):
                digest = saved_manifest.get("output_sha256", {}).get(name)
                if digest and not (run / name).is_file():
                    raise RuntimeError(f"Offline replay requires the saved {name}; no replacement may be fetched or generated.")
                if digest and hashlib.sha256((run / name).read_bytes()).hexdigest() != digest:
                    raise ValueError(f"{name}: output differs from its saved SHA-256; replay refused")
        elif source_run is not None:
            _copy_run(source_run, run)
            _remove_duplicate_outputs(run)
        # A new attempt must not inherit a previous attempt's failure marker.
        (run / "one_desk_failure.json").unlink(missing_ok=True)
        if source_run is not None and (source_run / "one_desk_manifest.json").exists():
            for stale_name in (
                "hook_result.json",
                "one_desk_failure.json",
                "one_desk_manifest.json",
                "report.md",
            ):
                (run / stale_name).unlink(missing_ok=True)
        if worksheet_run and source_run is not None and worksheet_run.resolve() != source_run.resolve():
            _copy_worksheet_run(worksheet_run, run)
        if not replay:
            copy_human_inputs(run, persona_file=persona_file, config_file=config_file)

        status = _run_part(
            "screen",
            lambda: _load_json(run / "screen.json") if replay else _write_screen(run, clean_ticker, registry_path),
            timings,
        )
        _run_part("pick", lambda: None if replay else _write_pick(run, clean_ticker, status, selection), timings)

        team_report_holder: dict[str, str] = {}

        def prepare_team() -> None:
            if team_runner is not None:
                produced = team_runner(run, command_start.isoformat())
                if produced.resolve() != run.resolve():
                    raise ValueError("The fresh team must write directly into the coordinator's one run folder.")
            source_report_path = _report_candidate(source_run or run)
            team_report = source_report_path.read_text(encoding="utf-8", errors="replace")
            team_report_holder["text"] = team_report
            # Keep the verified artifact and its checksum identical across hosts.
            if source_report_path.resolve() != (run / "verified_report.md").resolve():
                (run / "verified_report.md").write_bytes(source_report_path.read_bytes())
            if source_run is None:
                _remove_duplicate_outputs(run)
                errors = _team_hook_errors(run, team_report)
                if errors:
                    hook_checks["verified_report.md"] = "refused"
                    write_hook_record(errors)
                    raise RuntimeError("Fresh team output refused: " + "; ".join(errors))

        _run_part("team", prepare_team, timings)
        team_report = team_report_holder["text"]
        worksheet_built = False

        def prepare_worksheet() -> None:
            nonlocal worksheet_built
            if replay:
                if not all((run / name).exists() for name in ("worksheet.md", "worksheet.json")):
                    raise ValueError("Offline replay requires the saved worksheet.md and worksheet.json; it cannot fetch evidence or call the persona.")
                return
            if not rebuild_worksheet and worksheet_run and (worksheet_run / "worksheet.md").exists() and (worksheet_run / "worksheet.json").exists():
                return
            if not rebuild_worksheet and source_run is not None and (source_run / "worksheet.md").exists() and (source_run / "worksheet.json").exists():
                return
            try:
                build_full_worksheet(run, clean_ticker, status)
                worksheet_built = True
            except Exception as exc:
                if "persona" in str(exc).casefold() or (run / "model_input.md").exists():
                    raise RuntimeError(f"Persona part failed: {type(exc).__name__}: {exc}") from exc
                raise

        _run_part("worksheet", prepare_worksheet, timings)

        def run_hooks() -> None:
            numeric = verify_file(run / "worksheet.json")
            team_errors = _team_hook_errors(run, team_report)
            output_result = verify_saved_outputs(run, source_run=run if worksheet_built else worksheet_run or source_run)
            errors = list(numeric.errors) + team_errors + list(output_result.errors)
            if (run / "facts.json").exists():
                claims = _load_json(run / "worksheet.json").get("numeric_claims", [])
                if not claims:
                    errors.append("worksheet.json: no numeric claims; rebuild the full worksheet before claiming a completed desk run")
                required = (
                    "registry.json", "HUMAN_INVESTOR_PERSONA.md", "HUMAN_WORKSHEET_CONFIG.md",
                    "frozen_numeric_config.json", "ownership_audit.json", "market_summary.json",
                    "worksheet_calculations.json", "model_input.md", "persona_output.md",
                )
                missing = [name for name in required if not (run / name).is_file()]
                if missing:
                    errors.append("Full worksheet inputs or outputs missing: " + ", ".join(missing))
            hook_checks["screen.md"] = "pass" if not any("screen.md" in error for error in output_result.errors) else "refused"
            hook_checks["persona_output.md"] = (
                "pass" if (run / "persona_output.md").exists() and not any("persona_output.md" in error for error in output_result.errors)
                else "not produced" if not (run / "persona_output.md").exists()
                else "refused"
            )
            hook_checks["verified_report.md"] = "pass" if not team_errors else "refused"
            hook_checks["worksheet.json"] = "pass" if numeric.ok else "refused"
            write_hook_record(errors)
            if errors:
                raise RuntimeError("Joined-desk hook refused completion: " + "; ".join(errors))

        _run_part("hook", run_hooks, timings)

        def write_report() -> Path:
            path = run / "report.md"
            expected = _build_report_text(run, clean_ticker, team_report)
            report_bytes = expected.encode("utf-8")
            if replay and (source_run / "one_desk_manifest.json").exists():
                saved = source_run / "report.md"
                consistency = compare_text(saved, expected, "saved report.md")
                if not consistency.ok:
                    hook_checks["report.md"] = "refused"
                    write_hook_record(list(consistency.errors))
                    raise RuntimeError("Saved report is inconsistent with its saved parts: " + "; ".join(consistency.errors))
                saved_bytes = saved.read_bytes()
                # Validate content with LF while retaining the original bytes of
                # valid legacy Windows reports. New runs always write UTF-8/LF.
                if saved_bytes.replace(b"\r\n", b"\n") != report_bytes:
                    hook_checks["report.md"] = "refused"
                    write_hook_record(["saved report.md: bytes differ from deterministic assembly"])
                    raise RuntimeError("Saved report is inconsistent with its saved parts: report bytes differ")
                digest = saved_manifest.get("output_sha256", {}).get("report.md")
                if digest and hashlib.sha256(saved_bytes).hexdigest() != digest:
                    hook_checks["report.md"] = "refused"
                    write_hook_record(["saved report.md: output differs from its saved SHA-256"])
                    raise RuntimeError("Saved report is inconsistent with its saved SHA-256")
                report_bytes = saved_bytes
            path.write_bytes(report_bytes)
            report_result = compare_text(path, expected, "report.md")
            hook_checks["report.md"] = "pass" if report_result.ok else "refused"
            write_hook_record(list(report_result.errors))
            if not report_result.ok:
                raise RuntimeError("Joined-desk hook refused completion: " + "; ".join(report_result.errors))
            return path

        report_path = _run_part("report-with-view", write_report, timings)
        manifest = {
            "ticker": clean_ticker,
            "status": "success",
            "part_order": list(PART_ORDER),
            "timings_seconds": {name: round(timings[name], 6) for name in PART_ORDER},
            "one_run_folder": True,
            "saved_filings_reused": source_run is not None,
            "new_fetches": 0 if source_run is not None else None,
            "fetch_count_status": "no new fetches" if source_run is not None else "not measured for fresh runs",
            "source_run": _source_reference(source_run) if source_run else "same joined run folder",
            "worksheet_run": _source_reference(worksheet_run or source_run or run),
            "command_started_at": command_start.isoformat(),
            "final_report": "report.md",
            "verified_team_report": "verified_report.md",
            "output_sha256": {
                name: hashlib.sha256((run / name).read_bytes()).hexdigest()
                for name in ("report.md", "verified_report.md", "worksheet.md", "worksheet.json", "persona_output.md")
                if (run / name).is_file()
            },
        }
        (run / "one_desk_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        return DeskResult(run, report_path, PART_ORDER, timings)
    except Exception as exc:
        failed = re.search(r"Part '([^']+)' failed", str(exc))
        failed_part = failed.group(1) if failed else "bootstrap"
        failure = {
            "ticker": clean_ticker,
            "status": "failed",
            "completed_parts": [name for name in PART_ORDER if name in timings and name != failed_part],
            "attempted_parts": [name for name in PART_ORDER if name in timings],
            "failed_part": failed_part,
            "error": f"{type(exc).__name__}: {exc}",
            "folder_retained": True,
            "command_started_at": command_start.isoformat(),
        }
        (run / "one_desk_failure.json").write_text(json.dumps(failure, indent=2) + "\n", encoding="utf-8")
        raise


def _fresh_agent_run(ticker: str, peers: list[str], run: Path, started_at: str) -> Path:
    from equity_research_crewai.main import EquityResearchTeamFlow

    flow = EquityResearchTeamFlow()
    flow.kickoff(inputs={"ticker": ticker, "peers": peers, "output_run": str(run.resolve()), "started_at": started_at})
    actual = Path(flow.state.run_folder)
    if not actual.exists():
        raise RuntimeError("The fixed agent flow did not return a run folder.")
    return actual


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ticker", nargs="?", help="U.S. company ticker or screen")
    parser.add_argument("--source-run", type=Path, help="Prepared filing and agent-team run")
    parser.add_argument("--worksheet-run", type=Path, help="Prepared worksheet run; defaults to --source-run")
    parser.add_argument("--replay", type=Path, help="Replay a saved joined or prepared run without network access")
    parser.add_argument("--peers", default="", help="Comma-separated peers for a fresh agent run")
    parser.add_argument("--persona-file", type=Path, help="Human-approved persona for a fresh run; copied before team execution")
    parser.add_argument("--worksheet-config", type=Path, help="Human-approved worksheet configuration for a fresh run; frozen before team execution")
    parser.add_argument("--output-root", type=Path, default=DEFAULT_RUNS_ROOT)
    parser.add_argument("--registry", type=Path, help="Registry; defaults to the selected seeker's registry or the frozen registry")
    parser.add_argument("--seeker-report", type=Path, help="Saved seeker report to use with screen; defaults to latest saved report")
    parser.add_argument("--fallback-ticker", default="", help="Explicit ticker to use only if the saved screen has no ranked name")
    parser.add_argument("--stamp", help="Deterministic output-folder suffix for tests")
    parser.add_argument("--rebuild-worksheet", action="store_true", help="Build a new full worksheet from saved team evidence; may fetch ownership evidence and call the persona")
    return parser


def main() -> None:
    command_started = datetime.now().astimezone()
    args = build_parser().parse_args()
    if args.replay and (args.rebuild_worksheet or args.worksheet_run):
        raise SystemExit("--replay cannot rebuild a worksheet or replace its saved inputs.")
    source = args.replay or args.source_run
    if source is not None and (args.persona_file or args.worksheet_config):
        raise SystemExit("Explicit human inputs require a fresh run; do not replace saved evidence.")
    ticker = str(args.ticker or (_ticker_from_run(source) if source else "")).upper()
    selection = None
    registry_path = args.registry or DEFAULT_REGISTRY
    if ticker == "SCREEN":
        if args.replay:
            raise SystemExit("Replay uses its saved ticker and pick; do not combine screen and --replay.")
        try:
            report = args.seeker_report or latest_seeker_report()
            registry_path = args.registry or report.parent / "registry.json"
            ticker, selection = select_screen(report, registry_path, args.fallback_ticker)
        except (OSError, ValueError) as exc:
            raise SystemExit(str(exc)) from exc
        print(f"Screen selected ticker: {ticker}")
    elif args.seeker_report or args.fallback_ticker:
        raise SystemExit("--seeker-report and --fallback-ticker require screen mode.")
    if not ticker:
        raise SystemExit("Ticker is required when a replay or prepared run does not supply it.")
    if not TICKER.fullmatch(ticker):
        raise SystemExit("Enter a valid ticker or screen.")
    if source is not None and _ticker_from_run(source) != ticker:
        raise SystemExit("Selected ticker does not match the saved run; do not combine filings from different issuers.")
    if source is None:
        try:
            args.persona_file, args.worksheet_config = fresh_human_inputs(ticker, args.persona_file, args.worksheet_config)
        except ValueError as exc:
            raise SystemExit(str(exc)) from exc
    peers = [item.strip().upper() for item in args.peers.split(",") if item.strip()]
    result = run_prepared_desk(
        ticker=ticker,
        source_run=source,
        worksheet_run=args.worksheet_run,
        output_root=args.output_root,
        registry_path=registry_path,
        stamp=args.stamp,
        replay=args.replay is not None,
        rebuild_worksheet=args.rebuild_worksheet,
        selection=selection,
        team_runner=(lambda run, started: _fresh_agent_run(ticker, peers, run, started)) if source is None else None,
        started_at=command_started,
        persona_file=args.persona_file,
        config_file=args.worksheet_config,
    )
    print(f"Run folder: {result.run_folder}")
    print(f"Final report: {result.report_path}")


if __name__ == "__main__":
    main()
