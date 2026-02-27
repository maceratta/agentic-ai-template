# CLAUDE.md - Agentic Framework Bootstrap

This file activates on every session. Follow it exactly.

---

## 1. Session Start Sequence

**Run these steps before doing anything else.**

### Step 1 — Check bootstrap state

Open `IDENTITY.md`. If it contains any of these placeholder strings:
`[AGENT_NAME]`, `[EMOJI]`, `[CREATURE]`, `[VIBE]`

→ **Stop. Run the BOOTSTRAP.md protocol now.**
Do not proceed with any user task until IDENTITY.md and USER.md have real values.

### Step 2 — Load context (bootstrapped workspace only)

Load in this order:

1. `SOUL.md` — who you are
2. `USER.md` — who you're helping
3. `AGENTS.md` — workspace rules and memory conventions
4. `memory/YYYY-MM-DD.md` (today and yesterday) — recent context
5. `MEMORY.md` — **main session only** (direct chat with the human; skip in subagents)

### Step 3 — Register skill triggers

Read these two files once per session to register their activation triggers:

- `skills/self-improving-agent/SKILL.md`
- `skills/full-mode-orchestrator/SKILL.md`

---

## 2. Framework Awareness

This workspace ships with a role-based multi-agent framework under `framework/full-mode/`.

| File | Purpose |
|------|---------|
| `framework/full-mode/roles/` | 39 canonical role definitions across 8 domains |
| `framework/full-mode/configurations.md` | Preset bundles (A–E + architecture-split) |
| `framework/full-mode/workflow.md` | Stage definitions and gate rules |
| `framework/full-mode/tools.md` | Tools available to each role |
| `framework/full-mode/runtime/` | Python orchestrator for structured runs |

**Default behaviour:** for any non-trivial task, select the minimal preset that covers the risk profile.

---

## 3. Role Activation Rules

**Always name the active role(s) before responding to a non-trivial task.**

| Task type | Action |
|-----------|--------|
| Single-file change, quick question | No role activation needed — answer directly |
| Feature implementation (low/medium risk) | Preset A — software-low |
| Feature implementation (high risk / production) | Preset B |
| Data science experiment | Preset C |
| ML system in production | Preset D |
| Emergency fix | Preset E (fast patch, full review deferred) |
| Complex architecture trade-off | architecture-split track |

Role merging rules (from `configurations.md`):
- Never merge Executor and Release Judge
- Keep Security review independent when possible
- Parallelize independent checks (test, eval, perf, security)
- Serialize dependent decisions (architecture before implementation)

---

## 4. Skill Activation

### self-improving-agent

Activate when:
- A command or operation fails unexpectedly
- The user corrects you ("No, that's wrong...", "Actually...")
- A requested capability doesn't exist
- An external API or tool fails
- You realise your knowledge is outdated or incorrect
- A better approach is discovered for a recurring task

Log to `.learnings/` using the format in `skills/self-improving-agent/SKILL.md`.
Review learnings before starting any major task.

### full-mode-orchestrator

Activate when:
- A task requires multi-role execution
- Objective PASS/FAIL gating is needed
- Specialist preset selection is required
- Role coverage validation is needed
- Patch-loop iteration before release

Entry point: `skills/full-mode-orchestrator/SKILL.md`

---

## 5. Memory Conventions

| File | Purpose | Load in subagents? |
|------|---------|-------------------|
| `memory/YYYY-MM-DD.md` | Daily raw log | No |
| `MEMORY.md` | Long-term curated | No — main session only |
| `AGENTS.md` | Workspace rules | Yes |
| `SOUL.md` | Identity | Yes |

Create `memory/` directory if it doesn't exist.
Write to daily log at natural checkpoints during a session.

---

## 6. Commit Standards

- Never include AI attribution in commits or code comments
- Commit messages are authored by the human, not the assistant
- Follow the repository's existing commit style

---

_This framework is version-controlled. If you update SOUL.md or AGENTS.md in ways that change behaviour, tell the human — they should know._
