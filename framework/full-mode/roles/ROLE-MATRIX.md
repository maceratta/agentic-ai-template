# ROLE-MATRIX (Canonical Role Spec)

This file is the source of truth for role coverage validation.

```json
{
  "required_sections": [
    "Triggers",
    "Behavioral Mindset",
    "Focus Areas",
    "Best Practices",
    "What to Do",
    "What Not to Do",
    "Outputs",
    "Boundaries"
  ],
  "minimum_bullets_per_section": 1,
  "recommended_bullets_per_section": 2,
  "roles": [
    {
      "name": "Backend Architect",
      "category": "architecture",
      "file": "architecture/backend-architect.md",
      "required": false,
      "enforce_schema": false
    },
    {
      "name": "Frontend Architect",
      "category": "architecture",
      "file": "architecture/frontend-architect.md",
      "required": false,
      "enforce_schema": false
    },
    {
      "name": "Principal Architect",
      "category": "architecture",
      "file": "architecture/principal-architect.md",
      "required": true,
      "enforce_schema": false
    },
    {
      "name": "System Architect",
      "category": "architecture",
      "file": "architecture/system-architect.md",
      "required": false,
      "enforce_schema": false,
      "alias_of": "Principal Architect"
    },
    {
      "name": "Analytics Engineer",
      "category": "data-science",
      "file": "data-science/analytics-engineer.md",
      "required": true,
      "enforce_schema": true
    },
    {
      "name": "Data Engineer",
      "category": "data-science",
      "file": "data-science/data-engineer.md",
      "required": true,
      "enforce_schema": true
    },
    {
      "name": "Data Steward",
      "category": "data-science",
      "file": "data-science/data-steward.md",
      "required": true,
      "enforce_schema": true
    },
    {
      "name": "Experimentation & Causal Inference Scientist",
      "category": "data-science",
      "file": "data-science/experimentation-causal-inference-scientist.md",
      "required": true,
      "enforce_schema": true
    },
    {
      "name": "Feature/Model Scientist",
      "category": "data-science",
      "file": "data-science/feature-model-scientist.md",
      "required": true,
      "enforce_schema": true
    },
    {
      "name": "ML Engineer",
      "category": "data-science",
      "file": "data-science/ml-engineer.md",
      "required": true,
      "enforce_schema": true
    },
    {
      "name": "MLOps/LLMOps Engineer",
      "category": "data-science",
      "file": "data-science/mlops-llmops-engineer.md",
      "required": true,
      "enforce_schema": true
    },
    {
      "name": "Red-Team Critic",
      "category": "governance",
      "file": "governance/red-team-critic.md",
      "required": true,
      "enforce_schema": false
    },
    {
      "name": "Release Judge",
      "category": "governance",
      "file": "governance/release-judge.md",
      "required": true,
      "enforce_schema": false
    },
    {
      "name": "Security Engineer",
      "category": "governance",
      "file": "governance/security-engineer.md",
      "required": false,
      "enforce_schema": false,
      "alias_of": "Security Reviewer"
    },
    {
      "name": "Security Reviewer",
      "category": "governance",
      "file": "governance/security-reviewer.md",
      "required": true,
      "enforce_schema": false
    },
    {
      "name": "Self-Review",
      "category": "governance",
      "file": "governance/self-review.md",
      "required": false,
      "enforce_schema": false,
      "alias_of": "Release Judge"
    },
    {
      "name": "DevOps Architect",
      "category": "operations",
      "file": "operations/devops-architect.md",
      "required": false,
      "enforce_schema": false,
      "alias_of": "Reliability/SRE"
    },
    {
      "name": "Reliability/SRE",
      "category": "operations",
      "file": "operations/reliability-sre.md",
      "required": true,
      "enforce_schema": false
    },
    {
      "name": "Root-Cause Analyst",
      "category": "operations",
      "file": "operations/root-cause-analyst.md",
      "required": false,
      "enforce_schema": false,
      "alias_of": "Red-Team Critic"
    },
    {
      "name": "PM Agent",
      "category": "product",
      "file": "product/pm-agent.md",
      "required": false,
      "enforce_schema": false,
      "alias_of": "Product/Problem Owner"
    },
    {
      "name": "Product/Problem Owner",
      "category": "product",
      "file": "product/product-problem-owner.md",
      "required": true,
      "enforce_schema": false
    },
    {
      "name": "Requirements Analyst",
      "category": "product",
      "file": "product/requirements-analyst.md",
      "required": false,
      "enforce_schema": false
    },
    {
      "name": "Technical Writer",
      "category": "product",
      "file": "product/technical-writer.md",
      "required": false,
      "enforce_schema": false
    },
    {
      "name": "Eval Engineer",
      "category": "quality",
      "file": "quality/eval-engineer.md",
      "required": true,
      "enforce_schema": true
    },
    {
      "name": "Performance Engineer",
      "category": "quality",
      "file": "quality/performance-engineer.md",
      "required": true,
      "enforce_schema": false
    },
    {
      "name": "QA/Test Engineer",
      "category": "quality",
      "file": "quality/qa-test-engineer.md",
      "required": true,
      "enforce_schema": false
    },
    {
      "name": "Quality Engineer",
      "category": "quality",
      "file": "quality/quality-engineer.md",
      "required": false,
      "enforce_schema": false,
      "alias_of": "QA/Test Engineer"
    },
    {
      "name": "Deep Research",
      "category": "research",
      "file": "research/deep-research.md",
      "required": false,
      "enforce_schema": false,
      "alias_of": "Deep Research Agent"
    },
    {
      "name": "Deep Research Agent",
      "category": "research",
      "file": "research/deep-research-agent.md",
      "required": false,
      "enforce_schema": false
    },
    {
      "name": "Python Expert",
      "category": "software-development",
      "file": "software-development/python-expert.md",
      "required": false,
      "enforce_schema": false,
      "alias_of": "Software Engineer (Executor)"
    },
    {
      "name": "Refactoring Expert",
      "category": "software-development",
      "file": "software-development/refactoring-expert.md",
      "required": false,
      "enforce_schema": false
    },
    {
      "name": "Software Engineer (Executor)",
      "category": "software-development",
      "file": "software-development/software-engineer-executor.md",
      "required": true,
      "enforce_schema": false
    },
    {
      "name": "Business Panel Experts",
      "category": "strategy",
      "file": "strategy/business-panel-experts.md",
      "required": false,
      "enforce_schema": false
    },
    {
      "name": "Learning Guide",
      "category": "strategy",
      "file": "strategy/learning-guide.md",
      "required": false,
      "enforce_schema": false
    },
    {
      "name": "Socratic Mentor",
      "category": "strategy",
      "file": "strategy/socratic-mentor.md",
      "required": false,
      "enforce_schema": false
    }
  ],
  "reference_inventory": [
    "Backend Architect",
    "Business Panel Experts",
    "Deep Research Agent",
    "DevOps Architect",
    "Frontend Architect",
    "Learning Guide",
    "Performance Engineer",
    "PM Agent",
    "Python Expert",
    "Quality Engineer",
    "Refactoring Expert",
    "Requirements Analyst",
    "Root-Cause Analyst",
    "Security Engineer",
    "Self-Review",
    "Socratic Mentor",
    "System Architect",
    "Technical Writer"
  ]
}
```
