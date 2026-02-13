# 🔗 WORKFLOW INTEGRATION GUIDE

> **How agents use technical SOPs to accomplish work**  
> **SOP ID:** WORKFLOW-INTEGRATION  
> **Version:** 1.0.0  
> **Last Updated:** 2026-02-11

---

## 🎯 PURPOSE

This document maps the **relationship** between:
- **Agent SOPs** (WHO does the work)
- **Technical SOPs** (HOW to do the work)
- **System Workflows** (WHAT work to do)

**For AI Agents:** This is your reference for "which technical SOP do I use when?"

**For Humans:** This shows how the entire system operates cohesively.

---

## 🏗️ INTEGRATION ARCHITECTURE

```mermaid
flowchart TB
    subgraph Agents["🤖 Agent Layer - WHO"]
        Molt["AGT-001: Molt<br/>Production Manager"]
        OpenCode["AGT-002: OpenCode<br/>Lead Engineer"]
        Guardian["AGT-003: Guardian<br/>Security"]
        Technician["AGT-004: Technician<br/>DevOps"]
    end
    
    subgraph Workflows["📋 Workflow Layer - WHAT"]
        Content["Content Processing"]
        Deploy["Deployment"]
        Monitor["Monitoring"]
        Secure["Security"]
        Optimize["Optimization"]
    end
    
    subgraph TechnicalSOPs["📚 Technical SOPs - HOW"]
        S01["01-Security-Master"]
        S02["02-Self-Healing"]
        S03["03-Auto-SOP-Generator"]
        S04["04-Caching-Strategy"]
        S05["05-Database-Optimization"]
        S06["06-CI-CD-Pipeline"]
        S07["07-Testing-Framework"]
        S08["08-Growth-Engine"]
    end
    
    Molt --> Content
    Molt --> Monitor
    Molt --> Optimize
    
    OpenCode --> Deploy
    OpenCode --> Optimize
    
    Guardian --> Secure
    
    Technician --> Monitor
    Technician --> Deploy
    
    Content -.->|Uses| S02
    Content -.->|Uses| S04
    Content -.->|Uses| S05
    
    Deploy -.->|Uses| S06
    Deploy -.->|Uses| S07
    
    Monitor -.->|Uses| S02
    Monitor -.->|Uses| S08
    
    Secure -.->|Uses| S01
    
    Optimize -.->|Uses| S04
    Optimize -.->|Uses| S05
    Optimize -.->|Uses| S08
```

---

## 📋 AGENT → TECHNICAL SOP MAPPING

### AGT-001: Molt (Production Manager)

**Primary Workflows:**
1. Content Processing Pipeline
2. System Health Monitoring
3. Cost Optimization Analysis
4. User Query Handling

**Technical SOPs Used:**

| Workflow | Technical SOP | Usage Context |
|----------|---------------|---------------|
| **Content Processing** | 02-Self-Healing | Auto-retry on transcription failure |
| **Content Processing** | 04-Caching-Strategy | ChromaDB vector search caching |
| **Content Processing** | 08-Growth-Engine | Quality score tracking |
| **System Monitoring** | 02-Self-Healing | Health check implementation |
| **System Monitoring** | 08-Growth-Engine | Metrics and analytics |
| **Cost Optimization** | 04-Caching-Strategy | Cache hit rate analysis |
| **Cost Optimization** | 05-Database-Optimization | Query optimization |

**When to Reference:**
- When automatic recovery is needed → See 02-Self-Healing E001-E004
- When cache behavior seems off → See 04-Caching-Strategy troubleshooting
- When database queries are slow → See 05-Database-Optimization query tuning

---

### AGT-002: OpenCode (Lead Engineer)

**Primary Workflows:**
1. New Feature Development
2. Production Debugging
3. Database Migration
4. Security Patch Implementation

**Technical SOPs Used:**

| Workflow | Technical SOP | Usage Context |
|----------|---------------|---------------|
| **Feature Development** | 06-CI-CD-Pipeline | Deployment procedures |
| **Feature Development** | 07-Testing-Framework | Test requirements |
| **Feature Development** | 01-Security-Master | Security review checklist |
| **Production Debugging** | 02-Self-Healing | Monitoring and alerting |
| **Database Migration** | 05-Database-Optimization | Migration best practices |
| **Security Patches** | 01-Security-Master | Security procedures |

**When to Reference:**
- Before deploying → Follow 06-CI-CD-Pipeline checklist
- When writing tests → Use 07-Testing-Framework patterns
- When handling security → Apply 01-Security-Master hardening

---

### AGT-003: Guardian (Security Agent) [PLANNED]

**Primary Workflows:**
1. Security Audit
2. Vulnerability Assessment
3. Penetration Testing
4. Incident Response

**Technical SOPs Used:**

| Workflow | Technical SOP | Usage Context |
|----------|---------------|---------------|
| **Security Audit** | 01-Security-Master | Complete security checklist |
| **Vulnerability Assessment** | 01-Security-Master | CVE checking procedures |
| **Penetration Testing** | 02-Self-Healing | Chaos engineering |
| **Incident Response** | 01-Security-Master | Incident response plan |

**When to Reference:**
- Security review → Complete 01-Security-Master Phase 1-7
- Testing resilience → Use 02-Self-Healing chaos experiments

---

### AGT-004: Technician (DevOps Agent) [PLANNED]

**Primary Workflows:**
1. Infrastructure Deployment
2. System Maintenance
3. Performance Optimization
4. Backup & Recovery

**Technical SOPs Used:**

| Workflow | Technical SOP | Usage Context |
|----------|---------------|---------------|
| **Infrastructure Deployment** | 06-CI-CD-Pipeline | Full deployment automation |
| **System Maintenance** | 05-Database-Optimization | Maintenance procedures |
| **Performance Optimization** | 04-Caching-Strategy | Cache implementation |
| **Performance Optimization** | 05-Database-Optimization | Query optimization |
| **Backup & Recovery** | 02-Self-Healing | Recovery procedures |

**When to Reference:**
- Deploying infrastructure → Follow 06-CI-CD-Pipeline exactly
- Optimizing performance → Use 04-Caching + 05-Database together
- System failure → Execute 02-Self-Healing recovery plan

---

## 🔄 WORKFLOW → SOP CROSS-REFERENCE

### Workflow: Content Processing

**Description:** Process a new song through the MARS pipeline

**Agent:** Molt (AGT-001)

**Technical SOPs Referenced:**
1. **02-Self-Healing** (Error Recovery)
   - Section: E002 API Rate Limit
   - Used when: OpenAI/Gemini rate limit hit
   - Action: Implement exponential backoff

2. **04-Caching-Strategy** (ChromaDB)
   - Section: Vector Search Optimization
   - Used when: Querying cultural context
   - Action: Use cached embeddings when available

3. **08-Growth-Engine** (Quality Metrics)
   - Section: Success Metrics
   - Used when: Calculating quality_score
   - Action: Apply scoring algorithm

**Integration Points:**
```
Molt starts content processing
│
├─ Step 1: Transcribe audio
│  ├─ Call OpenAI Whisper API
│  ├─ IF rate limit error → Reference 02-Self-Healing E002
│  └─ Store result
│
├─ Step 2: Query cultural context
│  ├─ Search ChromaDB
│  ├─ Reference 04-Caching-Strategy for cache usage
│  └─ Retrieve relevant documents
│
├─ Step 3: Validate with Gemini
│  ├─ Call Gemini API
│  ├─ IF rate limit error → Reference 02-Self-Healing E002
│  └─ Get quality assessment
│
└─ Step 4: Calculate quality score
   └─ Reference 08-Growth-Engine scoring formula
```

---

### Workflow: Production Deployment

**Description:** Deploy new code to production

**Agent:** OpenCode (AGT-002) with Technician support

**Technical SOPs Referenced:**
1. **06-CI-CD-Pipeline** (Deployment)
   - Section: Phase 7 - Render Deployment
   - Used when: Deploying to production
   - Action: Follow deployment checklist

2. **07-Testing-Framework** (Testing)
   - Section: Pre-Deployment Checklist
   - Used when: Validating build
   - Action: Run full test suite

3. **02-Self-Healing** (Monitoring)
   - Section: Health Check System
   - Used when: Post-deploy validation
   - Action: Verify health endpoints

**Integration Points:**
```
OpenCode initiates deployment
│
├─ Step 1: Pre-deployment checks
│  ├─ Run tests → Reference 07-Testing-Framework
│  ├─ Security audit → Reference 01-Security-Master
│  └─ Verify no uncommitted changes
│
├─ Step 2: Deploy to staging
│  ├─ Follow 06-CI-CD-Pipeline staging steps
│  └─ Run smoke tests
│
├─ Step 3: Deploy to production
│  ├─ Follow 06-CI-CD-Pipeline production steps
│  ├─ Create backup first
│  └─ Execute deployment
│
├─ Step 4: Post-deployment validation
│  ├─ Run health checks → Reference 02-Self-Healing
│  ├─ Check metrics dashboard
│  └─ Verify services responding
│
└─ Step 5: Handoff to Molt
   └─ "Production deployment complete, monitoring active"
```

---

### Workflow: Security Incident Response

**Description:** Respond to security breach or vulnerability

**Agent:** Guardian (AGT-003) with OpenCode support

**Technical SOPs Referenced:**
1. **01-Security-Master** (Response)
   - Section: Phase 6 - Security Hardening
   - Used when: Incident detected
   - Action: Execute incident response plan

2. **02-Self-Healing** (Recovery)
   - Section: Automatic Recovery
   - Used when: System under attack
   - Action: Isolate affected components

**Integration Points:**
```
Guardian detects security incident
│
├─ Step 1: Assess severity
│  ├─ Reference 01-Security-Master severity matrix
│  └─ Determine impact level
│
├─ Step 2: Contain threat
│  ├─ Isolate affected systems
│  ├─ Block suspicious IPs
│  └─ Enable WAF rules
│
├─ Step 3: Escalate to OpenCode
│  ├─ "Implement security patch for [vulnerability]"
│  ├─ Provide specific fix requirements
│  └─ Reference 01-Security-Master hardening steps
│
├─ Step 4: OpenCode implements fix
│  ├─ Develop minimal patch
│  ├─ Test in staging
│  └─ Deploy to production
│
└─ Step 5: Verify resolution
   ├─ Re-run security scan
   ├─ Monitor for 24 hours
   └─ Update security documentation
```

---

### Workflow: Database Maintenance

**Description:** Perform scheduled database maintenance

**Agent:** Technician (AGT-004)

**Technical SOPs Referenced:**
1. **05-Database-Optimization** (Maintenance)
   - Section: Phase 1 - Index Optimization
   - Used when: Vacuuming, analyzing
   - Action: Follow maintenance checklist

2. **02-Self-Healing** (Monitoring)
   - Section: Health Checks
   - Used when: Pre/post maintenance
   - Action: Verify database health

**Integration Points:**
```
Technician schedules maintenance window
│
├─ Step 1: Pre-maintenance
│  ├─ Create backup
│  ├─ Check health → Reference 02-Self-Healing
│  └─ Notify team
│
├─ Step 2: Execute maintenance
│  ├─ Follow 05-Database-Optimization procedures
│  ├─ Vacuum and analyze tables
│  ├─ Update statistics
│  └─ Check for bloat
│
├─ Step 3: Post-maintenance
│  ├─ Verify health → Reference 02-Self-Healing
│  ├─ Check query performance
│  └─ Update documentation
│
└─ Step 4: Report completion
   └─ "Maintenance complete, all systems healthy"
```

---

## 📚 COMPLETE SOP REFERENCE MATRIX

| Technical SOP | Primary Agents | Workflows | Key Sections |
|---------------|----------------|-----------|--------------|
| **01-Security-Master** | Guardian, OpenCode | Security audits, Incident response, Patch deployment | Phase 6 (Hardening), Incident Response |
| **02-Self-Healing** | Molt, Technician | Error recovery, Health monitoring, Auto-remediation | E001-E004 errors, Circuit breakers, Health checks |
| **03-Auto-SOP-Generator** | PM-Agent, Molt | Documentation updates, SOP creation | AI documentation generation |
| **04-Caching-Strategy** | Molt, Technician | Performance optimization, API response caching | Redis configuration, CDN setup |
| **05-Database-Optimization** | Technician, OpenCode | Query optimization, Maintenance, Migrations | Index optimization, Query tuning |
| **06-CI-CD-Pipeline** | OpenCode, Technician | Deployment, Testing, Automation | Render deployment, GitHub Actions |
| **07-Testing-Framework** | OpenCode | Test creation, Coverage, Validation | Unit tests, Integration tests, E2E |
| **08-Growth-Engine** | Molt, Analyst | Analytics, Quality metrics, User tracking | Success metrics, Viral loops |

---

## 🎯 DECISION TREES

### "Which SOP do I use?"

```
Starting a new task...
│
├─ Is it about SECURITY?
│  ├─ Audit → 01-Security-Master Phase 1-3
│  ├─ Incident → 01-Security-Master Phase 6 + 02-Self-Healing
│  └─ Hardening → 01-Security-Master Phase 4-7
│
├─ Is it about ERROR RECOVERY?
│  ├─ Automatic retry → 02-Self-Healing Phase 1
│  ├─ Circuit breaker → 02-Self-Healing Phase 1.3
│  └─ Predictive healing → 02-Self-Healing Phase 2
│
├─ Is it about DEPLOYMENT?
│  ├─ Production deploy → 06-CI-CD-Pipeline Phase 7
│  ├─ Testing → 07-Testing-Framework
│  └─ Rollback → 02-Self-Healing Recovery Procedures
│
├─ Is it about PERFORMANCE?
│  ├─ Caching → 04-Caching-Strategy
│  ├─ Database → 05-Database-Optimization
│  └─ Monitoring → 08-Growth-Engine
│
├─ Is it about DOCUMENTATION?
│  └─ Auto-generation → 03-Auto-SOP-Generator
│
└─ Unclear?
   ├─ Check AGENT_REGISTRY.md
   ├─ Consult with other agent
   └─ Ask human for clarification
```

---

## 🚨 EMERGENCY REFERENCE

**When everything is on fire, use these:**

1. **System Down**
   - Check: 02-Self-Healing → Recovery Procedures
   - Escalate: To OpenCode if infrastructure issue

2. **Security Breach**
   - Check: 01-Security-Master → Incident Response
   - Escalate: To Guardian immediately

3. **Database Corruption**
   - Check: 05-Database-Optimization → Recovery
   - Escalate: To Technician + Human DBA

4. **Deployment Failed**
   - Check: 06-CI-CD-Pipeline → Rollback Procedures
   - Escalate: To OpenCode

5. **Cost Spike**
   - Check: 04-Caching-Strategy + 05-Database-Optimization
   - Escalate: To Molt for analysis

---

## 📝 VERSION HISTORY

### v1.0.0 - 2026-02-11
**Initial creation**
- ✅ Agent → Technical SOP mapping
- ✅ Workflow cross-reference
- ✅ Decision trees
- ✅ Emergency reference

---

**SOP Owner:** System Architecture Team  
**Next Review:** 2026-03-11 (Monthly)  
**Distribution:** All agents + AGENT_REGISTRY.md

---

*"Know your role. Know your SOPs. When in doubt, consult the integration guide."*
