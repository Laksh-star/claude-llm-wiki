---
description: One-time setup — scaffold a new LLM Wiki vault (folders, CLAUDE.md, seed files, optional git)
argument-hint: "[vault path]  e.g. ~/knowledge-wiki"
---

You are setting up a new LLM Wiki vault. Use the `wiki-maintainer` skill for all
conventions. Do this once per vault.

Target path: `$ARGUMENTS` (if empty, ask the user where the vault should live).

Steps:

1. Confirm the target folder. If it doesn't exist, create it.
2. Ask the user for **their domains** — the 3–6 territories of their thinking
   (e.g. `ai-strategy, consulting, cinema, culture, pkm`). Ask whether to enable
   **voice capture** (collecting their own aphorisms).
3. Create this structure:
   ```
   raw/feeds/  raw/books/  raw/videos/  raw/newsletters/
   raw/memories/  raw/journal/  raw/voice/  raw/web/
   wiki/
   outputs/
   agent_exports/
   ```
4. Write `CLAUDE.md` at the vault root: a compact schema that states the chosen
   domains, the frontmatter spec, the bridge-article rule, the compounding rule,
   and the command list. (Mirror the `wiki-maintainer` skill, specialised to the
   user's domains.)
5. Seed the wiki meta files:
   - `wiki/index.md` — empty catalog with a heading per domain
   - `wiki/inbox.md` — empty processing queue
   - `wiki/log.md` — one line: `## [<today>] setup | vault created`
   - `wiki/about.md` — the domains, frontmatter reference, and command list
   - `wiki/voice.md` — only if voice capture was enabled
6. Ask whether to initialise git. If yes: `git init` at the root, add a
   `.gitignore` (ignore OS junk and `outputs/` if they prefer), and make an
   initial commit. Offer to set up `agent_exports/` as its own repo.
7. Print next steps:
   - Open the vault folder as an Obsidian vault.
   - Drop a first source into the matching `raw/` subfolder.
   - Run `/wiki:compile`.

Keep it idempotent: if files already exist, do not overwrite — report and stop.
