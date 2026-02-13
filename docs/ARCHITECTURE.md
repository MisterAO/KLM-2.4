# Architecture Documentation

> **Version:** 2.4.0  
> **Status:** PRODUCTION  
> **Last Updated:** 2026-02-12

---

## Executive Summary

KLM V2.4 is a **Unified Nervous System** combining:
- **LlamaIndex** for high-level data construction (Construction Crew)
- **OpenRAG** for precision retrieval (Head Librarian)
- **Supabase pgvector** for unified storage (Single Source of Truth)
- **Multi-Agent RAG (MARS)** for distributed intelligence

---

## System Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         KLM V2 NERVOUS SYSTEM                               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                    INGESTION LAYER                                    │   │
│  │                                                                       │   │
│  │  ┌─────────────────────┐    ┌─────────────────────────────────────┐  │   │
│  │  │    LLAMAINDEX        │    │          ORCHESTRATION             │  │   │
│  │  │  (Construction Crew) │    │  ┌───────────┐  ┌───────────────┐  │  │   │
│  │  │                     │───▶│  │  Prefect  │  │     n8n       │  │  │   │
│  │  │  • SummaryIndex      │    │  │   Flows   │  │  Workflows    │  │  │   │
│  │  │  • Chunk Management  │    │  └───────────┘  └───────────────┘  │  │   │
│  │  │  • PROJECT_MAP.md    │    └─────────────────────────────────────┘  │   │
│  │  └─────────────────────┘                                               │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                    │                                        │
│                                    ▼                                        │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                 UNIFIED STORAGE LAYER                                │   │
│  │                                                                       │   │
│  │   ┌─────────────────────────────────────────────────────────────┐    │   │
│  │   │                    SUPABASE PGVECTOR                        │    │   │
│  │   │                                                             │    │   │
│  │   │   ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐  │    │   │
│  │   │   │   lyrics     │  │agent_sessions│  │  agent_learnings │  │    │   │
│  │   │   │  (vectors)   │  │   (memory)   │  │    (patterns)    │  │    │   │
│  │   │   └──────────────┘  └──────────────┘  └──────────────────┘  │    │   │
│  │   │                                                             │    │   │
│  │   └─────────────────────────────────────────────────────────────┘    │   │
│  │                                                                       │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                    │                                        │
│                                    ▼                                        │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                 RETRIEVAL & REFINEMENT LAYER                        │   │
│  │                                                                       │   │
│  │  ┌─────────────────────┐    ┌─────────────────────────────────────┐  │   │
│  │  │      OPENRAG        │    │           CONTEXT API              │  │   │
│  │  │   (Head Librarian) │    │       (Agent Interface)            │  │   │
│  │  │                     │    │                                     │  │   │
│  │  │  • Hybrid Search   │───▶│   GET /api/v1/context/search       │  │   │
│  │  │  • Query Expansion │    │   POST /api/v1/context/index        │  │   │
│  │  │  • Precision Rank  │    │   GET /api/v1/context/stats        │  │   │
│  │  │  • Re-ranking     │    │   DELETE /api/v1/context/...       │  │   │
│  │  └─────────────────────┘    └─────────────────────────────────────┘  │   │
│  │                                                                       │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                    │                                        │
│                                    ▼                                        │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                       AGENT CONSUMPTION                             │   │
│  │                                                                       │   │
│  │   ┌─────────────────────────────────────────────────────────────┐   │   │
│  │   │                        AGENTS                                │   │   │
│  │   │  ┌───────────┐ ┌───────────┐ ┌───────────┐ ┌───────────┐   │   │   │
│  │   │  │ OpenCode  │ │   Molt    │ │ Guardian  │ │ Historian │   │   │   │
│  │   │  │ AGT-002   │ │ AGT-001   │ │ AGT-003   │ │ AGT-005   │   │   │   │
│  │   │  │  Engineer │ │  Content  │ │ Security  │ │    Docs   │   │   │   │
│  │   │  └───────────┘ └───────────┘ └───────────┘ └───────────┘   │   │   │
│  │   └─────────────────────────────────────────────────────────────┘   │   │
│  │                                                                       │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Component Details

### 1. LlamaIndex (Construction Crew)

**Role:** High-level data construction and architectural overview

| Responsibility | Description |
|---------------|-------------|
| **SummaryIndex** | Creates high-level summaries for PROJECT_MAP.md |
| **Chunk Management** | Splits large documents into manageable pieces |
| **PROJECT_MAP.md** | Auto-generated documentation of the knowledge graph |

**Configuration:**

```bash
LLAMAINDEX_ENABLED=true
LLAMAINDEX_SUMMARY_MODEL=gemini-2.5-flash
LLAMAINDEX_SUMMARY_CHUNK_SIZE=4096
```

### 2. OpenRAG (Head Librarian)

**Role:** Precision retrieval for agent queries

| Capability | Description |
|-----------|-------------|
| **Hybrid Search** | Combines vector similarity + SQL filters |
| **Query Expansion** | Auto-generates synonyms and related terms |
| **Re-ranking** | LLM-based precision ranking |
| **Context Optimization** | Returns optimally-sized context windows |

**Search Flow:**

```
Agent Query
    │
    ▼
┌─────────────────────┐
│  Query Expansion    │
│  (synonyms + terms) │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   Hybrid Search     │
│  Vector + Keyword   │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   Result Re-ranking │
│  (LLM precision)    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   Perfect Context   │
│  (optimized for     │
│   agent usage)      │
└─────────────────────┘
```

**Configuration:**

```bash
OPENRAG_ENABLED=true
OPENRAG_EMBEDDING_MODEL=text-embedding-3-large
OPENRAG_EMBEDDING_DIMENSION=3072
OPENRAG_MATCH_THRESHOLD=0.7
OPENRAG_MATCH_COUNT=10
OPENRAG_QUERY_EXPANSION=true
OPENRAG_RERANKING=true
OPENRAG_RERANK_MODEL=gpt-4o
```

### 3. Supabase pgvector (Single Source of Truth)

All data lives in Supabase with zero drift:

| Table | Purpose | Schema |
|-------|---------|--------|
| `lyrics` | Core lyrics with vector embeddings | id, title, artist, content, embedding, metadata |
| `agent_sessions` | Session memory for agents | id, agent_id, context_hash, embedding |
| `agent_learnings` | Discovered patterns | id, agent_id, pattern_type, pattern_description |

**Vector Configuration:**

```sql
-- Embedding dimension for text-embedding-3-large
embedding vector(3072)

-- IVFFlat index for fast similarity search
CREATE INDEX lyrics_embedding_idx ON lyrics USING ivfflat (embedding vector_cosine_ops) WITH (lists = 100);
```

---

## Data Flow

### Ingestion Flow

```
Raw Lyrics (assets/raw_lyrics/)
    │
    ▼
LlamaIndex (Chunk & Summarize)
    │
    ▼
OpenRAG (Generate Embeddings)
    │
    ▼
Supabase pgvector (Store)
    │
    ▼
Index Updated
```

### Retrieval Flow

```
Agent Query
    │
    ▼
OpenRAG (Hybrid Search)
    │
    ▼
Re-ranking (LLM)
    │
    ▼
Context Returned
    │
    ▼
Agent Response
```

---

## API Reference

### Context API

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/context/search` | Search for context |
| POST | `/api/v1/context/index` | Index new document |
| DELETE | `/api/v1/context/document/{id}` | Delete document |
| GET | `/api/v1/context/stats` | Get statistics |

### Lyrics API

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/lyrics` | List lyrics |
| POST | `/api/v1/lyrics` | Create lyric |
| GET | `/api/v1/lyrics/{id}` | Get lyric |
| DELETE | `/api/v1/lyrics/{id}` | Delete lyric |

---

## Agent Registry

| Agent | ID | Domain | Responsibilities |
|-------|----|--------|------------------|
| **OpenCode** | AGT-002 | Engineering | Code, Infrastructure, Database, Git, Security |
| **Molt** | AGT-001 | Content | Users, Processing, Cost, Prioritization |
| **Guardian** | AGT-003 | Security | Quality, Compliance, Architecture Reviews |
| **Historian** | AGT-005 | Knowledge | Documentation, Sessions, Onboarding |

---

## Directory Structure

```
src/
├── api/                    # FastAPI endpoints
│   ├── context.py          # Context API (OpenRAG)
│   ├── lyrics.py           # Lyrics CRUD
│   ├── dependencies.py     # Shared dependencies
│   └── auth.py             # Authentication
├── models/                 # Pydantic models
│   ├── lyrics.py
│   ├── user.py
│   └── song.py
├── services/               # Business logic
│   ├── openrag_service.py  # OpenRAG retrieval
│   ├── gemini.py          # Gemini AI
│   ├── supabase.py        # Supabase client
│   └── auth.py            # Auth service
├── mars/                   # Multi-Agent RAG System
│   ├── agents/             # Agent implementations
│   ├── memory/            # Memory management
│   ├── integrations/      # External integrations
│   ├── orchestrator.py    # Task coordination
│   └── self_improvement.py # Learning engine
└── main.py                # API entry point
```

---

## Configuration

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `SUPABASE_URL` | Yes | Supabase project URL |
| `SUPABASE_SERVICE_ROLE_KEY` | Yes | Admin API key |
| `GEMINI_API_KEY` | Yes | Google AI API key |
| `OPENAI_API_KEY` | Yes | OpenAI API key for embeddings |
| `OPENRAG_EMBEDDING_MODEL` | No | Embedding model (default: text-embedding-3-large) |
| `OPENRAG_MATCH_THRESHOLD` | No | Similarity threshold (default: 0.7) |

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 2.4.0 | 2026-02-12 | Clean build, consolidated structure |
| 2.3.0 | 2026-02-12 | OpenRAG infrastructure added |
| 2.2.0 | 2026-02-11 | MARS Phase 2 complete |

---

## References

- [OpenRAG GitHub](https://github.com/your-org/openrag)
- [LlamaIndex Documentation](https://docs.llamaindex.ai/)
- [Supabase pgvector](https://supabase.com/docs/guides/database/extensions/pgvector)
- [OpenAI Embeddings](https://platform.openai.com/docs/guides/embeddings)
