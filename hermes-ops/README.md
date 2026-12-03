# hermes-ops

Small operational tools for running [Hermes Agent](https://github.com/NousResearch/hermes-agent)
in production-like daily use.

## hermes_usage.py — per-model API usage from agent.log

Aggregates the API-call records in a Hermes profile's `agent.log` per model
and provider: call count, input tokens, output tokens. Useful when you run
several free-tier models behind fallbacks and need to report *which model
actually did the work, and how much it consumed* — from the log, not from
impression.

```sh
# one profile, optionally filtered by session id substring and/or date
hermes_usage.py --profile verify [--session local-xxxx] [--date 2026-11-30]

# or point at a log file directly
hermes_usage.py --log /path/to/agent.log
```

It parses lines of the form:

```text
2026-11-30 18:29:02 INFO [local-...] agent.conversation_loop:
API call #1: model=gpt-oss-120b provider=custom in=11077 out=25 total=11102
```

Notes:

- Failed calls carry no usage figures in the log and are **not** counted.
- Figures are consumption only. They are never converted into an estimated
  free-tier remainder — a remainder cannot be derived from one side's log,
  and guessing it produces exactly the kind of wrong number this tool exists
  to avoid.

Requirements: Python 3, a Hermes Agent installation whose profiles keep
`logs/agent.log` (default layout under `~/.hermes/profiles/<name>/logs/`).
