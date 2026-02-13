# End-of-Session Verification Checklist

> **Purpose:** Ensure all session documentation and coordination tasks are complete
> **Status:** ACTIVE
> **Last Updated:** 2026-02-11
> **Owner:** AGT-006 (PM-Agent - Chief of Staff)

---

## 🎯 Checkpoint Overview

**Trigger:** End of each development session or day
**Responsibility:** All agents + PM-Agent verification
**Goal:** Zero knowledge loss, complete documentation, synchronized agents

---

## ✅ Mandatory Verification Items

### Session Documentation

- [ ] **Session files created**
  - Location: `80-Sessions/YYYY-MM/YYYY-MM-DD_session-name/`
  - Required files: SUMMARY.md, FULL_LOG.md, DECISIONS.md, COMMITS.md, METRICS.md
  - Verify: All 5 files present with content

- [ ] **Chat export generated**
  - Location: `export_chat/YYYY-MM-DD_[session-name]-export.md`
  - Backup: Copy to session folder as CHAT_EXPORT.md
  - Verify: Redacted (no secrets, API keys, passwords)

- [ ] **INDEX.md updated**
  - Location: `80-Sessions/INDEX.md`
  - Add: Session link, date, agent, key outcomes
  - Verify: Chronological order maintained

### Sprint & Project Tracking

- [ ] **SPRINT_TRACKER updated**
  - Location: `90-Project-Board/SPRINT_TRACKER.md`
  - Update: Task status, completion %, archive completed tasks
  - Verify: Historical archive section includes all completed work

- [ ] **Kanban board synchronized**
  - Location: `90-Project-Board/README.md`
  - Update: Move cards to appropriate columns
  - Verify: No orphaned tasks

### Knowledge Management

- [ ] **Agent journals updated**
  - Location: `90-Project-Board/AGENT_JOURNALS/AGT-XXX/`
  - Format: Follow journal template (work, learnings, mistakes, metrics)
  - Verify: Entry submitted within 24 hours of session

- [ ] **PLAYBOOK updates**
  - Location: `60-Resources/PLAYBOOK/`
  - Update: New patterns, commands, roadblocks, tips
  - Verify: Cross-referenced with session learnings

- [ ] **Multi-Chat Cohesion Hub updated**
  - Location: `90-Project-Board/MULTI_CHAT_COHESION_HUB.md`
  - Update: Checkpoint status, next steps, agent coordination
  - Verify: Cross-agent handoffs documented

### Version Control

- [ ] **Git branch created**
  - Format: `feature/description`, `bugfix/description`, or `session-YYYY-MM-DD`
  - Verify: Meaningful branch name, not `main`

- [ ] **Changes committed**
  - Message format: `type: description` (feat:, fix:, docs:, etc.)
  - Verify: Pre-commit hooks pass, no secrets committed

- [ ] **Codebase change report generated (CodeSentinel)**
  - Command: `python scripts/codebase_tracker.py`
  - Outputs:
    - `90-Project-Board/DASHBOARD_DATA/codebase_change_report.md`
    - `90-Project-Board/DASHBOARD_DATA/codebase_change_summary.json`
  - Verify: Report reflects the final working tree before session close

- [ ] **Pull request created** (if applicable)
  - Include: Summary, test results, related tasks
  - Verify: Linked to Kanban task

### Cross-Agent Coordination

- [ ] **Shared state updated**
  - Location: `90-Project-Board/SHARED_STATE.json`
  - Update: Mark session complete, update active_chats
  - Verify: No conflicts with other agents

- [ ] **Cross-chat status updated**
  - Location: `90-Project-Board/CROSS_CHAT_STATUS.md`
  - Update: Task completion, progress %, blockers
  - Verify: Other agents can see your status

- [ ] **Handoffs completed**
  - Location: `90-Project-Board/HANDOFFS/YYYY-MM-DD/`
  - Create: Handoff document for each recipient
  - Verify: Recipient acknowledged

---

## 📊 Checkpoint Status Template

```markdown
## EOD Checkpoint - YYYY-MM-DD

**Sessions Completed:** X
**Agent:** AGT-XXX (Name)
**Status:** COMPLETE / IN_PROGRESS / BLOCKED

### Verification Results

| Item | Status | Notes |
|------|--------|-------|
| Session files | ✅/❌ | |
| Chat export | ✅/❌ | |
| INDEX.md | ✅/❌ | |
| SPRINT_TRACKER | ✅/❌ | |
| Agent journals | ✅/❌ | |
| PLAYBOOK | ✅/❌ | |
| Git branch | ✅/❌ | |
| Multi-Chat Hub | ✅/❌ | |

### Pending Items
- [ ] Item 1
- [ ] Item 2

### Next Steps
1. Action item 1
2. Action item 2

**Checkpoint Verified By:** AGT-006 (PM-Agent)
**Date/Time:** YYYY-MM-DD HH:MM UTC
```

---

## 🔄 EOD Checkpoint Flow

```
Session Complete
       │
       ▼
┌─────────────────────┐
│ Agent completes     │
│ session work        │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Agent fills out     │
│ this checklist      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ PM-Agent verifies   │
│ checkpoint          │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Archive to          │
│ SPRINT_TRACKER      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Trigger other       │
│ agent updates       │
└─────────────────────┘
```

---

## 🚨 Common Issues & Resolutions

| Issue | Cause | Resolution |
|-------|-------|------------|
| Missing session files | Forgot to create | Use session template, check 80-Sessions/TEMPLATES/ |
| Uncommitted changes | Pre-commit failure | Run linting: `black`, `ruff check --fix` |
| Agent journals incomplete | No enforcement | PM-Agent triggers updates, 24h deadline |
| Outdated INDEX.md | Forgot to update | Add to session wrap-up routine |
| Git branch on main | Direct commit | Use `git checkout -b feature/name` |

---

## 📈 Checkpoint Metrics

**Target Metrics:**
- Documentation completeness: 100%
- Time to checkpoint: < 15 minutes
- Agent journal compliance: 100% within 24h
- Zero orphaned tasks

**Current Baseline (2026-02-11):**
- Sessions consolidated: 12
- Avg checkpoint time: 12 minutes
- Journal compliance: 60% (needs improvement)
- Documentation completeness: 90%

---

## 📝 Change Log

| Date | Change | Author |
|------|--------|--------|
| 2026-02-11 | Created EOD checkpoint checklist | AGT-006 |
| 2026-02-11 | Verified with 12-session checkpoint | AGT-006 |

---

**Enforced By:** AGT-006 (PM-Agent)
**Compliance Required:** All agents
**Frequency:** End of every session/day
**Escalation:** Missing checkpoints logged in DEVIATIONS.md
