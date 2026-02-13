# Session Registry

**Last Updated:** 2026-02-11 14:30 UTC  
**Hub:** [MULTI_CHAT_COHESION_HUB.md](./MULTI_CHAT_COHESION_HUB.md)

---

## Active Sessions

| Chat # | Agent | Session ID | Started | Status |
|--------|-------|-----------|---------|--------|
| #1 | OPENCODE | - | - | OFFLINE |
| #2 | MOLT | - | - | OFFLINE |
| #3 | HISTORIAN | - | - | OFFLINE |
| #4 | YOU | - | - | OFFLINE |

## Today's Sessions

### Completed
| Session ID | Agent | Duration | Tasks | Status |
|-----------|-------|----------|-------|--------|
| - | - | - | - | - |

### In Progress
| Session ID | Agent | Started | Duration | Tasks |
|------------|-------|---------|----------|-------|
| - | - | - | - | - |

## Session Structure

```
80-Sessions/
├── ACTIVE/
│   └── [session_id]/
│       ├── SUMMARY.md
│       ├── FULL_LOG.md
│       ├── DECISIONS.md
│       ├── COMMITS.md
│       └── METRICS.md
└── COMPLETED/
    └── [date]/
        └── [session_id]/
```

---

## Starting a New Session

1. Create folder: `80-Sessions/ACTIVE/SES-YYYYMMDD-XXX/`
2. Create session files from template
3. Update SHARED_STATE.json (add yourself)
4. Update CROSS_CHAT_STATUS.md
5. Begin work
