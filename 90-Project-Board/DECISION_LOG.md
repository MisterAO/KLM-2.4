# Cross-Chat Decision Log

**Last Updated:** 2026-02-11 14:30 UTC  
**Hub:** [MULTI_CHAT_COHESION_HUB.md](./MULTI_CHAT_COHESION_HUB.md)

---

## Golden Rules

> **Every decision that affects multiple agents must be logged here.**

This prevents:
- Contradictory decisions across chats
- Duplicate work
- Context fragmentation

---

## Today's Decisions

| ID | Decision | Made By | Chat | Impact | Status |
|----|----------|---------|------|--------|--------|
| DEC-20260212-001 | Add deterministic LCI/MCP smoke test | OpenCode | MCP Bridge Stable | MEDIUM | ACTIVE |
| DEC-20260212-002 | Rewrite `.lci.kdl` to official include/exclude blocks | OpenCode | MCP Bridge Stable | HIGH | ACTIVE |

## Decision: Add deterministic LCI/MCP smoke test

**ID:** DEC-20260212-001
**Date:** 2026-02-12
**Made By:** OpenCode (AGT-002)
**Chat:** MCP Bridge Stable

### Decision
Add `scripts/lci_mcp_smoke_test.py` to provide a repeatable, automated validation for LCI config + MCP bridge startup.

### Rationale
We need a stable "definition of done" for MCP bridge reliability across frequent refactors.

### Impact
- Ensures consistent checks before PR/merge
- Makes failures reproducible across environments (Windows vs Codespaces)

### Related
- `40-SOPs/Phase-2-God-Tier/09-Code-Index-MCP.md`
- `scripts/lci_mcp_smoke_test.py`

### Status
- ACTIVE

## Decision: Rewrite `.lci.kdl` to official schema

**ID:** DEC-20260212-002
**Date:** 2026-02-12
**Made By:** OpenCode (AGT-002)
**Chat:** MCP Bridge Stable

### Decision
Rewrite `.lci.kdl` to use `include {}` / `exclude {}` blocks so LCI actually recognizes patterns.

### Rationale
`lci config show/validate` indicated the prior format resulted in 0 include/exclude patterns being applied.

### Impact
- Restores real indexing (no more `Files indexed: 0`)
- Enables exclude patterns that reduce noise and speed up retrieval

### Related
- `.lci.kdl`
- `npx lci config show`

### Status
- ACTIVE

## How to Log a Decision

```markdown
## Decision: [SHORT_TITLE]

**ID:** DEC-YYYYMMDD-XXX
**Date:** 2026-02-11
**Made By:** [AGENT]
**Chat:** #[NUMBER]

### Decision
[What was decided]

### Rationale
[Why this decision]

### Impact
- [Affected area 1]
- [Affected area 2]

### Related
- [SOP/PRD/Doc reference]

### Status
- [ACTIVE / SUPERSEDED / REVERTED]
```

---

## Archival

Old decisions are moved to `archive/` with date prefix.
