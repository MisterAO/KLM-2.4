# DECISION_LOG: Lyrics Ingestion Framework

**Session:** 2026-02-11_lyrics-ingestion  
**Agent:** OpenCode (AGT-002)

---

## Decision 1: Architecture Choice - FastAPI + n8n

**Context:** Need to process raw lyrics files through AI pipeline (romanization, translation, vocab extraction).

**Option A:** Pure n8n workflow (n8n handles everything)
- Pros: Single orchestrator, visual debugging
- Cons: Limited AI model options, complex error handling

**Option B:** FastAPI backend with n8n orchestration (CHOSEN)
- Pros: Full Gemini API control, structured API, better scaling, existing pattern
- Cons: Two systems to maintain

**Rationale:** FastAPI provides better type safety, Pydantic validation, and direct Gemini SDK access. n8n handles file watching and workflow orchestration. Best of both worlds.

---

## Decision 2: Hybrid Storage - Supabase + ChromaDB

**Context:** Need both relational data and vector embeddings.

**Option A:** Supabase with pgvector
- Pros: Single database, unified auth
- Cons: pgvector performance at scale

**Option B:** ChromaDB for vectors only (CHOSEN)
- Pros: Purpose-built vector DB, better performance
- Cons: Two systems

**Rationale:** MARS architecture already uses ChromaDB for memory. Reuse that infrastructure for lyrics embeddings. Supabase handles structured data (lyrics, vocab, metadata).

---

## Decision 3: Processing Flow - Sync vs Async

**Context:** Gemini AI processing can take 10-30 seconds per song.

**Option A:** Synchronous HTTP
- Pros: Simple, stateless
- Cons: Timeouts, poor UX

**Option B:** Async with WebSocket (CHOSEN)
- Pros: Real-time updates, no timeouts
- Cons: More complex

**Rationale:** Chose synchronous with background task option. For MVP, process inline. Can migrate to workers/queues later.

---

## Decision 4: n8n Integration Points

**Context:** Existing n8n workflow needs to integrate with new FastAPI.

**Confirmed Endpoints:**
1. `POST /api/v1/lyrics/check-duplicate` - Check for duplicates
2. `POST /api/v1/lyrics/import-file` - Import raw lyrics
3. `POST /api/v1/lyrics/{id}/process` - Trigger AI processing
4. `GET /api/v1/lyrics/{id}` - Get results

**Rationale:** Existing n8n workflow already designed for these endpoints. Zero changes required to n8n.

---

## Decision 5: File Processing Strategy

**Context:** Raw lyrics files can be .txt, .csv, or structured formats.

**FormatParser Capabilities:**
- Auto-detect .txt (header-based or unstructured)
- Auto-detect .csv (flexible column names)
- Khmer script validation
- SHA-256 content hashing

**Rationale:** Flexible parser handles diverse sources without preprocessing.