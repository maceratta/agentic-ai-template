# Runtime Ops Cheatsheet

## Validate framework

```bash
python3 framework/full-mode/scripts/validate-role-coverage.py
```

## Run a task with a preset

```bash
python3 framework/full-mode/runtime/run_task.py \
  --preset ml-prod \
  --task-file framework/full-mode/runtime/examples/tasks/TASK-001.md \
  --emit-subagent-plan
```

## Where outputs land

- `framework/full-mode/runtime/runs/<timestamp>-<slug>/report.json`
- `framework/full-mode/runtime/runs/<timestamp>-<slug>/subagent_plan.json` (if enabled)

## Patch loop discipline

1. Read blockers in `report.json`.
2. Patch only blocker scope.
3. Re-run same preset.
4. Repeat until `final_status=PASS`.

## Preset list

- `software-low`
- `ml-prod`
- `research-deep`
- `debug-root-cause`
- `architecture-split`
