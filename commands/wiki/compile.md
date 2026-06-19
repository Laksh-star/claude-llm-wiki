---
description: Ingest new raw sources into the wiki (create/update articles, compound, log)
argument-hint: "[optional: a raw/ path to ingest; default = all unprocessed]"
---

Run the **ingest / compile** operation from the `wiki-maintainer` skill.

1. Read `CLAUDE.md` and `wiki/about.md` for this vault's domains and conventions.
2. Determine what to process: `$ARGUMENTS` if given, otherwise every file in
   `raw/` not yet marked done in `wiki/inbox.md`. For PDFs, extract text first
   (e.g. `pdftotext`).
3. For each source, follow the compile steps: read → create/update concept or
   entity article (full frontmatter, `## Summary`, sections, `## Related`,
   `## Sources`) → **compounding step** (revisit 5–10 related articles) →
   capture voice lines if enabled.
4. Keep all `[[links]]` bidirectional.
5. Tag bridge articles (`content_type: bridge`) and name the connection.
6. Update `wiki/index.md`, mark sources done in `wiki/inbox.md`, append to
   `wiki/log.md`.
7. End with a short summary: sources processed, new articles, articles updated,
   bridges found, voice lines captured.

Do not modify anything under `raw/`.
