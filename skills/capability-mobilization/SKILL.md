---
name: capability-mobilization
description: Capability Mobilization Routine — Upon receiving an instruction, inventory the five categories of owned skills, tools, knowledge, external resources, and delegates; formulate a mobilization plan and execute it; then connect retrospective and improvement proposals to the weekly review.
category: autonomous-ai-agents
license: MIT
---

# capability-mobilization (Capability Mobilization Routine)

## Trigger Expressions
- General work instructions such as "do ~", "create ~", "research ~", "organize ~"
- When starting new tasks, unknown domains, or composite work
- When receiving a request not covered by existing skills

---

## Procedure

### 1. Pre-Action Mobilization Check

**Input**: User instruction (natural language)

**Step 1-1: Instruction Decomposition**
- Decompose the instruction into "Objective," "Constraints," "Expected Deliverables," and "Verification Criteria"
- Make implicit assumptions and context-dependent elements explicit
- Retain decomposition results as structured notes

**Step 1-2: Capability Inventory by 5 Categories**

| Category | Inventory Target | Reference |
|----------|------------------|-----------|
| A. Owned Skills | Installed skill list, applicability | `skills_list` / `skill_view` |
| B. Internal Tools | terminal, browser, web_search, web_extract, execute_code, etc. | Tool Catalog |
| C. Knowledge & Memory | persistent memory, session context, Obsidian vault, GBrain | `memory` / `session_search` / `obsidian` |
| D. External Resources | Web search, APIs, official docs, GitHub, arXiv, etc. | `web_search` / `web_extract` / `arxiv` / `github` |
| E. Delegates | Specialist sub-agents (codex, claude-code, computer-use, etc.), external services | `delegate_task` / linked CLIs |

- Extract "usable for this task" and "missing" from each category
- Send missing items to Step 1-3

**Step 1-3: Mobilization Plan Formulation**
- Determine execution sequence (parallel/serial, dependencies)
- Define fallback paths (skill absent → search → create new, tool failure → alternative)
- Enumerate risks, unconfirmed items, and verification points
- Visualize the plan as a "Mobilization Plan" (Markdown table or JSON)

**Step 1-4: Activation Display**
- Present the "Mobilization Plan" to the user in a single screen
- Offer options: Approve / Revise / Abort
- Execute the first action immediately upon approval

**Step 1-5: Skill Activation Gate (Omission Prevention)**
- Before starting, always check the skill list and enumerate all applicable skills. If none, search; if still none, explicitly state "No applicable skills"
- Enumerated skills must actually be loaded and their procedures followed. Merely naming them does not count as activation
- Display "Skill Activated: <skill name>" immediately above the work report. If none used, display "Skill Activated: none"
- At completion, self-audit whether all enumerated skills were used; note reasons for any unused
- Record cases where work was wasted due to activation omissions; measure activation rate in weekly review

---

### 2. Search and New Skill Proposal When No Applicable Skill Exists

**Trigger**: No applicable skill found in "A. Owned Skills" at Step 1-2

**Step 2-1: Skill Ecosystem Search**
- Run `find-skills` (meta-skill) to cross-search by keyword, category, and use case
- Targets: public skill registries, community-shared skills, past custom skills
- Score candidates on "adoption cost," "fit," and "maintenance status"

**Step 2-2: Present Search Results and Decide**
- Present top 3 candidates in a comparison table (including install commands, estimated effort, risks)
- Ask user to choose: "Adopt," "Create New," or "Avoid (proceed with alternative)"

**Step 2-3: New Skill Proposal (When Create New Chosen)**
- Auto-generate skill template (YAML frontmatter + procedure template)
- Naming convention: `kebab-case`; category: align with existing classifications
- Inject common rules such as "Create explanatory materials as slides" and "Make articles visually understandable at a glance" into the template
- Save first version as "Draft"; promote to "Confirmed" after verification by reviewer / Muse

---

### 3. Retrospective, Improvement Proposals, and Weekly Review Connection After Completion

**Trigger**: Immediately after deliverable completion (`## Done` line written, `wc` verified)

**Step 3-1: Automatic Retrospective Log Generation**
- Actuals: Capabilities actually mobilized (Categories A–E), time taken, success/failure, blockers
- Plan vs. Actual: Unexpectedly used items, unused items, oversights
- Improvement Seeds: Procedural redundancy, missed parallelization, missed checks, naming issues, rule violations

**Step 3-2: Extract and Classify Improvement Proposals**

| Type | Target | Action |
|------|--------|--------|
| Skill Improvement | Existing Skill | Update procedures/checklists via `skill_manage patch` |
| New Skill | Generalizable Procedures | Promote to Step 2-3 template and register |
| Rule Reinforcement | Common Rules / Charter | Reflect contradictions/gaps into `memory` or relevant skill |
| Tool / Environment | CLI, MCP, Permissions | Add to next mobilization check inventory |

**Step 3-3: Connect to Weekly Review**
- Convert to `weekly-review-planning` skill input format (commitments / stalled / next-week)
- Auto-submit as "This Week's Mobilization Summary" and "Next Week's Mobilization Improvement Actions"
- At weekly review execution, also agenda the meta-improvement of the mobilization routine itself

---

## Checklist

### Pre-Action (Required)
- [ ] Decomposed instruction into "Objective / Constraints / Deliverables / Verification Criteria"
- [ ] Inventoried all 5 capability categories (Skills / Tools / Knowledge / External / Delegates)
- [ ] Defined fallback paths for missing capabilities
- [ ] Presented Mobilization Plan to user and obtained approval

### Search & New Creation (When Applicable)
- [ ] Cross-searched via `find-skills`
- [ ] Scored candidates and created comparison table
- [ ] Obtained user decision (Adopt / Create New / Avoid)
- [ ] If Create New: injected common rules into template and saved as Draft

### Task Register Entry (Required)
- Work must always be entered in the task register, stored and shared in the memory area, and progress-managed by the team. This ensures work does not fall through even if individual AI models forget.
- Register at start (assignee, deadline, deliverable, verification criteria); update on every progress change; record results and evidence at completion
- Work not in the register is treated as non-existent; if discovered, register immediately

### Post-Completion (Required)
- [ ] Recorded actuals, gaps, and improvement seeds (log / memory / skill)
- [ ] Classified improvement proposals by type; applied immediately actionable ones
- [ ] Converted to weekly review input format and submitted

---

## Article / Distribution / Lead-Generation Pipeline Setup

This skill has pipelines to repurpose execution artifacts (mobilization plans, search comparison tables, retrospective logs, etc.) into articles, slides, SNS posts, etc.

- **Setting**: `article_pipeline: true/false` (Default: `true` = always on)
- **When ON**:
  - Visualize artifacts using `claude-design` / `baoyu-infographic` / `popular-web-designs`, etc.
  - Remove AI-isms with `humanizer`; shape into experience-based articles/slides
  - Auto-generate distribution drafts for note / Substack / Blog / X (Twitter), etc.
  - Append lead-generation lines (CTA, newsletter signup, related skill intros) at the end
- **When OFF**: Internal log, memory, weekly review connection only; no external output
- **Toggle**: Immediately reflects on user instruction "Article off" / "Stop distribution"; applies from next mobilization

---

## Applicable Rules & Constraints (Self-Compliance)

1. **Pre-Action Rule Check**: Always verify own charter, SHARED_RULES, and order instructions; stop and report if contradictions exist
2. **Primary Source Principle**: Only record numbers, proper nouns, citations, commands, filenames, and timestamps confirmed from primary sources; mark unconfirmed as "Unconfirmed"
3. **Self-Audit**: At deliverable end, record (a) numbers used and sources, (b) unconfirmed items, (c) presence/absence of rule contradictions
4. **Draft Treatment**: Own deliverables are "Draft" until passing reviewer / Muse check; not "Confirmed"
5. **Free Model Order**: Follow canonical file (FREE_MODEL_ORDER.md) and `free-model-rotation` skill; do not use gateway auto-selection
6. **Naming Romaji**: Japanese readings only (Hepburn); Chinese readings prohibited
7. **Eliminate Unused Items**: Inspect and replace unused names, terms, tools, files, procedures
8. **Explanatory Materials as Slides**: Create as slides unless specified; use infographics, diagrams, charts
9. **Articles Visual**: Not just body text; use infographics, logos, diagrams for "understand at a glance" screens
10. **Internal Communication Concise**: Bot-to-bot, internal memos, logs, ledgers, reports to Muse — plain form, bullet points, token-saving

---

## Self-Audit (Template)

- **Numbers Used and Sources**: (Fill at execution)
- **Unconfirmed Items**: (Fill at execution)
- **Contradictions with Applicable Rules**: (Fill at execution)