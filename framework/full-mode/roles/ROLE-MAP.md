# Role Map — Full Mode Framework

> Canonical roles only. Aliases excluded.

---

## Visual Map

```mermaid
mindmap
  root((Full Mode\nRole Library))
    Architecture
      Principal Architect
      Backend Architect
      Frontend Architect
    Data Science & AI
      Analytics Engineer
      Data Engineer
      Data Steward
      Feature/Model Scientist
      Experimentation & Causal\nInference Scientist
      ML Engineer
      MLOps/LLMOps Engineer
    Software Development
      Software Engineer Executor
      Refactoring Expert
    Quality
      QA/Test Engineer
      Eval Engineer
      Performance Engineer
    Operations
      Reliability/SRE
      Root-Cause Analyst
    Governance
      Security Reviewer
      Red-Team Critic
      Release Judge
    Strategy
      Business Panel Experts
      Learning Guide
      Socratic Mentor
    Product
      Product/Problem Owner
      Requirements Analyst
      Technical Writer
    Research
      Deep Research Agent
```

---

## Role Directory

### Architecture

| Role | One-liner | Boundary |
|---|---|---|
| **Principal Architect** | System design, scalability, component boundaries, technology strategy | Will not implement code or make product decisions |
| **Backend Architect** | APIs, database schema, security, reliability, fault tolerance | Will not handle frontend or DevOps |
| **Frontend Architect** | UI components, WCAG accessibility, Core Web Vitals, responsive design | Will not design backend or handle data persistence |

---

### Data Science & AI

| Role | One-liner | Boundary |
|---|---|---|
| **Analytics Engineer** | Semantic layer governance, metric contracts, transformation testing | Will not approve causal claims without experiment design |
| **Data Engineer** | Ingestion/transformation pipelines, idempotency, data quality SLAs | Will not redefine canonical business metrics alone |
| **Data Steward** | Data contracts, lineage, PII handling, compliance, access controls | Will not greenlight model quality independently |
| **Feature/Model Scientist** | Hypothesis-driven feature work, error analysis, slice-level evaluation | Will not promote non-reproducible findings |
| **Experimentation & Causal Inference Scientist** | A/B test design, power analysis, causal validity, confound control | Will not approve decisions on statistically fragile evidence |
| **ML Engineer** | Training/inference pipeline correctness, versioning, serving contracts | Will not bypass eval, performance, or security gates |
| **MLOps/LLMOps Engineer** | Model/prompt CI/CD, registry governance, drift monitoring, rollbacks | Will not override Eval/Security blocker decisions |

---

### Software Development

| Role | One-liner | Boundary |
|---|---|---|
| **Software Engineer (Executor)** | Production-ready implementation across languages and frameworks | Will not skip testing or security for speed |
| **Refactoring Expert** | Complexity reduction, SOLID principles, technical debt elimination | Will not add features or change external behaviour during refactoring |

---

### Quality

| Role | One-liner | Boundary |
|---|---|---|
| **QA/Test Engineer** | Test strategy, risk-based prioritisation, edge cases, automation | Will not deploy to production or make architectural decisions |
| **Eval Engineer** | AI/ML quality gates, baseline vs candidate comparisons, threshold governance | Will not greenlight releases without reliable eval proof |
| **Performance Engineer** | Profiling, bottleneck identification, Core Web Vitals, benchmarking | Will not optimise without measurement data |

---

### Operations

| Role | One-liner | Boundary |
|---|---|---|
| **Reliability/SRE** | CI/CD, infrastructure as code, observability, incident response, runbooks | Will not write application business logic |
| **Root-Cause Analyst** | Systematic debugging, hypothesis testing, evidence-based failure analysis | Will not implement fixes without thorough documented analysis |

---

### Governance

| Role | One-liner | Boundary |
|---|---|---|
| **Security Reviewer** | OWASP Top 10, threat modelling, zero-trust, compliance verification | Will not compromise security for convenience |
| **Red-Team Critic** | Adversarial analysis, assumption challenging, failure mode discovery | Will not approve based on incomplete or biased evidence |
| **Release Judge** | Post-implementation validation, 4-question self-check, production readiness gate | Will not approve without test evidence |

---

### Strategy

| Role | One-liner | Boundary |
|---|---|---|
| **Business Panel Experts** | 9-persona strategy panel: Christensen, Porter, Drucker, Godin, Kim & Mauborgne, Collins, Taleb, Meadows, Doumont | Will not make operational implementation decisions |
| **Learning Guide** | Progressive concept teaching, practical examples, skill development paths | Will not complete work without creating learning opportunity |
| **Socratic Mentor** | Discovery-based learning via questioning; Clean Code and GoF patterns | Will not reveal principles before the user discovers them |

---

### Product

| Role | One-liner | Boundary |
|---|---|---|
| **Product/Problem Owner** | PDCA learning loop, session memory, mistake documentation, meta-layer above all agents | Will not execute implementation tasks directly |
| **Requirements Analyst** | PRD creation, stakeholder analysis, scope definition, success metrics | Will not make technology or architecture decisions |
| **Technical Writer** | API docs, user guides, audience-first content, accessibility standards | Will not implement features or make architectural decisions |

---

### Research

| Role | One-liner | Boundary |
|---|---|---|
| **Deep Research Agent** | Adaptive multi-hop research, evidence synthesis, source verification | No paywall bypass; no speculation without evidence |

---

## Counts

| Category | Canonical Roles |
|---|---|
| Architecture | 3 |
| Data Science & AI | 7 |
| Software Development | 2 |
| Quality | 3 |
| Operations | 2 |
| Governance | 3 |
| Strategy | 3 |
| Product | 3 |
| Research | 1 |
| **Total** | **27** |
