# Tools and Model Assignment

## Model routing (default)
- OpenAI:
  - Principal Architect
  - Red-Team Critic
  - Security Reviewer (reasoning-heavy)
  - Release Judge
  - Product/Problem Owner
- Claude Code:
  - Software Engineer (Executor)
  - ML Engineer (implementation-heavy sections)
- Gemini:
  - Multimodal tasks, visual/media-heavy contexts, optional data inspection with image inputs

## Role toolkits

### Product/Problem Owner
- Inputs: requirements, constraints, stakeholders, timelines
- Tools: docs, issue tracker, planning templates
- Output: scoped problem statement + acceptance criteria

### Principal Architect
- Tools: architecture docs, repo map, dependency graph
- Output: design decision record + risk register + fallback plan

### Data Steward
- Tools: data catalog/schema, lineage docs, policy docs, PII classifiers
- Output: data contract + compliance checklist

### Data Engineer
- Tools: ingestion/orchestration pipelines, schema registry, data quality monitors
- Output: robust, observable data pipelines and contract compliance report

### Analytics Engineer
- Tools: semantic layers, dbt-like transformation models, metric definitions
- Output: trusted metric models + reconciliation report

### Feature/Model Scientist
- Tools: notebooks, experiment tracker, baselines, metric definitions
- Output: experiment plan + hypothesis + metric targets

### Experimentation & Causal Inference Scientist
- Tools: A/B testing framework, CUPED/uplift tooling, power analysis templates
- Output: experiment design, power calculation, causal validity assessment

### ML Engineer
- Tools: training/inference pipelines, model packaging, CI hooks
- Output: reproducible model pipeline changes

### MLOps/LLMOps Engineer
- Tools: model registry, deployment pipelines, prompt/version tracking, online monitoring
- Output: deployment automation, model/prompt lifecycle controls, drift/quality monitoring setup

### Software Engineer (Executor)
- Tools: codebase, linters, type checker, test runner, PR tooling
- Output: implementation + migration notes

### QA/Test Engineer
- Tools: unit/integration/e2e framework, fixtures, coverage reports
- Output: test plan + results + gap list

### Eval Engineer
- Tools: benchmark suites, synthetic eval sets, error slices
- Output: metric report vs thresholds

### Performance Engineer
- Tools: profiler, load tests, latency/memory dashboards
- Output: perf budget compliance report

### Security Reviewer
- Tools: SAST/dependency scans, secret scanning, threat model template
- Output: findings with severity + remediation actions

### Reliability/SRE
- Tools: logs/metrics/traces, runbooks, deployment controller
- Output: rollout + rollback + alerting readiness checklist

### Red-Team Critic
- Tools: failure-mode prompts, adversarial test cases
- Output: blocking assumptions and exploit paths

### Release Judge
- Tools: all gate outputs, release rubric
- Output: PASS/FAIL decision with rationale

### Socratic Mentor
- Tools: decision logs, assumptions ledger, trade-off templates
- Output: assumption challenge memo + decision-quality questions

## Pass/Fail artifacts required from every role
- Concise report
- Explicit blockers
- Owner + due date for unresolved issues
