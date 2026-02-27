#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Any, List

from gates import evaluate_gate, evaluate_release

ROOT = Path(__file__).resolve().parent
PRESETS_PATH = ROOT / "presets.json"
ROLE_PROMPT_TEMPLATE_PATH = ROOT.parent / "prompts" / "subagent-role-template.md"


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def env_role_key(role: str) -> str:
    return re.sub(r"[^A-Z0-9]+", "_", role.upper()).strip("_")


def parse_task_file(path: Path) -> Dict[str, Any]:
    txt = path.read_text(encoding="utf-8")

    # Try JSON fenced block first
    m = re.search(r"```json\s*(\{.*?\})\s*```", txt, re.S)
    if m:
        return json.loads(m.group(1))

    # fallback: simple markdown parser
    title = "Untitled task"
    objective = ""
    constraints: List[str] = []
    acceptance: List[str] = []

    lines = txt.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("# ") and title == "Untitled task":
            title = line[2:].strip()
        if line.lower().startswith("objective:"):
            objective = line.split(":", 1)[1].strip()

    section = None
    for line in lines:
        l = line.strip()
        if l.lower().startswith("## constraints"):
            section = "constraints"
            continue
        if l.lower().startswith("## acceptance"):
            section = "acceptance"
            continue
        if l.startswith("## "):
            section = None
            continue
        if l.startswith("- "):
            if section == "constraints":
                constraints.append(l[2:].strip())
            if section == "acceptance":
                acceptance.append(l[2:].strip())

    return {
        "title": title,
        "objective": objective,
        "constraints": constraints,
        "acceptance_criteria": acceptance,
    }


def load_presets() -> Dict[str, Any]:
    return json.loads(PRESETS_PATH.read_text(encoding="utf-8"))["presets"]


def render_role_prompt(role: str, task: Dict[str, Any]) -> str:
    base = ROLE_PROMPT_TEMPLATE_PATH.read_text(encoding="utf-8")
    constraints = "\n".join(f"- {c}" for c in task.get("constraints", [])) or "- None"
    text = base.replace("<ROLE_NAME>", role)
    text = text.replace("<TASK>", f"{task.get('title','')} | {task.get('objective','')}")
    text = text.replace("<CONSTRAINTS>", constraints)
    text = text.replace("<FILES/DIFFS/METRICS>", "task file + project context")
    return text


def try_auto_run(role: str, prompt_path: Path, outputs_dir: Path) -> Dict[str, Any]:
    cmd = os.getenv(f"ROLE_CMD_{env_role_key(role)}")
    if not cmd:
        return {
            "role": role,
            "status": "PENDING",
            "summary": ["No auto command configured for role."],
            "blockers": ["Set ROLE_CMD_<ROLE> env var to enable automation."]
        }

    env = os.environ.copy()
    env["ROLE"] = role
    env["ROLE_PROMPT_PATH"] = str(prompt_path)
    env["ROLE_OUTPUT_DIR"] = str(outputs_dir)

    proc = subprocess.run(cmd, shell=True, text=True, capture_output=True, env=env)
    if proc.returncode != 0:
        return {
            "role": role,
            "status": "BLOCKED",
            "summary": ["Auto command failed."],
            "blockers": [proc.stderr.strip() or f"Exit code {proc.returncode}"]
        }
    try:
        obj = json.loads(proc.stdout)
        obj.setdefault("role", role)
        return obj
    except Exception:
        return {
            "role": role,
            "status": "BLOCKED",
            "summary": ["Auto command returned non-JSON output."],
            "blockers": [proc.stdout[:400] if proc.stdout else "Empty output"]
        }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--preset", required=True)
    ap.add_argument("--task-file", required=True)
    ap.add_argument("--run-dir", default=str(ROOT / "runs"))
    ap.add_argument("--auto", action="store_true", help="Run role commands if configured via ROLE_CMD_* env vars")
    ap.add_argument("--emit-subagent-plan", action="store_true", help="Emit subagent_plan.json for subagent orchestration")
    args = ap.parse_args()

    presets = load_presets()
    if args.preset not in presets:
        raise SystemExit(f"Unknown preset: {args.preset}")

    task_file = Path(args.task_file)
    task = parse_task_file(task_file)

    run_id = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S") + "-" + slug(task.get("title", "task"))[:48]
    run_root = Path(args.run_dir) / run_id
    prompts_dir = run_root / "prompts"
    outputs_dir = run_root / "outputs"
    run_root.mkdir(parents=True, exist_ok=True)
    prompts_dir.mkdir(exist_ok=True)
    outputs_dir.mkdir(exist_ok=True)

    preset = presets[args.preset]
    role_outputs: Dict[str, dict] = {}

    for role in preset["roles"]:
        prompt = render_role_prompt(role, task)
        prompt_path = prompts_dir / f"{slug(role)}.md"
        prompt_path.write_text(prompt, encoding="utf-8")

        out_path = outputs_dir / f"{slug(role)}.json"
        if out_path.exists():
            role_outputs[role] = json.loads(out_path.read_text(encoding="utf-8"))
            continue

        if args.auto:
            role_outputs[role] = try_auto_run(role, prompt_path, outputs_dir)
        else:
            role_outputs[role] = {
                "role": role,
                "status": "PENDING",
                "summary": ["Awaiting role execution output."],
                "blockers": ["Manual or automated role execution not yet provided."]
            }
        out_path.write_text(json.dumps(role_outputs[role], indent=2), encoding="utf-8")

    gate_results = []
    for g in preset["gates"]:
        status, details = evaluate_gate(g["name"], g["required_roles"], role_outputs)
        gate_results.append({"gate": g["name"], "status": status, "details": details})

    final_status = evaluate_release(gate_results)
    next_actions = []
    if final_status != "PASS":
        for role, out in role_outputs.items():
            for b in out.get("blockers", []):
                next_actions.append(f"{role}: {b}")

    report = {
        "run_id": run_id,
        "preset": args.preset,
        "task": task,
        "gate_results": gate_results,
        "final_status": final_status,
        "next_actions": next_actions[:25],
        "artifacts": {
            "run_root": str(run_root),
            "prompts_dir": str(prompts_dir),
            "outputs_dir": str(outputs_dir)
        }
    }

    subagent_plan_path = None
    if args.emit_subagent_plan:
        plan = {
            "run_id": run_id,
            "preset": args.preset,
            "roles": []
        }
        for role in preset["roles"]:
            plan["roles"].append({
                "role": role,
                "prompt_path": str((prompts_dir / f"{slug(role)}.md").resolve()),
                "output_path": str((outputs_dir / f"{slug(role)}.json").resolve()),
                "recommended_label": f"role-{slug(role)}-{run_id[:15]}"
            })
        subagent_plan_path = run_root / "subagent_plan.json"
        subagent_plan_path.write_text(json.dumps(plan, indent=2), encoding="utf-8")

    report_path = run_root / "report.json"
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    out = {"report": str(report_path), "final_status": final_status}
    if subagent_plan_path:
        out["subagent_plan"] = str(subagent_plan_path)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
