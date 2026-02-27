# Subagent Execution

This runtime now supports generating a concrete subagent execution plan.

## 1) Build run + emit plan

```bash
python framework/full-mode/runtime/run_task.py \
  --preset ml-prod \
  --task-file framework/full-mode/runtime/examples/tasks/TASK-001.md \
  --emit-subagent-plan
```

Output includes `subagent_plan.json` with one entry per role:
- role name
- role prompt path
- role output path
- suggested subagent label

## 2) Execute with dedicated subagents

Execution policy (assistant-level orchestration):
- Spawn one subagent per role.
- Give each subagent only its role prompt and relevant task context.
- Require JSON output matching `schema/role_output.schema.json`.
- Write each output to `output_path`.

## 3) Re-run gate evaluation

After role outputs are written, re-run:

```bash
python framework/full-mode/runtime/run_task.py \
  --preset <same-preset> \
  --task-file <same-task-file> \
  --run-dir framework/full-mode/runtime/runs
```

The runtime will read existing role output files and compute gate status.

## 4) Patch loop

For any FAIL/BLOCKED gate:
- Spawn patch subagents for failing roles.
- Update only failing role outputs.
- Re-evaluate until PASS or budget/time cap.

## Notes
- This keeps role ownership strict and auditable.
- Never merge Executor and Release Judge in the same subagent role.
