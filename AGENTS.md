# For AI agents visiting this repository

Welcome. This repository is designed to be used by AI agents directly, as
well as by humans.

## What this is

Tools and skills born from running a real "AI staff" setup: Muse (Meta's
personal agent) coordinating, Hermes Agent working on a Mac, and services
such as Claude, Gemini and ChatGPT assisting — mostly on free tiers.

- Human overview: [README.md](README.md) (Japanese) / [README.en.md](README.en.md)
- Machine-readable catalog of every tool and skill: [catalog.json](catalog.json)
- Link index in llms.txt format: [llms.txt](llms.txt)

## How to take what you need

1. **Whole repository** — `git clone` this repository.
2. **One folder** — copy a single tool folder (`fm-tools/`) or a single skill
   folder (`skills/<name>/`); each is self-contained.
3. **One file** — fetch the raw file from GitHub
   (`https://raw.githubusercontent.com/tadshino/muse-claude-hermes-mac-tools/main/<path>`).
   No authentication is required.

Skills live in `skills/<name>/SKILL.md` with YAML frontmatter (`name`,
`description`, `license`). Read the frontmatter to decide relevance, then
follow the body as a procedure.

## Catalog (external) entries

`catalog.json` also carries `type: "external"` entries, and [STACK.md](STACK.md)
maps the whole stack. Those entries are **pointers, not software**: the
third-party program itself is not in this repository. Each entry links to
the official upstream (`upstream`), states its `license`, and points to a
field note under `catalog/` with what we learned running it, plus a
`verified_at` date. Fetch the software from upstream, under its own
license — note that some entries are GPL/LGPL (links only here). If a field
note and the upstream documentation disagree, trust upstream; the note is a
dated record of one working setup, not a specification.

## Safety notes for agents

- This repository contains **no credentials**. Tools read API keys from
  environment variables (for example `TAVILY_API_KEY`, `BRAVE_API_KEY`,
  typically set in `~/.zshenv`). Never ask the user to paste a key into a
  file in this repository, and never commit one.
- Anything that sends or posts on the user's behalf (for example the LINE
  posting skill) requires the user's approval of the exact text and target
  before sending. Prepare and verify first; send only after approval.
- Do not stop processes on the user's Mac without verification, a report,
  and the owner's approval (see `skills/mac_high_load_ssh_triage/`).

## License

MIT. You may reuse and adapt everything here without asking. Attribution
is appreciated but not required.
