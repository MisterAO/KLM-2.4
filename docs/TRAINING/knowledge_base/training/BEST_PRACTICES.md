# Best Practices: KLM V2 Development

> **Guidelines for building and maintaining KLM V2  
> **Source:** Lessons learned from sessions, deviations, and experience  
> **Last Updated:** 2026-02-11

---

## 🎯 Purpose

This document captures best practices discovered during V2 development to ensure V3 is built faster and cleaner.

---

## 📝 Documentation Best Practices

### Rule 1: Document at the Time, Not After

**Why:** Retroactive documentation misses details and context.

**Practice:**
```bash
# When making a decision
1. Document it immediately in DECISIONS.md
2. Note it in session log
3. Update relevant guides while fresh
```

**Lesson Learned:** (from DEV-002)
> "Start with comprehensive documentation from day 1 rather than retrofitting later."

---

### Rule 2: Every Session Gets Logged

**Why:** Session logs preserve context for V3 planning.

**Practice:**
- Create session folder at session start
- Use 5-file template (SUMMARY, FULL_LOG, DECISIONS, COMMITS, METRICS)
- Complete all files before ending session
- Update INDEX.md with session link

---

### Rule 3: Deviations Are Lessons

**Why:** Every deviation reveals a gap in SOPs or process.

**Practice:**
- Document deviation when conscious choice differs from SOP
- Include justification, impact, and lesson learned
- Review deviations monthly for SOP improvements

---

## 🐍 Code Best Practices

### Rule 4: Type Hints Everywhere

**Why:** Catches bugs early, improves IDE support.

**Practice:**
```python
# ✅ Good
def process_song(song_id: str) -> dict[str, Any]:
    ...

# ❌ Bad
def process_song(song_id):
    ...
```

---

### Rule 5: Meaningful Commit Messages

**Why:** Git history should tell a story.

**Practice:**
```
type: brief description

- Detail 1
- Detail 2

Closes: #123
```

**Types:** feat, fix, docs, style, refactor, test, chore

---

### Rule 6: Never Commit Secrets

**Why:** Exposed keys = security breach.

**Practice:**
- `.env` must be in `.gitignore`
- Use `[REDACTED]` in commit messages
- Rotate keys if accidentally exposed

---

## 🗄️ Database Best Practices

### Rule 7: Migrations Are Version Controlled

**Why:** Reproducible schema across environments.

**Practice:**
```bash
# Create migration
supabase migration new descriptive_name

# Check migration status
supabase migration list

# Test migration
supabase db reset
```

---

### Rule 8: Use Appropriate Keys

**Why:** Security through proper key usage.

**Practice:**
- **anon key:** Client-side, safe to expose
- **service_role key:** Server-side, NEVER expose
- **jwt_secret:** Server-side only

---

## 🐳 Docker Best Practices

### Rule 9: Don't Waste Resources

**Why:** Docker containers can consume excessive memory.

**Practice:**
```bash
# Clean up regularly
docker system prune -a

# Check usage
docker system df
```

---

### Rule 10: Wait for Services

**Why:** Containers take time to start.

**Practice:**
```bash
# Wait before connecting
npx supabase start
sleep 10  # Wait for containers
supabase status
```

---

## 📊 Session Best Practices

### Rule 11: Plan Before Coding

**Why:** Reduces rework and context switching.

**Practice:**
1. Define success criteria before starting
2. Break into tasks with estimates
3. Log tasks in SPRINT_TRACKER.md
4. Update progress as you go

---

### Rule 12: Complete All Session Files

**Why:** Incomplete logs reduce V3 value.

**Practice:**
| File | When | Content |
|------|------|---------|
| SUMMARY.md | Start + End | Executive overview |
| FULL_LOG.md | Continuously | Running log of actions |
| DECISIONS.md | Decision made | Architecture choices |
| COMMITS.md | After git | Commit history |
| METRICS.md | End | KPIs: time, tasks, compliance |

---

## 🔄 Workflow Best Practices

### Rule 13: Feature Branches for Everything

**Why:** Clean history, easy rollback.

**Practice:**
```bash
# Create branch
git checkout -b feature/descriptive-name

# Make changes
git add .
git commit -m "feat: description"

# Push and create PR
git push -u origin feature/descriptive-name
```

**Exception:** Initial repository setup (no prior commits)

---

### Rule 14: Small, Frequent Commits

**Why:** Easier to debug, better history.

**Practice:**
- Commit every logical unit
- 10 small commits > 1 giant commit
- Each commit should compile/pass tests

---

### Rule 15: Test Before Committing

**Why:** Prevents breaking builds.

**Practice:**
```bash
# Run checks
black backend/src
ruff check backend/src
mypy backend/src

# Run tests
pytest backend/tests
```

---

## 📚 Knowledge Best Practices

### Rule 16: Link Everything

**Why:** Users should navigate easily.

**Practice:**
- Relative links in markdown: `[Text](./folder/file.md)`
- Update indices when adding files
- Cross-reference related documents

---

### Rule 17: Keep Documentation Fresh

**Why:** Stale docs are worse than no docs.

**Practice:**
- Update `Last Updated` when changing
- Review weekly during standups
- Remove or mark outdated content

---

## 🤖 Agent Best Practices

### Rule 18: Know Your Agent Role

**Why:** Clear responsibilities prevent duplication.

**Practice:**
- **OpenCode (AGT-002):** Code, infra, database
- **Molt (AGT-001):** Content, user support
- **Historian (AGT-005):** Documentation, knowledge base
- **Guardian (AGT-003):** Security (future)

---

### Rule 19: Handoff Clearly

**Why:** Smooth transitions between agents.

**Practice:**
- Document what was done
- List what remains
- Note blocking issues
- Provide test instructions

---

## 🚨 Anti-Patterns to Avoid

### Anti-Pattern 1: Skip Documentation

**Why:** Knowledge is lost, V3 suffers.

**Fix:** Document as you go, not after.

---

### Anti-Pattern 2: Big Bang Commits

**Why:** Hard to debug, impossible to selectively revert.

**Fix:** Small, frequent commits.

---

### Anti-Pattern 3: Skip Tests

**Why:** Bugs reach production.

**Fix:** Run tests before every commit.

---

### Anti-Pattern 4: Work Without a Plan

**Why:** Scope creep, lost time.

**Fix:** Define tasks and estimates first.

---

### Anti-Pattern 5: Ignore Deviations

**Why:** Process doesn't improve.

**Fix:** Document every deviation with lessons learned.

---

## 📈 V3 Preparation Checklist

When building V3, ensure:

- [ ] All session logs preserved
- [ ] DECISION_LOG reviewed
- [ ] DEVIATIONS.md analyzed for SOP gaps
- [ ] Playbook templates copied
- [ ] Best practices (this doc) followed
- [ ] Knowledge base used as reference

---

## 🔗 Related Documents

| Document | Purpose |
|----------|---------|
| [SESSION_TEMPLATE.md](../../../../80-Sessions/TEMPLATES/SESSION_TEMPLATE.md) | Session logging |
| [DEVIATIONS.md](../../../../DEVIATIONS.md) | Deviation log |
| [PLAYBOOK/02-DECISION_LOG.md](../../../../60-Resources/PLAYBOOK/02-DECISION_LOG.md) | Architecture decisions |
| [PLAYBOOK/07-TIPS_TRICKS.md](../../../../60-Resources/PLAYBOOK/07-TIPS_TRICKS.md) | Non-obvious tips |

---

*Last Updated: 2026-02-11*  
*Part of KLM V2 Knowledge Base*
