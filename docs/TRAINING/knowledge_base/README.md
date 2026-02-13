# KLM V2 Knowledge Base

> **Purpose:** Comprehensive reference for developers, operators, and future maintainers  
> **Status:** ACTIVE  
> **Last Updated:** 2026-02-11  
> **Maintainer:** Documentation Agent (AGT-005) + OpenCode

---

## 📚 Knowledge Base Sections

### 🏗️ Architecture

| Document | Description | Last Updated |
|----------|-------------|--------------|
| [SYSTEM_ARCHITECTURE.md](./architecture/SYSTEM_ARCHITECTURE.md) | High-level system design | 2026-02-11 |
| [DATA_MODEL.md](./architecture/DATA_MODEL.md) | Database schema reference | 2026-02-11 |
| [API_REFERENCE.md](./architecture/API_REFERENCE.md) | API endpoints documentation | 2026-02-11 |

### 🚀 Getting Started

| Document | Description | Last Updated |
|----------|-------------|--------------|
| [QUICK_START.md](./getting_started/QUICK_START.md) | 5-minute setup guide | 2026-02-11 |
| [ENVIRONMENT_SETUP.md](./getting_started/ENVIRONMENT_SETUP.md) | Full environment configuration | 2026-02-11 |
| [DOCKER_GUIDE.md](./getting_started/DOCKER_GUIDE.md) | Docker Desktop setup | 2026-02-11 |

### 🔧 Operations

| Document | Description | Last Updated |
|----------|-------------|--------------|
| [RUNNING_SUPABASE.md](./operations/RUNNING_SUPABASE.md) | How to run Supabase locally | 2026-02-11 |
| [DATABASE_MIGRATIONS.md](./operations/DATABASE_MIGRATIONS.md) | Managing schema changes | 2026-02-11 |
| [DEPLOYMENT.md](./operations/DEPLOYMENT.md) | Production deployment guide | TBD |

### 📖 Tutorials

| Document | Description | Last Updated |
|----------|-------------|--------------|
| [LYRICS_INGESTION_TUTORIAL.md](./tutorials/LYRICS_INGESTION_TUTORIAL.md) | Step-by-step lyrics ingestion | 2026-02-11 |
| [API_USAGE.md](./tutorials/API_USAGE.md) | Using the lyrics API | 2026-02-11 |

### 📖 Reference

| Document | Description | Last Updated |
|----------|-------------|--------------|
| [FAQ.md](./FAQ.md) | Frequently asked questions | 2026-02-11 |
| [TROUBLESHOOTING.md](./operations/TROUBLESHOOTING.md) | Common problems and solutions | 2026-02-11 |
| [BEST_PRACTICES.md](./training/BEST_PRACTICES.md) | Development guidelines | 2026-02-11 |

### 🎓 Training

| Document | Description | Level |
|----------|-------------|-------|
| [DOCKER_CONCEPTS.md](./training/DOCKER_CONCEPTS.md) | Docker fundamentals | Beginner |
| [POSTGRES_BASICS.md](./training/POSTGRES_BASICS.md) | PostgreSQL for beginners | Beginner |
| [API_DESIGN.md](./training/API_DESIGN.md) | REST API best practices | Intermediate |

---

## 🎯 Quick Links

```
NEW DEVELOPER → START HERE → 70-Training/getting_started/QUICK_START.md
RUN SUPABASE  → OPERATIONS → 70-Training/operations/RUNNING_SUPABASE.md
TROUBLESHOOT → OPERATIONS → 70-Training/operations/TROUBLESHOOTING.md
LEARN DOCKER → TRAINING   → 70-Training/training/DOCKER_CONCEPTS.md
```

---

## 📝 How to Contribute

### Adding New Documentation

1. Create file in appropriate folder
2. Add entry to this index
3. Update `LAST_UPDATED` date
4. Commit with `docs: add [title]`

### Documentation Standards

| Rule | Description |
|------|-------------|
| **Language** | English (primary), Khmer (optional) |
| **Format** | Markdown (.md) |
| **Headers** | H1 for title, H2 for sections |
| **Code** | Language-tagged code blocks |
| **Images** | Store in `assets/images/` |

---

## 🔄 Document Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.1.0 | 2026-02-11 | Historian (AGT-005) | Added FAQ, Troubleshooting, Best Practices |
| 1.0.0 | 2026-02-11 | OpenCode | Initial knowledge base structure |

---

## 🤖 Automated Documentation

This knowledge base is maintained by:
- **Documentation Agent (AGT-005)**: Primary maintainer
- **OpenCode (AGT-002)**: Technical accuracy review
- **Molt (AGT-001)**: Content review

### Triggers for Updates

| Trigger | Action |
|---------|--------|
| New feature deployed | Add architecture docs |
| New problem solved | Add to troubleshooting |
| New command discovered | Add to guides |
| Process changed | Update relevant tutorial |

---

*Last Updated: 2026-02-11*  
*Next Review: 2026-02-18*
