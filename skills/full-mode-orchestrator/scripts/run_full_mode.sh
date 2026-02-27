#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 2 ]]; then
  echo "Usage: $0 <preset> <task-file> [extra run_task args...]"
  exit 1
fi

PRESET="$1"
TASK_FILE="$2"
shift 2

python3 framework/full-mode/runtime/run_task.py \
  --preset "$PRESET" \
  --task-file "$TASK_FILE" \
  --emit-subagent-plan \
  "$@"
