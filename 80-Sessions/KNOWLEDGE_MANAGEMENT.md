# 📚 KLM V2 Knowledge Management Guide

> **Purpose:** Quick reference for OpenCode on what to log and update  
> **For:** OpenCode Agent (AGT-002)  
> **Status:** ACTIVE  
> **Last Updated:** 2026-02-11

---

## 🎯 Overview

Every action OpenCode takes should be logged for V3 planning. This guide specifies:

- What to log
- Where to log it
- When to update
- Template to use

---

## 📝 Session Logging (MANDATORY)

### When: Start of EVERY session

```bash
# 1. Create session folder
mkdir -p 80-Sessions/2026-02/2026-02-11_feature-name/

# 2. Copy template to all session files
cp 80-Sessions/TEMPLATES/SESSION_TEMPLATE.md 80-Sessions/2026-02/2026-02-11_feature-name/SUMMARY.md
cp 80-Sessions/TEMPLATES/SESSION_TEMPLATE.md 80-Sessions/2026-02/2026-02-11_feature-name/FULL_LOG.md
cp 80-Sessions/TEMPLATES/SESSION_TEMPLATE.md 80-Sessions/2026-02/2026-02-11_feature-name/DECISIONS.md
cp 80-Sessions/TEMPLATES/SESSION_TEMPLATE.md 80-Sessions/2026-02/2026-02-11_feature-name/COMMITS.md
cp 80-Sessions/TEMPLATES/SESSION_TEMPLATE.md 80-Sessions/2026-02/2026-02-11_feature-name/METRICS.md
```

### Files Required Per Session

| File | Purpose | Triggers Update |
|------|---------|-----------------|
| **SUMMARY.md** | Executive overview | INDEX.md |
| **FULL_LOG.md** | Complete conversation log | None |
| **DECISIONS.md** | Architecture decisions | PLAYBOOK/02-DECISION_LOG.md |
| **COMMITS.md** | Git history | None |
| **METRICS.md** | KPIs | SPRINT_TRACKER.md |

### End of Session Checklist

- [ ] Complete all 5 session files
- [ ] Add session link to `80-Sessions/INDEX.md`
- [ ] Update `90-Project-Board/SPRINT_TRACKER.md`
- [ ] Update PLAYBOOK if new patterns:
  - `60-Resources/PLAYBOOK/02-DECISION_LOG.md`
  - `60-Resources/PLAYBOOK/03-ROADBLOCKS.md`
  - `60-Resources/PLAYBOOK/04-COMMANDS.md`
  - `60-Resources/PLAYBOOK/07-TIPS_TRICKS.md`
- [ ] Update `DEVIATIONS.md` if any SOP deviations

---

## 📦 Documentation Updates

### When to Update PLAYBOOK

| Event | Update Location |
|-------|-----------------|
| New architecture decision | `02-DECISION_LOG.md` |
| New problem + solution | `03-ROADBLOCKS.md` |
| New command discovered | `04-COMMANDS.md` |
| New tip/trick learned | `07-TIPS_TRICKS.md` |

### When to Update SPRINT_TRACKER

| Event | Update |
|-------|--------|
| Task completed | Move to DONE, add date |
| Task started | Move to IN PROGRESS |
| New task identified | Add to appropriate column |
| Blocker found | Add to CRITICAL column |

### When to Update DEVIATIONS.md

| Event | Update |
|-------|--------|
| SOP not followed | Log deviation + reason |
| New procedure needed | Note for SOP update |
| Process improvement | Document for future |

---

## 🎯 What to Document

### Decisions (Always Document)

- Framework/library choices
- Database schema designs
- API endpoint structures
- Third-party integrations
- Any "why" question answered

### Roadblocks (Always Document)

- Problems encountered
- Root causes found
- Solutions applied
- Prevention measures

### Metrics (Always Capture)

- Time spent per task
- Tasks completed
- Files modified
- SOP compliance %

### Lessons Learned (Always Capture)

- What went well
- What could improve
- New patterns discovered

---

## 📂 Document Locations Quick Reference

| Document | Path | Update Trigger |
|----------|------|----------------|
| Session INDEX | `80-Sessions/INDEX.md` | End of session |
| Session SUMMARY | `80-Sessions/YYYY-MM/SESSION/SUMMARY.md` | Start + End |
| Session FULL_LOG | `80-Sessions/YYYY-MM/SESSION/FULL_LOG.md` | Continuously |
| Session DECISIONS | `80-Sessions/YYYY-MM/SESSION/DECISIONS.md` | Decision made |
| Session COMMITS | `80-Sessions/YYYY-MM/SESSION/COMMITS.md` | Git commit |
| Session METRICS | `80-Sessions/YYYY-MM/SESSION/METRICS.md` | End of session |
| Sprint Tracker | `90-Project-Board/SPRINT_TRACKER.md` | Task change |
| Playbook | `60-Resources/PLAYBOOK/*.md` | New patterns |
| Deviations | `DEVIATIONS.md` | SOP deviation |
| Agent Registry | `40-SOPs/AGENT_REGISTRY.md` | Major changes |

---

## 🔗 Session Template Location

**Primary Template:** `80-Sessions/TEMPLATES/SESSION_TEMPLATE.md`

Copy this template to all 5 session files at session start.

---

## 🚨 V3 Knowledge Preservation

This documentation serves V3 planning:

- **Why decisions made** → DECISION_LOG.md
- **What problems occurred** → ROADBLOCKS.md
- **How long things took** → METRICS.md
- **What we learned** → TIPS_TRICKS.md
- **Complete history** → Session FULL_LOG.md

---

*OpenCode maintains this knowledge base for future builds.*
