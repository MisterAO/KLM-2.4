# KLM V2.4 - Multi-Agent RAG System for Khmer Language Learning

> **Version:** 2.4.0  
> **Status:** PRODUCTION - OpenRAG Integrated  
> **Repository:** https://github.com/MisterAO/KLM-2.4

---

## What is KLM V2?

KLM (Khmer Language Music) is a multi-agent RAG system that:
- **Ingests** raw song lyrics from various sources
- **Processes** with AI (romanization, translation, vocabulary)
- **Stores** in Supabase with vector embeddings
- **Retrieves** context using OpenRAG for precision search

---

## Quick Start

```bash
# 1. Clone repository
git clone https://github.com/MisterAO/KLM-2.4.git
cd KLM-2.4

# 2. Setup environment
cp .env.example .env
# Edit .env with your API keys

# 3. Start Supabase
supabase start

# 4. Run migrations
supabase db reset

# 5. Start API
uvicorn src.main:app --reload
```

---

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   KLM V2 NERVOUS SYSTEM                │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  ┌─────────────────┐     ┌─────────────────────────┐   │
│  │    LLAMAINDEX   │     │     n8n / Prefect      │   │
│  │  (Construction) │────▶│     (Orchestration)    │   │
│  └─────────────────┘     └─────────────────────────┘   │
│           │                        │                       │
│           ▼                        ▼                       │
│  ┌─────────────────────────────────────────────────┐  │
│  │              SUPABASE PGVECTOR                    │  │
│  │  ┌─────────────┐ ┌─────────────┐ ┌───────────┐  │  │
│  │  │   Lyrics    │ │Agent Sessions│ │  Learnigns │  │  │
│  │  │  (vectors)  │ │  (memory)  │ │ (patterns)│  │  │
│  │  └─────────────┘ └─────────────┘ └───────────┘  │  │
│  └─────────────────────────────────────────────────┘  │
│                          │                               │
│                          ▼                               │
│  ┌─────────────────────────────────────────────────┐  │
│  │                   OPENRAG                          │  │
│  │  ┌─────────────┐ ┌─────────────┐ ┌───────────┐  │  │
│  │  │   Hybrid    │ │   Query    │ │ Reranking │  │  │
│  │  │   Search    │ │  Expansion │ │           │  │  │
│  │  └─────────────┘ └─────────────┘ └───────────┘  │  │
│  └─────────────────────────────────────────────────┘  │
│                          │                               │
│                          ▼                               │
│  ┌─────────────────────────────────────────────────┐  │
│  │                     AGENTS                          │  │
│  │  OpenCode │ Molt │ Guardian │ Historian         │  │
│  └─────────────────────────────────────────────────┘  │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## Project Structure

```
KLM-2.4/
├── src/                          # Backend code
│   ├── main.py                 # API entry point
│   ├── api/                    # FastAPI endpoints
│   │   ├── context.py          # OpenRAG Context API
│   │   ├── lyrics.py          # Lyrics CRUD
│   │   └── auth.py            # Authentication
│   ├── services/               # Business logic
│   │   ├── openrag_service.py  # OpenRAG service
│   │   └── gemini.py          # Gemini AI
│   ├── models/                 # Pydantic models
│   └── mars/                  # Multi-Agent RAG System
│       ├── agents/            # Agent implementations
│       ├── memory/            # Memory management
│       └── integrations/       # External integrations
├── supabase/                   # Database
│   └── migrations/            # SQL migrations
├── docs/                      # Documentation
│   ├── ARCHITECTURE.md       # System architecture
│   ├── SETUP.md             # Setup guide
│   ├── API_REFERENCE.md      # API endpoints
│   ├── ARCHITECTURE/        # Architecture diagrams
│   ├── FOUNDATIONS/         # Core philosophy
│   ├── IMPLEMENTATION/       # Deployment configs
│   ├── OPERATIONS/          # Runbooks
│   └── TRAINING/            # Best practices
├── 40-SOPs/                  # Standard Operating Procedures
│   ├── AGENTS.md            # Agent registry & SOPs
│   ├── WORKFLOWS.md         # Git, ingestion workflows
│   ├── TECHNICAL.md         # Code style, security
│   ├── AGENTS/              # Individual agent SOPs
│   ├── Phase-2-God-Tier/    # Technical SOPs
│   └── WORKFLOWS/          # Workflow definitions
├── 80-Sessions/              # Session logs
│   ├── INDEX.md             # Session index
│   ├── TEMPLATES/          # Session templates
│   ├── ACTIVE/             # Current sessions
│   └── ARCHIVE/            # Historical sessions
├── 90-Project-Board/        # Task tracking
│   ├── README.md           # Board overview
│   ├── CURRENT.md          # Active tasks
│   ├── SPRINT_TRACKER.md   # Sprint progress
│   ├── DECISION_LOG.md     # Key decisions
│   ├── DEVIATIONS.md       # SOP deviations
│   └── AGENT_JOURNALS/     # Agent journals
├── scripts/                  # Utility scripts
├── assets/                  # Data
│   ├── raw_lyrics/        # Input files
│   └── archive/           # Processed files
├── logs/                    # Application logs
├── .env.example           # Environment template
├── pyproject.toml         # Python config
└── README.md              # This file
```

---

## Key Components

### OpenRAG (Head Librarian)
Precision retrieval layer with hybrid search:
- `src/services/openrag_service.py`
- `docs/ARCHITECTURE.md`

### LlamaIndex (Construction Crew)
High-level data construction:
- SummaryIndex for PROJECT_MAP.md
- Chunk management

### Agents

| Agent | ID | Domain | Status |
|-------|----|--------|--------|
| **OpenCode** | AGT-002 | Code, Infrastructure, Database, Git, Security | Active |
| **Molt** | AGT-001 | Content, Users, Operations | Active |
| **Guardian** | AGT-003 | Security, Quality, Compliance | Active |
| **Historian** | AGT-005 | Documentation, Knowledge, Sessions | Active |

---

## Environment Variables

```bash
# Required
SUPABASE_URL
SUPABASE_SERVICE_ROLE_KEY
GEMINI_API_KEY
OPENAI_API_KEY

# OpenRAG
OPENRAG_ENABLED=true
OPENRAG_EMBEDDING_MODEL=text-embedding-3-large
OPENRAG_MATCH_THRESHOLD=0.7
OPENRAG_MATCH_COUNT=10
OPENRAG_QUERY_EXPANSION=true
OPENRAG_RERANKING=true
```

---

## Commands

```bash
# Development
uvicorn src.main:app --reload      # API server
supabase start                      # Database
supabase db reset                   # Run migrations

# Testing
pytest src/tests/                   # Run tests
black src/                         # Format code
ruff check src/                    # Lint code

# Session logging
python scripts/session_logger.py
```

---

## Documentation

| Document | Description |
|----------|-------------|
| `docs/SETUP.md` | Environment setup |
| `docs/ARCHITECTURE.md` | System architecture |
| `docs/API_REFERENCE.md` | API endpoints |
| `40-SOPs/AGENTS.md` | Agent SOPs |
| `40-SOPs/WORKFLOWS.md` | Workflows |
| `80-Sessions/INDEX.md` | Session logs |

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 2.4.0 | 2026-02-12 | Clean build, all assets consolidated |
| 2.3.0 | 2026-02-12 | OpenRAG infrastructure added |
| 2.2.0 | 2026-02-11 | MARS Phase 2 complete |
| 2.0.0 | 2026-02-11 | Initial v2 release |

---

## Contributing

1. Read `40-SOPs/AGENTS.md` for your role
2. Follow `40-SOPs/WORKFLOWS.md` for processes
3. Log sessions in `80-Sessions/ACTIVE/`
4. Track tasks in `90-Project-Board/CURRENT.md`

---

## For Questions

- See session logs in `80-Sessions/`
- Check documentation in `docs/`
- Ask in Discord

---

*Built with ❤️ for Khmer language learning*
