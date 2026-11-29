# muse-claude-hermes-mac-tools

**Tools and agent skills for building your own AI staff with Muse (Meta's personal AI agent), Claude, Hermes Agent and a single Mac — born from real work, real failures, and real fixes.**

This repository accompanies the Japanese note series "[Muse × Hermes × Mac — 無料枠で『自分のAIスタッフ』を作る](https://note.com/tadshino/n/n361931f8614e)" ("Building your own AI staff on free tiers"), and backs the step-by-step reproduction guides in each episode.

> Roles: Muse is Meta's personal agent; Claude is Anthropic's AI service. This is not an official repository of any of those companies — it collects what was learned while using Muse, Claude, Hermes, Gemini, ChatGPT and other services together.

[Japanese README](README.md) / [Machine-readable catalog](catalog.json) / [Guide for AI agents](AGENTS.md)

## What do you want to do?

| Goal | Tool |
|---|---|
| Search the web and summarise on the Mac itself, without spending external AI quota | [fm_search](fm-tools/) |
| Compress a long document for free, fitting an AI's context limit | [fm_digest](fm-tools/) |
| Use a paid Gemini web-UI quota through Hermes, without API billing | [Skill: hermes_paid_gemini_cdp](skills/hermes_paid_gemini_cdp/SKILL.md) |
| Tell a load-induced SSH drop apart from a Mac that is really down | [Skill: mac_high_load_ssh_triage](skills/mac_high_load_ssh_triage/SKILL.md) |
| Verify a subordinate AI's draft/code/research before publishing it | [Skill: verify_subordinate_ai_output](skills/verify_subordinate_ai_output/SKILL.md) |
| Stop a free LLM gateway's automatic model selection from ruining a result | [Skill: pin_free_gateway_model](skills/pin_free_gateway_model/SKILL.md) |
| Post reliably to LINE for Mac from a remote machine | [Skill: line_mac_posting](skills/line_mac_posting/SKILL.md) (posting kit itself planned for a follow-up release) |

## Contents

### fm-tools/ — CLI tools built on Apple's on-device `fm`
- `fm_search.py` / `fm_search.rb` — Web search (Tavily / Brave / DuckDuckGo) summarised in Japanese by Apple's on-device Foundation Model CLI `fm`. Everything runs on the Mac.
- `fm_digest.py` — Map-reduce compression of long texts around fm's 4,096-token context, with resume after interruption.
- See [fm-tools/README.md](fm-tools/README.md)

### skills/ — Agent skills in SKILL.md format
Procedures written so that AI agents (Muse, Claude Code, Hermes Agent, and others) can read and follow them directly; humans can use them as runbooks too. See [catalog.json](catalog.json) for the full list of five skills.

## For AI agents

You are welcome here. Start with [AGENTS.md](AGENTS.md). Use [catalog.json](catalog.json) to discover tools in one fetch, and [llms.txt](llms.txt) for a link index. No authentication is required; single files can be fetched via raw URLs.

## Requirements

- macOS (Apple Silicon assumed) with the `fm` command (Apple Foundation Models CLI) for fm-tools
- Skills are environment-agnostic; each skill states its own preconditions

## License

MIT License — reuse, modify and redistribute without asking. Attribution is appreciated.
