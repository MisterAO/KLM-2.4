# 📋 SOP INDEX - Standard Operating Procedures

> **Complete SOP Library with Agent & Technical SOPs**
> **Version:** 2.1.0
> **Last Updated:** 2026-02-11
> **Status:** PRODUCTION

---

## 🗂️ SOP STRUCTURE

This SOP library is organized into three categories:

```
40-SOPs/
├── AGENT_REGISTRY.md          ← Start here for agent assignments
├── SOP_INDEX.md               ← This file (complete catalog)
│
├── AGENTS/                    ← WHO does the work
│   ├── AGENT-MOLT.md          # AGT-001: Production Manager
│   ├── AGENT-OPENCODE.md      # AGT-002: Lead Engineer
│   ├── AGENT-GUARDIAN.md      # AGT-003: Security (planned)
│   └── AGENT-TECHNICIAN.md    # AGT-004: DevOps (planned)
│
├── WORKFLOWS/                 ← HOW work integrates
│   ├── WORKFLOW_INDEX.md       # System workflow catalog
│   ├── WORKFLOW_INTEGRATION.md # Agent → Technical SOP mapping
│   └── WORKFLOW_AGENTIC_GIT_DOC_SYNC.md # Git + docs enforcement (vibe-coding)
│
└── Phase-2-God-Tier/          ← HOW to do technical work
    ├── 01-Security-Master.md
    ├── 02-Self-Healing.md
    ├── 03-Auto-SOP-Generator.md
    ├── 04-Caching-Strategy.md
    ├── 05-Database-Optimization.md
    ├── 06-CI-CD-Pipeline.md
    ├── 07-Testing-Framework.md
  ├── 08-Growth-Engine.md
  └── 09-Code-Index-MCP.md
```

**Quick Navigation:**

- **New Agent?** → Start with [AGENT_REGISTRY.md](./AGENT_REGISTRY.md)
- **Need to know WHO does WHAT?** → [AGENTS/](./AGENTS/) folder
- **Need technical HOW-TO?** → [Phase-2-God-Tier/](./Phase-2-God-Tier/)
- **Need to understand workflow integration?** → [WORKFLOWS/](./WORKFLOWS/)

---

## 🤖 AGENT SOPs (WHO)

Agent SOPs define **roles, responsibilities, workflows, and decision-making** for each AI agent.

### Active Agents

| SOP                                             | Agent ID | Role               | Status   | Priority |
| ----------------------------------------------- | -------- | ------------------ | -------- | -------- |
| [AGENT-MOLT.md](./AGENTS/AGENT-MOLT.md)         | AGT-001  | Production Manager | ✅ ACTIVE | CRITICAL |
| [AGENT-OPENCODE.md](./AGENTS/AGENT-OPENCODE.md) | AGT-002  | Lead Engineer      | ✅ ACTIVE | CRITICAL |

### Planned Agents

| SOP                                                 | Agent ID | Role                  | Status     | Priority |
| --------------------------------------------------- | -------- | --------------------- | ---------- | -------- |
| [AGENT-GUARDIAN.md](./AGENTS/AGENT-GUARDIAN.md)     | AGT-003  | Security/Quality      | 📋 PLANNED | HIGH     |
| [AGENT-TECHNICIAN.md](./AGENTS/AGENT-TECHNICIAN.md) | AGT-004  | DevOps/Infrastructure | 📋 PLANNED | HIGH     |
| [AGENT-HISTORIAN.md](./AGENTS/AGENT-HISTORIAN.md)   | AGT-005  | Content/Culture       | 📋 PLANNED | MEDIUM   |
| [AGENT-PM.md](./AGENTS/AGENT-PM.md)                 | AGT-006  | Project Management    | 📋 PLANNED | LOW      |
| [AGENT-ANALYST.md](./AGENTS/AGENT-ANALYST.md)       | AGT-007  | Data/Metrics          | 📋 PLANNED | LOW      |
| [AGENT-CODESENTINEL.md](./AGENTS/AGENT-CODESENTINEL.md) | AGT-010  | Codebase Change Tracking | 📋 PLANNED | MEDIUM   |

**What's in an Agent SOP?**

- ✅ Purpose and operational context
- ✅ Decision matrix (what work to take vs escalate)
- ✅ Standard workflows with step-by-step procedures
- ✅ Error recovery procedures with decision trees
- ✅ Agent handoff protocols
- ✅ Success metrics and KPIs
- ✅ Onboarding notes for new instances

---

## 🔧 TECHNICAL SOPs (HOW)

Technical SOPs define **implementation details** for infrastructure, security, and automation.

### Phase 2: God-Tier SOPs

| SOP                                                                           | Priority    | Time | Agent Owner | Purpose                                |
| ----------------------------------------------------------------------------- | ----------- | ---- | ----------- | -------------------------------------- |
| [01-Security-Master.md](./Phase-2-God-Tier/01-Security-Master.md)             | 🔴 CRITICAL | 4-6h | Guardian    | Security hardening & incident response |
| [02-Self-Healing.md](./Phase-2-God-Tier/02-Self-Healing.md)                   | 🔴 CRITICAL | 3-4h | Technician  | Auto-recovery & fault tolerance        |
| [05-Database-Optimization.md](./Phase-2-God-Tier/05-Database-Optimization.md) | 🟠 HIGH     | 2-3h | Technician  | Query optimization & maintenance       |
| [04-Caching-Strategy.md](./Phase-2-God-Tier/04-Caching-Strategy.md)           | 🟠 HIGH     | 2-3h | OpenCode    | Multi-layer caching                    |
| [06-CI-CD-Pipeline.md](./Phase-2-God-Tier/06-CI-CD-Pipeline.md)               | 🟡 MEDIUM   | 4-6h | OpenCode    | Deployment automation                  |
| [07-Testing-Framework.md](./Phase-2-God-Tier/07-Testing-Framework.md)         | 🟡 MEDIUM   | 3-4h | OpenCode    | Testing standards                      |
| [09-Code-Index-MCP.md](./Phase-2-God-Tier/09-Code-Index-MCP.md)               | 🟡 MEDIUM   | 1-2h | OpenCode    | Code indexing + MCP bridge operations  |
| [03-Auto-SOP-Generator.md](./Phase-2-God-Tier/03-Auto-SOP-Generator.md)       | 🟢 LOW      | 3-4h | PM-Agent    | AI documentation                       |
| [08-Growth-Engine.md](./Phase-2-God-Tier/08-Growth-Engine.md)                 | 🟢 MEDIUM   | 4-6h | Molt        | Analytics & growth                     |

**Implementation Priority:**

1. **Week 1:** Security (01) + Self-Healing (02)
2. **Week 2:** Database (05) + Caching (04)
3. **Week 3:** CI/CD (06) + Testing (07)
4. **Week 4:** Growth (08) + Auto-SOP (03)

---

## 🔗 WORKFLOW INTEGRATION

**[WORKFLOW_INTEGRATION.md](./WORKFLOWS/WORKFLOW_INTEGRATION.md)** maps how agents use technical SOPs.

**Key Integration Points:**

- **Content Processing** (Molt) → Uses 02-Self-Healing + 04-Caching + 08-Growth
- **Production Deployment** (OpenCode) → Uses 06-CI-CD + 07-Testing + 02-Self-Healing
- **Security Response** (Guardian) → Uses 01-Security-Master + 02-Self-Healing
- **Database Maintenance** (Technician) → Uses 05-Database + 02-Self-Healing

**When to use:**

- Agent unsure which technical SOP applies
- Mapping workflows across agents
- Understanding system-wide procedures

---

## 📊 IMPLEMENTATION TRACKER

### Active Implementations

#### Week 1: Security & Reliability

- [ ] **01-Security-Master.md**

  - [ ] Cloudflare WAF setup

  - [ ] Supabase RLS policies

  - [ ] Vault configuration

  - [ ] Audit logging

  - **Owner:** Guardian (when active)

  - **Current:** OpenCode (interim)

- [ ] **02-Self-Healing.md**

  - [ ] Health monitoring

  - [ ] Circuit breakers

  - [ ] Auto-recovery rules

  - **Owner:** Technician (when active)

  - **Current:** Molt + OpenCode (interim)

#### Week 2: Performance

- [ ] **05-Database-Optimization.md**

  - [ ] Index creation

  - [ ] Query optimization

  - **Owner:** Technician

- [ ] **04-Caching-Strategy.md**

  - [ ] Redis setup

  - [ ] CDN configuration

  - **Owner:** OpenCode

#### Week 3: Automation

- [ ] **06-CI-CD-Pipeline.md**

  - [ ] GitHub Actions workflows

  - [ ] Automated testing

  - **Owner:** OpenCode

- [ ] **07-Testing-Framework.md**

  - [ ] Unit test suite

  - [ ] Integration tests

  - **Owner:** OpenCode

#### Week 4: Intelligence

- [ ] **08-Growth-Engine.md**

  - [ ] Analytics setup

  - [ ] Viral loop implementation

  - **Owner:** Molt

- [ ] **03-Auto-SOP-Generator.md**

  - [ ] AI documentation pipeline

  - **Owner:** PM-Agent (when active)

---

## 🎯 QUICK ACCESS

### "I need to..."

**Deploy to production**
→ AGENT: OpenCode
→ SOP: [AGENT-OPENCODE.md](./AGENTS/AGENT-OPENCODE.md) Workflow 1
→ TECH: [06-CI-CD-Pipeline.md](./Phase-2-God-Tier/06-CI-CD-Pipeline.md)

**Process a song**
→ AGENT: Molt
→ SOP: [AGENT-MOLT.md](./AGENTS/AGENT-MOLT.md) Workflow 1
→ TECH: [02-Self-Healing.md](./Phase-2-God-Tier/02-Self-Healing.md) E002

**Fix a security issue**
→ AGENT: Guardian (escalate to OpenCode for implementation)
→ SOP: [AGENT-GUARDIAN.md](./AGENTS/AGENT-GUARDIAN.md) (planned)
→ TECH: [01-Security-Master.md](./Phase-2-God-Tier/01-Security-Master.md)

**Optimize database performance**
→ AGENT: Technician (or OpenCode interim)
→ SOP: [AGENT-TECHNICIAN.md](./AGENTS/AGENT-TECHNICIAN.md) (planned)
→ TECH: [05-Database-Optimization.md](./Phase-2-God-Tier/05-Database-Optimization.md)

**Handle an error automatically**
→ AGENT: Molt (self-healing)
→ SOP: [AGENT-MOLT.md](./AGENTS/AGENT-MOLT.md) Error Recovery
→ TECH: [02-Self-Healing.md](./Phase-2-God-Tier/02-Self-Healing.md)

**Onboard a new agent**
→ START: [AGENT_REGISTRY.md](./AGENT_REGISTRY.md)
→ READ: Assigned Agent SOP
→ REVIEW: [WORKFLOW_INTEGRATION.md](./WORKFLOWS/WORKFLOW_INTEGRATION.md)

---

## 🚨 EMERGENCY CONTACTS

**Critical System Down:**

1. Check: [02-Self-Healing.md](./Phase-2-God-Tier/02-Self-Healing.md) Recovery Procedures
2. Escalate: OpenCode → Infrastructure
3. Human: On-call engineer (PagerDuty)

**Security Breach:**

1. Check: [01-Security-Master.md](./Phase-2-God-Tier/01-Security-Master.md) Incident Response
2. Escalate: Guardian → OpenCode (implementation)
3. Human: Security team immediately

**Data Loss:**

1. Check: [05-Database-Optimization.md](./Phase-2-God-Tier/05-Database-Optimization.md) Recovery
2. Escalate: Technician → Human DBA
3. Human: Tech lead + CTO

---

## 🔄 VERSION CONTROL

All SOPs follow semantic versioning: `MAJOR.MINOR.PATCH`

### Recent Changes

#### v2.1.0 - 2026-02-11

**Added Agent SOPs Structure**

- ✅ Created [AGENT_REGISTRY.md](./AGENT_REGISTRY.md)
- ✅ Created [AGENTS/](./AGENTS/) folder with Molt & OpenCode SOPs
- ✅ Created [WORKFLOWS/](./WORKFLOWS/) folder with integration guide
- ✅ Reorganized SOP_INDEX.md to show new structure
- ✅ Added implementation tracker

#### v2.0.0 - 2026-02-10

**Complete Package Population**

- ✅ All 8 Phase-2 God-Tier SOPs created
- ✅ Deployment configurations (30-Implementation/)
- ✅ Operations guides (50-Operations/)
- ✅ Architecture diagrams (20-Architecture/)

#### v1.0.0 - 2026-02-01

**Initial Technical SOPs**

- ✅ Phase 1 Foundation SOPs
- ✅ Phase 2 God-Tier SOPs

### Change Log Format

All SOPs include version history at the bottom:

```markdown
## v2.0.0 - 2026-02-11
### Added
- New feature X
- New procedure Y

### Changed
- Updated step 3 in workflow A
- Modified threshold from 5 to 10

### Fixed
- Race condition in procedure B
- Missing error handling

### Deprecated
- Old method (replaced by new)
```

---

## 📈 METRICS

### SOP Coverage

- **Agent SOPs:** 2 active, 5 planned (28% complete)
- **Technical SOPs:** 8 active (100% complete)
- **Workflow Integrations:** 4 documented
- **Total SOPs:** 15+ with plans for 20+

### Implementation Status

- **Security (01):** ⬜ Not started
- **Self-Healing (02):** 🟡 In progress
- **Database (05):** ⬜ Not started
- **Caching (04):** ⬜ Not started
- **CI/CD (06):** 🟡 In progress
- **Testing (07):** ⬜ Not started
- **Growth (08):** ⬜ Not started
- **Auto-SOP (03):** ⬜ Not started

---

## 🔗 RELATED DOCUMENTATION

### For Agents

- **System Overview:** [AGENT_REGISTRY.md](./AGENT_REGISTRY.md)
- **Role Definitions:** [10-Foundations/AGENT_HANDSHAKE.md](../10-Foundations/AGENT_HANDSHAKE.md)
- **Core Principles:** [10-Foundations/SYSTEM_PHILOSOPHY.md](../10-Foundations/SYSTEM_PHILOSOPHY.md)

### For Implementation

- **Deployment:** [30-Implementation/](../30-Implementation/)
- **Operations:** [50-Operations/](../50-Operations/)
- **Architecture:** [20-Architecture/diagrams/](../20-Architecture/diagrams/)

### For Training

- **Code Style:** [70-Training/best-practices/CODE_STYLE.md](../70-Training/best-practices/CODE_STYLE.md)
- **Security:** [70-Training/best-practices/SECURITY.md](../70-Training/best-practices/SECURITY.md)

---

## 📝 NOTES FOR AI AGENTS

**When using this index:**

1. **Always check version** - Ensure you're reading latest version
2. **Follow decision trees** - Use Agent SOP decision matrices
3. **Reference technical SOPs** - For implementation details
4. **Escalate appropriately** - Don't work outside your role
5. **Update SOPs** - When you find gaps or improvements

**Version Control Rules:**

- Patch changes (0.0.X): Clarifications, typos
- Minor changes (0.X.0): New procedures, updates
- Major changes (X.0.0): Structural changes, role redefinitions

**SOP Updates Require:**

- Change log entry
- Version bump
- Review by complementary agent
- Approval by human (for major changes)

---

**Total SOPs:** 15+ documented, 20+ planned
**Total Implementation Time:** 25-35 hours for Phase 2
**Status:** Production Ready, Continuously Improving
**Next Review:** 2026-02-18 (Weekly)

---

*"Every agent has a role. Every role has an SOP. Every SOP is version controlled. This is how we scale."*
