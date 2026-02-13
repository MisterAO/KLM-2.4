# 🧬 Agentic Git + Documentation Sync ("Vibe-Coding")

> **Purpose:** Force strict version control + docs sync so the repo remains the single source of truth
> **SOP ID:** WORKFLOW-AGENTIC-GIT-DOC-SYNC
> **Owner:** OpenCode (AGT-002)
> **Version:** 1.0.0
> **Last Updated:** 2026-02-11
> **Status:** PRODUCTION

---

## Core Rules (Non-Negotiable)

### 1) Atomic Feature Branching

- **Action:** For every new feature, refactor, or experimental "vibe", create a new branch from `v2.1`.
- **Command (example):**
  - `git checkout v2.1`
  - `git pull`
  - `git checkout -b feature/brief-description`
- **Goal:** Isolate experiments so the `v2.1` baseline stays clean.

**Enforcement:** pre-commit blocks committing code while on `v2.1` (or `main`).

---

### 2) The "Twin-Commit" Requirement

- **Action:** You are prohibited from committing code/config without updating relevant documentation.
- **Validation:** Any commit that includes code/config changes must also include at least one `.md` file change.
- **Commit Message Format (required for code commits):**
  - `feat(scope): brief description | docs updated`

**Enforcement:** pre-commit blocks code commits missing `.md` updates, and commit-msg validates the message.

---

### 3) Automatic Post-Commit Index Refresh

- **Action:** After every successful commit, trigger an LCI refresh.
- **Goal:** Internal search reflects the literal current state.

**Implementation:** a `post-commit` hook runs:
- `npx lci status`
- `npx lci list`

**Opt-out (rare):** set `KLM_SKIP_LCI_REFRESH=1` for that session and document the deviation.

---

### 4) Pull Request (PR) Handover

- **Action:** When a task is "done", do not merge locally. Open a PR.
- **Requirement:** Include a "Vibe Summary" of what changed and why.
- **Goal:** Prevent architectural drift; enable a high-reasoning review before integration.

**Implementation:** `.github/pull_request_template.md` requires the summary sections.

---

## Setup (One-Time)

### Install pre-commit hooks

```bash
pre-commit install
pre-commit install --hook-type commit-msg
```

### Install the post-commit hook (LCI refresh)

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/install_git_hooks.ps1
```

---

## Operating Procedure (Every Work Item)

1. **Branch:** create `feature/...` from `v2.1`.
2. **Build the change.**
3. **Update docs in the same work item** (README, SOPs, API docs, session logs, tracker).
4. **Commit:**
   - `git add -A`
   - `git commit -m "feat(scope): ... | docs updated"`
5. **Index refresh:** post-commit hook runs automatically.
6. **Push + PR:** open PR using the template; include Vibe Summary.

---

## Failure Modes

### Commit blocked: "code changes require docs"

- Add/update at least one `.md` file in the same commit.
- If genuinely not applicable, log a deviation in `DEVIATIONS.md` and use a docs-only follow-up commit immediately.

### Commit blocked: "no code commits on v2.1/main"

- Create a feature branch from `v2.1` and commit there.

### Index refresh fails

- Run manually: `npx lci status` then `npx lci list`.
- If still failing, follow `40-SOPs/Phase-2-God-Tier/09-Code-Index-MCP.md`.

---

## v1.0.0 - 2026-02-11

### Added
- Atomic branching requirement from `v2.1`
- Twin-commit enforcement (code + docs)
- Post-commit LCI refresh hook guidance
- PR handover template + Vibe Summary requirement
