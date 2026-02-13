# Content Ideas Catalog

> **Purpose:** Blog/vlog topics + angles for content creation
> **Reference:** Content pipeline for YouTube, Substack, Medium, personal blog

---

## Content Ideas Index

| # | Title | Format | Status | Audience |
|---|-------|--------|--------|----------|
| 1 | "Day 1: Building a Language App from Scratch" | Vlog/Blog | Ready | Beginners |
| 2 | "Why I Chose Supabase over Firebase" | Blog | Ready | Developers |
| 3 | "FastAPI + pgvector for Song Search" | Tech Deep-dive | Draft | Intermediate |
| 4 | "100 Commits Later: Lessons from AI Collaboration" | Reflection | Draft | General |
| 5 | "The Project Structure Nobody Talks About" | Best Practices | Draft | Developers |
| 6 | "How Long Does It Take to Build an App?" | Transparency | Draft | Beginners |
| 7 | "Authentication in 2026: JWT vs Sessions" | Tutorial | Draft | Developers |
| 8 | "My First Vector Database (pgvector)" | Learning Journey | Backlog | Beginners |
| 9 | "Building for Khmer: Why Localization Matters" | Cultural | Backlog | General |
| 10 | "The 5 Tools I Can't Code Without" | Tool Recommendations | Backlog | Developers |

---

## 📝 Detailed Content Ideas

### C-001: "Day 1: Building a Language App from Scratch"

**Format:** Vlog + Blog  
**Status:** ✅ Ready  
**Estimated Time:** 2 hours to write

**Angle:** First-person journey of starting a project from zero

**Hook (Vlog):**
"So today I decided to build something I've been thinking about for a while..."

**Structure:**
1. The idea - Khmer Lyrics Mastery
2. Why I'm building it
3. Starting from zero
4. First 3 hours of work
5. What I accomplished

**Key Stats to Include:**
- Time: ~3 hours
- Commits: 3
- Technology: FastAPI, Supabase

**Assets Needed:**
- [ ] Screen recording of setup
- [ ] Directory structure screenshot
- [ ] API health check screenshot

**Related Entries:**
- `01-daily/2026-02-11_day-1.md`

---

### C-002: "Why I Chose Supabase over Firebase"

**Format:** Blog  
**Status:** ✅ Ready  
**Estimated Time:** 3 hours to write

**Angle:** Technical comparison with clear decision criteria

**Hook:**
"Choosing a backend is one of the most important decisions you'll make. Here's how I decided..."

**Structure:**
1. My requirements (database + auth + AI-ready)
2. Firebase pros/cons
3. Supabase pros/cons
4. The deciding factors
5. What I gained
6. What I gave up

**Key Points:**
| Firebase | Supabase |
|----------|----------|
| NoSQL | PostgreSQL (SQL) |
| Vendor lock-in | Open source |
| Limited querying | Full SQL power |
| Firestore | pgvector extension |
| Simple auth | Flexible auth |

**Related Entries:**
- `01-daily/2026-02-11_day-1.md`
- `03-breakthroughs.md` (B-002)

---

### C-003: "FastAPI + pgvector for Song Search"

**Format:** Technical Deep-dive  
**Status:** 📝 Draft  
**Estimated Time:** 4 hours to write

**Angle:** Future-proofing with vector search

**Hook:**
"Most apps use keyword search. Here's how I added AI-powered semantic search..."

**Structure:**
1. The problem with keyword search
2. What is vector search?
3. Adding pgvector to PostgreSQL
4. Generating embeddings
5. Query implementation
6. Demo results

**Code Examples:**
```python
# Vector similarity query
SELECT * FROM songs
ORDER BY embedding <=> query_embedding
LIMIT 5;
```

**Related Entries:**
- `03-breakthroughs.md` (B-002)

---

### C-004: "100 Commits Later: Lessons from AI Collaboration"

**Format:** Reflection / Meta  
**Status:** 📝 Draft  
**Estimated Time:** 2 hours to write

**Angle:** What I learned from working with AI agents

**Hook:**
"I built an app with AI help. Here's what surprised me..."

**Structure:**
1. The AI partnership model
2. What AI handled well
3. Where I still added value
4. Mistakes AI made
5. Would I do it again?

**Key Lessons:**
- AI accelerates coding, not thinking
- Context matters more than code
- Review everything AI produces
- Tribal knowledge still lives with humans

---

### C-005: "The Project Structure Nobody Talks About"

**Format:** Best Practices  
**Status:** 📝 Draft  
**Estimated Time:** 3 hours to write

**Angle:** Directory structure patterns that scale

**Hook:**
"Most tutorials show you how to write code. Almost none show you how to structure it..."

**Structure:**
1. The problem with "put everything in one folder"
2. The structure I chose
3. Why each directory exists
4. When to split, when to merge
5. Scaling considerations

**Directory Tree to Show:**
```
project/
├── backend/
│   ├── src/
│   │   ├── api/
│   │   ├── models/
│   │   ├── services/
│   │   ├── workers/
│   │   └── utils/
│   └── tests/
├── frontend/
├── supabase/
├── docs/
└── 80-Sessions/
```

---

### C-006: "How Long Does It Take to Build an App?"

**Format:** Transparency / Metrics  
**Status:** 📝 Draft  
**Estimated Time:** 1 hour to write

**Angle:** Raw data on development time

**Hook:**
"Everyone says 'it depends.' Here's actual data from my project..."

**Structure:**
1. The metrics (hours, commits, tests)
2. Phase breakdown
3. Time per feature
4. What slowed me down
5. What surprised me

**Data Table:**
| Feature | Time | Commits |
|---------|------|---------|
| Foundation | 3h | 3 |
| Models | 1h | 2 |
| API | 2h | 2 |
| Auth | 3h | 6 |
| **Total** | **~9h** | **13** |

**Related Entries:**
- `05-stats-dashboard.md`

---

### C-007: "Authentication in 2026: JWT vs Sessions"

**Format:** Tutorial  
**Status:** 📝 Draft  
**Estimated Time:** 4 hours to write

**Angle:** Practical guide to choosing auth

**Hook:**
"Authentication is the one thing every app needs but nobody wants to build..."

**Structure:**
1. How sessions work (cookie-based)
2. How JWT works (token-based)
3. When to use which
4. FastAPI implementation
5. Security best practices

**Code Examples:**
```python
# JWT creation
token = jwt.encode(claims, SECRET, algorithm="HS256")

# Protected route
@app.get("/me")
async def get_me(user = Depends(get_current_user)):
    return user
```

---

### C-008: "My First Vector Database (pgvector)"

**Format:** Learning Journey  
**Status:** 🔘 Backlog  
**Estimated Time:** 3 hours to write

**Angle:** First-time experience with vector databases

**Hook:**
"I always heard about vector databases but never used one. Here's what happened..."

**Structure:**
1. What is a vector database?
2. Why I needed one for Khmer
3. Installing pgvector
4. My first embedding
5. Querying for similarity
6. Results

---

### C-009: "Building for Khmer: Why Localization Matters"

**Format:** Cultural / Mission  
**Status:** 🔘 Backlog  
**Estimated Time:** 2 hours to write

**Angle:** Why this project matters culturally

**Hook:**
"Most language apps ignore minority languages. I built one specifically for Khmer..."

**Structure:**
1. The Khmer language challenge
2. Why transliteration matters
3. Cultural context in learning
4. The songs that defined a generation
5. What's missing in existing apps

**Related Entries:**
- `01-daily/2026-02-11_day-1.md` (mission)

---

### C-010: "The 5 Tools I Can't Code Without"

**Format:** Tool Recommendations  
**Status:** 🔘 Backlog  
**Estimated Time:** 1 hour to write

**Angle:** Personal toolkit recommendations

**Hook:**
"After 100+ hours of coding, here are the tools I actually use..."

**Tools List:**
1. FastAPI
2. Supabase
3. VS Code
4. Git
5. Docker

---

## Content Status Key

| Status | Meaning |
|--------|---------|
| ✅ Ready | Outline complete, ready to write |
| 📝 Draft | Rough idea, needs expansion |
| 🔘 Backlog | Saved for later |

---

## Content Pipeline Workflow

```
1. Pick topic from this file
2. Read related journal entries
3. Review milestone/breakthrough notes
4. Check stats for metrics
5. Draft in 06-transcription-notes/
6. Write full piece
7. Publish (YouTube/Substack/Blog)
8. Mark as "Published" with link
```

---

## Content Performance Tracking

| # | Title | Published | Views | Engagement | Revenue |
|---|-------|-----------|-------|------------|---------|
| - | - | - | - | - | - |

*(Track performance after publishing)*

---

## How to Add New Content Ideas

When you have a content idea:

1. **Add to this file** following the template
2. **Link** to related entries
3. **Estimate** time to write
4. **Set status** (Ready/Draft/Backlog)

**Template:**
```markdown
### C-XXX: Content Title

**Format:** Blog / Vlog / Video  
**Status:** 🔘 Backlog / 📝 Draft / ✅ Ready  
**Estimated Time:** X hours to write

**Angle:** Unique perspective or hook

**Hook (opening line):**
"One sentence that makes people want to read more..."

**Structure:**
1. Point 1
2. Point 2
3. Point 3

**Key Points to Cover:**
- Point 1
- Point 2

**Assets Needed:**
- [ ] Screenshot/code
- [ ] Diagram
- [ ] Demo video

**Related Entries:**
- `01-daily/YYYY-MM-DD_day-N.md`
- `02-milestones.md`
- `03-breakthroughs.md`
```
