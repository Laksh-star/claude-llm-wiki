---
description: Generate an audience-facing artifact from wiki content (article, newsletter, thread, deck)
argument-hint: "<format> <topic>   formats: medium | newsletter | thread | deck"
---

Run the **output** operation from the `wiki-maintainer` skill.

Request: `$ARGUMENTS` (format then topic).

1. Read the relevant wiki articles for the topic.
2. Produce the artifact into `outputs/` — never modify the wiki:
   - `medium`    → `outputs/medium--<slug>.md` (hook, build, framework, close)
   - `newsletter`→ `outputs/newsletter--<YYYY-WW>.md`
   - `thread`    → `outputs/thread--<slug>.md` (each post on its own line, max 280 chars)
   - `deck`      → `outputs/deck--<slug>.md` (Marp: `marp: true` frontmatter)
   - or any vault-specific format declared in `wiki/about.md`.
3. Draw only from wiki content; carry citations through.
4. Append a line to `wiki/log.md` noting the output produced.
