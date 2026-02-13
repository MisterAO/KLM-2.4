# 2026-02-11 Path A Implementation - DECISIONS

> **Session:** Path A Full Implementation  
> **Date:** 2026-02-11

---

## Key Decisions Made

### 1. Use LightweightVectorStore Fallback for ChromaDB

| Aspect | Details |
|--------|---------|
| **Decision** | Implement NumPy-based vector store as fallback when ChromaDB unavailable |
| **Rationale** | ChromaDB incompatible with Python 3.14 (Pydantic v1). LightweightVectorStore already existed in codebase. |
| **Impact** | MARS components work immediately without Python downgrade. Production deployment still benefits from ChromaDB upgrade later. |
| **Trade-offs** | NumPy vectors are slower than ChromaDB for large datasets. Acceptable for development/POC. |

**Technical Details:**
- Modified `backend/src/mars/memory/__init__.py` to catch all exceptions (not just ImportError)
- Added `CHROMADB_AVAILABLE` flag to indicate backend in use
- Maintained same API for transparent migration

---

### 2. Create Dashboard Agent (AGT-010) as Command Hub

| Aspect | Details |
|--------|---------|
| **Decision** | Create dedicated Dashboard Agent for server building and agent coordination |
| **Rationale** | User needed central hub for Discord server management and agent feedback loops |
| **Impact** | 8 new commands added, improved workflow for server setup and task tracking |

**Features Included:**
- Server building 5-phase guide
- Task assignment and tracking
- Feedback collection (1-5 stars)
- MARS system integration
- System-wide metrics

---

### 3. Configure MiniMax M2.1 as Default Mode

| Aspect | Details |
|--------|---------|
| **Decision** | Add MiniMax M2.1 as primary model with Kimi K2.5 fallback |
| **Rationale** | MiniMax costs ~30% less than GPT-5 while maintaining "thinking" capabilities |
| **Impact** | Reduced API costs, maintained quality |

**Model Configuration:**
```python
MINIMAX_MODELS = {
    "opencode": "minimax/minimax-m2.1",
    "molt": "minimax/minimax-m2.1",
    "creative": "minimax/minimax-m2.1",
    "bizdev": "minimax/minimax-m2.1",
    "historian": "minimax/minimax-m2.1",
}
```

---

### 4. Implement 5-Dimension MARS Score

| Aspect | Details |
|--------|---------|
| **Decision** | Use 5-dimension scoring system for Guardian Agent quality assessment |
| **Rationale** | Comprehensive quality assessment covering code, security, architecture, correctness, efficiency |

**Score Dimensions:**
1. **Code Quality (25%)** - Style, tests, error handling, documentation
2. **Security (25%)** - Secrets, injection, auth, validation
3. **Architecture (20%)** - Patterns, scalability, maintainability
4. **Correctness (20%)** - Solves problem, edge cases, tested
5. **Efficiency (10%)** - Time/space complexity, caching

**Thresholds:**
- 0.90+ ✅ Production Ready
- 0.70-0.89 ⚠️ Minor Fixes Needed
- 0.50-0.69 🔧 Major Revisions Needed
- <0.50 ❌ Rejected

---

### 5. Maintain Backward Compatibility

| Aspect | Details |
|--------|---------|
| **Decision** | Keep existing model modes (!eco, !premium, !eod) alongside new commands |
| **Rationale** | No breaking changes for existing workflows |
| **Impact** | Users can transition gradually, no learning curve |

---

## Architecture Decisions

### Memory Backend Strategy

| Option | Pros | Cons | Decision |
|--------|------|------|----------|
| ChromaDB | Fast, production-ready | Python 3.14 incompatible | ⏳ Deferred |
| LightweightVectorStore | Works now, no deps | Slower, no persistence | ✅ Active |
| Fake/None | Simple | No memory features | ❌ Rejected |

**Verdict:** LightweightVectorStore allows immediate development, upgrade path clear.

---

## Documentation Decisions

### Path A Roadmap Structure

| Week | Focus | Justification |
|------|-------|---------------|
| 1 | Memory | Foundation for all other features |
| 2 | Critique | Quality gate for all work |
| 3 | Orchestration | Enable autonomous coordination |
| 4 | Self-Improvement | Long-term value add |
| 5 | Integration | Production readiness |

---

## Future Decisions Deferred

1. **Python 3.12 Upgrade** - Optional for ChromaDB production
2. **Guardian Agent API Integration** - LLM-based critique implementation
3. **Orchestrator Full Autonomy** - Week 3 milestone
4. **Self-Improvement Learning Loops** - Week 4 milestone

---

*Decision Log - Complete*
