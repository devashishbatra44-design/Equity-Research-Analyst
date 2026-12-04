#!/usr/bin/env python3
"""Check or restore report provenance from saved model role outputs."""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime
from pathlib import Path

try:
    from week02.desk_app import render_report_text, report_body_from_role_outputs
except ModuleNotFoundError:  # Support: python week02/report_provenance.py RUN_FOLDER
    from desk_app import render_report_text, report_body_from_role_outputs


def expected_report(run_folder: Path) -> str:
    current = (run_folder / "report.md").read_text(encoding="utf-8")
    header_lines = current.splitlines()[:2]
    if len(header_lines) != 2 or not header_lines[0].startswith("# ") or not header_lines[1].startswith("# Run time:"):
        raise RuntimeError(f"{run_folder}/report.md does not have the required two-line header.")
    outputs = json.loads((run_folder / "role_outputs.json").read_text(encoding="utf-8"))
    return render_report_text("\n".join(header_lines), report_body_from_role_outputs(outputs))


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def correction_status(run_folder: Path) -> tuple[bool, str]:
    manifest_path = run_folder / "report_provenance.json"
    raw_path = run_folder / "raw_model_report.md"
    if not manifest_path.exists() or not raw_path.exists():
        return False, "no correction manifest"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("status") != "human_audited_correction":
        return False, "unsupported correction status"
    current = (run_folder / "report.md").read_text(encoding="utf-8")
    if manifest.get("report_sha256") != sha256_text(current):
        return False, "report.md hash does not match correction manifest"
    raw = raw_path.read_text(encoding="utf-8")
    expected = expected_report(run_folder)
    if raw != expected:
        return False, "raw_model_report.md does not match saved role outputs"
    if manifest.get("raw_model_report_sha256") != sha256_text(raw):
        return False, "raw model report hash does not match correction manifest"
    return True, "published report is an explicitly recorded human-audited correction"


def record_correction(run_folder: Path) -> None:
    current = (run_folder / "report.md").read_text(encoding="utf-8")
    raw = expected_report(run_folder)
    (run_folder / "raw_model_report.md").write_text(raw, encoding="utf-8")
    manager_path = run_folder / "manager_review.json"
    manager_status = None
    if manager_path.exists():
        manager_status = json.loads(manager_path.read_text(encoding="utf-8")).get("status")
    manifest = {
        "schema_version": 1,
        "status": "human_audited_correction",
        "recorded_at": datetime.now().astimezone().isoformat(),
        "report_file": "report.md",
        "report_sha256": sha256_text(current),
        "raw_model_report_file": "raw_model_report.md",
        "raw_model_report_sha256": sha256_text(raw),
        "manager_status": manager_status,
        "note": (
            "The published report differs from raw saved role output. The raw reconstruction is preserved, "
            "and REPORT_CORRECTION.md explains the correction. This record does not change the original commit time."
        ),
    }
    (run_folder / "report_provenance.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )


def restore_report(run_folder: Path) -> bool:
    report_path = run_folder / "report.md"
    current = report_path.read_text(encoding="utf-8")
    expected = expected_report(run_folder)
    if current == expected:
        return False
    notes_path = run_folder / "student_notes.md"
    if not notes_path.exists():
        notes_path.write_text(
            "# Student analysis notes — not desk output\n\n"
            "This file archives the manually edited report that previously occupied `report.md`. "
            "It is not model output. It is not the report used for the provenance audit.\n\n"
            + current,
            encoding="utf-8",
        )
    report_path.write_text(expected, encoding="utf-8")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_folders", nargs="+", type=Path)
    parser.add_argument("--restore", action="store_true", help="Archive edited text and restore report.md")
    parser.add_argument(
        "--record-correction",
        action="store_true",
        help="Preserve the raw role-output reconstruction and hash the explicit human correction",
    )
    args = parser.parse_args()
    failed = False
    for folder in args.run_folders:
        report_path = folder / "report.md"
        if not report_path.exists() or not (folder / "role_outputs.json").exists():
            raise RuntimeError(f"{folder} must contain report.md and role_outputs.json.")
        matches = report_path.read_text(encoding="utf-8") == expected_report(folder)
        if matches:
            print(f"PASS {folder}: report matches saved role outputs")
        elif args.record_correction:
            record_correction(folder)
            print(f"RECORDED {folder}: raw model output and correction hashes saved")
        elif args.restore:
            restore_report(folder)
            print(f"RESTORED {folder}: edited text archived in student_notes.md")
        else:
            valid, reason = correction_status(folder)
            if valid:
                print(f"PASS WITH CORRECTION {folder}: {reason}")
            else:
                print(f"FAIL {folder}: report differs from saved role outputs; {reason}")
                failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
