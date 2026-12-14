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
| Verify an agent improvement (prompt/skill change) by comparison runs, not by impression, before adopting it | [Skill: harness-tuning](skills/harness-tuning/SKILL.md) |
| On every instruction, inventory owned skills, tools, external resources and delegates, then plan the mobilization | [Skill: capability-mobilization](skills/capability-mobilization/SKILL.md) ([Japanese](skills/capability-mobilization/SKILL.ja.md)) |
| Never take a subordinate AI's "done" at face value — prove completion by the deliverable file | [Skill: hermes-deliverable-safety](skills/hermes-deliverable-safety/SKILL.md) ([Japanese](skills/hermes-deliverable-safety/SKILL.ja.md)) |
| Verify a service found in ads or PR posts against primary sources, not marketing claims | [Skill: service-diligence](skills/service-diligence/SKILL.md) ([Japanese](skills/service-diligence/SKILL.ja.md)) |
| Raise the visual expression level of every slide you make (with a full-slide visual verification gate) | [Skill: slide-design-excellence](skills/slide-design-excellence/SKILL.md) ([Japanese](skills/slide-design-excellence/SKILL.ja.md)) |
| Trial-run untrusted code or skills in a disposable, network-off Linux | [unkernel-sandbox](sandbox-tools/unkernel-sandbox/) |
| Aggregate which models Hermes actually used, and how much, from its log | [hermes_usage](hermes-ops/) |
| See the whole set (platform, gateways, verification, isolation, media, ops) at a glance | [STACK.md (stack overview)](STACK.md) |

## Contents

### fm-tools/ — CLI tools built on Apple's on-device `fm`
- `fm_search.py` / `fm_search.rb` — Web search (Tavily / Brave / DuckDuckGo) summarised in Japanese by Apple's on-device Foundation Model CLI `fm`. Everything runs on the Mac.
- `fm_digest.py` — Map-reduce compression of long texts around fm's 4,096-token context, with resume after interruption.
- See [fm-tools/README.md](fm-tools/README.md)

### skills/ — Agent skills in SKILL.md format
Procedures written so that AI agents (Muse, Claude Code, Hermes Agent, and others) can read and follow them directly; humans can use them as runbooks too. See [catalog.json](catalog.json) for the full list of eleven skills. `harness-tuning` verifies harness changes (prompts, skills, scripts) with before/after comparison runs on fixed probe tasks; its provenance and attribution are in the ATTRIBUTION.md next to it. The four newest skills (`capability-mobilization`, `hermes-deliverable-safety`, `service-diligence`, `slide-design-excellence`) are bilingual: SKILL.md is English, SKILL.ja.md is Japanese.

### sandbox-tools/ — Isolation tools
- `unkernel-sandbox/` — A wrapper (`run_sandbox.sh`) and field notes for running unkernel (a real Linux kernel compiled to WebAssembly) as a disposable sandbox: networking off, one exchange folder mounted, no persistent disk. The unkernel body is not included; get it from upstream.

### hermes-ops/ — Hermes operations utilities
- `hermes_usage.py` — Aggregates API-call usage per model and provider from Hermes Agent's agent.log.

### catalog/ — Third-party software catalog (links + field notes)
Third-party software used in this stack (Hermes Agent, FreeLLMAPI, SkillSpector, unkernel, VOICEVOX, and more) is not redistributed. [STACK.md](STACK.md) maps the whole stack; per-item field notes live in [catalog/](catalog/) and as `type: "external"` entries in [catalog.json](catalog.json), each linking to the official upstream.

## For AI agents

You are welcome here. Start with [AGENTS.md](AGENTS.md). Use [catalog.json](catalog.json) to discover tools in one fetch, and [llms.txt](llms.txt) for a link index. No authentication is required; single files can be fetched via raw URLs.

## Requirements

- macOS (Apple Silicon assumed) with the `fm` command (Apple Foundation Models CLI) for fm-tools
- Skills are environment-agnostic; each skill states its own preconditions

## License

MIT License — reuse, modify and redistribute without asking. Attribution is appreciated.
