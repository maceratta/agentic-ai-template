# Full-Mode Agentic Engineering Framework

Purpose: run high-rigor software + data science work with explicit role ownership, adversarial challenge, measurable quality gates, and model specialization.

## Design principles
- Separate thinking, implementation, verification, and release authority.
- Require objective pass/fail gates before merge/deploy.
- Use model specialization by role (reasoning vs implementation vs review).
- Keep role contracts stable; compose only the roles needed per project.

## Role inventory (full mode)
- Product/Problem Owner
- Principal Architect
- Data Steward
- Data Engineer
- Analytics Engineer
- Feature/Model Scientist
- Experimentation & Causal Inference Scientist
- ML Engineer
- MLOps/LLMOps Engineer
- Software Engineer (Executor)
- QA/Test Engineer
- Eval Engineer
- Performance Engineer
- Security Reviewer
- Reliability/SRE
- Red-Team Critic
- Release Judge

See `roles/` for each role card.

## Core workflow
1) Scoping + acceptance criteria (Product/Problem Owner)
2) Architecture + risk register (Principal Architect)
3) Data/compliance checks (Data Steward)
4) Build plan + implementation (Executor / ML Engineer)
5) Tests + evals + perf + security + reliability checks
6) Red-team challenge and patch loop
7) Release Judge go/no-go

Details: `workflow.md`

## Runtime orchestration
- Runnable runtime is under `runtime/`.
- Use `runtime/run_task.py` with presets.
- Use `--emit-subagent-plan` to generate a role-by-role subagent execution plan.
- Use `runtime/subagent-execution.md` for execution/patch-loop procedure.

## Adaptation model
- Full mode is the superset.
- For each task, instantiate only required roles from the superset.
- Role selection rules and presets: `configurations.md`

## Tool and model routing
- Tool assignment by role: `tools.md`
- Default model routing (recommended):
  - OpenAI: architecture, challenge, cross-role reasoning, release judgment
  - Claude Code: implementation-heavy coding loops
  - Gemini: multimodal/vision or specific media workflows
