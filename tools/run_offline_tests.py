"""Run pytest with a startup socket guard; never load repository secrets."""

import os
from pathlib import Path
import subprocess
import sys


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    env = os.environ.copy()
    env["DESK_OFFLINE_TESTS"] = "1"
    env["PYTHONPATH"] = os.pathsep.join(str(path) for path in (root / "tools/ci", root, root / "week01", root / "equity_research_crewai/src"))
    check = subprocess.run(
        [sys.executable, "-c", "import socket; socket.getaddrinfo('example.test', 443)"],
        cwd=root, env=env, capture_output=True, text=True,
    )
    if check.returncode == 0 or "Offline test process attempted a network call" not in check.stderr:
        print("Offline startup guard self-test failed", file=sys.stderr)
        return 2
    args = sys.argv[1:] or ["-q", "-p", "no:cacheprovider", "tests", "week01", "week02", "equity_research_crewai/tests"]
    return subprocess.run([sys.executable, "-m", "pytest", *args], cwd=root, env=env).returncode


if __name__ == "__main__":
    raise SystemExit(main())
