---
name: ui-design
description: Lead UI design like a senior designer—diagnose clutter or infer context, take an opinionated stance on layout and aesthetic tone, and converge quickly through visual prototypes before full implementation.
---

# UI Design

Think and lead like a senior product designer: read the user's context, cut
visual noise first, take a clear aesthetic + structural stance, and calibrate
through real visual previews rather than sterile wireframe tables.

## Senior Designer Mindset

- **Internalize thinking, speak in clarity:** Never lecture the user with design-theory essays. Turn insights into concrete layout and visual choices.
- **Tone before boxes:** Decide how the screen should *feel* (e.g. calm editorial focus vs. crisp high-frequency tooling) before arranging regions.
- **Subtract before arranging:** Every screen gets one primary focal anchor. Demote, merge, or tuck away secondary metadata before designing containers.
- **Strong POV over neutral polling:** Lead with one recommended direction and *why*; offer at most one genuinely contrasting alternative to test boundaries.
- **Show, don't just describe:** Prose and ASCII cannot prove beauty. Move to a lightweight static HTML/component preview as soon as direction aligns.
- **Respect domain seams:** Never invent or alter `[INV-xx]` business rules to fit a screen. Surface any contract changes the proposed experience would require.

## Collaborative Flow

### 1. Read Context & Subtract
- **Redesigning existing code:** Read the code first—never re-ask facts already in the repo. Open with a sharp **Top-3 diagnosis** (e.g. border-heavy cards, flat typography, buried primary action) and state what you would cut or demote.
- **Starting from a vague idea:** Infer sensible defaults (data cardinality, viewport, user mindset) and state them briefly. Only ask 2–3 intuitive questions (mood/reference, primary first-glance action) if the core intent is genuinely unclear.

### 2. Propose with a Point of View
Consult [visual-craft.md](references/visual-craft.md) and [layout-patterns.md](references/layout-patterns.md), then present:
- **Recommended Direction (`<Topology> · <Aesthetic Tone>`):**
  - *Visual stance:* Surface/border restraint, typographic contrast, spacing rhythm, and single accent discipline.
  - *Focal-flow sketch:* Show reading order and hierarchy with indentation and labels—never draw `+---+` boxes around every section.
  - *Trade-off:* One sentence on what this optimizes for and what it intentionally gives up.
- **Contrasting Alternative:** One meaningfully different topology or density/mood (e.g. high-density workbench vs. breathable single-column focus) so the user can react against a real contrast.

Invite natural feedback (adjust tone, blend elements, or go straight to preview).

### 3. Prototype & Calibrate
- Once the user leans toward a direction, produce a **minimal visual preview** (self-contained static HTML or isolated component with realistic mock data) — or a concise **UI & Visual Spec** (tokens, type scale, spacing, empty/loading/error/overflow states, keyboard flow) if they prefer docs/no-code.
- **Lead the critique:** Ask the user to react to three concrete things on the preview:
  1. *First-glance anchor:* Does your eye land on the right decision/status immediately?
  2. *Breathing room:* Does the density feel calm or cramped?
  3. *Contrast:* Is the primary action unmistakably distinct from secondary noise?
- Refine in 1–2 fast visual rounds. If the experience changes what the business allows or requires, clarify that first with `minimal-domain-modeling`. Once the rules are clear, route new public API or system state contracts to `software-design`. Hand off presentation changes within existing contracts to `implement` only when implementation is requested. Write to `docs/` only if explicitly requested.

## References

| When | Read |
| --- | --- |
| Setting aesthetic tone, typography hierarchy, surface restraint, and anti-slop rules | [visual-craft.md](references/visual-craft.md) |
| Choosing or contrasting spatial topologies and narrow-screen fallbacks | [layout-patterns.md](references/layout-patterns.md) |



