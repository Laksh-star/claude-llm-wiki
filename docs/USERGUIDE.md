# User Guide — claude-llm-wiki

This guide walks you through what to expect: the questions the setup asks, what
each command does, and a few example sessions so nothing feels like a surprise.

> The example terminal blocks below are **illustrative** — they show the *shape*
> of a typical session. Your wording will vary because Claude is conversational.
> (Want real screenshots? Run it once and drop your own into `docs/img/`.)

---

## 1. Before you start

You need:

- **Claude Code** installed and signed in.
- **Python 3.10+** (the helper scripts use the standard library only).
- **git** — optional but recommended.
- **[Obsidian](https://obsidian.md)** — optional, but the nicest way to *read*
  your wiki (graph view, backlinks). The plugin does everything except install
  Obsidian for you.

This tool reads and writes files on your computer, so run it in **Claude Code in
your terminal**, pointed at a real folder. (It also works in Claude Cowork if you
connect the vault folder, but the terminal is the natural home.)

---

## 2. Install

In Claude Code:

```
/plugin marketplace add Laksh-star/claude-llm-wiki
/plugin install claude-llm-wiki@Laksh-star
```

Restart Claude Code so it loads the skill and the `/wiki:*` commands.

---

## 3. First run — what `/wiki:setup` asks

Run this once to create a new vault:

```
/wiki:setup ~/knowledge-wiki
```

It asks you **three short questions**, then scaffolds everything.

![What /wiki:setup asks](img/setup-questions.png)

**Example session:**

```
You:  /wiki:setup ~/knowledge-wiki

Claude:  Setting up a new LLM Wiki at ~/knowledge-wiki.
         1) What are your domains? Give me 3–6 areas of your thinking —
            every article will be tagged to one or more of these.

You:  ai-strategy, consulting, cinema, culture, pkm

Claude:  2) Enable voice capture? I'll watch for your own aphorisms and
            maxims as I compile, and collect them in wiki/voice.md.

You:  yes

Claude:  3) Initialise a git repo here (version history, easy backups)?

You:  yes

Claude:  Done. Created:
           raw/   (feeds, books, videos, newsletters, memories, journal, voice, web)
           wiki/  (index.md, inbox.md, log.md, voice.md, about.md)
           outputs/   agent_exports/   CLAUDE.md
         Initialised git and made the first commit.

         Next:
           • Open ~/knowledge-wiki as an Obsidian vault.
           • Drop a source into the right raw/ subfolder.
           • Run /wiki:compile.
```

That's the whole setup. You won't be asked these again for this vault.

---

## 4. The mental model

Four layers — you only ever *put things* in `raw/`; the agent owns the rest.

```
raw/            you drop sources here (the agent never edits them)
wiki/           the agent builds & maintains the linked knowledge base
outputs/        articles, decks, threads it generates on request
agent_exports/  a short, distilled context layer for a downstream assistant
```

You curate and ask. The agent summarises, links, files, and lints.

---

## 5. The weekly loop

![The weekly loop](img/weekly-loop.png)

Drop sources into `raw/` whenever you find them. Once or twice a week, run
`/wiki:compile` then `/wiki:lint`. Ask questions with `/wiki:qa` any time, and
`/wiki:agent-export` after a compile if you use a downstream assistant.

---

## 6. The commands — what to expect from each

### `/wiki:compile`
Ingests new sources from `raw/` into the wiki.

```
You:  /wiki:compile

Claude:  Found 3 new sources in raw/.
         • feeds/fde.md → new article "forward-deployed-engineer" (bridge:
           ai-strategy ↔ consulting)
         • books/antifragile-ch3.md → updated "risk-and-optionality"
         • videos/agents-talk.md → new "agent-runtime-harness"
         Compounded: added cross-links to 6 existing articles.
         Captured 1 voice line. Updated index.md and log.md.
```

It may pause to check a judgment call ("this could sit in consulting *or*
cinema — which fits your thinking?"). Answer in a sentence and it continues.

### `/wiki:lint`
Health-check. Add `--fix` to auto-repair backlinks.

```
You:  /wiki:lint --fix

Claude:  Broken links: 0
         Asymmetric backlinks: 4 → repaired
         Orphan pages: 1 (culture/telugu-poetics — no inbound links yet)
         Possible contradiction: "agent-cost" vs "intelligence-routing"
           on pricing — flagged for you, not changed.
```

It **flags** contradictions and stale claims but never silently overwrites them.

### `/wiki:qa`
Ask a question; get an answer grounded in *your* wiki, with citations.

```
You:  /wiki:qa "how does the FDE model connect to my consulting work?"

Claude:  The forward-deployed-engineer model maps onto your SME advisory in
         three ways… [synthesised answer]
         Sources: [[forward-deployed-engineer]], [[sme-transformation]],
         [[agent-runtime-harness]]
         Want me to file this as a new page? (yes/no)
```

Say **yes** and the answer becomes a permanent article, so good thinking
compounds instead of vanishing into chat history.

### `/wiki:next`
Direction check — where are the gaps?

```
You:  /wiki:next

Claude:  Domain balance: ai-strategy 25 · consulting 4 · cinema 4 · pkm 3 ·
         culture 0.
         culture has been empty for 3 checks — that's a *sourcing* gap, not a
         writing gap. Add a cultural source to raw/books/ or raw/feeds/.
```

### `/wiki:output`
Turn wiki content into something publishable (never touches the wiki).

```
You:  /wiki:output medium "the FDE model for Indian SMEs"

Claude:  Drafted outputs/medium--fde-for-indian-smes.md
         (hook → build → framework → close, with citations carried through).
```

Formats: `medium`, `newsletter`, `thread`, `deck`.

### `/wiki:triage`
Read-only preview of what's queued in `raw/` (no changes made) — handy before a
big compile.

### `/wiki:log-session`
Append a quick note about what you did this session.

### `/wiki:agent-export`
Distil the wiki into the small `agent_exports/` context layer for a downstream
assistant. Run it after a compile if you use one.

---

## 7. When will it ask me something?

So you're never caught off guard, the agent typically pauses for you when:

- **Setup** — the three questions above (once per vault).
- **Compile** — only if a source is genuinely ambiguous about which domain it
  belongs to, or seems to contradict an existing article.
- **Q&A** — at the end, to ask whether to file the answer back as a page.
- **Anything destructive** — it won't delete or overwrite your notes; it flags
  and asks first.

Everything else runs without interruption.

---

## 8. FAQ

**Do I have to use Obsidian?** No. The wiki is plain markdown — any editor works.
Obsidian just gives you graph view and backlinks for free.

**Will it edit my raw sources?** Never. `raw/` is read-only to the agent.

**What if I have hundreds of articles?** The index file scales surprisingly far.
Only add search tooling (e.g. `qmd`) when you actually feel it slow down.

**Can I change my domains later?** Yes — edit `CLAUDE.md` and `wiki/about.md`.
New compiles follow the updated list.

**Does it work offline?** The file operations do. Compiling/answering needs
Claude Code online.

---

## 9. Troubleshooting

- **"command not found" for `/wiki:…`** — restart Claude Code after install so it
  picks up the plugin.
- **PDFs not ingesting** — install `pdftotext` (part of `poppler`).
- **Lint reports many asymmetric links** — run `/wiki:lint --fix` once; after
  that, compiles write links both ways.
- **Git push asks for a password** — use a GitHub Personal Access Token, not your
  account password (or run `gh auth login`).

---

*Part of [claude-llm-wiki](https://github.com/Laksh-star/claude-llm-wiki). Based on
Andrej Karpathy's LLM Wiki pattern; agent-export layer inspired by Daniel
Miessler's PAI.*
