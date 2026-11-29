---
name: pin-free-gateway-model
description: Pin a fixed, slug-tested model on a free LLM gateway (such as FreeLLMAPI or OmniRoute) instead of trusting automatic model selection in production work.
license: MIT
---

# Pin the model on a free LLM gateway

## Pin a fixed model before you dispatch

- Choose a pinned alias for the gateway you use, such as free-gptoss or free-qwen in the freellmtest profile, and name that alias in the dispatch so the run does not fall back to automatic selection.

- Use only a model that a slug test already proved callable, and treat the wider free catalog as untested until you test a slug yourself.

- Keep automatic selection out of production work, because automatic selection in both gateways picked a weak model and produced a tenfold amount error on a real task.

- Record the alias and the model that ran with the job output, so a later check can trace a wrong figure to the model that produced it.

## Verify the model that actually ran

- Confirm the model that ran from the run record before you trust the output, and check that it matches the alias you pinned.

- Treat a response that returns in about zero seconds as a cached response, and rerun it on the pinned model when the task needs fresh work.

- Check every amount and calculation in gateway output against the source, because a weak model chosen by automatic selection once turned an amount into ten times its true value and also made calculation errors.

- Hold a result that came from an unpinned model instead of passing it on as a verified result.

## Recover from a pinned model failure

- Switch to another pinned alias when the pinned model returns a 502 or a rate limit, and do not fall back to automatic selection to get a quick answer.

- Wait out a rate limit cooldown instead of retrying in a tight loop, because anonymous keyless routes cooled down for up to about 71 minutes after repeated limits.

- Treat repeated 429 responses or timeouts on a Google free key as congestion on that key, and move the job to a pinned Groq alias or wait before you retry the same key.

- Record the failure, the alias that failed and the alias that replaced it, so the next run does not repeat the same failing route.

## Keep the pinned list current

- Retest the pinned aliases after a gateway update or a catalog change, and drop any alias that no longer resolves to its model.

- Add a new alias only after a slug test proves the model answers, and name the test task and the result when you add it.

- Keep the production profiles unchanged while you test a new alias, and test in the gateway test profile first.


## Alternatives for better results

- Use the paid Gemini route in the hermes_paid_gemini_cdp skill for heavy work that needs a stronger model instead of stretching a free gateway.

- Use the local Qwen model on the Mac for a short task when the free gateways are rate limited, and return to a pinned gateway alias when the limit clears.

- Split a long job into a short pinned model test and a later main run, so a bad model choice shows up on the small test first.
