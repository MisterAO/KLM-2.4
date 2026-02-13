# FAQ: Docker & Supabase

> **Frequently Asked Questions for KLM V2 Development  
> **Source:** Session logs, deviations, and troubleshooting experience  
> **Last Updated:** 2026-02-11

---

## 🐳 Docker Questions

### Q: What is Docker and why do I need it?

**A:** Docker packages applications with their dependencies, ensuring consistent behavior across environments.

**Key benefits:**
- Run full Supabase stack locally
- No cloud costs during development
- Works offline
- Consistent environments

**Related:**
- [DOCKER_GUIDE.md](../getting_started/DOCKER_GUIDE.md)

---

### Q: Docker Desktop won't start

**A:** This usually means the Docker daemon isn't running.

**Solutions:**
1. Open Docker Desktop application manually
2. Check system requirements (Windows 10/11 with virtualization enabled)
3. Restart your computer
4. Reinstall Docker Desktop

**Check:**
```bash
docker --version
```

---

### Q: How much memory does Docker need?

**A:** Recommended: 4GB+ memory allocated to Docker.

**To configure:**
1. Docker Desktop → Settings → Resources
2. Memory: 4096 MB or higher
3. CPUs: 4 or higher
4. Apply & Restart

---

### Q: "Cannot connect to Docker daemon" error

**A:** Docker daemon isn't running or not accessible.

**Fix:**
```bash
# Check Docker status
docker info

# If error, start Docker Desktop application
```

---

## 🗄️ Supabase Questions

### Q: What is Supabase?

**A:** Supabase is an open-source Firebase alternative providing:
- PostgreSQL database
- Auto-generated REST API
- Authentication
- Real-time subscriptions
- Storage

**Why we use it:**
- Full database + auth in one package
- Local development with `supabase start`
- Production deployment to cloud.supabase.com

---

### Q: `npx supabase start` fails

**A:** Common causes and solutions:

**1. Docker not running:**
```bash
# Verify Docker is running
docker ps
```

**2. Port conflict:**
```bash
# Check what's using the port
netstat -ano | findstr :5432

# Stop conflicting service or change Supabase port
```

**3. Missing Docker images:**
```bash
# Pull images
docker pull supabase/postgres
docker pull supabase/postgREST
```

---

### Q: How do I reset the database?

**A:** Two methods:

**Quick reset (keeps Supabase running):**
```bash
supabase db reset
```

**Full restart (stops and starts Supabase):**
```bash
npx supabase stop
npx supabase start
```

---

### Q: What's the difference between anon key and service_role key?

**A:** Key types:

| Key | Purpose | Security |
|-----|---------|-----------|
| **anon key** | Public, client-side access | Safe to expose |
| **service_role key** | Admin, server-side operations | NEVER expose |

**Usage:**
```bash
# Public (anon)
SUPABASE_ANON_KEY=eyJ...

# Private (service_role)
SUPABASE_SERVICE_ROLE_KEY=eyJ...
```

---

### Q: Can I access Supabase Studio?

**A:** Yes! Open browser to:

```
http://localhost:54323
```

**Login:** Use any email/password (local auth)

**Features:**
- Table editor
- SQL editor
- User management
- Schema browser

---

## 🔧 Development Questions

### Q: How do I run the FastAPI server?

**A:**
```bash
uvicorn src.main:app --reload
```

Access at: http://localhost:8000

---

### Q: What's the project structure?

**A:**
```
KLM V2/
├── backend/src/          # Python backend
│   ├── api/              # FastAPI endpoints
│   ├── models/           # Pydantic models
│   ├── services/         # Business logic
│   └── utils/            # Helpers
├── supabase/migrations/  # Database migrations
├── 30-Implementation/    # Deployment configs
├── 80-Sessions/         # Session logs
├── 70-Training/         # Documentation
└── 90-Project-Board/   # Task tracking
```

---

### Q: How do I add a new feature?

**A:**
1. Create feature branch: `git checkout -b feature/name`
2. Implement in `backend/src/`
3. Add tests
4. Run lint: `black backend/src && ruff check`
5. Commit: `feat: description`
6. Create PR

---

### Q: Where do I find environment variables?

**A:** In `.env` file in project root.

**Required:**
```bash
SUPABASE_URL=http://localhost:54321
SUPABASE_ANON_KEY=[from supabase start output]
SUPABASE_SERVICE_ROLE_KEY=[from supabase start output]
GEMINI_API_KEY=[from Google AI Studio]
```

---

## 📚 Documentation Questions

### Q: Where is documentation located?

**A:**

| Type | Location |
|------|----------|
| Quick Start | [README.md](../../README.md) |
| Environment | [ENVIRONMENT_SETUP.md](../getting_started/ENVIRONMENT_SETUP.md) |
| Docker | [DOCKER_GUIDE.md](../getting_started/DOCKER_GUIDE.md) |
| Supabase | [RUNNING_SUPABASE.md](../../operations/RUNNING_SUPABASE.md) |
| API | [API_REFERENCE.md](../../architecture/API_REFERENCE.md) |
| Session Logs | [80-Sessions/INDEX.md](../../80-Sessions/INDEX.md) |

---

### Q: How do I document a session?

**A:**
1. Create folder: `80-Sessions/YYYY-MM/SESSION_NAME/`
2. Copy template: `SESSION_TEMPLATE.md` to 5 files
3. Fill: SUMMARY.md, FULL_LOG.md, DECISIONS.md, COMMITS.md, METRICS.md
4. Update INDEX.md

**Template:** `80-Sessions/TEMPLATES/SESSION_TEMPLATE.md`

---

## 🚨 Troubleshooting Questions

### Q: Something broke and I don't know why

**A:** Follow this process:

1. **Check logs:**
   ```bash
   # API logs
   uvicorn output
   
   # Database logs
   supabase logs
   ```

2. **Check status:**
   ```bash
   supabase status
   docker ps
   ```

3. **Review recent changes:**
   ```bash
   git log --oneline -10
   ```

4. **Search documentation:**
   - [TROUBLESHOOTING.md](../operations/TROUBLESHOOTING.md)
   - [DEVIATIONS.md](../../DEVIATIONS.md)
   - Session logs

---

### Q: Migration failed

**A:**
```bash
# Reset database
supabase db reset

# If persists, check migration files
ls supabase/migrations/

# Review migration syntax
```

---

## 🔒 Security Questions

### Q: I accidentally committed secrets

**A:**
1. **If on main branch:**
   ```bash
   # Rotate keys immediately (Supabase dashboard)
   # Never commit real keys
   ```

2. **Prevention:**
   - Always check `.env` before commit
   - `.env` is in `.gitignore`
   - Use `[REDACTED]` in commit messages

---

### Q: Is my `.env` file secure?

**A:** Yes, if:
- `.env` is in `.gitignore`
- Never committed to git
- Keys are rotated if exposed

**Check:**
```bash
cat .env
# Should show your keys only locally
```

---

## 📖 Learning Questions

### Q: I'm new to this project, where do I start?

**A:**
1. **5-minute setup:** [QUICK_START.md](../getting_started/QUICK_START.md)
2. **Read the README:** [README.md](../../README.md)
3. **Follow a tutorial:** [LYRICS_INGESTION_TUTORIAL.md](../../tutorials/LYRICS_INGESTION_TUTORIAL.md)
4. **Ask questions:** Check this FAQ first

---

### Q: What should I learn first?

**A:** Recommended learning path:

1. **Day 1:** Docker + Supabase basics
2. **Day 2:** API structure (read `backend/src/api/`)
3. **Day 3:** Run a test lyrics ingestion
4. **Day 4:** Explore session logs

---

## 📞 Support Questions

### Q: Who do I ask for help?

**A:**

| Issue | Contact |
|-------|---------|
| Code/Architecture | OpenCode (AGT-002) |
| Content/Processing | Molt (AGT-001) |
| Documentation | Historian (AGT-005) |
| Infrastructure | See [RUNNING_SUPABASE.md](../operations/RUNNING_SUPABASE.md) |

---

*Last Updated: 2026-02-11*  
*Part of KLM V2 Knowledge Base*
