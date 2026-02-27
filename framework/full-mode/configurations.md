# Role Configurations by Task Type

## How specific are role definitions?
- Role cards are specific on:
  - mission
  - decisions owned
  - required outputs
  - handoff contracts
  - anti-patterns
- Role cards are intentionally generic on domain internals so they are reusable across projects.

## How configuration works
- Start from full role inventory.
- Select roles by task profile.
- Keep mandatory gates even when roles are merged.

## Preset A — Software Feature (low/medium risk)
Use:
- Product/Problem Owner
- Principal Architect
- Software Engineer
- QA/Test Engineer
- Performance Engineer
- Security Reviewer
- Release Judge
Optional:
- Red-Team Critic (recommended)

## Preset B — Software Feature (high risk / production critical)
Use all in Preset A plus:
- Reliability/SRE
- Red-Team Critic (mandatory)

## Preset C — Data Science Experiment
Use:
- Product/Problem Owner
- Data Steward
- Data Engineer
- Analytics Engineer
- Feature/Model Scientist
- Experimentation & Causal Inference Scientist
- Eval Engineer
- Performance Engineer
- Security Reviewer
- Release Judge
Optional:
- Principal Architect
- ML Engineer
- MLOps/LLMOps Engineer

## Preset D — ML System / Model in Production
Use:
- Product/Problem Owner
- Principal Architect
- Data Steward
- Data Engineer
- Analytics Engineer
- Feature/Model Scientist
- Experimentation & Causal Inference Scientist
- ML Engineer
- MLOps/LLMOps Engineer
- QA/Test Engineer
- Eval Engineer
- Performance Engineer
- Security Reviewer
- Reliability/SRE
- Red-Team Critic
- Release Judge

## Preset E — Fast emergency patch
Use minimum roles:
- Product/Problem Owner
- Software Engineer
- QA/Test Engineer
- Security Reviewer
- Release Judge
Then run deferred full review post-release.

## Role merging rules
- One agent may hold multiple roles only if no conflict of interest:
  - Never merge Executor and Release Judge.
  - Prefer separate Critic from Architect.
  - Keep Security review independent when possible.

## Subagent strategy
- Parallelize independent checks:
  - test/eval/perf/security can run in parallel.
- Serialize dependent decisions:
  - architecture before implementation,
  - final judgment after all checks.


## Cross-cutting optional role
- Socratic Mentor: use during problem framing, architecture trade-off debates, and pre-decision challenge rounds.
