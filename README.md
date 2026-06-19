# claude-llm-wiki

**A Claude Code skill + plugin that turns [Andrej Karpathy's LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) into a one-command personal knowledge system.**

Point it at a folder, drop in raw sources (articles, PDFs, notes, transcripts),
and the agent compiles them into an interlinked markdown **wiki** it maintains
for you — with **domains**, **bridge articles** (knowledge that lives between
domains), health **linting**, **Q&A**, publishable **outputs**, and a distilled
**agent-export** layer for a downstream assistant.

You curate sources and ask questions. The agent does the writing and the
bookkeeping. Everything is plain markdown in a git repo — visible, portable,
yours.

> 📖 **New here? Start with the [User Guide](docs/USERGUIDE.md)** — what `/wiki:setup` asks, what each command does, and example sessions.

## Install (Claude Code)

```
/plugin marketplace add Laksh-star/claude-llm-wiki
/plugin install claude-llm-wiki@Laksh-star
```

Restart Claude Code so it picks up the skill and commands. (A private repo works
too, as long as you have access to it.)

## Quick start

```
/wiki:setup ~/knowledge-wiki     # one-time: scaffolds folders, CLAUDE.md, seeds
```

Then open that folder as an [Obsidian](https://obsidian.md) vault (the only thing
this plugin does **not** do for you), drop a source into the matching `raw/`
subfolder, and:

```
/wiki:compile                    # ingest new sources into the wiki
/wiki:qa "what do I know about X?"
/wiki:lint --fix                 # health-check and repair backlinks
```

See the **[User Guide](docs/USERGUIDE.md)** for a full walkthrough with example sessions.

## Commands

| Command | What it does |
|---|---|
| `/wiki:setup` | One-time scaffold of a new vault (folders, `CLAUDE.md`, seed files, optional git) |
| `/wiki:compile` | Ingest new `raw/` sources → create/update articles → compound → log |
| `/wiki:lint` | Broken links, asymmetric backlinks, orphans, frontmatter, contradictions (`--fix` repairs links) |
| `/wiki:qa` | Answer a question from the wiki, with citations |
| `/wiki:next` | Direction check — find gaps, propose what to source or write next |
| `/wiki:output` | Generate an article / newsletter / thread / deck into `outputs/` |
| `/wiki:triage` | Read-only scan of `raw/` — what's queued, what to skip |
| `/wiki:log-session` | Append a manual session note |
| `/wiki:agent-export` | Distil the wiki into a concise context layer in `agent_exports/` |

## How it's laid out

```
raw/           immutable sources (the agent never edits these)
wiki/          the canonical, interlinked knowledge base
outputs/       articles, decks, threads you publish
agent_exports/ a small distilled layer for a downstream assistant
CLAUDE.md      your vault's schema (created by /wiki:setup)
```

## Customise it

`/wiki:setup` asks for **your** domains (3–6 territories of your thinking) and
whether to enable voice capture. Everything else — frontmatter, bridge rules,
the compounding step — is in the `wiki-maintainer` skill and your generated
`CLAUDE.md`, which you can edit freely.

## Requirements

- Claude Code
- Python 3.10+ (helper scripts are standard-library only)
- git (optional, recommended)
- `pdftotext` (optional, for ingesting PDFs)

## Works in Cowork too

The same plugin runs in Claude Cowork if you connect the vault folder. The
terminal is the natural home (local files + git); Cowork is the away-from-desk
option.

## Documentation

- **[User Guide](docs/USERGUIDE.md)** — setup questions, command-by-command examples, FAQ, troubleshooting.

## Credits

- **Pattern** — Andrej Karpathy's [LLM Wiki gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).
- **Agent-export layer** — inspired by Daniel Miessler's [Personal AI Infrastructure (PAI)](https://github.com/danielmiessler/Personal_AI_Infrastructure): the idea of distilling a knowledge base into a concise, agent-ready context layer.
- Structure modeled on the Claude Code plugin format.

## License

MIT — see [LICENSE](LICENSE). © 2026 Lakshmi Narayana.

---

<sub>**Suggested GitHub topics** (Settings → Topics, for discoverability): `claude` · `claude-code` · `claude-skill` · `claude-plugin` · `agent-skills` · `llm-wiki` · `karpathy` · `knowledge-base` · `pkm` · `obsidian`</sub>
