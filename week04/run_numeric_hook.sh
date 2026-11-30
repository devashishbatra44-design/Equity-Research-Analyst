#!/bin/sh
set -eu

task_script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
task_repo_root=$(CDPATH= cd -- "$task_script_dir/.." && pwd)

cd "$task_repo_root"
PYTHONPATH=equity_research_crewai/src \
  .venv/bin/python -m equity_research_crewai.numeric_hook_runner
