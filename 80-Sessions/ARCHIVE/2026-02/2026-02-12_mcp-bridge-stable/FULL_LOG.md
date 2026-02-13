# FULL LOG: MCP Bridge Stability (LCI/MCP)

## Activities

- Updated `.lci.kdl` to reduce index noise (venv/caches/build outputs).
- Aligned `.opencode/mcp_config.json` default tool mapping with LCI command surface.
- Added `scripts/lci_mcp_smoke_test.py` to make MCP bridge startup repeatable.
- Updated `40-SOPs/Phase-2-God-Tier/09-Code-Index-MCP.md` with stability additions.

## Issue + Fix

- Root cause: smoke test could hang in `_start_mcp()` by blocking on `proc.stdout.readline()` when `lci mcp` produced no output (server is long-running and may be silent).
- Fix: treat “MCP stayed alive for N seconds” as success, use `proc.poll()` in a timed loop (no blocking reads), pipe `stdin`, and always terminate/kill the MCP process after the timeout.

## Commands Run

- `npx lci status`
- `npx lci list`
- `npx lci search "guardian_loop"`
- `python scripts/lci_mcp_smoke_test.py`
- `python scripts/lci_mcp_smoke_test.py --wait 180 --timeout 5` (Codespaces)
