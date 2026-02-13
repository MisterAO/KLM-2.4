# 09 - Code Index + MCP Operations

> **Purpose:** Standardize code-index setup and MCP bridge verification for LCI workflows
> **Owner:** OpenCode (AGT-002)
> **Version:** 1.0.0
> **Last Updated:** 2026-02-11

---

## Purpose

Use this SOP to validate local code indexing and reliably start the MCP bridge used by agent tooling.

---

## Required Files

- `.lci.kdl`
- `.opencode/mcp_config.json`

---

## Stability Additions (V2.1)

### Smoke Test (Recommended)

Run the deterministic smoke test:

1. `python scripts/lci_mcp_smoke_test.py`

This runs:
- `npx lci status`
- `npx lci list`
- `npx lci search "guardian_loop"`
- Starts `npx lci mcp` briefly to confirm it does not crash on startup

### MCP Tool Mapping

Canonical MCP config is `.opencode/mcp_config.json`.

Default tool mapping (preferred):
- `search`
- `grep`
- `def`
- `refs`
- `list`

---

## Verification Workflow

Run in order:

1. `npx lci status`
   - Confirms config parses and index service is reachable.
2. `npx lci list`
   - Confirms indexed sources are visible.
3. `npx lci search "guardian_loop"`
   - Confirms semantic/text retrieval path works.
4. `npx lci mcp`
   - Starts MCP bridge (stdio) after checks pass.

---

## Common Failures and Fixes

### 1) KDL Parse Failure

**Symptom:** parse error loading `.lci.kdl`
**Cause:** INI-style sections were used.
**Fix:** Convert config to KDL node blocks:

- `project {}`
- `index {}`
- `search {}`

Re-run `status` and `list`.

### 2) Index Noise from `.git` and Caches

**Symptom:** noisy or slow results; irrelevant files dominate search.
**Cause:** index scope includes `.git`, caches, build outputs, or large generated folders.
**Fix:** tighten excludes in `.lci.kdl` (for `.git`, cache dirs, build artifacts), then re-run `list` and `search`.

---

## Completion Checklist

- [ ] `.lci.kdl` parses without errors
- [ ] `.opencode/mcp_config.json` points to the expected MCP command
- [ ] `npx lci status` returns healthy output
- [ ] `npx lci list` shows expected project scope
- [ ] `npx lci search "guardian_loop"` returns valid result(s)
- [ ] `npx lci mcp` starts successfully

---

## v1.0.0 - 2026-02-11

### Added
- Initial SOP for LCI verification and MCP bridge startup
- Common failure patterns and fixes
- Operational completion checklist

---

## v1.1.0 - 2026-02-12

### Added
- LCI/MCP smoke test script for repeatable bridge validation
- Documented MCP tool mapping alignment
- Tightened `.lci.kdl` exclude patterns (caches/venvs/build)

