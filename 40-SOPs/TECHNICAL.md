# Technical SOPs

> **Version:** 2.4.0  
> **Status:** PRODUCTION  
> **Last Updated:** 2026-02-12

---

## Code Style

### Python

| Tool | Configuration |
|------|---------------|
| **Formatter** | Black (line length 88) |
| **Import Sorter** | isort (black profile) |
| **Linter** | ruff |
| **Type Checker** | mypy (strict) |

### Naming Conventions

| Type | Convention | Example |
|------|------------|---------|
| Files | `snake_case.py` | `openrag_service.py` |
| Classes | `PascalCase` | `OpenRAGService` |
| Functions | `snake_case()` | `search()` |
| Variables | `snake_case` | `match_count` |
| Constants | `UPPER_CASE` | `MAX_RESULTS` |
| Private | `_leading_underscore` | `_private_method()` |

### Error Handling

```python
# ✅ DO: Specific exceptions with context
try:
    result = await db.query(query)
except UserNotFoundError:
    logger.warning(f"User {user_id} not found")
    raise HTTPException(status_code=404, detail="User not found")
except DatabaseError as e:
    logger.error(f"Database error: {e}")
    raise HTTPException(status_code=500, detail="Internal error")

# ❌ DON'T: Bare except
try:
    do_something()
except:
    pass
```

---

## Security

### Secrets Management

- **Never** commit `.env` files
- **Never** commit API keys or passwords
- Use `.env.example` for template
- Use GitHub Secrets for CI/CD

### API Security

- Validate all inputs
- Use authentication on sensitive endpoints
- Rate limit public endpoints
- Log security events

### Database Security

- Use Row Level Security (RLS)
- Never use service_role in frontend
- Encrypt sensitive data
- Regular backup verification

---

## Database

### Schema Management

1. **Create migration**: `supabase migration new name`
2. **Test locally**: `supabase db reset`
3. **Document changes**: Update schema docs
4. **Apply to production**: `supabase db push`

### pgvector Setup

```sql
-- Enable extension
CREATE EXTENSION IF NOT EXISTS vector;

-- Create table with vector
CREATE TABLE lyrics (
    id TEXT PRIMARY KEY,
    content TEXT NOT NULL,
    embedding vector(3072)
);

-- Create index
CREATE INDEX ON lyrics USING ivfflat (embedding vector_cosine_ops) WITH (lists = 100);
```

---

## Testing

### Test Structure

```
src/tests/
├── unit/           # Unit tests
├── integration/    # Integration tests
└── conftest.py     # Shared fixtures
```

### Running Tests

```bash
# All tests
pytest src/tests/

# Verbose
pytest src/tests/ -v

# Specific test
pytest src/tests/unit/test_openrag.py::test_search

# Coverage
pytest --cov=src/
```

### Coverage Requirements

- Minimum: 70%
- Critical paths: 90%

---

## API Development

### Endpoint Structure

```
/api/v1/{resource}/{id}/{sub-resource}
```

### Response Format

```json
{
  "status": "success",
  "data": {...},
  "meta": {
    "page": 1,
    "per_page": 20,
    "total": 100
  }
}
```

### Error Response

```json
{
  "status": "error",
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input",
    "details": [...]
  }
}
```

---

## Performance

### Caching

- Use Redis for frequently accessed data
- Cache embeddings for 24 hours
- Invalidate cache on updates

### Query Optimization

- Use indexes for frequently queried columns
- Batch database operations
- Limit result sets with pagination

### Vector Search

```sql
-- Use IVFFlat index for >10K documents
CREATE INDEX ON lyrics USING ivfflat (embedding vector_cosine_ops) WITH (lists = 100);

-- For <10K documents, consider brute force
```

---

## Monitoring

### Logs

| Level | Use Case |
|-------|----------|
| DEBUG | Detailed debugging info |
| INFO | General information |
| WARNING | Unexpected but handled |
| ERROR | Failures that need attention |
| CRITICAL | System failures |

### Metrics

- Request latency (p50, p95, p99)
- Error rate by endpoint
- Database query time
- Vector search latency

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Import errors | Activate venv, `pip install -e ".[dev]"` |
| Supabase won't start | `supabase stop` then `supabase start` |
| API returns 500 | Check logs in `logs/` |
| Tests failing | Run with `-v` for details |
| Type errors | Run `mypy src/` |

---

## Technical References

| Topic | Reference |
|-------|----------|
| Python style | `docs/CODE_STYLE.md` |
| API reference | `docs/API_REFERENCE.md` |
| Setup | `docs/SETUP.md` |
| Architecture | `docs/ARCHITECTURE.md` |
| Diagrams | `20-Architecture/diagrams/` |
