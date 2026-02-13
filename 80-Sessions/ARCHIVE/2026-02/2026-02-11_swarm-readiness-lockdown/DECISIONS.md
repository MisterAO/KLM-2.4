# Decisions - 2026-02-11 Swarm Readiness Lockdown

## ADR-019: CodeSentinel + CI Gate for Swarm Readiness

**Decision:** Treat codebase change tracking + CI validation as non-optional prerequisites before ingestion work.

**Rationale:** Autonomy requires (1) explainable diffs and (2) validated correctness signals.

**Implementation:**
- CodeSentinel report: `python scripts/codebase_tracker.py`
- CI workflow: `.github/workflows/ci.yml`

**Status:** Active
