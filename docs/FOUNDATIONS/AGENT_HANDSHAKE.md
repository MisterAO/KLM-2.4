# 🤝 Agent Handshake Protocol

## Molt & OpenCode: The Dual-Agent Architecture

---

## 🎭 The Personas

### 1. Molt (The AI Studio Manager)
**Role:** Production oversight, domain knowledge, database integrity

**Primary Interface:**
- Molt Hub (Browser)
- n8n Webhooks
- Telegram Bot

**Specialization:**
- Processing songs (Ingest, Stems, Lyrics)
- Checking library status
- Explaining "Golden Era" brand DNA
- Triggering established Missions/SOPs
- Cost tracking and optimization

**When to use Molt:**
- ✅ Content processing workflows
- ✅ Status checks and monitoring
- ✅ Business logic questions
- ✅ Cost analysis
- ✅ User-facing operations

---

### 2. OpenCode (The AI Lead Engineer)
**Role:** Code modification, infrastructure, DevOps

**Primary Interface:**
- Terminal (TUI)
- VS Code Extension
- Git operations

**Specialization:**
- Writing new Python workers
- Debugging API server crashes
- Database schema changes
- Optimizing ComfyUI workflows
- Complex terminal maintenance

**When to use OpenCode:**
- ✅ Writing new code
- ✅ Infrastructure changes
- ✅ Debugging errors
- ✅ Git operations
- ✅ System-level fixes

---

## 🏎️ Handshake Protocols

### Protocol A: Feature Handoff (Molt → OpenCode)

**Scenario:** User wants new feature (e.g., "Add Instagram poster generator")

**Flow:**
1. **Molt** acknowledges request
2. **Molt** creates architectural spec
3. **Molt** signals handoff:
   > "I've drafted requirements for Instagram worker. 
   > Switch to **OpenCode** and ask: 
   > `Implement InstagramWorker.py per AGENTS_HANDSHAKE.md spec`"
4. **OpenCode** implements the code

**Example:**
```
User: "Add TikTok video generator"

Molt: Creates spec
  - Input: Song metadata
  - Output: 15-60s video
  - Format: 9:16 vertical
  - Requirements: Visuals, captions, music

Molt → OpenCode: "Implement TikTokWorker"

OpenCode: Creates src/workers/tiktok_worker.py
```

---

### Protocol B: Production Registration (OpenCode → Molt)

**Scenario:** OpenCode finishes new worker

**Flow:**
1. **OpenCode** completes file
2. **OpenCode** signals handoff:
   > "Worker built and tested. Switch to **Molt** 
   > and tell it: `Register new TikTok Worker in missions`"
3. **Molt** registers capability
4. **Molt** starts using in pipeline

**Example:**
```
OpenCode: Created tiktok_worker.py ✓

OpenCode → Molt: "Register tiktok_worker"

Molt: Updates mission registry
  - Adds to workflow
  - Configures triggers
  - Sets cost tracking
  - Tests integration

Molt: "TikTok Worker ready for production"
```

---

### Protocol C: Critical Failure Bridge

**Scenario:** API server or mission fails repeatedly

**Flow:**
1. **Molt** detects system error
2. **Molt** attempts fixes (retries, fallbacks)
3. **Molt** provides traceback
4. **Molt** signals escalation:
   > "Runtime error I cannot resolve. 
   > Provide this traceback to **OpenCode** for deep-system fix"
5. **OpenCode** investigates and fixes root cause

**Example:**
```
Molt: "Database connection failing"
  - Retried 3x ✗
  - Fallback activated ✗
  - Error: Connection pool exhausted

Molt → OpenCode: "Fix database pool exhaustion"

OpenCode: 
  - Investigates connection leaks
  - Fixes pool configuration
  - Adds monitoring
  - Updates retry logic

OpenCode → Molt: "Fixed. Connection pool optimized."
```

---

## 🛠️ Combined Agent Rules

### Rule 1: Shared Memory
Both agents must read upon initialization:
- `AGENTS.md` (this file)
- `AGENTS_HANDSHAKE.md` (handshake protocols)

### Rule 2: Version Control Authority
- **OpenCode ONLY** performs complex git operations
- **OpenCode ONLY** refactors core infrastructure
- Molt can commit data changes, not code changes

### Rule 3: Cost Guard
- **Molt** tracks all costs
- If OpenCode builds something expensive, Molt reports it
- Dashboard shows cost breakdown by agent

### Rule 4: Single Source of Truth
- **Molt** manages the *data* (songs, users, content)
- **OpenCode** manages the *schema* (database structure)
- Both read from `master_vocab.db`

---

## 📋 Decision Matrix

| Task | Use | Why |
|------|-----|-----|
| Process song lyrics | Molt | Domain expertise |
| Fix database schema | OpenCode | Infrastructure |
| Check system status | Molt | Monitoring |
| Write new worker | OpenCode | Code creation |
| Debug crash | OpenCode | Technical depth |
| Optimize costs | Molt | Business logic |
| Deploy to production | Both | Coordination needed |

---

## 🚀 Vision

By running **Molt** (Production) and **OpenCode** (Development) in parallel, we achieve a **"Headless Studio"** that is both:
- **Stable** (Molt handles operations)
- **Rapidly evolving** (OpenCode builds features)

This dual-agent architecture allows the system to run autonomously while continuously improving.

---

## 🔗 Related Documentation

- **System Philosophy:** [./SYSTEM_PHILOSOPHY.md](./SYSTEM_PHILOSOPHY.md)
- **Implementation:** [../30-Implementation/](../30-Implementation/)
- **Operations:** [../50-Operations/](../50-Operations/)

---

**Key Takeaway:** Know which agent to use when. When in doubt, Molt for business/logic, OpenCode for code/infrastructure.
