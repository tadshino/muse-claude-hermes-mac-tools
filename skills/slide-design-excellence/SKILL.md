---
name: slide-design-excellence
description: Design standard skill to raise the visual expression level of every slide created. Used when creating business plans, explanatory materials, and report decks. Defines StylePlan-based design system finalization, cover hero images, palette color charts, type hierarchy, whitespace and grid, infographics, and a full-slide visual verification gate after rendering.
category: creative
license: MIT
---

# Slide Design Excellence

Purpose: Every time a slide is created, raise the visual, layout, infographic, typography, and image/illustration expression level above the previous one. Slides that merely arrange text and shapes are considered incomplete.

## Process (The Presentation Process of the `documents` Skill Is Canonical)

1. **Plan the Structure**: Arrange in the order the audience (e.g., loan officer) needs to make decisions. Title wording should be a sentence showing the business content, numbers, and mechanism; do not make the means (fundraising, loan, etc.) the main heading. Handle funding in the body.
2. **Finalize StylePlan with `hatch-slide-style`**: Take colors and typefaces only from that plan. Do not add colors or typefaces outside the plan.
3. **Images**: Cover hero + minimum 2 illustrations/photos on content slides. Search for real subjects; generate for concepts. Do not let generated images render text or numbers.
4. **Charts**: Render data as palette-colored figures using matplotlib, etc. Do not create charts, tables, maps, or factual diagrams via image generation.
5. **Build per-slide HTML with shared CSS (`deck.css`) as the sole design system**. Cover: title + hero image only. No decorative parts such as badges or kickers. Sentence case at sentence start.
6. **Font embedding → Typesetting (assemble) → Rendering Audit Gate (`render_audit`, `--gate`)**. Decks failing the gate are not delivered.
7. **Visually verify all slides on rendered images (`page-*.png`)**: Text clipping/overflow, image-claim alignment, palette and type application, layout repetition excess (if 5+ slides, require 3+ layout types), whitespace imbalance.
8. **PPTX is built from verified rendered images (`build_pptx.py`)**. Explicitly state in the report that the editable source of truth remains the slide HTML.

## Design Standards

- **Type**: Maximum 2 typefaces for headings and body. Numbers large, labels small, hierarchy within 3 levels.
- **Whitespace**: Align slide-edge and inter-element whitespace to grid; solve crowding by splitting slides (do not shrink text to cram).
- **Color**: Palette consists of 4 color groups: paper, ink, primary, accent. Accent used only for key points.
- **Infographics**: Prioritize scheme diagrams (actor and money flow), timelines, phase diagrams, risk matrices, comparison bars. Slides with only bullet points: 40% or less of total.
- **Unconfirmed Numbers/Conditions**: Display as "To Be Decided / Placeholder"; do not fill with fabricated numbers. Only sourced numbers are displayed prominently.

## Pre-Delivery Checklist

- [ ] Structure Table (claim and evidence per slide) exists first
- [ ] Only StylePlan colors and typefaces used
- [ ] Cover is title + hero image only
- [ ] 3+ images present and aligned with claims
- [ ] Charts in palette colors; numbers match primary sources
- [ ] Rendering Audit Gate passed
- [ ] All slides visually verified on rendered images
- [ ] Unconfirmed items explicitly marked; no fabricated numbers

## Graphical Standards & Professional Writing

- Make every slide graphical: infographics, imagery, beautiful layouts, logos, pictograms refined as screen elements; achieve professional consultant document quality. Slides that merely arrange text and shapes are incomplete and not delivered.
- Minimum 1 visual element per slide (diagram, chart, photo/illustration, or pictogram row). Slides with only bullet points are not created as a rule.
- Writing at business plan standard: Conclusion-first, quantitative expression, formal business tone. Eliminate colloquialisms, ambiguous expressions, and promotional exaggeration; make grounds and assumptions explicit.
- **Production Division**: Material proposals, structure proposals, pictogram/infographic proposals, expression reviews — order in parallel to subordinate AIs; thoroughly leverage skills, profiles, and external services to produce output equivalent to the lead AI. The lead AI focuses on direction, quality gates, and integration.
- Before delivery, self-judge "Has expression level risen from last time?"; if not, rebuild.

## Principles for External-Facing Copy

- Distribution/ad copy: As product PR/ad professionals, make it safe and general: Product action/ingredient explanation (attributed as manufacturer claim; no definitive medical efficacy claims); intake/use methods suited to lifestyle; user testimonial introductions (explicitly labeled as samples); general themes such as seasons, gifting, recipes.
- Do not write internal matters into external copy: Internal org structure/role division, internal staff names, agency/member recruitment internal matters, NDA information, unconfirmed business conditions. Keep these within internal documents.
- Every time, verify and use all skills needed for ad production (slide-design-excellence, documents, design-taste-frontend, humanizer, image-search, verification-before-completion, etc.). Apply without waiting for instruction; explicitly state in work report if none applicable.