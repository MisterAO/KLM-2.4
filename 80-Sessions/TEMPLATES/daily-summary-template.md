---
title: "Session Summary: {{DATE}} - {{SESSION_TITLE}}"
date: "{{DATE}}"
duration: "{{DURATION}}"
agent: "{{AGENT}}"
context: "{{CONTEXT}}"
status: "{{STATUS}}"
sop_compliance: "{{COMPLIANCE_PERCENT}}%"
---

# Session Summary: {{DATE}} - {{SESSION_TITLE}}

**Date:** {{DATE}}  
**Duration:** {{DURATION}}  
**Agent:** {{AGENT}}  
**Context:** {{CONTEXT}}  
**Status:** {{STATUS}}  
**SOP Compliance:** {{COMPLIANCE_PERCENT}}%

---

## 🎯 Objectives

{{#each objectives}}
- [{{status}}] {{description}}
{{/each}}

---

## 💡 Key Decisions

{{#each decisions}}
### {{number}}. {{title}}
**Decision:** {{decision}}

**Rationale:** {{rationale}}

**Impact:** {{impact}}

{{#if alternatives}}
**Alternatives Considered:**
{{#each alternatives}}
- {{this}}
{{/each}}
{{/if}}

---
{{/each}}

## ⚡ Actions Executed

| # | Action | Commit | SOP Followed | Notes |
|---|--------|--------|--------------|-------|
{{#each actions}}
| {{number}} | {{description}} | {{commit}} | {{sop_status}} | {{notes}} |
{{/each}}

---

## 📊 Framework Adherence

| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| **SOP Compliance** | 100% | {{sop_compliance}}% | {{sop_status}} |
| **Feature Branch Usage** | 100% | {{branch_usage}}% | {{branch_status}} |
| **Documentation** | 100% | {{doc_coverage}}% | {{doc_status}} |
| **Pre-commit Success** | 100% | {{precommit_success}}% | {{precommit_status}} |
| **Commit Quality** | 100% | {{commit_quality}}% | {{commit_status}} |

### SOP Compliance Details

{{#if deviations}}
**Deviations Logged:**
{{#each deviations}}
- [{{id}}]({{link}}): {{description}}
{{/each}}
{{else}}
✅ No deviations from SOPs
{{/if}}

---

## 🚧 Blockers Encountered

{{#if blockers}}
{{#each blockers}}
### Blocker {{number}}: {{title}}
**Issue:** {{description}}

**Resolution:** {{resolution}}

**Time to Resolve:** {{duration}}

**Lesson Learned:** {{lesson}}

---
{{/each}}
{{else}}
✅ No blockers encountered
{{/if}}

---

## 📝 Next Actions

{{#each next_actions}}
{{number}}. **{{title}}** - Priority: {{priority}}
   - {{description}}
   - Assigned to: {{assignee}}
   - ETA: {{eta}}
   {{/each}}

---

## 🎓 Process Improvements

{{#if improvements}}
**Identified for v3:**
{{#each improvements}}
- {{category}}: {{description}}
  - Impact: {{impact}}
  - Effort: {{effort}}
{{/each}}
{{else}}
No process improvements identified this session.
{{/if}}

---

## 📚 Resources Created/Modified

{{#each resources}}
- **{{type}}:** {{name}} - {{description}}
  {{#if link}}- [Link]({{link}}){{/if}}
  {{/each}}

---

## 🔗 Related Sessions

{{#if related_sessions}}
{{#each related_sessions}}
- [{{date}} - {{title}}](./{{path}})
{{/each}}
{{else}}
N/A - First session
{{/if}}

---

## 📊 Session Metrics

```
Duration:        {{duration}}
Commits:         {{commit_count}}
Files Changed:   {{files_changed}}
Lines Added:     {{lines_added}}
Lines Removed:   {{lines_removed}}
Deviations:      {{deviation_count}}
Blockers:        {{blocker_count}}
Decisions:       {{decision_count}}
```

---

## 🏷️ Tags

{{#each tags}}
- {{this}}
{{/each}}

---

*Generated: {{timestamp}} | Agent: {{agent}} | Template: daily-summary v1.0*
