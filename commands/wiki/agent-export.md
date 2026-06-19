---
description: Distil the wiki into a concise agent-ready context layer in agent_exports/
argument-hint: ""
---

Run the **agent-export** operation from the `wiki-maintainer` skill.

1. Read the current wiki state (index, recent log, key hub articles, voice).
2. Write/refresh these concise files under `agent_exports/` — each short and
   operational, not a copy of the wiki:
   - `wiki-brief.md`        — orientation: domains, scale, recent additions (~300 words)
   - `active-projects.md`   — current threads and experiments (~400 words)
   - `writing-style.md`     — voice, structure, things to avoid (~400 words)
   - `reusable-frameworks.md` — named frameworks with one-line use cases
   - `article-pipeline.md`  — ideas and their status
   - `assistant-context.md` — operating instructions for the downstream agent (~300 words)
3. If `agent_exports/` is its own git repo, commit (and push if a remote is set)
   only when there are substantive changes.
4. Keep the deep knowledge layer rich; keep this export layer small.
