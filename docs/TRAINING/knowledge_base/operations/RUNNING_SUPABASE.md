# Running Supabase Locally

> **Purpose:** Start and manage Supabase local development environment  
> **Prerequisites:** Docker Desktop installed and running  
> **Last Updated:** 2026-02-11

---

## Quick Start

```bash
# 1. Start Supabase
npx supabase start

# 2. Wait for output (30-60 seconds)
# You'll see URLs and keys displayed

# 3. Access Supabase Studio
# Open: http://localhost:54323
```

---

## Supabase Local Services

When running, Supabase includes:

| Service | Port | Purpose | URL |
|---------|------|---------|-----|
| **PostgreSQL** | 5432 | Database | localhost:5432 |
| **PostgREST** | 54321 | Auto API | localhost:54321 |
| **GoTrue** | 54324 | Auth service | localhost:54324 |
| **Kong** | 54323 | API Gateway | localhost:54323 |
| **Studio** | 54323 | Web UI | localhost:54323 |

---

## Command Reference

### Start Supabase

```bash
npx supabase start
```

**Expected Output:**
```
Started local Supabase...
         API URL: http://localhost:54321
        DB URL: postgresql://postgres:postgres@localhost:5432/postgres
      Studio URL: http://localhost:54323
    Inbucket URL: http://localhost:54324
      JWT secret: [long-string]
        anon key: [long-string]
service_role key: [long-string]
```

### Stop Supabase

```bash
npx supabase stop
```

### Reset Database

```bash
# Wipes database and re-runs all migrations
supabase db reset
```

**Use this when:**
- Migration files changed
- Want clean slate
- Testing from scratch

### Check Status

```bash
supabase status
```

---

## Accessing Services

### Supabase Studio (Web UI)

1. Open: http://localhost:54323
2. Login: Use any email/password (local auth)
3. Features:
   - Table editor
   - SQL editor
   - User management
   - Schema browser

### Database (psql)

```bash
# Connect to database
psql "postgresql://postgres:postgres@localhost:5432/postgres"

# Or use Supabase CLI
supabase db connect
```

### API Endpoints

```bash
# Test API is working
curl http://localhost:54321/rest/v1/

# Should return: {"message":"Hello"}
```

---

## Environment Variables

Create `.env` file:

```bash
# Supabase (from `npx supabase start` output)
SUPABASE_URL=http://localhost:54321
SUPABASE_ANON_KEY=[anon-key-from-output]
SUPABASE_SERVICE_ROLE_KEY=[service-role-key]

# Database
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/postgres
```

---

## Troubleshooting

### Problem: "Docker daemon not running"

**Solution:** Start Docker Desktop application

### Problem: Port already in use

```bash
# Check what's using the port
netstat -ano | findstr :5432

# Stop conflicting service or change port
```

### Problem: "Cannot connect to database"

```bash
# Check if Supabase is running
supabase status

# Restart Supabase
npx supabase stop
npx supabase start
```

### Problem: Migration failed

```bash
# Reset database
supabase db reset

# If persists, check migration files in supabase/migrations/
```

---

## Common Workflows

### Workflow 1: Fresh Start

```bash
# 1. Start Supabase
npx supabase start

# 2. Reset to apply migrations
supabase db reset

# 3. Start development server
uvicorn src.main:app --reload
```

### Workflow 2: Quick Restart

```bash
# Stop and start
npx supabase stop
npx supabase start
```

### Workflow 3: Database Only Reset

```bash
# Keep Supabase running, reset database
supabase db reset
```

---

## Next Steps

| Task | Document |
|------|----------|
| Configure API keys | [ENVIRONMENT_SETUP.md](./ENVIRONMENT_SETUP.md) |
| Run migrations | [DATABASE_MIGRATIONS.md](./DATABASE_MIGRATIONS.md) |
| Test API | [API_USAGE.md](../tutorials/API_USAGE.md) |

---

## See Also

- [Docker Guide](./DOCKER_GUIDE.md)
- [Supabase CLI Docs](https://supabase.com/docs/reference/cli)

---

*Part of KLM V2 Knowledge Base*
