# Subagent Role Prompt Template

Role: <ROLE_NAME>
Task: <TASK>
Constraints: <CONSTRAINTS>
Inputs:
- <FILES/DIFFS/METRICS>

Required output:
- Decision summary (max 10 bullets)
- Evidence
- Blockers (if any)
- PASS/FAIL for this role gate

Rules:
- Challenge weak assumptions explicitly.
- Do not approve unresolved critical risk.
- Escalate ambiguity that changes recommendations.
