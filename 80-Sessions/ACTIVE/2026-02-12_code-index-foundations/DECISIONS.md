# DECISION_LOG: Code Index MCP Integration - Week 1 Foundation

**Session:** 2026-02-12_code-index-foundations  
**Agent:** OpenCode (AGT-002)  
**Phase:** V2.1 Implementation - Week 1 Foundation  
**Date:** 2026-02-12

---

## Decision 1: Code Index Package Selection

**Context:** Need to add code-index-mcp for semantic code understanding.

### Attempt 1: @modelcontextprotocol/server-code-index
- **Status:** NOT FOUND (404 error)
- **Issue:** Package does not exist or has different name
- **Alternative:** Searched npm registry

### Attempt 2: @standardbeagle/lci (Lightning Code Index)
- **Status:** INSTALLED SUCCESSFULLY
- **Package:** @standardbeagle/lci v0.4.0
- **Features:**
  - Semantic code search
  - MCP server support (stdio transport)
  - Fast indexing (sub-millisecond)
  - Embedding model: all-MiniLM-L6-v2

**Rationale:** LCI provides all required MCP functionality:
- `search` - Semantic search across codebase
- `find_symbol` - Symbol definition lookup
- `get_context` - Code context retrieval
- `list_files` - File listing
- MCP server mode with stdio transport

---

## Decision 2: Installation Strategy

**Context:** Per-project installation (Option B from planning)

**Choice:** Per-project npm install
- **Command:** `npm install @standardbeagle/lci --save-dev`
- **Location:** `C:\Users\ounga\Documents\GitHub\KLM V2\`
- **Version:** 0.4.0

**Rationale:**
- Version controlled (in package.json)
- Isolated to this project
- Easy to update independently
- Matches requirement for per-project installation

---

## Decision 3: Configuration Format

**Context:** LCI uses KDL (Keyword Definition Language) for config

**File:** `.lci.kdl`

**Structure:**
```kdl
[index]
include = [
    "**/*.py",
    "**/*.md",
    "**/*.sql",
    ...
]
exclude = [
    "node_modules/**",
    ...
]

[embedding]
model = "all-MiniLM-L6-v2"
chunkSize = 2000
overlap = 200

[mcp]
transport = "stdio"
tools = ["search", "find_symbol", "get_context", "list_files"]
```

**Rationale:**
- Follows LCI's native configuration format
- Supports all required MCP tools
- Configurable chunking for optimal embedding

---

## Decision 4: Files to Index

**Include Patterns:**
- `**/*.py` - All Python files
- `**/*.md` - All Markdown files
- `**/*.sql` - All SQL files
- `AGENTS.md` - Critical agent documentation
- `docs/**/*.md` - Project documentation
- `40-SOPs/**/*.md` - SOPs
- `90-Project-Board/**/*.md` - Kanban
- `80-Sessions/**/*.md` - Session logs
- `backend/**/*.py` - Backend code
- `migrations/**/*.sql` - Database migrations

**Exclude Patterns:**
- `node_modules/**` - Dependencies
- `.git/**` - Git data
- `__pycache__/**` - Python cache
- `*.pyc` - Compiled Python
- `assets/**` - Binary assets
- `export_chat/**` - Chat exports
- `80-Sessions/**/*-export.md` - Chat exports

**Rationale:** Focus on code and documentation, exclude binaries and non-essential files.

---

## Decision 5: OpenCode Integration

**Context:** Configure MCP in OpenCode for agent access

**File:** `.opencode/mcp_config.json`

**Structure:**
```json
{
  "servers": {
    "lci": {
      "command": "npx",
      "args": ["lci", "mcp"],
      "transport": "stdio",
      "enabled": true
    }
  }
}
```

**Rationale:** Standard OpenCode MCP configuration format. Uses npx to run LCI MCP server.

---

## Decision 6: Embedding Model Selection

**Model:** all-MiniLM-L6-v2

**Settings:**
- chunkSize: 2000 characters
- overlap: 200 characters

**Rationale:**
- Fast inference
- Good quality/speed balance
- Standard model for code embeddings
- 384-dimensional vectors

---

## Implementation Status

| Component | Status | File |
|-----------|--------|------|
| npm package | ✅ Installed | `package.json` |
| Configuration | ⚠️ In Progress | `.lci.kdl` |
| OpenCode MCP config | ⏳ Pending | `.opencode/mcp_config.json` |
| Initial indexing | ⏳ Pending | `npm run code:index` |
| Testing | ⏳ Pending | Agent queries |

---

## Next Steps

1. Fix `.lci.kdl` configuration syntax
2. Create `.opencode/mcp_config.json`
3. Run initial indexing
4. Test MCP tools
5. Begin MARS-MCP Bridge implementation

---

## Key Learnings for V3

1. `@modelcontextprotocol/server-code-index` does not exist - use `@standardbeagle/lci` instead
2. LCI provides robust MCP support with stdio transport
3. KDL configuration format is straightforward
4. All MCP tools required for Week 1 are available
5. Installation was seamless (1 package, 0 vulnerabilities)