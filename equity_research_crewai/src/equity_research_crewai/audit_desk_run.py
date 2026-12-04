"""Read-only acceptance inventory for saved joined runs; never calls a model."""

import argparse
import hashlib
import json
from pathlib import Path
import re

from .numeric_hook import verify_file
from .one_desk import REPOSITORY_ROOT, _team_hook_errors, verify_saved_outputs

OPTIONAL_FILES = {
    "form-10.txt": {"writer": "SEC spinoff filing step", "reader": "Worksheet builder and filing review"},
}


def file_contract() -> dict[str, dict[str, str]]:
    text = (REPOSITORY_ROOT / "week05/ONE_DESK_FILE_CONTRACT.md").read_text(encoding="utf-8")
    return {name: {"writer": writer.strip(), "reader": reader.strip()}
            for name, writer, reader in re.findall(r"^\| `([^`]+)` \| ([^|]+) \| ([^|]+) \|$", text, flags=re.M)}


def audit(run: Path) -> dict:
    contract = file_contract()
    files = sorted(str(path.relative_to(run)) for path in run.rglob("*") if path.is_file())
    missing = sorted(set(contract) - set(files))
    errors = [f"Missing required file: {name}" for name in missing]
    unmapped = sorted(set(files) - set(contract) - set(OPTIONAL_FILES))
    errors.extend(f"File requires an explicit writer/reader mapping: {name}" for name in unmapped)
    forbidden = sorted(set(files) & {"facts.csv", "peers.csv", "team_report.md", "verifier_input_team_report.json", "verifier_output_team_report.json"})
    errors.extend(f"Duplicate output: {name}" for name in forbidden)
    claims = 0
    if (run / "worksheet.json").is_file():
        try:
            claims = len(json.loads((run / "worksheet.json").read_text(encoding="utf-8")).get("numeric_claims", []))
        except (ValueError, TypeError, AttributeError):
            errors.append("Malformed structured worksheet")
    if not missing:
        try:
            document = json.loads((run / "worksheet.json").read_text(encoding="utf-8"))
            if json.loads((run / "screen.json").read_text(encoding="utf-8")).get("applicable") and not (run / "form-10.txt").is_file():
                errors.append("Applicable spinoff lacks its saved registration submission: form-10.txt")
            claims = len(document.get("numeric_claims", []))
            if not claims:
                errors.append("Worksheet has no checked numeric claims")
            errors.extend(verify_file(run / "worksheet.json").errors)
            errors.extend(_team_hook_errors(run, (run / "verified_report.md").read_text(encoding="utf-8")))
            errors.extend(verify_saved_outputs(run).errors)
            manifest = json.loads((run / "one_desk_manifest.json").read_text(encoding="utf-8"))
            hook = json.loads((run / "hook_result.json").read_text(encoding="utf-8"))
            if manifest.get("status") != "success" or hook.get("ok") is not True:
                errors.append("Run or hook did not record success")
            hashes = manifest.get("output_sha256", {})
            for name in ("report.md", "verified_report.md", "worksheet.md", "worksheet.json", "persona_output.md"):
                if hashes.get(name) != hashlib.sha256((run / name).read_bytes()).hexdigest():
                    errors.append(f"Missing or incorrect SHA-256: {name}")
            if not (run / "report.md").read_text(encoding="utf-8").startswith("Filings read:"):
                errors.append("Final report does not begin with the filing inventory")
            if not all(hook.get("checks", {}).get(name) == "pass" for name in ("screen.md", "persona_output.md", "verified_report.md", "worksheet.json", "report.md")):
                errors.append("Not every required output has a passing hook check")
        except (OSError, ValueError, TypeError, KeyError) as exc:
            errors.append(f"Malformed acceptance evidence: {type(exc).__name__}")
    return {
        "run_folder": str(run), "ready_for_independent_review": not errors,
        "numeric_claim_count": claims, "files": files, "missing_required": missing,
        "duplicate_outputs": forbidden, "unmapped_files": unmapped,
        "inventory": [{"file": name, **contract.get(name, OPTIONAL_FILES.get(name, {"writer": "requires manual mapping", "reader": "requires manual mapping"}))} for name in files],
        "errors": errors,
        "manual_checks_remaining": ["filing spot-checks", "human diagram arrows", "configuration approval provenance", "independent offline replay"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", nargs="+", type=Path)
    args = parser.parse_args()
    results = [audit(run) for run in args.runs]
    print(json.dumps(results, indent=2))
    raise SystemExit(0 if all(item["ready_for_independent_review"] for item in results) else 1)


if __name__ == "__main__":
    main()
