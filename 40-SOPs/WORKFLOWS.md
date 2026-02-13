# Workflows

> **Version:** 2.4.0  
> **Status:** PRODUCTION  
> **Last Updated:** 2026-02-12

---

## Git Workflow

### Feature Branching

```bash
# Create feature branch
git checkout -b feature/description

# Make changes
git add .
git commit -m "feat(scope): description | docs updated"

# Push
git push -u origin feature/description
```

### Branch Types

| Type | Pattern | Example |
|------|---------|---------|
| Feature | `feature/` | `feature/user-auth` |
| Bugfix | `bugfix/` | `bugfix/login-error` |
| Hotfix | `hotfix/` | `hotfix/security-patch` |
| Release | `release/` | `release/v2.4.0` |

### Commit Message Format

```
<type>(<scope>): <subject> | docs updated

Types:
- feat: New feature
- fix: Bug fix
- docs: Documentation
- style: Formatting
- refactor: Restructuring
- test: Testing
- chore: Maintenance
```

---

## Ingestion Workflow

### Lyrics Processing

```
Raw Lyrics (assets/raw_lyrics/)
    │
    ▼
┌──────────────────┐
│  File Detection  │  ← Watch for new .json/.txt files
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│   Parse Format   │  ← Extract title, artist, content
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  Gemini Process  │  ← Romanization, translation, vocabulary
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│   OpenRAG Index  │  ← Generate embeddings, store in pgvector
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│   Archive File   │  ← Move to assets/archive/
└──────────────────┘
```

---

## Agent Workflow

### Task Execution

```
Incoming Request
        │
        ├─ Is it in my domain?
        │   └─ YES → Handle it
        │   └─ NO → Handoff to correct agent
        │
        ├─ Requirements clear?
        │   └─ YES → Execute
        │   └─ NO → Ask for clarification
        │
        ├─ Requires escalation?
        │   └─ YES → Escalate
        │   └─ NO → Complete task
        │
        └─ Complete
            │
            ├─ Log session
            ├─ Update task board
            └─ Handoff if needed
```

### Session Logging Workflow

```bash
# 1. Create session folder
mkdir -p 80-Sessions/ACTIVE/YYYY-MM-DD_session-name/

# 2. Log decisions as made
echo "- Decision: X because Y" >> 80-Sessions/ACTIVE/YYYY-MM-DD_session-name/DECISIONS.md

# 3. At end of session
python scripts/session_logger.py --session 80-Sessions/ACTIVE/YYYY-MM-DD_session-name/
```

---

## Code Review Workflow

### Pre-submission Checklist

- [ ] Code follows style guide
- [ ] Tests written and passing
- [ ] Documentation updated
- [ ] Session logged
- [ ] Branch up to date

### Review Process

1. **Self-review**: Check against checklist
2. **PR creation**: Create pull request
3. **Automated checks**: CI/CD validation
4. **Human review**: Guardian agent or human
5. **Merge**: After approval

---

## Deployment Workflow

### Development Deployment

```bash
# Local testing
uvicorn src.main:app --reload

# Test in Supabase
supabase db reset

# Verify all tests pass
pytest src/tests/
```

### Production Deployment (Future)

```bash
# Create release branch
git checkout -b release/vX.X.X

# Update version
bump2version patch  # or minor/major

# Tag release
git tag vX.X.X

# Push
git push origin release/vX.X.X --tags
```

---

## Migration Workflow

### Database Migrations

```bash
# Create new migration
supabase migration new migration_name

# Apply locally
supabase db reset

# Test migration
pytest src/tests/test_migrations.py

# Deploy to production
supabase db push
```

---

## SOP Compliance Workflow

### Deviations

If SOP cannot be followed:

1. **Document immediately**: `90-Project-Board/DEVIATIONS.md`
2. **Explain reason**: Why deviation is necessary
3. **Mitigate risk**: Steps taken to reduce impact
4. **Schedule fix**: When SOP will be followed

---

## Workflow Index

| Workflow | Description | SOP Reference |
|----------|-------------|----------------|
| Git | Branching and commits | `WORKFLOW_AGENTIC_GIT_DOC_SYNC.md` |
| Ingestion | Lyrics processing | `docs/ARCHITECTURE.md` |
| Agent | Task execution | `40-SOPs/AGENTS.md` |
| Code Review | PR process | This file |
| Deployment | Release process | `docs/DEPLOYMENT.md` |
| Migration | Database changes | `supabase/migrations/` |
