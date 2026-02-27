#!/usr/bin/env python3
"""
Convert subagent_plan.json into spawn-task prompts.
These prompts are consumed by a subagent orchestrator (assistant-level tool call).
"""
import json
from pathlib import Path
import argparse


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    plan = json.loads(Path(args.plan).read_text())
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    for role in plan["roles"]:
        txt = f"""Role execution task.

Role: {role['role']}
Read role prompt file:
{role['prompt_path']}

Produce JSON output matching role_output schema and write to:
{role['output_path']}

Rules:
- Keep decisions evidence-based.
- Set status PASS/FAIL/BLOCKED/PENDING.
- Include concrete blockers and next_actions.
"""
        fname = out_dir / f"spawn-{role['recommended_label']}.txt"
        fname.write_text(txt)

    print(f"Generated {len(plan['roles'])} spawn task files in {out_dir}")


if __name__ == "__main__":
    main()
