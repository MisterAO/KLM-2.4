---
title: "Task: Tighten LCI Scope Excludes (LCI-005)"
task_id: "LCI-005"
priority: "HIGH"
status: "BACKLOG"
category: "LCI/MCP"
---

# LCI-005: Tighten LCI Scope Excludes

**Task ID:** LCI-005
**Title:** Tighten LCI Scope Excludes
**Priority:** HIGH
**Status:** BACKLOG
**Category:** LCI/MCP
**Created:** 2026-02-11
**Last Updated:** 2026-02-11

---

## 🎯 Objective

Reduce indexing noise and improve retrieval quality by tightening `.lci.kdl` exclude patterns.

---

## 📋 Requirements

- [ ] Exclude `.git` and cache/build directories
- [ ] Keep source and docs paths indexed
- [ ] Re-verify with `status` + `search`

---

## ✅ Acceptance Criteria

- [ ] Search results prioritize project source/docs
- [ ] Index runtime/output is cleaner and faster
- [ ] Exclude strategy documented for future updates

---

## 🔗 Dependencies

- [LCI-002](../04-Done-Completed/LCI-002_validate_status_and_warmup.md) - warm-up baseline complete

---

## 📝 Notes

Focus on precision and maintainability; avoid over-excluding relevant folders.

---

*Last updated by: OpenCode (AGT-002) on 2026-02-11*
