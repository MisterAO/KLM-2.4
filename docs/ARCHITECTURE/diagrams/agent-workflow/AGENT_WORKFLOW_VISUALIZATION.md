# Agent Workflow & Handoffs Visualization

> **POC Agent Ecosystem - Complete Workflow Map**
> **Version:** 1.0.0
> **Last Updated:** 2026-02-11
> **Purpose:** Visual guide to how agents work together in KLM V2 POC

---

## 🎯 Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    KLM V2 POC - AGENT ECOSYSTEM                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  HUMAN (CEO)                                                                  │
│      │                                                                         │
│      ├─────────────────────────────────────────────────────────────────────┐  │
│      │                                                                     │  │
│      ▼                                                                     ▼  │
│  ┌──────────────┐                                                    ┌──────────────┐
│  │  PM-AGENT    │                                                    │   JOURNAL    │
│  │  (AGT-006)    │                                                    │  (Human +    │
│  │  Chief of     │                                                    │   Molt)      │
│  │  Staff)       │                                                    │              │
│  └──────┬───────┘                                                    └──────────────┘
│         │                                                                   ▲
│         │ Handoff: Delegation, Coordination, Daily Reports                  │
│         │                                                                   │
│         ▼                                                                   │
│  ┌─────────────────────────────────────────────────────────────────────────┐ │
│  │                         AGENT COORDINATION LAYER                       │ │
│  │                                                                         │ │
│  │    ┌─────────┐     ┌─────────┐     ┌─────────┐     ┌─────────┐       │ │
│  │    │  MOLT   │◄───►│OPENCODE │◄───►│HISTORIAN│◄───►│PM-AGENT │       │ │
│  │    │(AGT-001)│     │(AGT-002)│     │(AGT-005)│     │ (AGT-006)│       │ │
│  │    └────┬────┘     └────┬────┘     └────┬────┘     └────┬────┘       │ │
│  │         │              │              │              │                │ │
│  │         └──────────────┴──────────────┴──────────────┘                │ │
│  │                         Handoffs & Communication                       │ │
│  └─────────────────────────────────────────────────────────────────────────┘ │
│         │              │              │              │                      │
│         ▼              ▼              ▼              ▼                      │
│  ┌───────────┐  ┌───────────┐  ┌───────────┐  ┌───────────┐              │
│  │  CONTENT  │  │   CODE    │  │   DOCS    │  │   PLAN    │              │
│  │ PROCESSING│  │ BUILDING  │  │ & HISTORY │  │  & TRACK  │              │
│  └───────────┘  └───────────┘  └───────────┘  └───────────┘              │
│                                                                               │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 📍 Phase 0: Clean Build (Foundation)

### Trigger
Fresh clone or new development environment

### Workflow
```
HUMAN: "Start fresh"
    │
    ▼
┌─────────────────┐
│  PM-AGENT       │ ───► Delegation
│  Coordinates    │
└────────┬────────┘
         │
         │ Assigns to agents
         ▼
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│  OPENCODE       │     │  MOLT           │     │  HISTORIAN      │
│  Sets up infra  │     │  Prepares docs │     │  Initializes    │
│  - Docker       │     │  - PLAYBOOK    │     │  - Session logs │
│  - Supabase     │     │  - Templates   │     │  - INDEX.md     │
│  - Python env   │     │                │     │                 │
└────────┬────────┘     └─────────────────┘     └────────┬────────┘
         │                                               │
         │ Completions                                   │ Completions
         ▼                                               ▼
┌─────────────────┐                            ┌─────────────────┐
│  PM-AGENT       │                            │  PM-AGENT       │
│  Verifies setup │                            │  Logs progress  │
└────────┬────────┘                            └────────┬────────┘
         │                                               │
         └───────────────────────────────────────────────┘
                           │
                           ▼
                  ┌─────────────────┐
                  │  PROJECT READY  │
                  │  POC Can Begin  │
                  └─────────────────┘
```

### Handoffs
| From | To | What | When |
|------|----|-----|------|
| Human | PM-Agent | "Start fresh" | Project init |
| PM-Agent | OpenCode | Setup infrastructure | Day 1 |
| PM-Agent | Historian | Initialize docs | Day 1 |
| OpenCode | PM-Agent | "Setup complete" | Infra ready |
| Historian | PM-Agent | "Docs ready" | Templates ready |

---

## 📍 Phase 1: Session Start

### Trigger
New chat session begins

### Workflow
```
HUMAN: "I want to build [FEATURE]"
    │
    ▼
┌─────────────────┐
│  PM-AGENT       │ ───► Presence Declaration
│  Checks agents  │
└────────┬────────┘
         │
         │ Broadcast to all agents
         ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    ALL AGENTS LISTEN                                │
│                                                                     │
│  MOLT: "Ready for content"                                         │
│  OPENCODE: "Ready for code"                                        │
│  HISTORIAN: "Ready for docs"                                       │
│  PM-AGENT: "Coordinating"                                          │
└─────────────────────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────┐
│  PM-AGENT       │
│  Routes request │
└────────┬────────┘
         │
         ├─────────────────────────────────────────────────────┐
         │                                                     │
         ▼                                                     ▼
┌─────────────────┐                               ┌─────────────────┐
│  OPENCODE       │                               │  HISTORIAN      │
│  If code work   │                               │  If docs work   │
└────────┬────────┘                               └────────┬────────┘
         │                                                 │
         │ ◄──────────────────────────────────────────────┤
         │                                                 │
         └──────────────────┬──────────────────────────────┘
                            │
                            ▼
                   ┌─────────────────┐
                   │  WORK BEGINS    │
                   └─────────────────┘
```

### Handoffs
| From | To | What | When |
|------|----|-----|------|
| Human | PM-Agent | Feature request | Session start |
| PM-Agent | All Agents | "Session starting" | Every session |
| PM-Agent | Agent | Delegation based on work type | Work identified |

---

## 📍 Phase 2: During Session Work

### Trigger
Work in progress

### Workflow (Parallel Work)
```
┌─────────────────────────────────────────────────────────────────────┐
│                    MULTI-AGENT WORK IN PROGRESS                      │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  HUMAN: "Build X and document Y"                                   │
│      │                                                             │
│      ├─────────────────────────────────────────────────────────┐   │
│      │                                                         │   │
│      ▼                                                         ▼   │
│  ┌───────────────┐                                         ┌───────────────┐
│  │  OPENCODE     │ ◄───────────► ┌───────────────┐         │  HISTORIAN    │
│  │  Building X   │              │  PM-AGENT     │         │  Documenting  │
│  │               │   [UPDATE]   │  Monitoring   │         │      Y        │
│  │               │ ────────────► │               │         │               │
│  │               │              │               │         │               │
│  └───────┬───────┘              └───────┬───────┘         └───────┬───────┘
│          │                             │                            │
│          │ Progress updates            │ Coordination              │ Updates PLAYBOOK
│          ▼                             ▼                            ▼
│  ┌─────────────────────────────────────────────────────────────────────┐
│  │                    SESSION PULSE (Every ~15 min)                     │
│  │                                                                     │
│  │  [UPDATE] OpenCode: "Making progress on X"                          │
│  │  [UPDATE] Historian: "Added Y to PLAYBOOK"                         │
│  │  [UPDATE] PM-Agent: "All agents aligned"                          │
│  └─────────────────────────────────────────────────────────────────────┘
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Communication Patterns

#### Pattern 1: Discovery
```
[UPDATE] OpenCode: Found a new pattern
    │
    ▼
PM-Agent: "[REMINDER] Should I document this in PLAYBOOK?"
    │
    ▼
OpenCode: "Yes, add to TIPS_TRICKS"
    │
    ▼
Historian updates PLAYBOOK
```

#### Pattern 2: Decision
```
[DECISION] OpenCode: "Choosing Option A over B"
    │
    ▼
PM-Agent: "Logged in DECISION_LOG"
    │
    ▼
Historian: "Added rationale for future devs"
```

#### Pattern 3: Problem
```
[ALERT] OpenCode: "Blocked on X"
    │
    ▼
PM-Agent: "[HANDOFF] Molt, can you help?"
    │
    ▼
Molt: "Here's how to solve it"
    │
    ▼
OpenCode: "Thanks, working again"
```

#### Pattern 4: Documentation
```
[UPDATE] Historian: "Documented X"
    │
    ▼
PM-Agent: "Added to INDEX.md"
    │
    ▼
Historian: "PLAYBOOK updated"
```

### Handoffs
| From | To | What | Trigger |
|------|----|-----|--------|
| Any | PM-Agent | Discovery | Pattern found |
| PM-Agent | Any | [REMINDER] | Gap detected |
| Any | Historian | Documentation need | New pattern |
| OpenCode | Molt | Content question | Need Molt's expertise |
| Molt | OpenCode | Code question | Need OpenCode's expertise |
| Any | All | [UPDATE] | Progress made |

---

## 📍 Phase 3: Session Close (Light)

### Trigger
Human says "close session", "pause here", "continue later"

### Workflow
```
HUMAN: "close session"
    │
    ▼
┌─────────────────┐
│  PM-AGENT       │ ───► Session Close Workflow
│  Initiates      │
└────────┬────────┘
         │
         │ Collects updates
         ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    SESSION SUMMARY                                   │
│                                                                     │
│  OPENCODE: "Completed X, docs updated"                             │
│  HISTORIAN: "PLAYBOOK updated, INDEX linked"                       │
│  PM-AGENT: "Next session can continue Y"                           │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────┐
│  PM-AGENT       │
│  Saves session   │ ───► 1. Session linked in INDEX.md
└────────┬────────┘     2. Docs synced
         │              3. Next steps documented
         │              4. Chat exported to export_chat/
         ▼
┌─────────────────┐
│  HUMAN          │ ◄──── "Session saved. Ready for next session!"
└─────────────────┘
```

### Handoffs
| From | To | What | When |
|------|----|-----|------|
| Human | PM-Agent | "close session" | Pausing work |
| PM-Agent | All Agents | "Session summary?" | Collecting updates |
| PM-Agent | INDEX.md | Link session | Session close |
| PM-Agent | export_chat/ | Export chat | Session close |

---

## 📍 Phase 4: End-of-Day (Full)

### Trigger
Human says "end of day", "wrap up", "done for today"

### Workflow
```
HUMAN: "end of day"
    │
    ▼
┌─────────────────┐
│  PM-AGENT       │ ───► End-of-Day Workflow
│  Full review    │
└────────┬────────┘
         │
         │ Collects from ALL agents
         ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    END-OF-DAY REVIEW                                 │
│                                                                     │
│  1. COLLECT UPDATES                                                 │
│     → OpenCode: "Built X, Y, Z"                                    │
│     → Molt: "Processed A, B, C"                                    │
│     → Historian: "Documented D, E, F"                               │
│                                                                     │
│  2. COHESION CHECK (6 Pillars)                                     │
│     → SOPs synced?     → PLAYBOOK updated?                          │
│     → Kanban accurate? → Dashboard current?                         │
│     → Journal complete? → Session logs done?                        │
│                                                                     │
│  3. LOG ALL CHANGES                                                 │
│     → INDEX.md updated                                              │
│     → SPRINT_TRACKER updated                                        │
│     → PLAYBOOK updated                                              │
│     → DEVIATIONS.md (if any)                                       │
│                                                                     │
│  4. REFACTORING NEEDS                                               │
│     → Code issues? → Documentation gaps?                            │
│     → Process improvements?                                          │
│                                                                     │
│  5. LEARNING SERIES                                                 │
│     → How many entries today?                                        │
│     → Future devs can understand?                                    │
│                                                                     │
│  6. HUMAN REPORT                                                    │
│     → Daily summary with cohesion score                             │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────┐
│  PM-AGENT       │
│  Generates      │ ───► Full daily report
│  Report         │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  HUMAN          │ ◄──── "End-of-Day complete. Report below."
└─────────────────┘
```

### Handoffs
| From | To | What | When |
|------|----|-----|------|
| Human | PM-Agent | "end of day" | Day complete |
| PM-Agent | All Agents | "End-of-Day Review" | Full collection |
| PM-Agent | INDEX.md | Full update | Daily |
| PM-Agent | SPRINT_TRACKER | Progress logged | Daily |
| PM-Agent | Dashboard | Metrics update | Weekly |
| PM-Agent | export_chat/ | Chat export | Daily |

---

## 📍 Phase 5: New Feature Branching

### Trigger
Complex feature requiring multiple approaches

### Workflow
```
HUMAN: "We need to evaluate auth providers"
    │
    ▼
┌─────────────────┐
│  PM-AGENT       │ ───► Branching Workflow
│  Plans branch   │
└────────┬────────┘
         │
         │ Creates parallel branches
         ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    PARALLEL BRANCHING                               │
│                                                                     │
│  BRANCH A: Auth0 Evaluation                                        │
│  ┌─────────────────┐                                                │
│  │  OPENCODE       │                                                │
│  │  Research Auth0 │                                                │
│  └────────┬────────┘                                                │
│           │                                                        │
│           │ Results                                                │
│           ▼                                                        │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │                  SYNTHESIS SESSION                          │   │
│  │                                                             │   │
│  │  BRANCH B: Supabase Auth                                    │   │
│  │  ┌─────────────────┐                                        │   │
│  │  │  OPENCODE       │                                        │   │
│  │  │  Research       │                                        │   │
│  │  │  Supabase       │                                        │   │
│  │  └────────┬────────┘                                        │   │
│  │           │                                                 │   │
│  │           │ Results                                         │   │
│  │           ▼                                                 │   │
│  │  ┌─────────────────────────────────────────────────────────┐│   │
│  │  │              PM-AGENT SYNTHESIS                         ││   │
│  │  │                                                       ││   │
│  │  │  COMPARISON MATRIX:                                   ││   │
│  │  │  ┌─────────┬─────────┬─────────┐                      ││   │
│  │  │  │ Criteria│ Auth0   │ Supabase │                      ││   │
│  │  │  ├─────────┼─────────┼─────────┤                      ││   │
│  │  │  │ Cost    │ High    │ Low     │                      ││   │
│  │  │  │ Ease    │ Medium  │ High    │                      ││   │
│  │  │  │ Fit     │ Good    │ Better  │                      ││   │
│  │  │  └─────────┴─────────┴─────────┘                      ││   │
│  │  │                                                       ││   │
│  │  │  DECISION: Supabase Auth                              ││   │
│  │  │  Rationale: Better fit, lower cost                   ││   │
│  │  │                                                       ││   │
│  │  └─────────────────────────────────────────────────────────┘│   │
│  │                                                             │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
         │
         │ Decision made
         ▼
┌─────────────────┐
│  PM-AGENT       │ ───► Update DECISION_LOG
│  Documents      │ ───► Update Kanban
└────────┬────────┘ ───► Notify agents
         │
         ▼
┌─────────────────┐
│  OPENCODE       │ ◄──── "Implement using Supabase Auth"
└─────────────────┘
```

### Handoffs
| From | To | What | When |
|------|----|-----|------|
| Human | PM-Agent | "Evaluate options" | Decision needed |
| PM-Agent | Agent | Branch assignment | Parallel work |
| Agent | PM-Agent | Results | Branch complete |
| PM-Agent | All Agents | Decision | Choice made |
| All | DECISION_LOG | Rationale | Decision documented |

---

## 📍 Phase 6: Documentation Sync

### Trigger
New pattern, decision, or insight discovered

### Workflow
```
[UPDATE] OpenCode: "Found a better pattern for X"
    │
    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    DOCUMENTATION SYNC                                │
│                                                                     │
│  1. IDENTIFY DOCUMENT                                               │
│     → PLAYBOOK for patterns                                         │
│     → DECISION_LOG for decisions                                    │
│     → ROADBLOCKS for problems                                        │
│     → TIPS_TRICKS for insights                                      │
│                                                                     │
│  2. UPDATE DOCUMENT                                                 │
│     ┌───────────────┐     ┌───────────────┐     ┌───────────────┐  │
│     │   OPENCODE    │────►│  HISTORIAN    │────►│   PM-AGENT    │  │
│     │   Discovers   │     │   Updates     │     │   Verifies     │  │
│     └───────────────┘     └───────────────┘     └───────────────┘  │
│                                                                     │
│  3. CROSS-REFERENCE                                                 │
│     → INDEX.md updated                                              │
│     → Kanban updated (if task)                                      │
│     → Sprint Tracker updated                                        │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Handoffs
| From | To | What | When |
|------|----|-----|------|
| Any Agent | Historian | "New pattern found" | Discovery |
| Historian | PLAYBOOK | Documentation | Pattern complete |
| Historian | INDEX.md | Link | Doc updated |
| Historian | PM-Agent | "Documentation complete" | Sync verified |

---

## 📍 Phase 7: Self-Improvement

### Trigger
Gap detected, process missing, or improvement opportunity

### Workflow
```
PM-Agent: Monitors for gaps continuously
    │
    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    SELF-IMPROVEMENT CYCLE                            │
│                                                                     │
│  DETECT    → Gap identified (missing SOP, outdated doc, etc.)      │
│      │                                                             │
│      ▼                                                             │
│  ANALYZE   → What's causing the gap?                                │
│      │                                                             │
│      ▼                                                             │
│  PROPOSE   → Suggest fix to human                                   │
│      │                                                             │
│      ▼                                                             │
│  HUMAN     → Approves or modifies                                   │
│      │                                                             │
│      ▼                                                             │
│  IMPLEMENT → PM-Agent updates SOPs/docs                             │
│      │                                                             │
│      ▼                                                             │
│  VALIDATE  → Confirm fix works                                      │
│      │                                                             │
│      ▼                                                             │
│  DOCUMENT  → Log improvement in DECISIONS.md                        │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Example: Missing SOP Detected
```
PM-Agent: "[REMINDER] We don't have an SOP for X"

Human: "You're right, can you create one?"

PM-Agent: "Drafting SOP..."

→ Creates new SOP
→ Updates AGENTS.md
→ Updates INDEX.md
→ Notifies agents

PM-Agent: "SOP created. Ready for review."
```

### Handoffs
| From | To | What | When |
|------|----|-----|------|
| PM-Agent | Human | "[REMINDER] Gap detected" | Gap identified |
| Human | PM-Agent | "Create SOP" | Approval given |
| PM-Agent | SOPs/ | Update SOP | Implementation |
| PM-Agent | All Agents | "New SOP" | Rollout |

---

## 📊 Complete Handoff Matrix

| From | To | Trigger | Frequency |
|------|----|---------|-----------|
| Human | PM-Agent | Any request | Per session |
| PM-Agent | All Agents | Delegation | Per session |
| PM-Agent | Agent | Work assignment | As needed |
| Any Agent | PM-Agent | Discovery | Per session |
| Any Agent | Historian | Documentation | When found |
| Historian | PLAYBOOK | Pattern | When discovered |
| Historian | INDEX.md | Update | After doc |
| PM-Agent | INDEX.md | Session link | Session close |
| PM-Agent | export_chat/ | Export | Session close |
| PM-Agent | Kanban | Progress | Per task |
| PM-Agent | Dashboard | Metrics | Weekly |
| Any Agent | All Agents | [UPDATE] | Progress |
| Any Agent | All Agents | [ALERT] | Issue |
| PM-Agent | All Agents | [REMINDER] | Gap |
| Agent | Agent | [HANDOFF] | Transfer |

---

## 🔗 Quick Reference: Where Things Live

| What | Where | Owner |
|------|-------|-------|
| Session logs | `80-Sessions/` | Session owner |
| Chat exports | `export_chat/` | PM-Agent |
| Decisions | `DECISION_LOG.md` | PM-Agent |
| Patterns | `60-Resources/PLAYBOOK/` | Historian |
| Problems | `60-Resources/PLAYBOOK/03-ROADBLOCKS.md` | Any agent |
| Commands | `60-Resources/PLAYBOOK/04-COMMANDS.md` | OpenCode |
| Tips | `60-Resources/PLAYBOOK/07-TIPS_TRICKS.md` | Any agent |
| Kanban | `90-Project-Board/` | PM-Agent |
| SOPs | `40-SOPs/AGENTS/` | Agent owner |
| Agents | `AGENTS.md` | PM-Agent |
| Journal | `70-Training/journal/` | Human + Molt |
| Dashboard | `PROJECT_DASHBOARD.md` | PM-Agent |

---

## 📈 Visual Summary: POC Evolution

```
PHASE 0: Clean Build
  └─► Agents initialized, docs created

PHASE 1: Session Start
  └─► Agents declare presence, work routed

PHASE 2: Work in Progress
  └─► Multi-agent collaboration, continuous updates

PHASE 3: Session Close (Light)
  └─► Save state, export chat, link INDEX

PHASE 4: End-of-Day
  └─► Full review, cohesion check, report

PHASE 5: Branching (As needed)
  └─► Parallel work, synthesis, decision

PHASE 6: Documentation Sync
  └─► Patterns captured, cross-references updated

PHASE 7: Self-Improvement
  └─► Gaps filled, SOPs updated, continuously
```

---

*This document evolves as the POC grows. Last updated: 2026-02-11*

---

## 🔄 Maintenance: Keeping This Document Updated

### When to Update This Document

| Trigger | Update Action |
|---------|--------------|
| New workflow discovered | Add to appropriate phase |
| Workflow improved | Update existing phase |
| New handoff type | Update handoff matrix |
| New agent added | Update overview diagram |
| Phase reorganized | Update visual summary |
| Self-improvement | Update self-improvement section |

### PM-Agent Duties

PM-Agent ensures this document stays current:

```markdown
## 🧠 Workflow Visualization Update Check

**After each End-of-Day Review:**

[ ] Any new workflows discovered?
[ ] Any handoffs changed?
[ ] Any phases need updating?
[ ] Any diagrams need refreshing?

**If changes found:**
→ Update AGENT_WORKFLOW_VISUALIZATION.md
→ Note changes in DECISION_LOG
→ Notify agents of updates
```

### Update Template

When adding new workflow:

```markdown
## 📍 Phase X: [Phase Name]

### Trigger
[When this phase begins]

### Workflow
```
[ASCII diagram]
```

### Handoffs
| From | To | What | When |
|------|----|-----|------|
```

---

*Document maintained by: PM-Agent (AGT-006)*
*Location: 20-Architecture/diagrams/agent-workflow/*
