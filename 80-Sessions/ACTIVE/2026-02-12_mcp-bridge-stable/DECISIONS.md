# DECISIONS: MCP Bridge Stability (LCI/MCP)

## DEC-20260212-001: Add smoke test script

- **Decision:** Add a repo-local smoke test to validate LCI config + MCP bridge startup.
- **Rationale:** Makes stability measurable and repeatable across refactors.
- **Artifacts:** `scripts/lci_mcp_smoke_test.py`, SOP update in `40-SOPs/Phase-2-God-Tier/09-Code-Index-MCP.md`

## DEC-20260212-002: Tighten LCI excludes

- **Decision:** Exclude venvs/caches/build outputs.
- **Rationale:** Improves retrieval quality and speeds indexing while keeping source + docs indexed.
- **Artifacts:** `.lci.kdl`
