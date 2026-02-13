# Decision Log: v2.3 OpenRAG Migration

## D001: Keep LlamaIndex, Add OpenRAG

**Decision:** Promoted LlamaIndex to "Construction Crew" role, added OpenRAG as "Head Librarian"

**Rationale:**
- LlamaIndex excels at high-level data construction and PROJECT_MAP.md generation
- OpenRAG provides precision retrieval with hybrid search and reranking
- Separation of concerns: LlamaIndex zooms OUT, OpenRAG zooms IN

**Impact:** Zero breaking changes to existing LlamaIndex usage

## D002: Single Source of Truth (Supabase pgvector)

**Decision:** Consolidate all storage to Supabase pgvector

**Rationale:**
- Eliminated ChromaDB placeholder dependency
- Zero data drift between vector and metadata storage
- Production-ready with RLS and enterprise features

**Impact:** All future embeddings go to Supabase

## D003: Hybrid Search Architecture

**Decision:** OpenRAG combines vector similarity + SQL filters

**Rationale:**
- Vector search for semantic matching
- SQL filters for exact matches (artist, language, etc.)
- Re-ranking for precision

**Impact:** Better retrieval accuracy for agent queries
