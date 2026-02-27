#!/usr/bin/env bash
# Example adapter for ROLE_CMD_* env vars.
# Expected env:
# - ROLE
# - ROLE_PROMPT_PATH
# - ROLE_OUTPUT_DIR

set -euo pipefail

role="${ROLE:-Unknown}"

# In real usage, replace this with model/tool calls.
cat <<JSON
{
  "role": "${role}",
  "status": "PASS",
  "summary": ["Example adapter ran successfully for ${role}."],
  "evidence": ["Prompt file: ${ROLE_PROMPT_PATH:-n/a}"],
  "blockers": [],
  "next_actions": []
}
JSON
