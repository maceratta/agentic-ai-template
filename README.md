# agentic-ai-template

A Claude Code workspace template for building agentic AI projects with a structured multi-role framework, self-improving skills, and persistent memory.

Clone this repo, open it with Claude Code, and the agent bootstraps itself on first run.

---

## What's included

### Role library — `framework/full-mode/roles/`

39 canonical role definitions across 8 domains:

| Domain | Roles |
|--------|-------|
| Architecture | Backend Architect, Frontend Architect, Principal Architect, System Architect |
| Data Science | Analytics Engineer, Data Engineer, Data Steward, Experimentation Scientist, Feature/Model Scientist, ML Engineer, MLOps/LLMOps Engineer |
| Governance | Red-Team Critic, Release Judge, Security Engineer, Security Reviewer, Self-Review |
| Operations | DevOps Architect, Reliability/SRE, Root-Cause Analyst |
| Product | PM Agent, Product/Problem Owner, Requirements Analyst, Technical Writer |
| Quality | Eval Engineer, Performance Engineer, QA/Test Engineer, Quality Engineer |
| Research | Deep Research Agent, Deep Research |
| Software | Python Expert, Refactoring Expert, Software Engineer Executor |
| Strategy | Business Panel Experts, Learning Guide, Socratic Mentor |

### Preset configurations — `framework/full-mode/configurations.md`

Pre-bundled role sets for common task profiles:

- **Preset A** — Software feature (low/medium risk)
- **Preset B** — Software feature (high risk / production critical)
- **Preset C** — Data science experiment
- **Preset D** — ML system in production
- **Preset E** — Fast emergency patch
- **architecture-split** — Parallel backend/frontend architecture alignment

### Runtime orchestrator — `framework/full-mode/runtime/`

Python scripts for structured multi-role runs with PASS/FAIL gating and subagent plans.

### Skills

- **`skills/self-improving-agent/`** — Captures errors, corrections, and learnings into `.learnings/` for continuous improvement
- **`skills/full-mode-orchestrator/`** — Orchestrates tasks through the full framework with explicit role gates

### Core workspace files

| File | Purpose |
|------|---------|
| `CLAUDE.md` | Session bootstrap — activates the framework automatically |
| `SOUL.md` | Agent identity and principles |
| `AGENTS.md` | Workspace rules, memory conventions, safety |
| `IDENTITY.md` | Agent name, vibe, emoji (filled in on first run) |
| `USER.md` | Human preferences and context (filled in on first run) |
| `MEMORY.md` | Long-term curated memory |
| `HEARTBEAT.md` | Periodic check checklist (optional) |
| `TOOLS.md` | Local environment notes |
| `BOOTSTRAP.md` | First-run conversation guide |

---

## Setup

### 1. Clone the template

```bash
gh repo clone <your-username>/agentic-ai-template my-agent-workspace
cd my-agent-workspace
```

Or use GitHub's "Use this template" button to create a new repo.

### 2. Open with Claude Code

```bash
claude .
```

On first session, Claude detects the placeholder values in `IDENTITY.md` and runs the BOOTSTRAP.md protocol — a short conversation to name the agent and capture your preferences.

### 3. After bootstrap

Claude loads `SOUL.md` → `USER.md` → `AGENTS.md` → `MEMORY.md` at the start of every subsequent session. No manual setup needed.

### 4. Set up the security guard (optional)

The skill guard prevents untrusted skill installations:

```bash
chmod +x scripts/install_skill_guarded.sh scripts/skill_guard.py
```

Review `config/security/skill-guard-rules.json` to configure allowed sources.

---

## How role selection works

For any non-trivial task, Claude names the active roles before responding:

```
Active roles: Product/Problem Owner, Principal Architect, Software Engineer, QA/Test Engineer, Security Reviewer, Release Judge
Preset: A (software-low)
```

For trivial tasks (quick questions, single-file edits), no role activation is needed.

See `framework/full-mode/configurations.md` for the full preset reference.

---

## How self-improvement works

When Claude makes an error, gets corrected, or finds a better approach, it logs to `.learnings/`:

- `.learnings/ERRORS.md` — failed commands, exceptions
- `.learnings/LEARNINGS.md` — corrections, knowledge gaps, best practices
- `.learnings/FEATURE_REQUESTS.md` — requested capabilities

Learnings that prove broadly applicable get promoted to `CLAUDE.md`, `AGENTS.md`, or `SOUL.md`.

---

## Memory structure

```
workspace/
├── MEMORY.md              # Long-term curated memory (main session only)
├── memory/
│   └── YYYY-MM-DD.md      # Daily raw logs
└── .learnings/
    ├── ERRORS.md
    ├── LEARNINGS.md
    └── FEATURE_REQUESTS.md
```

The `memory/` directory is gitignored by default — it's personal context that stays local.

---

## Running a structured task via the runtime

```bash
# Validate role library
python3 framework/full-mode/runtime/run_task.py --validate

# Run a task with a preset
python3 framework/full-mode/runtime/run_task.py \
  --preset software-low \
  --task-file my-task.md \
  --emit-subagent-plan
```

See `framework/full-mode/runtime/subagent-execution.md` for the full reference.

---

## Customising the framework

The framework is designed to be extended:

- **Add a role:** create a new `.md` file under `framework/full-mode/roles/<domain>/` following the pattern in `framework/full-mode/roles/README.md`
- **Add a preset:** edit `framework/full-mode/configurations.md`
- **Add a skill:** create `skills/<skill-name>/SKILL.md` following the spec in `skills/self-improving-agent/assets/SKILL-TEMPLATE.md`
- **Update agent identity:** edit `SOUL.md` and `IDENTITY.md`

---

## License

MIT
