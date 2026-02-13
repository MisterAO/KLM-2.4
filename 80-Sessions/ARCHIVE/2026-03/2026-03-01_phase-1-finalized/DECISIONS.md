# Decisions: Phase 1 - Raw Lyrics Ingestion

**Date:** 2026-02-11  
**Session:** Phase 1 Planning  
**Context:** Finalizing plan for raw lyrics ingestion system

---

## Decision 1: Input Folder Location

**Decision:** Use `assets/raw_lyrics` as the input folder for raw lyrics.

**Rationale:**
- Simple, clear location for user uploads
- Self-contained within the project
- Easy to watch with n8n folder trigger

**Outcome:**
- Directory created: `assets/raw_lyrics/`
- All user uploads go here first

---

## Decision 2: Archive Folder Location

**Decision:** Use `assets/archive` for processed files.

**Rationale:**
- Clear separation between unprocessed and processed
- Prevents re-processing of same files
- Easy to audit processed files

**Outcome:**
- Directory created: `assets/archive/`
- Files move here after successful processing

---

## Decision 3: Duplicate Handling

**Decision:** Skip duplicate files (exact match) with logging and notification.

**Rationale:**
- Prevents data pollution
- Maintains database integrity
- User gets notified of skipped files

**Implementation:**
- Hash file content before processing
- If hash exists in database, skip
- Log to file: `logs/duplicates.log`
- Notify via Slack: "Duplicate skipped: filename"

---

## Decision 4: Cover Song Handling

**Decision:** Process cover songs (same song, different artist) normally and link to original.

**Rationale:**
- Preserves cultural context (covers are significant in Khmer music)
- Allows users to find both versions
- Enables analysis of interpretation differences

**Implementation:**
- Fuzzy match on title + lyrics content
- If match found with different artist, process as cover
- Store `cover_of_id` linking to original
- Notify: "Cover detected: Artist A's version of Artist B's song"

---

## Decision 5: Force Import Option

**Decision:** Add "Force Import" option in admin dashboard for edge cases.

**Rationale:**
- Sometimes user wants to import despite warnings
- Covers might be misidentified
- Database issues might cause false positives

**Implementation:**
- Admin dashboard checkbox: "Force Import"
- Sets `forced: true` flag on record
- Bypass duplicate detection
- Logs reason for force import

---

## Summary Table

| Decision | Value | Impact |
|----------|-------|--------|
| Input Folder | `assets/raw_lyrics` | User upload location |
| Archive Folder | `assets/archive` | Processed files location |
| Duplicates | Skip + Notify | Data integrity |
| Covers | Process + Link | Cultural preservation |
| Force Import | Admin option | Flexibility |

---

*Decisions documented per session logging requirements.*
