---
name: free-model-rotation
version: 0.1.0
description: Keep a fleet of free LLM routes healthy — pinned usage order, a tiny weekly benchmark, failure-driven rotation, and a monthly survey for new free models. Use when choosing which free model a job should call, when a free route starts failing or degrading, when adding a newly released free model, or when reviewing the model routing table. Token-frugal by design — fixed micro-tasks only, never open-ended probing.
license: MIT
---

# Free Model Rotation

Free tiers change without notice: models are discontinued, quotas shrink, quality drifts. This skill keeps a **pinned usage order** (never auto-routing) and rotates it on measured evidence, spending as few tokens as possible on the checking itself.

## Canonical state

- The usage-order table (roles → 1st/2nd/3rd choice, candidate pool, swap log) is the single source of truth. Keep it in one document both the agent and any worker fleet can read.
- Every job names its model explicitly. A gateway "auto" mode is forbidden: it has misread figures and varies in quality.

## Weekly benchmark (the only routine spend)

- Fixed set of 3 micro-tasks with objective checks (e.g. amount extraction from an invoice sentence, an arithmetic word problem, JSON-only summarization), 1–2 runs each, ≤512 output tokens.
- Run once a week against every candidate route (≤ ~60 small calls total). Record per route: pass counts, median latency, error count. Append to a history file; keep the raw JSON per run.
- A scheduler (launchd/cron) runs it; a reviewer reads results once a week and applies the swap rules below. Report to the owner only when something changed.

## Swap rules

1. A route that fails all tasks **2 weeks in a row**, or whose pass rate clearly drops, is demoted; the next candidate is promoted.
2. A discontinued model (404 / model gone / provider announcement) is removed immediately and the order shifts up.
3. If production logs show one route dominating errors, demote it provisionally without waiting for the weekly cycle, and report.
4. New models enter only through: catalog check → one manual smoke call → 2 weeks on the benchmark → promotion. Never straight to primary.

## Monthly survey (deep but bounded)

Once a month, search widely for: newly released free models, new free tiers, discontinued ones, and changed terms (rate limits, commercial-use clauses, verification requirements). Verify candidates against primary sources (provider catalog/API, official docs) — never adopt from a social post alone. Feed confirmed candidates into the benchmark pool; record rejected ones with the reason.

## Adoption checklist for a new free model

- [ ] Exists in the provider's official catalog/API (checked directly, not via an aggregator post)
- [ ] License/terms allow the intended use (note trial-only or non-commercial limits)
- [ ] Reachable through the existing gateway with an explicit pinned name
- [ ] Smoke test in the working language(s), including one numeric-extraction task
- [ ] Added to the benchmark pool and the order document's candidate list

## Anti-patterns

- Trusting a gateway's auto-router for production work.
- Judging a model by a launch announcement (announced ≠ released; check for weights/API).
- Letting the checker itself burn tokens: no long generations, no daily probing, no re-benchmarking unchanged routes more than weekly.
- Silently swapping a primary model — every change is logged in the order document with date and reason.
