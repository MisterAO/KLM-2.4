# Agent Availability Matrix

**Last Updated:** 2026-02-11 14:30 UTC  
**Hub:** [MULTI_CHAT_COHESION_HUB.md](./MULTI_CHAT_COHESION_HUB.md)  
**Collective Hub:** [COLLECTIVE_HUB.md](./COLLECTIVE_HUB.md)

---

## Current Status

| Agent  | Chat ID | Status    | Capacity | Current Task |
|--------|---------|-----------|----------|--------------|
| YOU    | Chat #4 | 🔴 OFF    | - | - |
| OPENCODE | Chat #1 | 🔴 OFF    | - | - |
| MOLT   | Chat #2 | 🔴 OFF    | - | - |
| HISTORIAN | Chat #3 | 🔴 OFF    | - | - |
| BIZDEV | Chat #5 | 🔴 OFF    | - | - |
| CREATIVE | Chat #6 | 🔴 OFF    | - | - |
| GUARDIAN | N/A | ⚪ OFFLINE | - | - |
| TECHNICIAN | N/A | ⚪ OFFLINE | - | - |
| PM-AGENT | N/A | ⚪ OFFLINE | - | Coordination |

## Chat Assignment

| Chat # | Agent     | Primary Focus              |
|--------|-----------|---------------------------|
| #1     | OPENCODE  | Backend, API, Infrastructure|
| #2     | MOLT      | Content, Processing, Users |
| #3     | HISTORIAN | Documentation, Knowledge   |
| #4     | YOU       | Planning, Decisions       |
| #5     | BIZDEV    | Business, Finance        |
| #6     | CREATIVE  | Art, Music, Video, Brand |

## Status Legend

| Status | Meaning |
|--------|---------|
| 🟢 FREE | Available, no active task |
| 🟡 BUSY | Active task in progress |
| 🔵 WAIT | Waiting for dependency |
| 🔴 OFF | No active session |
| ⚪ OFFLINE | Agent not yet active |

## Status Legend

| Status | Meaning |
|--------|---------|
| 🟢 FREE | Available, no active task |
| 🟡 BUSY | Active task in progress |
| 🔵 WAIT | Waiting for dependency |
| 🔴 OFF | No active session |

## Best Use Guidelines

| Task Type | Primary Agent | Secondary |
|-----------|---------------|-----------|
| Build API | OPENCODE | - |
| Process songs | MOLT | OPENCODE |
| Write docs | HISTORIAN | OPENCODE |
| Security review | GUARDIAN | OPENCODE |
| Infrastructure | TECHNICIAN | OPENCODE |
| Planning | YOU | PM-AGENT |

## Quick Assignment

```
Need API work? → Chat #1 (OPENCODE)
Need song processing? → Chat #2 (MOLT)
Need docs? → Chat #3 (HISTORIAN)
Need decision? → Chat #4 (YOU)
```

---

## How to Update Status

```markdown
## Status Update - [TIMESTAMP]

**Agent:** OPENCODE
**Chat:** #1
**Status:** 🟡 BUSY
**Current Task:** Building /api/lyrics/search endpoint
**Progress:** 60%
**Blockers:** None
**Outputs For:** MOLT (API endpoint), HISTORIAN (Docs)
**Updated:** [TIMESTAMP]
```
