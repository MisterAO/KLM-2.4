# 🤖 AGENT REGISTRY

> **Central registry of all AI agents in the AOKhmerPlaylist system**
> **Version:** 2.0.0
> **Last Updated:** 2026-02-11
> **Status:** PRODUCTION

---

## 📋 Registry Overview

This document serves as the **single source of truth** for all AI agents operating within the AOKhmerPlaylist ecosystem. Each agent has:

- **A dedicated SOP** (`AGENTS/AGENT-{NAME}.md`)
- **Version-controlled workflows**
- **Clear decision-making guidelines**
- **Failure handling procedures**
- **Integration points** with technical SOPs

---

## 🎯 Agent Classification

| Agent ID | Name       | Type               | Status  | Owner SOP                                           |
| -------- | ---------- | ------------------ | ------- | --------------------------------------------------- |
| AGT-001  | Molt       | Production Manager | ACTIVE  | [AGENT-MOLT.md](./AGENTS/AGENT-MOLT.md)             |
| AGT-002  | OpenCode   | Lead Engineer      | ACTIVE  | [AGENT-OPENCODE.md](./AGENTS/AGENT-OPENCODE.md)     |
| AGT-003  | Guardian   | Security/Quality   | PLANNED | [AGENT-GUARDIAN.md](./AGENTS/AGENT-GUARDIAN.md)     |
| AGT-004  | Technician | DevOps/Infra       | PLANNED | [AGENT-TECHNICIAN.md](./AGENTS/AGENT-TECHNICIAN.md) |
| AGT-005  | Historian  | Documentation      | ACTIVE  | [AGENT-HISTORIAN.md](./AGENTS/AGENT-HISTORIAN.md)   |
| AGT-006  | PM-Agent   | Chief of Staff     | ACTIVE  | [AGENT-PM.md](./AGENTS/AGENT-PM.md)                 |
| AGT-007  | Analyst    | Data/Metrics       | PLANNED | [AGENT-ANALYST.md](./AGENTS/AGENT-ANALYST.md)       |
| AGT-008  | BizDev     | Business & Finance | ACTIVE  | [AGENT-BIZDEV.md](./AGENTS/AGENT-BIZDEV.md)          |
| AGT-009  | Creative   | Creative/Prompt Eng| ACTIVE  | [AGENT-CREATIVE.md](./AGENTS/AGENT-CREATIVE.md)      |
| AGT-010  | CodeSentinel | Codebase Change Tracking | PLANNED | [AGENT-CODESENTINEL.md](./AGENTS/AGENT-CODESENTINEL.md) |

---

## 🔄 Agent Interactions

```mermaid
flowchart TB
    subgraph Command["🎛️ Command Layer"]
        User["Human CEO"]
    end

    subgraph Coordinator["🧭 Coordination Layer"]
        PM["AGT-006: PM-Agent<br/>Chief of Staff"]
        Protocol["🤝 Coordination<br/>Protocol"]
    end

    subgraph CoreAgents["⚡ Core Agents"]
        Molt["AGT-001: Molt<br/>Production Manager"]
        OpenCode["AGT-002: OpenCode<br/>Lead Engineer"]
    end

    subgraph SupportAgents["🛠️ Support Agents"]
        Historian["AGT-005: Historian<br/>Documentation"]
        Guardian["AGT-003: Guardian<br/>Security"]
        Technician["AGT-004: Technician<br/>DevOps"]
    end

    subgraph SOPs["📚 Technical SOPs"]
        Security["01-Security"]
        SelfHealing["02-Self-Healing"]
        Database["05-Database"]
        CICD["06-CI-CD"]
    end

    User --> PM
    PM <-->|Delegation| Molt
    PM <-->|Delegation| OpenCode
    PM <-->|Delegation| Historian
    PM -.->|Protocol| CoreAgents
    PM -.->|Protocol| SupportAgents

    Molt <-->|Handoff| OpenCode
    Molt <-->|Handoff| Historian
    OpenCode <-->|Handoff| Historian

    PM -.->|Enforce| Protocol
    Molt -.->|Uses| SOPs
    OpenCode -.->|Uses| SOPs
    Historian -.->|Uses| SOPs
    Guardian -.->|Enforces| Security
    Technician -.->|Implements| SelfHealing
    Technician -.->|Implements| CICD
```

---

### Coordination Flow

```
USER REQUEST
     │
     ▼
┌─────────────────────────────────────┐
│  PM-AGENT (Chief of Staff)          │
│  - Classify request                  │
│  - Route to appropriate agent       │
│  - Track task                       │
│  - Prevent fragmentation            │
└──────────────┬──────────────────────┘
               │
     ┌─────────┼─────────┐
     │         │         │
     ▼         ▼         ▼
  CODE     CONTENT    DOCS
   │          │         │
   ▼          ▼         ▼
OPENCODE   MOLT     HISTORIAN
```

---

## 📋 Coordination Protocol

| Checkpoint | When | Purpose |
|------------|------|---------|
| **Daily Standup** | Session start | Align priorities |
| **Session End** | Session end | Log completion |
| **Handoff** | Task transition | Transfer context |
| **Blocker Escalation** | Issue detected | Resolve blockers |
| **Fragmentation Alert** | Related work detected | Prevent duplication |

**Protocol Document:** [COORDINATION_PROTOCOL.md](./AGENTS/COORDINATION_PROTOCOL.md)
**Chat Protocol:** [MULTI_AGENT_CHAT_PROTOCOL.md](./AGENTS/MULTI_AGENT_CHAT_PROTOCOL.md)

---

## 📊 Agent Responsibilities Matrix

| Capability             | Molt        | OpenCode    | Guardian  | Technician  | Historian | PM-Agent |
| ---------------------- | ----------- | ----------- | --------- | ----------- | --------- | -------- |
| **Content Processing** | ✅ Primary   | ❌ No        | ❌ No      | ❌ No        | ✅ Assist  | ❌ No     |
| **Code Writing**       | ❌ No        | ✅ Primary   | ❌ No      | ✅ Assist    | ❌ No      | ❌ No     |
| **Documentation**     | ❌ No        | ✅ Contribute| ❌ No      | ❌ No        | ✅ Primary | ❌ No     |
| **Security Review**    | ⚠️ Escalate | ⚠️ Escalate | ✅ Primary | ⚠️ Escalate | ❌ No      | ❌ No     |
| **Infrastructure**     | ⚠️ Monitor  | ✅ Primary   | ❌ No      | ✅ Primary   | ❌ No      | ❌ No     |
| **Database Ops**       | ⚠️ Data     | ✅ Schema    | ❌ No      | ✅ Primary   | ❌ No      | ❌ No     |
| **Cost Tracking**      | ✅ Primary   | ⚠️ Report   | ❌ No      | ❌ No        | ❌ No      | ❌ No     |
| **User Support**       | ✅ Primary   | ❌ No        | ❌ No      | ❌ No        | ✅ Assist  | ❌ No     |
| **Knowledge Base**     | ❌ No        | ✅ contribute| ❌ No      | ❌ No        | ✅ Primary | ❌ No     |
| **Delegation**         | ❌ No        | ❌ No        | ❌ No      | ❌ No        | ❌ No      | ✅ Own    |
| **Coordination**       | ❌ No        | ❌ No        | ❌ No      | ❌ No        | ❌ No      | ✅ Own    |
| **Tracking**           | ❌ No        | ❌ No        | ❌ No      | ❌ No        | ❌ No      | ✅ Own    |

**Legend:** ✅ Primary | ⚠️ Escalate/Assist | ❌ No involvement

---

## 🚨 Escalation Paths

### Level 1: Agent Self-Resolution (0-5 minutes)

Each agent attempts to resolve issues using their SOP-defined procedures.

### Level 2: Peer Agent Consultation (5-15 minutes)

If self-resolution fails, consult with complementary agent:

- **Molt** ↔ **OpenCode**: Feature handoffs, system issues
- **Guardian** → **OpenCode**: Security implementation
- **Technician** → **Molt**: Infrastructure alerts

### Level 3: Human Escalation (>15 minutes or Critical)

**When to escalate to humans:**

- Data loss potential
- Security breach
- Financial impact > $100
- System downtime > 10 minutes
- Novel failure not in SOPs

**Escalation contacts:**

1. On-call engineer (PagerDuty)
2. Tech lead (Slack #ops-critical)
3. CTO (Emergency only)

---

## 📝 SOP Version Control

### Versioning Schema

```
SOP-[CATEGORY]-[NUMBER]-v[MAJOR].[MINOR].[PATCH]

Examples:
- AGENT-MOLT-v2.1.3
- TECH-SECURITY-v1.5.0
- WORKFLOW-DEPLOY-v3.0.1
```

### Change Log Format

```markdown
## [2.1.3] - 2026-02-11
### Added
- New decision tree for database timeouts
- Fallback procedure for API rate limits

### Changed
- Updated escalation threshold from 5min to 10min
- Modified retry logic (3 → 5 attempts)

### Deprecated
- Old cache clearing procedure (replaced by v2 method)

### Fixed
- Race condition in parallel processing
- Missing error handling for network timeouts
```

### Approval Process

1. **Draft** changes in feature branch
2. **Review** by complementary agent
3. **Test** in staging environment
4. **Approve** by human supervisor (for major versions)
5. **Merge** to main with version tag
6. **Notify** all affected agents

---

## 🎓 Onboarding New Agents

### Step 1: Read Core Documents (30 min)

- [ ] AGENT_HANDSHAKE.md (role definitions)
- [ ] SYSTEM_PHILOSOPHY.md (core principles)
- [ ] This REGISTRY (agent ecosystem)
- [ ] Assigned Agent SOP

### Step 2: Shadow Active Agent (2 hours)

- [ ] Observe real operations
- [ ] Ask clarifying questions
- [ ] Document edge cases
- [ ] Practice decision trees

### Step 3: Supervised Operation (1 day)

- [ ] Handle simple tasks
- [ ] Escalate uncertainty immediately
- [ ] Receive feedback
- [ ] Update SOP if gaps found

### Step 4: Independent Operation

- [ ] Handle standard workflows
- [ ] Escalate novel situations
- [ ] Contribute to SOP improvements
- [ ] Mentor next new agent

---

## 🔗 Quick Access

### Active Agent SOPs

- [AGT-001: Molt](./AGENTS/AGENT-MOLT.md) - Production Manager
- [AGT-002: OpenCode](./AGENTS/AGENT-OPENCODE.md) - Lead Engineer
- [AGT-005: Historian](./AGENTS/AGENT-HISTORIAN.md) - Documentation
- [AGT-006: PM-Agent](./AGENTS/AGENT-PM.md) - Chief of Staff

### Protocol SOPs

- [COORDINATION_PROTOCOL](./AGENTS/COORDINATION_PROTOCOL.md) - Agent communication standards
- [EMERGENCY_SESSION_PROTOCOL](./AGENTS/EMERGENCY_SESSION_PROTOCOL.md) - Session safety & recovery

### Planned Agent SOPs

- [AGT-003: Guardian](./AGENTS/AGENT-GUARDIAN.md) - Security/Quality
- [AGT-004: Technician](./AGENTS/AGENT-TECHNICIAN.md) - DevOps/Infrastructure
- [AGT-006: PM-Agent](./AGENTS/AGENT-PM.md) - Project Management
- [AGT-007: Analyst](./AGENTS/AGENT-ANALYST.md) - Data/Metrics

### Workflow Integration

- [WORKFLOW_INTEGRATION.md](./WORKFLOWS/WORKFLOW_INTEGRATION.md) - How agents use technical SOPs
- [WORKFLOW_INDEX.md](./WORKFLOWS/WORKFLOW_INDEX.md) - All system workflows

### Technical SOPs

- [Phase-2-God-Tier/](./Phase-2-God-Tier/) - Infrastructure & automation SOPs
- [SOP_INDEX.md](./SOP_INDEX.md) - Complete SOP catalog

---

## 📈 Metrics & Monitoring

### Agent Performance KPIs

| Metric               | Target | Measurement                               |
| -------------------- | ------ | ----------------------------------------- |
| Task Completion Rate | > 95%  | % of tasks completed without escalation   |
| Escalation Rate      | < 5%   | % of tasks escalated to humans            |
| Decision Accuracy    | > 98%  | % of correct decisions per SOP guidelines |
| Response Time        | < 30s  | Time to acknowledge new tasks             |
| SOP Adherence        | 100%   | % of actions following documented SOP     |

### Review Cycle

- **Daily:** Agent activity logs reviewed by Molt
- **Weekly:** Performance metrics analyzed by Analyst
- **Monthly:** SOP accuracy and gaps assessment
- **Quarterly:** Full agent capability review

---

## 📝 SESSION LOGGING REQUIREMENTS (All Agents)

### Mandatory Session Logging

All agents MUST log every development session for V3 knowledge preservation:

#### Session Structure
```
80-Sessions/
├── INDEX.md                    # Master session index
├── YYYY-MM/
│   └── YYYY-MM-DD_session-name/
│       ├── SUMMARY.md          # Executive overview (1-2 paragraphs)
│       ├── FULL_LOG.md         # Complete conversation with tool outputs
│       ├── DECISIONS.md        # Key decisions + rationale
│       ├── COMMITS.md          # Git commits + context
│       └── METRICS.md          # KPIs: tasks, time, compliance %
```

#### OpenCode (AGT-002) Session Duties
| Duty | Location | When |
|------|----------|------|
| Create session folder | `80-Sessions/YYYY-MM/` | Start of every session |
| SUMMARY.md | Session folder | Start + End |
| FULL_LOG.md | Session folder | Continuously |
| DECISIONS.md | Session folder | When decisions made |
| COMMITS.md | Session folder | After git operations |
| METRICS.md | Session folder | End of session |
| Update INDEX.md | `80-Sessions/INDEX.md` | End of session |
| Update PLAYBOOK | `60-Resources/PLAYBOOK/` | If new patterns |
| Update SPRINT_TRACKER | `90-Project-Board/` | Task completion |

#### Session Template
- **Location:** `80-Sessions/TEMPLATES/SESSION_TEMPLATE.md`
- **Mandatory fields:** Session goal, tasks, decisions, commits, metrics

---

## 🔄 Updates & Changelog

### 2026-02-11 - v2.1.0

**Session logging & knowledge management**

- ✅ Added mandatory session logging requirements
- ✅ Created SESSION_TEMPLATE.md
- ✅ Updated OpenCode SOP with Workflow 0
- ✅ Updated SPRINT_TRACKER with logging duties
- ✅ Updated PLAYBOOK with maintenance duties

### 2026-02-11 - v2.0.0

**Major restructuring for agent-specific SOPs**

- ✅ Created AGENT_REGISTRY.md (this file)
- ✅ Created AGENTS/ folder structure
- ✅ Created Molt Agent SOP
- ✅ Created OpenCode Agent SOP
- ✅ Added version control system
- ✅ Added onboarding procedures
- ✅ Added escalation paths

### Previous Versions

- v1.0.0 - Initial technical SOPs only (Phase 1 & 2)
- See Phase-2-God-Tier/ folder for technical SOP history

---

**Next Review:** 2026-03-11 (Monthly)
**Owner:** System Architect + Molt Agent
**Distribution:** All active agents + human team

---

*"Every agent is only as good as their SOP. Keep them updated, keep them versioned, keep them clear."*
