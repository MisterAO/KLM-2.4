# Troubleshooting Guide

> **Common problems and solutions for KLM V2 development  
> **Source:** Session logs, deviations, and real issues encountered  
> **Last Updated:** 2026-02-11

---

## 🔍 How to Use This Guide

1. **Identify your problem** - Find the category below
2. **Check symptoms** - Match your error message
3. **Try the fix** - Follow the solution steps
4. **If unresolved** - Check related documentation or create deviation

---

## 🐳 Docker Issues

### Problem: Docker Desktop won't start

**Symptoms:**
- Docker Desktop shows error on launch
- "Docker daemon not running" message

**Diagnosis:**
```bash
docker --version
# If no output or error → Docker not running
```

**Solutions:**

1. **Start Docker Desktop manually**
   - Search "Docker Desktop" in Start menu
   - Click to open
   - Wait for icon to stabilize (~30s)

2. **Enable virtualization**
   - Restart computer
   - Enter BIOS/UEFI (Del/F2 during boot)
   - Enable Intel VT-x or AMD-V
   - Save and restart

3. **Reinstall Docker Desktop**
   - Uninstall from Programs
   - Download latest from docker.com
   - Install and restart

---

### Problem: Out of disk space

**Symptoms:**
- "No space left on device"
- Container creation fails

**Diagnosis:**
```bash
docker system df
```

**Solutions:**

```bash
# Clean up unused data
docker system prune -a

# Remove unused images
docker image prune -a

# Check disk space
df -h
```

---

## 🗄️ Supabase Issues

### Problem: `npx supabase start` fails

**Symptoms:**
- Error messages during startup
- "Failed to start" output

**Diagnosis:**
```bash
# Check Docker is running
docker ps

# Check port conflicts
netstat -ano | findstr :5432
```

**Solutions:**

1. **Ensure Docker is running**
   ```bash
   docker ps
   # Should show running containers
   ```

2. **Stop conflicting services**
   ```bash
   # If something using port 5432
   netstat -ano | findstr :5432
   # Note PID, then:
   taskkill /PID [PID] /F
   ```

3. **Reset Supabase**
   ```bash
   npx supabase stop
   npx supabase start
   ```

---

### Problem: Database migration fails

**Symptoms:**
- "Migration failed" error
- Schema mismatch

**Solutions:**

1. **Reset database**
   ```bash
   supabase db reset
   ```

2. **Check migration files**
   ```bash
   ls supabase/migrations/
   # Ensure files are properly named: YYYYMMDDHHMMSS_description.sql
   ```

3. **Manual migration check**
   ```bash
   # Connect to database
   supabase db connect
   
   # Check current schema
   \dt
   ```

---

### Problem: Can't connect to database

**Symptoms:**
- "Connection refused" error
- API returns 500

**Diagnosis:**
```bash
# Check Supabase status
supabase status

# Test connection
psql "postgresql://postgres:postgres@localhost:5432/postgres"
```

**Solutions:**

1. **Start Supabase**
   ```bash
   npx supabase start
   ```

2. **Check credentials**
   ```bash
   # Verify .env has correct values
   cat .env | grep -E "SUPABASE|DATABASE"
   ```

3. **Restart Supabase**
   ```bash
   npx supabase stop
   npx supabase start
   ```

---

## 🐍 Python/FastAPI Issues

### Problem: Import errors

**Symptoms:**
- "Module not found" error
- ImportError in logs

**Solutions:**

1. **Install dependencies**
   ```bash
   pip install -e ".[dev]"
   ```

2. **Activate virtual environment**
   ```bash
   # On Windows
   .\venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Check Python path**
   ```bash
   python -c "import sys; print(sys.path)"
   ```

---

### Problem: Uvicorn won't start

**Symptoms:**
- "Address already in use" error
- Server fails to bind

**Solutions:**

1. **Find conflicting process**
   ```bash
   netstat -ano | findstr :8000
   ```

2. **Kill conflicting process**
   ```bash
   taskkill /PID [PID] /F
   ```

3. **Use different port**
   ```bash
   uvicorn src.main:app --reload --port 8001
   ```

---

### Problem: Type checking errors

**Symptoms:**
- mypy errors
- Type warnings

**Solutions:**

1. **Run mypy**
   ```bash
   mypy backend/src
   ```

2. **Fix type hints**
   - Add missing type annotations
   - Use `Any` when type is unknown

3. **Ignore if necessary**
   ```python
   type: ignore  # Add to specific line
   ```

---

## 🌐 API Issues

### Problem: API returns 401 Unauthorized

**Symptoms:**
- "Unauthorized" response
- Auth token errors

**Solutions:**

1. **Check auth header**
   ```bash
   curl -H "Authorization: Bearer [token]" http://localhost:8000/api/v1/lyrics
   ```

2. **Verify Supabase auth**
   ```bash
   # Check Supabase is running
   supabase status
   
   # Test auth endpoint
   curl http://localhost:54324/health
   ```

3. **Regenerate token**
   - Get new token from Supabase Studio or API

---

### Problem: API returns 500 Internal Server Error

**Symptoms:**
- "Internal server error"
- No specific error message

**Diagnosis:**
```bash
# Check API logs
uvicorn output (terminal running server)
```

**Solutions:**

1. **Check database connection**
   ```bash
   supabase status
   ```

2. **Verify environment variables**
   ```bash
   cat .env
   ```

3. **Check database schema**
   ```bash
   supabase db connect
   \d lyrics_raw
   ```

---

## 📝 Documentation Issues

### Problem: Can't find documentation

**Solutions:**

1. **Check knowledge base index**
   ```bash
   cat 70-Training/knowledge_base/README.md
   ```

2. **Search session logs**
   ```bash
   grep -r "keyword" 80-Sessions/
   ```

3. **Check deviations**
   ```bash
   cat DEVIATIONS.md
   ```

---

### Problem: Documentation is outdated

**Solution:**
1. Note the issue
2. Update the document
3. Update `Last Updated` date
4. Create deviation if systemic issue

---

## 🔧 Git Issues

### Problem: Merge conflicts

**Symptoms:**
- "CONFLICT" message in git status
- Files with `<<<<<<<` markers

**Solutions:**

1. **Check conflicts**
   ```bash
   git status
   git diff --name-only --diff-filter=U
   ```

2. **Resolve conflicts**
   - Open conflicting files
   - Remove conflict markers
   - Keep desired changes

3. **Complete merge**
   ```bash
   git add .
   git commit -m "resolve: merge conflict in [file]"
   ```

---

### Problem: Accidentally committed secrets

**Solutions:**

1. **If not pushed:**
   ```bash
   # Remove from git tracking
   git rm --cached .env
   
   # Add to .gitignore (if not there)
   echo ".env" >> .gitignore
   
   # Commit the fix
   git add .gitignore
   git commit -m "fix: add .env to gitignore"
   ```

2. **If already pushed:**
   ```bash
   # Rotate keys immediately (Supabase dashboard)
   # Never expose keys in commits
   ```

3. **Prevention:**
   - Always check `git status` before commit
   - Use pre-commit hooks (configured)

---

## 🚨 Emergency Procedures

### Nuclear Option: Complete Reset

**Use when:** Everything is broken and you can't identify the issue

```bash
# 1. Stop everything
npx supabase stop

# 2. Reset database
supabase db reset

# 3. Reinstall dependencies
pip install -e ".[dev]"

# 4. Restart services
npx supabase start

# 5. Start API
uvicorn src.main:app --reload
```

---

### Get Help Checklist

Before asking for help:

- [ ] Checked this troubleshooting guide
- [ ] Checked session logs in `80-Sessions/`
- [ ] Checked DEVIATIONS.md
- [ ] Ran `supabase status`
- [ ] Checked `.env` is correct
- [ ] Ran `docker ps`
- [ ] Reviewed recent git commits

---

## 📞 Escalation

| Problem Type | Escalate To |
|--------------|-------------|
| Docker/Infra | [DOCKER_GUIDE.md](../getting_started/DOCKER_GUIDE.md) |
| Database | [RUNNING_SUPABASE.md](../operations/RUNNING_SUPABASE.md) |
| API Code | OpenCode (AGT-002) |
| Documentation | Historian (AGT-005) |
| Unclear | Create deviation in DEVIATIONS.md |

---

*Last Updated: 2026-02-11*  
*Part of KLM V2 Knowledge Base*
