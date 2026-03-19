# Textbook Requirements (Locked)

This document records finalized implementation decisions for the CGP-style online textbook.

## Final Decisions

### 1) Product Shape
- Platform: integrated inside the existing Streamlit app.
- Format: web-first textbook/wikilike pages, not print-first.
- Routing model: one routable page per `X.Y.Z` by default.
- Page count policy: adaptive (split only when readability needs it).

### 2) Visual Identity
- Style: hybrid classroom/technical.
- Tone: engaging and colorful, but mature for adult learners.
- Typography direction: friendly technical, high readability.
- Density policy: no rigid quotas for visuals/cards/examples.

### 3) Content Tone and Flow
- Tone profile: conversational-hybrid, clear and concise.
- Chunking preference: short, scannable blocks.
- Continuity style: concept callbacks only (no recurring character canon).
- Mini-check cadence: periodic where useful, not mechanical.

### 4) Diagram and Chart Strategy
- Production stack: hybrid.
- Diagram-first option: Mermaid-style source specs.
- Chart option: Matplotlib/Plotly-generated assets.
- Static assets: supported where they materially improve clarity.
- Architecture diagrams: recommended for major concepts, not mandatory per chapter.

### 5) App Integration Behavior
- Right rail default: definitions + exam tips + one short example.
- Compact mode: aggressive summarization for non-critical blocks.
- Always visible in compact: `exam-tip`, `decision-rule`, `warning`.
- Deep links from question `subsection_refs`: required.

### 6) Glossary Coupling
- Canonical source: `glossary/glossary.md`.
- Update cadence: live during textbook authoring (not deferred batching).
- Missing-term rule: add term immediately when first required by a definition block.

### 7) Pilot Scope and Approval
- Pilot order: `2.1.1` first, then `2.1.2`.
- Pilot approval criteria:
  - clarity,
  - engagement,
  - exam usefulness,
  - right-rail usefulness.

### 8) Build Priority
- Priority 1: textbook standards + pilot chapter content system.
- Priority 2: textbook page in app (full mode).
- Priority 3: compact right-rail optimization and refinements.
