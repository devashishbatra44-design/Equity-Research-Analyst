"""Deterministic guards for joined-desk Markdown outputs."""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from pathlib import Path


REFUSAL = "REFUSE: joined-desk output verification failed"


@dataclass(frozen=True)
class OutputVerification:
    ok: bool
    errors: tuple[str, ...]


def compare_text(candidate: Path, expected: str, label: str) -> OutputVerification:
    """Compare one saved output with its deterministic expected text by line."""

    actual = candidate.read_text(encoding="utf-8", errors="replace")
    actual_lines = actual.splitlines()
    expected_lines = expected.splitlines()
    total = max(len(actual_lines), len(expected_lines))
    for index in range(total):
        actual_line = actual_lines[index] if index < len(actual_lines) else "<missing>"
        expected_line = expected_lines[index] if index < len(expected_lines) else "<missing>"
        if actual_line != expected_line:
            return OutputVerification(
                False,
                (
                    f"{label} line {index + 1}: output differs from the saved pipeline components; "
                    f"expected {expected_line!r}; found {actual_line!r}",
                ),
            )
    return OutputVerification(True, ())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", required=True, type=Path, help="Saved joined-desk run folder")
    parser.add_argument("--report", type=Path, help="Report copy to check; defaults to RUN/report.md")
    parser.add_argument("--screen", type=Path, help="Screen copy to check; defaults to RUN/screen.md")
    parser.add_argument("--persona", type=Path, help="Persona copy to check; defaults to RUN/persona_output.md")
    args = parser.parse_args()

    from .one_desk import verify_saved_outputs

    result = verify_saved_outputs(
        args.run,
        report_path=args.report,
        screen_path=args.screen,
        persona_path=args.persona,
    )
    if result.ok:
        return
    print(REFUSAL, file=sys.stderr)
    for error in result.errors:
        print(f"- {error}", file=sys.stderr)
    raise SystemExit(2)


if __name__ == "__main__":
    main()
