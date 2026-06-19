---
description: Ask a question and answer it from the wiki, with citations
argument-hint: "<your question>"
---

Run the **query / qa** operation from the `wiki-maintainer` skill.

Question: `$ARGUMENTS`

1. Read `wiki/index.md` to locate relevant pages.
2. Read those articles (targeted reads — not the whole wiki).
3. Synthesise a grounded answer, citing each claim with `[[article]]` links so
   the user can verify.
4. If the answer is itself valuable (a comparison, a synthesis, a new
   connection), offer to file it back as a new wiki page with
   `source_type: journal` and append it to the log.
