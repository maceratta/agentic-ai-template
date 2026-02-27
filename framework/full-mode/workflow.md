# Workflow and Gates

## Stage 0 — Intake (must pass)
Owner: Product/Problem Owner
- Define objective, scope, constraints, non-goals.
- Define measurable acceptance criteria.
- Define risk class: low / medium / high.

Gate:
- No coding until acceptance criteria and risk class are explicit.

## Stage 1 — Architecture (must pass)
Owner: Principal Architect
- Produce design proposal with alternatives and tradeoffs.
- Include failure modes and rollback options.
- Include dependency and migration impact.

Challenge:
- Red-Team Critic attacks assumptions before implementation starts.

Gate:
- Architect + Critic alignment on chosen design.

## Stage 2 — Data/ML Readiness (conditional gate)
Owners: Data Steward, Feature/Model Scientist, ML Engineer
- Validate data contracts and lineage.
- Check leakage, bias/compliance constraints, PII handling.
- Define baseline metrics and eval set.

Gate:
- For DS/ML tasks, no training/inference changes without this pass.

## Stage 3 — Implementation
Owners: Software Engineer (Executor), ML Engineer
- Implement only against approved design.
- If scope changes, escalate back to Stage 1.

Gate:
- All changed components documented with test impact.

## Stage 4 — Quality Verification (must pass)
Owners: QA/Test Engineer, Eval Engineer, Performance Engineer, Security Reviewer, Reliability/SRE

Required checks:
- Tests: unit/integration/e2e as applicable.
- Evals: metric thresholds (task-defined).
- Performance: latency/memory/cost budget.
- Security: secrets/dependency/threat checks.
- Reliability: observability, rollout, rollback, failure handling.

Gate:
- All required checks pass, no unresolved critical findings.

## Stage 5 — Adversarial Review + Patch Loop
Owner: Red-Team Critic
- Attempt to break assumptions, edge cases, and safety guarantees.
- Produce concrete blocking findings.

Loop:
- Executor patches.
- Verification reruns deltas.
- Repeat until critical findings are closed.

## Stage 6 — Release Judgment (final gate)
Owner: Release Judge
- Apply rubric:
  - Correctness
  - Robustness
  - Performance/cost
  - Security/compliance
  - Operational readiness

Decision:
- PASS → merge/deploy with rollback plan.
- FAIL → return to Stage 3 or Stage 1 depending on issue class.

## Severity policy
- Critical: block release.
- High: block unless explicit waiver from Product/Problem Owner.
- Medium: may release with tracked follow-up.
- Low: backlog.


## Specialist Tracks (preset-driven)

### Deep Research Track
Owners: Requirements Analyst, Deep Research Agent, Technical Writer, Business Panel Experts, Socratic Mentor
- Use for strategic memos, market/technical synthesis, and decision pre-reads.
- Requires explicit challenge stage before synthesis.

### Root-Cause Debug Track
Owners: Root-Cause Analyst, Refactoring Expert, Software Engineer (Executor)
- Use for incidents and difficult regressions.
- Diagnosis evidence is mandatory before patching.

### Architecture Split Track
Owners: Principal Architect, Backend Architect, Frontend Architect
- Use when UI/API/data boundaries are all changing.
- Requires contract alignment before implementation starts.
