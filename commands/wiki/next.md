---
description: Direction check — identify gaps and propose what to source or write next
argument-hint: ""
---

Run the **next** operation from the `wiki-maintainer` skill.

1. Read `wiki/log.md` and scan the wiki's domain distribution (articles per
   domain).
2. Identify: thin or empty domains, missing bridge opportunities, concepts
   mentioned but lacking their own page, and questions worth investigating.
3. Distinguish **content gaps** (write from existing sources) from **sourcing
   gaps** (no raw material exists yet). A gap that has persisted across three
   `next` passes is structural — name it as a sourcing problem and tell the user
   exactly what to add to `raw/`.
4. Output a short, prioritised list of next actions. Append a summary line to
   `wiki/recommendations.md` (create it if absent).
