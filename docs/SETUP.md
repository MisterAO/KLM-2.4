# Setup Guide

> Complete environment setup for KLM V2.4

---

## Prerequisites

- Python 3.11+
- Node.js 18+ (for n8n, Supabase CLI)
- PostgreSQL 14+ (via Supabase)
- Git

---

## 1. Clone and Install

```bash
# Clone repository
git clone https://github.com/MisterAO/KLM-V2.git
cd KLM-V2

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
.\venv\Scripts\activate   # Windows

# Install dependencies
pip install -e ".[dev]"

# Install Supabase CLI (for local development)
npm install -g supabase
```

---

## 2. Environment Configuration

```bash
# Copy environment template
cp .env.example .env

# Edit with your API keys
notepad .env
```

### Required Keys

| Variable | Description | Source |
|----------|-------------|--------|
| `SUPABASE_URL` | Supabase project URL | Dashboard → Settings → API |
| `SUPABASE_SERVICE_ROLE_KEY` | Admin API key | Dashboard → Settings → API |
| `GEMINI_API_KEY` | Google AI API | https://makersuite.google.com/app/apikey |
| `OPENAI_API_KEY` | OpenAI API key | https://platform.openai.com/api-keys |

### Optional Keys

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENRAG_EMBEDDING_MODEL` | Embedding model | `text-embedding-3-large` |
| `OPENRAG_MATCH_THRESHOLD` | Similarity threshold | `0.7` |

---

## 3. Start Supabase (Local Development)

```bash
# Start Supabase services
npx supabase start

# Output shows:
# - API URL: http://localhost:54321
# - Studio URL: http://localhost:54323
# - Anon key: ...
# - Service role key: ...

# Update .env with displayed keys
```

### Run Migrations

```bash
# Apply database migrations
supabase db reset

# Or run specific migration
supabase db push
```

---

## 4. Start Development Server

```bash
# Terminal 1: API Server
uvicorn src.main:app --reload

# Terminal 2: n8n (optional)
npx n8n start

# Terminal 3: Supabase Studio (optional)
# Access at http://localhost:54323
```

---

## 5. Verify Installation

```bash
# Check API health
curl http://localhost:8000/health

# List lyrics
curl http://localhost:8000/api/v1/lyrics

# Check Supabase status
supabase status
```

---

## 6. Add Lyrics

```bash
# Place raw lyrics files in:
assets/raw_lyrics/
├── artist_name/
│   ├── song1.json
│   └── song2.json
└── another_artist/
    └── song.json
```

### Lyrics File Format

```json
{
  "title": "Song Title",
  "artist": "Artist Name",
  "album": "Album Name (optional)",
  "lyrics": "Original lyrics content..."
}
```

---

## 7. Development Tools

### Code Formatting

```bash
# Format code
black src/

# Sort imports
isort src/

# Lint
ruff check src/

# Type checking
mypy src/
```

### Testing

```bash
# Run all tests
pytest src/tests/

# Run with coverage
pytest --cov=src/
```

---

## 8. Troubleshooting

| Problem | Solution |
|---------|----------|
| API won't start | Check `.env` has all required keys |
| Supabase won't start | Run `supabase stop` then `supabase start` |
| n8n can't connect | Verify API running on port 8000 |
| Gemini errors | Check `GEMINI_API_KEY` in `.env` |
| Import errors | Activate venv and `pip install -e ".[dev]"` |

---

## Production Deployment

For production deployment, see:
- `docs/DEPLOYMENT.md` (coming soon)
- `20-Architecture/diagrams/deployment/`

---

## Next Steps

1. Read `docs/ARCHITECTURE.md` to understand the system
2. Review `40-SOPs/AGENTS.md` for your role
3. Check `80-Sessions/INDEX.md` for recent activity
