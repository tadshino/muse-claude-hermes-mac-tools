---
name: service-diligence
description: Standard procedure to verify services found in ads, Reels, and PR posts against primary sources — never taking marketing claims at face value. Covers claim ledgering, official source cross-check, GitHub artifact verification, OSS source review, operator/pricing confirmation, competitor mapping, scoring via the rating system, and content-worthiness judgment.
category: research
license: MIT
---

# Service Diligence (Service Verification & Competitor Research)

Standard procedure to verify services found in ads, Reels, and PR posts against primary sources — never taking marketing claims at face value. Single-investigation version; scoring connects to the rating system.

## Display on Invocation

When starting work with this skill, the reply opens with "Skill invoked: service-diligence (Service Verification & Competitor Research)". The "Skills used" entry in the work report at the end follows the usual convention.

## Procedure

1. **Target Identification**: Read the linked post, article, or landing page to identify the service name, operator, and marketing claims. All claims in the post or LP are treated as "unverified claims" at this stage.
   - **Standard X (Twitter) post path**: Read the X post URL first via the FxTwitter public API. `curl -s "https://api.fxtwitter.com/status/<postID>"` returns body, author, expanded links, and stats as JSON (no login required, ~1 second). Quoted posts are read the same way via the same API for the quoted target. This is a third-party service, so use only for identifying public posts. The on-device browser is a fallback only when video content or full threads are needed (browser.open cannot fetch x.com; cloud browsers are rejected by X).
2. **Claim Ledgering**: Extract each verifiable claim (performance, price, scale, star count, user count, efficacy) one by one and build a claim ledger. Numeric claims must not be omitted.
3. **Primary Source Cross-Check**: Verify claims against the official website, official blog, official documentation, and pricing page. Distinguish whether numbers come from the provider's own measurements or third-party verification. Do not write "fact" without a source URL and verification date.
4. **GitHub Artifact Verification**: Confirm the existence of official repositories, SDKs, MCP servers, etc. If present, record star count, latest commit, license, and issue/PR activity as measured data (measure via API or official page; do not write estimates).
5. **OSS Source Review for Specs**: If OSS, read the source to confirm that specs (feature scope, auth method, rate limits, data flow, dependencies) match the marketing. If closed, explicitly state "closed" and delimit the verifiable scope.
6. **Operator, Pricing & Delivery Model**: Confirm the operating entity (name, location, incorporation), pricing plans and free-tier limits, delivery model (GA / beta / research stage), availability from Japan, and any notable terms-of-service points.
7. **Peer & Competitor Map**: List 3–5 similar services verified for existence and content via primary sources only; compare them in a table by pricing, scale, and model. Do not merely list names.
8. **Scoring**: Score via the rating system (6 axes, 100 pts: claim backing 25 / real demand & utility 20 / cost reasonableness 15 / maturity & operational transparency 15 / risk low 15 / uniqueness & future potential 10; grades S–D; hype level 5-tier; "PR-led caution" for large gaps). If the design document cannot be read, do not assign points — stop at qualitative assessment.
9. **Content-Worthiness Judgment**: Judge whether the finding is usable as content; if yes, register it in the series candidate list. If articleizing, follow the common visualization rules (infographics, logos, mechanism diagrams).
10. **Pre-Presentation Verification**: If a subordinate AI performed the research, run a mutual check (primary source cross-match) before presenting. Unverified items are explicitly marked "unverified"; do not fill numbers with estimates.

## Output Format

Conclusion (verdict summary) / per-claim cross-check table (claim, source, result) / artifacts & GitHub measured data / OSS specs verified from source / operator & pricing / competitor comparison table / score / unverified items. Append a work report section (assignee / skills used / model used / per-model usage; if unavailable, "unavailable").

## Prohibitions

- Writing as fact anything not verified against a primary source.
- Transcribing GitHub star counts or user counts from marketing copy without measuring them.
- Attributing deductions to a specific operator on anything other than verifiable facts.