"""Streamlit page for the fixed-order equity-research agent team."""

from __future__ import annotations

import subprocess
import sys
import shutil
import json
import re
from datetime import date
from pathlib import Path

import streamlit as st


PACKAGE_ROOT = Path(__file__).resolve().parent
REPOSITORY_ROOT = PACKAGE_ROOT.parents[2]
WEEK4_FACTOR_BASELINE = REPOSITORY_ROOT / "week04/OWNED_FACTOR_CHECK_BASELINE.md"


def joined_command(mode: str, ticker: str = "", peers: str = "", saved_run: str = "", fallback: str = "", seeker_report: str = "", registry: str = "", persona_file: str = "", worksheet_config: str = "") -> list[str]:
    command = [sys.executable, "-m", "equity_research_crewai.one_desk"]
    if mode == "Offline replay":
        if not saved_run.strip():
            raise ValueError("Enter the saved run folder.")
        command.extend(["--replay", saved_run.strip()])
    elif mode == "Latest saved screen":
        command.append("screen")
        if seeker_report.strip():
            command.extend(["--seeker-report", seeker_report.strip()])
        if registry.strip():
            command.extend(["--registry", registry.strip()])
        if fallback.strip():
            command.extend(["--fallback-ticker", fallback.strip().upper()])
    elif mode == "Ticker":
        if not ticker.strip():
            raise ValueError("Enter a ticker.")
        command.append(ticker.strip().upper())
    else:
        raise ValueError("Choose a joined-desk mode.")
    if peers.strip() and mode != "Offline replay":
        command.extend(["--peers", peers.strip().upper()])
    if mode != "Offline replay":
        if bool(persona_file.strip()) != bool(worksheet_config.strip()):
            raise ValueError("Supply both approved input files or leave both blank.")
        if persona_file.strip():
            command.extend(["--persona-file", persona_file.strip(), "--worksheet-config", worksheet_config.strip()])
    return command


def _joined_report(path: Path) -> Path:
    resolved = (path if path.is_absolute() else REPOSITORY_ROOT / path).resolve()
    if resolved.name != "report.md" or not resolved.is_relative_to((REPOSITORY_ROOT / "week05/runs").resolve()):
        raise RuntimeError("The joined command did not return a final report inside the desk run folders.")
    manifest = json.loads((resolved.parent / "one_desk_manifest.json").read_text(encoding="utf-8"))
    if manifest.get("status") != "success" or not resolved.is_file():
        raise RuntimeError("The joined run has no successful saved final report.")
    return resolved


def run_joined_command(command: list[str], status, output_box) -> Path:
    process = subprocess.Popen(command, cwd=REPOSITORY_ROOT, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, text=True, bufsize=1)
    assert process.stdout is not None
    lines: list[str] = []
    report: Path | None = None
    diagnostic = ""
    failed_part = ""
    for line in process.stdout:
        clean = line.rstrip()
        if clean.startswith(("Seeker screen is empty:", "No saved seeker report exists;", "Saved seeker report ", "Top ranked company ", "Selected ticker does not match")):
            diagnostic = clean
        failure = re.search(r"Part '([A-Za-z-]+)' failed", clean)
        if failure:
            failed_part = failure.group(1)
        if clean.startswith(("Part:", "Node:", "Run folder:", "Final report:", "Screen selected ticker:", "LSEG close unavailable:")):
            lines.append(clean)
            output_box.code("\n".join(lines[-30:]))
            if clean.startswith(("Part:", "Node:")):
                status.write(clean)
        if clean.startswith("Final report: "):
            report = Path(clean.split(": ", 1)[1])
    code = process.wait()
    if code:
        if diagnostic:
            raise RuntimeError(diagnostic)
        detail = f" at part {failed_part}" if failed_part else ""
        raise RuntimeError(f"Joined desk stopped{detail} with exit code {code}. Run the same command in the CLI for full diagnostics; any failed run folder is retained.")
    if report is None:
        raise RuntimeError("The joined command returned no final report.")
    return _joined_report(report)


def render_joined_desk() -> None:
    st.subheader("Joined desk")
    mode = st.radio("Run mode", ("Ticker", "Latest saved screen", "Offline replay"))
    ticker = peers = saved_run = fallback = seeker_report = registry = persona_file = worksheet_config = ""
    if mode == "Ticker":
        ticker = st.text_input("Company ticker", key="joined_ticker")
    elif mode == "Offline replay":
        saved_run = st.text_input("Saved run folder", key="joined_saved_run")
    else:
        fallback = st.text_input("Empty-screen fallback ticker (optional)", key="joined_fallback")
        with st.expander("Choose saved screen inputs (optional)"):
            seeker_report = st.text_input("Saved seeker report", key="joined_seeker_report")
            registry = st.text_input("Matching registry", key="joined_registry")
            st.caption("Leave both blank to use the latest saved screen. An older screen keeps its original date and ranking.")
    if mode != "Offline replay":
        peers = st.text_input("Joined-desk peers (comma-separated)", key="joined_peers")
        st.caption("Market data comes from the configured LSEG reader. Unavailable price-dependent values remain not computed.")
        with st.expander("Approved persona and worksheet inputs (optional)"):
            persona_file = st.text_input("Approved persona file", key="joined_persona_file")
            worksheet_config = st.text_input("Approved worksheet configuration", key="joined_worksheet_config")
            st.caption("NVDA, AMAT and FDXF use their own frozen files by default. Supply both suitable human-approved files for another issuer.")
    if st.button("Run joined desk", type="primary"):
        st.session_state.pop("joined_final_report", None)
        try:
            command = joined_command(mode, ticker, peers, saved_run, fallback, seeker_report, registry, persona_file, worksheet_config)
        except ValueError as exc:
            st.error(str(exc))
        else:
            status = st.status("Running joined desk", expanded=True)
            output_box = st.empty()
            try:
                final = run_joined_command(command, status, output_box)
            except (OSError, ValueError, RuntimeError) as exc:
                status.update(label="Joined desk stopped", state="error")
                st.error(str(exc))
            else:
                st.session_state["joined_final_report"] = str(final)
                status.update(label="Joined desk complete; final report checked", state="complete")
    saved = st.session_state.get("joined_final_report")
    if saved:
        try:
            final = _joined_report(Path(saved))
            st.markdown(final.read_text(encoding="utf-8"))
        except (OSError, ValueError, RuntimeError) as exc:
            st.error(str(exc))


def _latest(pattern: str) -> Path | None:
    matches = sorted(REPOSITORY_ROOT.glob(pattern), key=lambda path: path.stat().st_mtime)
    return matches[-1] if matches else None


def _run_command(command: list[str]) -> None:
    subprocess.run(command, cwd=REPOSITORY_ROOT, check=True)


def _refresh_seeker(start_date: date, end_date: date) -> Path:
    source_report = _latest("week04/runs/seeker_*/report.md")
    if source_report is None:
        raise RuntimeError("No saved seeker registry is available.")
    source = source_report.parent
    output = REPOSITORY_ROOT / "week04" / "runs" / f"seeker_{end_date:%Y%m%d}_ui"
    output.mkdir(parents=True, exist_ok=True)
    for name in ("registry.json", "f2_filing_evidence.json"):
        shutil.copy2(source / name, output / name)
    python = sys.executable
    module = [python, "-m"]
    _run_command(module + ["equity_research_crewai.sec_spinoff_discovery", "--start", start_date.isoformat(), "--end", end_date.isoformat(), "--output", str(output / "sec_form10_cert_candidates.json")])
    _run_command(module + ["equity_research_crewai.sec_form10_text_screen", "--input", str(output / "sec_form10_cert_candidates.json"), "--output", str(output / "form10_text_screen.json")])
    _run_command(module + ["equity_research_crewai.official_close_f1_audit", "--registry", str(output / "registry.json"), "--output", str(output / "official_close_f1_audit.json")])
    _run_command(module + ["equity_research_crewai.sec_f2_audit", "--input", str(output / "f2_filing_evidence.json"), "--output", str(output / "sec_f2_audit.json")])
    _run_command(module + ["equity_research_crewai.sec_form4_audit", "--registry", str(output / "registry.json"), "--output", str(output / "form4_f3_audit.json")])
    _run_command(module + ["equity_research_crewai.build_full_seeker_report", "--registry", str(output / "registry.json"), "--f1", str(output / "official_close_f1_audit.json"), "--f2", str(output / "sec_f2_audit.json"), "--f3", str(output / "form4_f3_audit.json"), "--form10-screen", str(output / "form10_text_screen.json"), "--human-factors", str(REPOSITORY_ROOT / "week04/HUMAN_FACTORS.md"), "--report-output", str(output / "report.md"), "--evidence-output", str(output / "evidence.md")])
    return output / "report.md"


def main() -> None:
    st.set_page_config(page_title="Verified Equity-Research Desk", layout="wide")
    st.title("Verified Equity-Research Desk")
    st.caption("One command joins the fixed team, full worksheet, numeric hook, and final report.")
    render_joined_desk()

    with st.expander("Week 4 seeker and investor worksheet"):
        start_date = st.date_input("Distribution start date", value=date(2025, 11, 19))
        end_date = st.date_input("Index date", value=date.today())
        if st.button("Run seeker from start date"):
            if end_date < start_date:
                st.error("The index date must be on or after the start date.")
            else:
                with st.spinner("Refreshing SEC census, factors, prices, and report"):
                    try:
                        refreshed = _refresh_seeker(start_date, end_date)
                    except (OSError, subprocess.CalledProcessError, RuntimeError) as exc:
                        st.error(f"Seeker refresh failed: {exc}")
                    else:
                        st.success(f"Saved {refreshed.relative_to(REPOSITORY_ROOT)}")
        seeker_report = _latest("week04/runs/seeker_*/report.md")
        worksheet_report = _latest("week04/runs/worksheet_*/worksheet.md")
        seeker_column, worksheet_column, factor_column = st.columns(3)
        with seeker_column:
            st.subheader("Spinoff seeker")
            if seeker_report is not None:
                st.markdown(seeker_report.read_text(encoding="utf-8"))
            else:
                st.warning("The saved Week 4 seeker report is not available.")
        with worksheet_column:
            st.subheader("Latest investor worksheet")
            if worksheet_report is not None:
                st.markdown(worksheet_report.read_text(encoding="utf-8"))
                desk_report = next(iter(sorted(worksheet_report.parent.glob("verified_report*.md"))), None)
                if desk_report is not None:
                    st.subheader("Desk report")
                    st.markdown(desk_report.read_text(encoding="utf-8"))
                else:
                    st.info("No desk report is saved beside this worksheet.")
            else:
                st.warning("The saved Week 4 worksheet is not available.")
        with factor_column:
            st.subheader("Owned factor check")
            if WEEK4_FACTOR_BASELINE.exists():
                st.markdown(WEEK4_FACTOR_BASELINE.read_text(encoding="utf-8"))
            else:
                st.warning("The frozen factor-check baseline is not available.")

    st.subheader("Week 3 agent team (legacy)")
    ticker = st.text_input("Ticker").strip().upper()
    peers = st.text_input("Peers (comma-separated)").strip().upper()
    price = st.number_input("Closing price", min_value=0.0, value=0.0, step=0.01)
    price_date = st.text_input("Closing-price date (YYYY-MM-DD)").strip()
    price_source = st.text_input("Price source (exchange or LSEG)").strip()
    use_faskills = st.checkbox(
        "Run the course-safe FAskills methodology",
        help=(
            "Uses one Financial Datasets API request, applies all nine source-bounded analytical lenses through the three course personas, "
            "and saves the DRIVER trace plus audited metrics."
        ),
    )
    use_tavily = st.checkbox(
        "Add supplementary Tavily web research",
        help=(
            "Runs one focused Tavily search. Web results go only to the Research Analyst and cannot replace SEC evidence."
        ),
    )
    tavily_depth = st.selectbox(
        "Tavily search depth",
        options=("advanced", "basic"),
        help="Advanced uses 2 Tavily credits. Basic uses 1 Tavily credit.",
        disabled=not use_tavily,
    )

    if st.button("Run agent team"):
        if not ticker or price <= 0 or not price_date or not price_source:
            st.error("Enter a ticker, a positive price, the price date, and the price source.")
            return
        command = [
            sys.executable,
            "-m",
            "equity_research_crewai.main",
            ticker,
            "--peers",
            peers,
            "--price",
            str(price),
            "--price-date",
            price_date,
            "--price-source",
            price_source,
        ]
        if use_faskills:
            command.append("--faskills")
        if use_tavily:
            command.extend(["--tavily", "--tavily-depth", tavily_depth])
        status = st.status("Starting fixed graph", expanded=True)
        output_box = st.empty()
        lines: list[str] = []
        process = subprocess.Popen(
            command,
            cwd=REPOSITORY_ROOT,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
        )
        assert process.stdout is not None
        verified_path: Path | None = None
        for line in process.stdout:
            clean = line.rstrip()
            lines.append(clean)
            output_box.code("\n".join(lines[-60:]))
            if clean.startswith("Node: "):
                status.write(clean)
            if clean.startswith("Verified report saved: "):
                verified_path = Path(clean.split(": ", 1)[1])
        return_code = process.wait()
        if return_code:
            status.update(label="Run failed", state="error")
            return
        status.update(label="Run complete; the Verifier ran", state="complete")
        if verified_path and verified_path.exists():
            st.markdown(verified_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
