---
title: "Full Session Log: {{DATE}}"
date: "{{DATE}}"
session_id: "{{SESSION_ID}}"
agent: "{{AGENT}}"
classification: "{{CLASSIFICATION}}"
---

# Full Session Log: {{DATE}}

**Session ID:** {{SESSION_ID}}  
**Date:** {{DATE}}  
**Duration:** {{DURATION}}  
**Agent:** {{AGENT}}  
**Classification:** {{CLASSIFICATION}}

---

## 🔒 Security Notice

This log has been automatically redacted for sensitive information:
- API keys and secrets have been replaced with `[REDACTED-*]`
- Personal file paths have been replaced with `[REDACTED-PATH]`
- Email addresses have been replaced with `[REDACTED-EMAIL]`
- Passwords have been replaced with `[REDACTED-PASSWORD]`

All technical decisions, file structures, and commands are preserved.

---

## 🎬 Session Start

**Timestamp:** {{start_timestamp}}  
**Context:** {{initial_context}}  
**Objectives:** {{initial_objectives}}

---

## 💬 Conversation Log

{{#each messages}}
### {{timestamp}} - {{speaker}}

{{content}}

{{#if actions}}
**Actions Taken:**
{{#each actions}}
- {{this}}
{{/each}}
{{/if}}

{{#if decisions}}
**Decisions Made:**
{{#each decisions}}
- {{this}}
{{/each}}
{{/if}}

{{#if files}}
**Files Modified:**
{{#each files}}
- `{{path}}` ({{operation}})
{{/each}}
{{/if}}

{{#if blockers}}
**Blockers:**
{{#each blockers}}
- {{this}}
{{/each}}
{{/if}}

---
{{/each}}

## 🏁 Session End

**Timestamp:** {{end_timestamp}}  
**Duration:** {{total_duration}}  
**Status:** {{end_status}}  
**Next Session:** {{next_session_planned}}

---

## 📎 Attachments

{{#if attachments}}
{{#each attachments}}
- [{{name}}]({{path}}) - {{description}}
{{/each}}
{{else}}
No attachments
{{/if}}

---

## 🔍 Search Keywords

{{#each keywords}}
- {{this}}
{{/each}}

---

## 🔐 Redaction Log

The following redactions were applied:

| Type | Count | Example |
|------|-------|---------|
{{#each redaction_stats}}
| {{type}} | {{count}} | {{example}} |
{{/each}}

---

## 📊 Technical Details

**Environment:**
- OS: {{os}}
- Shell: {{shell}}
- Git Version: {{git_version}}
- Agent Version: {{agent_version}}

**Repository State (Start):**
- Branch: {{start_branch}}
- Commit: {{start_commit}}
- Status: {{start_status}}

**Repository State (End):**
- Branch: {{end_branch}}
- Commit: {{end_commit}}
- Status: {{end_status}}

---

*Log generated: {{generation_timestamp}} | Redaction engine: v1.0 | Retention: Permanent*
