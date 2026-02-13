# 🏭 Heritage Factory Manual

## Lessons Learned from Original KLM Project

---

## 📋 The Tech Stack (Battle-Tested)

### Orchestration: Prefect 🎯
**Role:** The "Nervous System" - replaces fragile scripts

**Why Prefect:**
- Visual workflow monitoring
- Automatic retries
- Error handling
- Local execution (no cloud dependency)

**Key Flows:**
- `night_shift.py` - Main factory loop
- `content_ingestion` - YouTube → Database
- `aokhmer_generation` - AI song creation
- `quality_control` - MARS validation

---

### Interface: Solara 🖥️
**Role:** The "Control Room" - replaces React/Streamlit

**Why Solara:**
- Pure Python (no JavaScript)
- Reactive UI
- Embeddable in Jupyter
- Fast development

**Components:**
- `admin.py` - Dashboard & DB Editor
- `player.py` - Public PWA Music Player
- `analyzer.py` - Content analytics

---

### Database: SQLite + ChromaDB 🗄️
**Role:** Local data sovereignty

**SQLite (`master.db`):**
- Primary relational data
- Songs, users, metadata
- Easy backups
- Git-tracked schema

**ChromaDB:**
- Vector embeddings
- Semantic search
- RAG context retrieval
- Local storage

---

### AI Models 🧠

**Text/Logic:**
- Gemini 2.5 Flash (primary)
- Claude 3.7 Sonnet (complex reasoning)
- Qwen 2.5 72B (Khmer language)

**Vision:**
- Leonardo.ai API (cloud)
- ComfyUI (local)
- FLUX.1 (open source)

**Audio:**
- ElevenLabs API (TTS)
- Whisper (transcription)
- Demucs (stem separation)
- Note: Run in CPU mode (quantized)

---

## 🏗️ Directory Structure

```
/project_root
├── /assets                 # RAW MEDIA (GitIgnore)
│   ├── /audio_in           # MP3s from YouTube
│   ├── /stems              # Demucs output
│   └── /images_out         # ComfyUI generations
├── /src
│   ├── /agents             # MARS Squad
│   │   ├── ear.py          # Whisper Wrapper
│   │   ├── historian.py    # ChromaDB/RAG
│   │   └── visualist.py    # ComfyUI Wrapper
│   ├── /ui                 # Solara Interface
│   │   ├── admin.py        # Dashboard
│   │   └── player.py       # Public Player
│   └── /flows              # Prefect Flows
│       └── night_shift.py  # Main Factory Loop
├── config.py               # CENTRAL CONFIG
├── master.db               # SQLite Database
└── requirements.txt        # Dependencies
```

---

## 🔧 Key Lessons Learned

### Lesson 1: CPU Mode is Fine
**Discovery:** No GPU needed for production

**Why:**
- Quantized models work well
- Batch processing overnight
- Cost savings significant

**Implementation:**
```python
# Use quantized Whisper
whisper.load_model("base", device="cpu")

# Demucs in CPU mode
demucs.separate(path, device="cpu")
```

---

### Lesson 2: Local-First Architecture
**Discovery:** Cloud is backup, not primary

**Benefits:**
- Predictable costs
- Works offline
- Fast development
- Easy debugging

**Pattern:**
```
Local Processing → Quality Check → Cloud Backup
```

---

### Lesson 3: MARS Quality Control
**Discovery:** Multi-agent review catches errors

**Process:**
1. **Listener** transcribes
2. **Historian** adds context
3. **Critic** validates
4. **Human** approves (optional)

**Result:**
- 90%+ accuracy without human review
- Cultural errors caught automatically
- Consistent quality

---

### Lesson 4: Cost Tracking is Essential
**Discovery:** AI costs spiral without monitoring

**Implementation:**
```python
# Log every API call
cost_log = {
    "agent": "linguist",
    "model": "claude-3.7",
    "tokens_in": 1500,
    "tokens_out": 800,
    "cost_usd": 0.045
}

# Daily budget alerts
if daily_cost > 50.00:
    alert("Budget threshold reached")
```

---

### Lesson 5: Content is King
**Discovery:** Educational value drives retention

**What Works:**
- Phoneme-level breakdowns
- Cultural context (Sanskrit/Pali roots)
- Historical background
- Vocabulary extraction

**What Doesn't:**
- Raw lyrics only
- No translations
- Missing context

---

## 📊 Operational Playbooks

### SOP 1: The "Night Shift" (Ingest)

**Command:**
```bash
prefect deployment run night-shift/production
```

**Goal:** Process 50 songs overnight

**Steps:**
1. Fetch `NEW` songs from SQLite
2. Download audio from YouTube
3. Run MARS Pipeline:
   - Listen (Whisper transcription)
   - Research (ChromaDB context)
   - Critique (Gemini validation)
4. Generate artwork (Leonardo/ComfyUI)
5. Update status → `REVIEW`

**Success Criteria:**
- All songs processed by 6 AM
- Quality score > 0.8
- No errors in logs

---

### SOP 2: The "Publish" (Deploy)

**Command:**
```bash
python tools/deploy_pwa.py
```

**Goal:** Update user-facing app

**Steps:**
1. Filter `master.db` for `status='PUBLISHED'`
2. Optimize assets (compress images/audio)
3. Upload DB and assets to VPS
4. Restart Solara container
5. Verify health checks pass

**Success Criteria:**
- Zero downtime
- All songs accessible
- Performance < 100ms

---

### SOP 3: The "Quality Check"

**Command:**
```bash
python tools/quality_audit.py
```

**Goal:** Ensure cultural accuracy

**Steps:**
1. Random sample 10% of songs
2. Run MARS critique
3. Flag low scores (< 0.7)
4. Human review flagged items
5. Update or remove problematic content

**Success Criteria:**
- 95%+ pass rate
- All flags resolved
- Users report no errors

---

## 🎯 White Label Configuration

To adapt for other cultures (Lao, Hmong, etc.):

Edit ONLY `config.py`:

```python
# 1. IDENTITY
PROJECT_NAME = "AOLao"          # Brand name
CULTURE_ERA = "1955-1975"       # Time period
PRIMARY_LANG = "lo"             # ISO code

# 2. AESTHETIC (Auto-injected to prompts)
STYLE_KEYWORDS = [
    "Luang Prabang Temple",
    "Mekong River Sunset",
    "Vintage Silk Texture",
    "Kodak Ektachrome"
]

# 3. DATABASE
DB_PATH = "master.db"
CHROMA_PATH = "chroma_db"

# 4. AI MODELS
TEXT_MODEL = "gemini-2.5-flash"
VISION_MODEL = "leonardo-ai"
AUDIO_MODEL = "elevenlabs"

# 5. COST LIMITS
DAILY_BUDGET = 50.00  # USD
MAX_RETRIES = 3
```

---

## 💰 Monetization Lessons

### What Works:
1. **Freemium Model**
   - Free: Basic lyrics + audio
   - Premium: Phonemes + context + practice

2. **Educational Packs**
   - Themed collections ("1960s Love Songs")
   - Vocabulary guides
   - Anki flashcards

3. **Merchandise**
   - Vintage-style posters
   - T-shirts with lyrics
   - Cultural art prints

### What Doesn't:
- Pure subscription (high churn)
- Ads (ruins experience)
- Pay-per-song (friction)

---

## 🔗 Related Documentation

- **System Philosophy:** [./SYSTEM_PHILOSOPHY.md](./SYSTEM_PHILOSOPHY.md)
- **MARS Architecture:** [./MARS_ARCHITECTURE.md](./MARS_ARCHITECTURE.md)
- **SOPs:** [../40-SOPs/SOP_INDEX.md](../40-SOPs/SOP_INDEX.md)
- **Deployment:** [../30-Implementation/](../30-Implementation/)

---

**Remember:** These lessons cost time and money to learn. Use them to avoid the same pitfalls.
