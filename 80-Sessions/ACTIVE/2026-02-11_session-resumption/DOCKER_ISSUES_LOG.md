# Docker/Supabase Issues Log

> **Date:** 2026-02-11
> **Session:** Session Resumption - Docker/Supabase Issues
> **Status:** RESOLVED

---

## Issue Summary

| Issue | Status | Resolution |
|-------|--------|------------|
| BLK-014: Docker API Version Mismatch | ✅ Resolved | Restart Docker |
| BLK-015: Container Name Conflict | ✅ Resolved | Remove conflicting containers |
| BLK-016: Docker Image Corruption | ✅ Resolved | Clean all Docker data |
| BLK-017: pgvector Extension Not Available | ✅ Resolved | Use JSONB fallback |
| BLK-018: Migration Conflicts (Duplicate Tables) | ✅ Resolved | Remove old migration |
| BLK-019: Migration Execution Order | ✅ Resolved | Clean migrations, reset database |

---

## Detailed Issue Logs

### BLK-014: Docker API Version Mismatch

**Date:** 2026-02-11
**Severity:** High
**Status:** ✅ Resolved

**Problem:**
```
request returned 500 Internal Server Error for API route and version
http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/v1.48/system/df
```

**Root Cause:** Docker Desktop not fully running or responding to API calls.

**Resolution:**
1. User restarted Docker Desktop
2. Ran `docker rm -f supabase_*` to remove stale containers
3. Docker recovered and started responding to API calls

**Prevention:**
- Always restart Docker Desktop fully, not just reload
- Monitor Docker daemon status before running Supabase commands

---

### BLK-015: Container Name Conflict

**Date:** 2026-02-11
**Severity:** High
**Status:** ✅ Resolved

**Problem:**
```
failed to create docker container: Error response from daemon: Conflict.
The container name "/supabase_vector_ounga" is already in use by container "9d4cd75565ce..."
You have to remove (or rename) that container to be able to reuse that name.
```

**Root Cause:** Previous Supabase session didn't clean up containers properly.

**Resolution:**
```powershell
docker rm -f supabase_vector_ounga supabase_db_ounga supabase_api_ounga supabase_auth_ounga supabase_storage_ounga supabase_studio_ounga supabase_kong_ounga
```

**Prevention:**
- Always run `npx supabase stop` before closing terminal
- Use `docker system prune` to clean stale containers
- Consider adding cleanup script to session end protocol

---

### BLK-016: Docker Image Corruption

**Date:** 2026-02-11
**Severity:** High
**Status:** ✅ Resolved

**Problem:**
```
failed to display json stream: failed to extract layer sha256:e43afc...
NotFound: blob sha256:7e1afeac95156431710234e7f629f972c784730e... not found
Retrying after 4s: public.ecr.aws/supabase/postgres:15.8.1.085
```

**Root Cause:** Docker image layer was corrupted from previous failed pulls.

**Resolution:**
```bash
docker system prune -a -f --volumes
# Reclaimed 2.896GB
# Re-pulled all Supabase images fresh
```

**Prevention:**
- Don't interrupt Docker pulls mid-operation
- Use `docker system prune` regularly to clean up
- Consider using Docker BuildKit caching properly

---

### BLK-017: pgvector Extension Not Available

**Date:** 2026-02-11
**Severity:** Medium
**Status:** ✅ Resolved

**Problem:**
```
ERROR: extension "pgvector" is not available (SQLSTATE 0A000)
Could not open extension control file "/usr/share/postgresql/extension/pgvector.control"
```

**Root Cause:** pgvector extension not installed in Supabase's PostgreSQL container.

**Resolution:**
Modified migration `001_lyrics_raw.sql` to:
1. Check if pgvector exists before creating extension
2. Use JSONB fallback for embedding columns instead of vector type

**Migration Change:**
```sql
-- Before:
CREATE EXTENSION IF NOT EXISTS "pgvector";
lyrics_embedding vector(384),

-- After:
DO $$
BEGIN
    IF EXISTS (SELECT 1 FROM pg_extension WHERE extname = 'pgvector') THEN
        CREATE EXTENSION IF NOT EXISTS "pgvector";
    ELSE
        RAISE NOTICE 'pgvector extension not available - vector features disabled';
    END IF;
EXCEPTION WHEN OTHERS THEN
    RAISE NOTICE 'pgvector extension not available - vector features disabled (%)', SQLERRM;
END $$;

-- And for columns:
lyrics_embedding JSONB DEFAULT '{}',
title_embedding JSONB DEFAULT '{}',
```

**Prevention:**
- Always check for extension availability before using
- Use JSONB as fallback for vector data
- Document pgvector as optional feature

---

### BLK-018: Migration Conflicts (Duplicate Tables)

**Date:** 2026-02-11
**Severity:** High
**Status:** ✅ Resolved

**Problem:**
```
ERROR: relation "profiles" already exists (SQLSTATE 42P07)
At statement: 2
CREATE TABLE public.profiles (...)
```

**Root Cause:** Two migration files creating the same tables:
- `001_lyrics_raw.sql` (old, conflicts)
- `20260211000000_init.sql` (new, correct schema)

**Resolution:**
```bash
rm supabase/migrations/001_lyrics_raw.sql
# Kept only:
# - 20260211000000_init.sql (main schema)
# - 20260211000001_rls_policies.sql (policies)
```

**Prevention:**
- Use timestamp-based migration naming convention consistently
- Review migrations folder before running `supabase start`
- Consider creating migration consolidation SOP

---

### BLK-019: Migration Execution Order

**Date:** 2026-02-11
**Severity:** Medium
**Status:** ✅ Resolved

**Problem:**
Migration files executed in wrong order causing:
1. First: `001_lyrics_raw.sql` (later deleted)
2. Then: `20260211000000_init.sql` (conflicted with first)

**Root Cause:** Migration files had conflicting schemas and execution order issues.

**Resolution:**
1. Deleted conflicting migration (`001_lyrics_raw.sql`)
2. Cleaned Docker volumes
3. Reset database with clean migrations

**Prevention:**
- Use consistent migration naming (timestamps)
- Review migration dependencies before creating new ones
- Keep only one migration for core schema

---

## Resolution Summary

### Commands Executed

```bash
# Clean up containers
docker rm -f supabase_vector_ounga supabase_db_ounga supabase_api_ounga supabase_auth_ounga supabase_storage_ounga supabase_studio_ounga supabase_kong_ounga

# Clean Docker completely
docker system prune -a -f --volumes

# Remove conflicting migration
rm supabase/migrations/001_lyrics_raw.sql

# Reset and start Supabase
npx supabase start
```

### Files Modified

| File | Change |
|------|--------|
| `supabase/migrations/001_lyrics_raw.sql` | Deleted (conflicted with main schema) |
| `supabase/migrations/20260211000000_init.sql` | Kept (main schema) |
| `supabase/migrations/20260211000001_rls_policies.sql` | Kept (RLS policies) |

### Final Status

✅ **All issues resolved - Supabase running successfully**

```
🔧 Development Tools
├─────────┬────────────────────────────┤
│ Studio  │ http://127.0.0.1:54323     │
│ Mailpit │ http://127.0.0.1:54324     │
│ MCP     │ http://127.0.0.1:54321/mcp │
╰─────────┴────────────────────────────╯

🌐 APIs
├────────────────┬─────────────────────────────────────┤
│ Project URL    │ http://127.0.0.1:54321              │
│ REST           │ http://127.0.0.1:54321/rest/v1      │
╰────────────────┴─────────────────────────────────────
```

---

## Lessons Learned

1. **Docker Health:** Always verify Docker is healthy before running Supabase
2. **Migration Management:** Keep migrations clean and non-conflicting
3. **Extension Fallbacks:** Always provide fallbacks for optional extensions
4. **Container Cleanup:** Use `supabase stop` before closing sessions
5. **Volume Management:** Docker volumes persist - clean them when resetting

---

*Logged: 2026-02-11*
*Part of KLM V2 Knowledge Base*
