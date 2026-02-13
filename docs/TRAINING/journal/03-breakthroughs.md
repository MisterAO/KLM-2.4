# Breakthroughs

> **Purpose:** Catalog of "Aha" moments - key insights during development
> **Reference:** Inspiration for content, understanding key decisions

---

## Breakthrough Index

| # | Title | Date | Impact |
|---|-------|------|--------|
| 1 | JWT Authentication is Simpler Than I Thought | 2026-02-11 | HIGH |
| 2 | pgvector for Khmer Language Semantic Search | 2026-02-11 | HIGH |
| 3 | Session Logging System for Tribal Knowledge | 2026-02-11 | MEDIUM |
| 4 | Separation of Service Layer | 2026-02-11 | MEDIUM |
| 5 | Hybrid Pre-commit Mode | 2026-02-11 | LOW |

---

## ✅ Documented Breakthroughs

### B-001: JWT Authentication is Simpler Than I Thought

**Date:** 2026-02-11  
**Category:** Authentication / Architecture

**The Breakthrough**

Before: "Authentication is complex and scary. Building auth from scratch is hard."

After: "JWT tokens are just base64-encoded JSON signed with a secret. FastAPI's Depends() makes protected routes trivial."

**Before vs After**

| Before | After |
|--------|-------|
| Build session storage | Stateless JWT tokens |
| Complex session management | Simple Bearer token |
| Server-side state | Client-side claims |
| Hard to scale | Horizontally scalable |

**How It Works**

```python
# 1. Create token (on login)
from jose import jwt
payload = {"sub": user_id, "exp": expiry}
token = jwt.encode(payload, SECRET, algorithm="HS256")

# 2. Verify token (on protected route)
from jose import jwt
payload = jwt.decode(token, SECRET, algorithms=["HS256"])
user_id = payload["sub"]

# 3. Use Depends for automatic verification
@app.get("/protected")
async def protected_route(user: dict = Depends(get_current_user)):
    return {"user": user}
```

**Why This Changes Everything**

1. No server-side session storage needed
2. Works seamlessly with mobile and web
3. FlutterFlow has native JWT support
4. Scales horizontally without session affinity

**Content Hook**

- **Title:** "Authentication is Scary... Until It's Not (JWT Explained)"
- **Angle:** Simplify complex concepts for beginners
- **Format:** Blog + YouTube

**Related Entries:**
- `01-daily/2026-02-11_day-4.md`

---

### B-002: pgvector for Khmer Language Semantic Search

**Date:** 2026-02-11  
**Category:** Database / AI / Future Features

**The Breakthrough**

Before: "We'll need a separate vector database like Pinecone for semantic search."

After: "PostgreSQL has a pgvector extension that does the same thing. One database, one query language, zero extra infrastructure."

**The Problem It Solves**

Khmer transliterations can vary:
- "Champa" vs "Champā"
- "Sinn" vs "Sinn Sisamouth"
- "Ros Serey Sothea" variations

Vector embeddings can match similar sounds regardless of spelling.

**How It Works**

```sql
-- Enable extension
CREATE EXTENSION IF NOT EXISTS vector;

-- Add embedding column
ALTER TABLE songs ADD COLUMN embedding vector(384);

-- Generate embeddings (using a model like all-MiniLM-L384)
UPDATE songs 
SET embedding = model.encode(lyrics_khmer)
WHERE embedding IS NULL;

-- Find similar songs
SELECT * FROM songs
ORDER BY embedding <=> query_embedding
LIMIT 5;
```

**Why This Matters for KLM**

1. Users can search by meaning, not just keywords
2. Matches transliterations to original Khmer
3. Enables "songs similar to X" recommendations
4. Future: AI-powered vocabulary suggestions

**Content Hook**

- **Title:** "I Put a Vector Database in My PostgreSQL"
- **Angle:** Future-proof your app with one line of SQL
- **Format:** Blog + Technical Deep-dive

**Related Entries:**
- `01-daily/2026-02-11_day-1.md`

---

### B-003: Session Logging System for Tribal Knowledge

**Date:** 2026-02-11  
**Category:** Development Process / Documentation

**The Breakthrough**

Before: "Just commit code and move on. The code speaks for itself."

After: "Code doesn't explain why decisions were made. Session logs capture the context that code misses. This is invaluable for v3 planning."

**What Gets Captured**

| What Code Captures | What Session Logs Capture |
|--------------------|--------------------------|
| What changed | Why it was changed |
| When it changed | What problems occurred |
| Who changed it | How problems were solved |
| | What alternatives were considered |
| | Time spent on each task |

**The System**

```
80-Sessions/
├── INDEX.md              # Dashboard
├── 2026-02/
│   ├── 2026-02-11_project-initialization/
│   │   ├── SUMMARY.md
│   │   ├── FULL_LOG.md
│   │   ├── DECISIONS.md
│   │   └── COMMITS.md
```

**Why This Matters**

1. **v3 Planning:** Understand past decisions
2. **Onboarding:** New developers get context
3. **Content Creation:** Raw material for blogs/vlogs
4. **Personal Reflection:** Track growth

**Content Hook**

- **Title:** "I Logged Everything for 3 Months - Here's What I Learned"
- **Angle:** Process over code
- **Format:** Substack / Reflection

**Related Entries:**
- `01-daily/2026-02-11_day-1.md`

---

### B-004: Separation of Service Layer

**Date:** 2026-02-11  
**Category:** Architecture / Testing

**The Breakthrough**

Before: "Put all business logic in API routes. Simpler."

After: "Separating Service layer makes testing easier and code cleaner. API routes should just handle HTTP; services handle logic."

**The Pattern**

```
API Layer (src/api/)
├── songs.py           # HTTP handling only
├── auth.py            # HTTP handling only
└── ...

Service Layer (src/services/)
├── song_service.py    # Business logic
├── auth_service.py    # Business logic
└── ...

Data Layer (src/services/)
├── supabase.py        # Database access
└── ...
```

**Benefits**

1. **Testability:** Mock services without hitting database
2. **Reusability:** Use services from CLI, workers, tests
3. **Clean Code:** Each layer has one responsibility
4. **Maintenance:** Changes stay contained

**Example**

```python
# API Layer - thin wrapper
@app.get("/songs")
async def list_songs(service: SongService = Depends()):
    return await service.list()

# Service Layer - business logic
class SongService:
    async def list(self, page=1, page_size=20, **filters):
        offset = (page - 1) * page_size
        # Complex query logic here
        return results
```

**Content Hook**

- **Title:** "The Architecture Pattern That Made Testing Easy"
- **Angle:** Patterns over quick hacks
- **Format:** Blog / Technical

**Related Entries:**
- `01-daily/2026-02-11_day-3.md`

---

### B-005: Hybrid Pre-commit Mode

**Date:** 2026-02-11  
**Category:** Development Workflow / Quality

**The Breakthrough**

Before: "Either block everything with pre-commit or skip it entirely."

After: "Hybrid mode - block on critical (secrets, syntax), warn on style. Perfect for POC phase."

**The Configuration**

```yaml
# .pre-commit-config.yaml
repos:
  - repo: local
    hooks:
      # Critical - must pass
      - id: secrets-check
        name: Secrets Detection
        entry: bash scripts/secrets_check.sh
        pass_filenames: false
        stages: [commit]
      
      # Non-critical - warn only
      - id: lint-check
        name: Lint Check
        entry: bash scripts/lint_check.sh
        pass_filenames: true
        stages: [commit]
```

**Why It Matters**

1. **POC Speed:** Don't block on style during rapid iteration
2. **Quality Gate:** Catch secrets and syntax errors
3. **Learning:** Warnings guide better practices
4. **Flexibility:** Can be tightened later

**Content Hook**

- **Title:** "The Pre-commit Setup That Balances Speed and Quality"
- **Angle:** Process optimization
- **Format:** Blog / DevOps

**Related Entries:**
- `01-daily/2026-02-11_day-1.md`

---

## How to Add New Breakthroughs

When you have an "Aha" moment:

1. **Document immediately** in your session log
2. **Add to this file** following the template
3. **Link** to related entries
4. **Add content hook** for potential content

**Template:**
```markdown
### B-XXX: Brief Title

**Date:** YYYY-MM-DD  
**Category:** Category / Architecture / Process

**The Breakthrough**

Before: "What you thought before"

After: "What you realized"

**How It Works**

```python
# Code example
```

**Why This Matters**

1. Reason 1
2. Reason 2

**Content Hook**

- **Title:** "Catchy title"
- **Angle:** Unique perspective
- **Format:** Blog / Video / Substack

**Related Entries:**
- `01-daily/YYYY-MM-DD_day-N.md`
```
