---
description: Read-only scan of raw/ — what's queued, what it likely touches, what to skip
argument-hint: ""
---

Run a read-only **triage** (no writes anywhere).

1. List files in `raw/` not yet marked done in `wiki/inbox.md`.
2. For each, note its likely `source_type`, the domains it probably touches, and
   whether it looks high-signal or skippable (low-signal sources should be left
   un-ingested).
3. Suggest an ingest order and flag any obvious bridge candidates.
4. Do not create or modify any files — this is planning only.
