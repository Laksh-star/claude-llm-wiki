---
description: Health-check the wiki — broken links, asymmetric backlinks, orphans, frontmatter, contradictions
argument-hint: "[optional: --fix to repair backlinks automatically]"
---

Run the **lint** operation from the `wiki-maintainer` skill.

1. Run the bundled linter:
   ```
   python3 "${CLAUDE_PLUGIN_ROOT}/skills/wiki-maintainer/scripts/lint.py" --wiki ./wiki
   ```
2. If the user passed `--fix`, repair asymmetric backlinks:
   ```
   python3 "${CLAUDE_PLUGIN_ROOT}/skills/wiki-maintainer/scripts/backlinks.py" --wiki ./wiki --fix
   ```
3. Read through the wiki for things scripts can't catch: factual
   **contradictions** between articles that share domains, and **stale claims**
   superseded by newer sources. Flag these — do NOT auto-resolve them.
4. Summarise findings grouped by severity, and append a one-line entry to
   `wiki/log.md` (e.g. `## [<today>] lint | N fixed, M flagged`).
