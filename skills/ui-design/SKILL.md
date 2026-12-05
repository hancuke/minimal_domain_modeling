---
name: ui-design
description: Propose 2-3 structurally and aesthetically distinct UI options with visual direction and trade-offs, then refine the chosen direction into an implementation-ready UI & visual spec (or preview) while preserving business rules and data contracts.
---

# UI Design

Turn a user task (or existing UI code) into comparable **structure + aesthetic**
options, calibrate visual direction quickly, and specify states cleanly before
full implementation.

## Output Protocol (UI Direction Card)

> **Verdict:** Recommend **Option A (<Topology> · <Aesthetic Tone>)** because <1-sentence task/aesthetic rationale>
> **Diagnosis / Assumptions:** <Top-3 visual/UX issues if redesigning code, OR explicit default assumptions if prompt is vague>
> **Options:** 2–3 distinct options pairing **focal-flow sketch** (not boxed-in grids) + **Visual Direction** (surface/border, typography contrast, density, accent) + comparison table (`Option | Optimizes For | Visual Tone | Trade-off | Narrow Screen`)
> **Data & Seam Needs:** <Data shape / API expectations passed downstream to `software-design`>
> **Next:** `[1] Accept Option A & generate UI/Visual spec (or static preview)` | `[2] Drill down in chat (edge states, responsive & keyboard flow)` | `[3] Switch option, tweak tone, or persist spec to docs/`

## Contract

| Clause | Rule |
| --- | --- |
| **Inputs** | Vague/clear user task + optional tone, OR existing UI code/screenshots to redesign; key actions, data shape, viewport constraints. |
| **Refuse & Redirect** | Refuse full feature implementation before alignment, altering `[INV-xx]` rules, or proposing fake options differing only in color/radius without structural or typographic contrast. |
| **Handoff Targets** | Missing business rules ➔ `minimal-domain-modeling`. API/state contracts implied by UI ➔ `software-design`. Approved UI spec / preview ➔ `implement`. |
| **Stop Gates** | 1. **High-Leverage Alignment (Optional):** Only if task focus and visual tone are both uninferable, ask <= 3 intuitive questions (with defaults) before proposing options.<br>2. **Selection Gate:** Stop after UI Direction Card; stop again after refined UI & Visual Spec (or preview). |
| **Delivery** | In-session default; write a spec file under `docs/` only on explicit request. Keep small controls small. |

## Decision Rules

| Context / Tension | Do (Good) | Avoid |
| --- | --- | --- |
| **Vague prompt vs. code redesign** | For vague prompts, lead with strong default assumptions + contrasting options. For existing code, extract data/actions silently and open with a Top-3 visual/UX diagnosis. | Interrogating users with 5–10 upfront engineering questions or re-asking facts already visible in code. |
| **Structure + aesthetic pairing** | Pair spatial topology with an explicit aesthetic tone (surface, typography scale, spacing rhythm, accent discipline). | Producing sterile ASCII box-grids with zero visual direction, leaving downstream code to fall back to generic template defaults. |
| **Hierarchy & restraint** | Create depth with whitespace, alignment, and 2–3 clear typographic/opacity steps; give one primary action strong emphasis. | Wrapping every group in 1px borders + shadows, styling every button filled, or stacking generic equal-width cards. |
| **Priority & information shape** | Surface primary status, key decision context, and main action above the fold; use aligned rows for multi-item comparison. | Rendering fields in DB-column order or forcing non-tabular/editorial content into rigid CRUD tables. |
| **Visual convergence** | Offer a lightweight static HTML/component preview when visual calibration is needed before full implementation. | Iterating endlessly on prose specs when the user needs to see spacing, proportion, and contrast with their own eyes. |

## Flow & Verification

1. **Triage entry mode:**
   - *Existing code:* Inspect code to infer data shape/actions and diagnose Top-3 visual/UX flaws (border clutter, flat hierarchy, buried actions).
   - *Vague request:* Infer sensible defaults (cardinality, viewport) or ask <= 3 intuitive questions (tone/reference + primary focus) if truly ambiguous.
2. **Propose distinct options:** Consult [layout-patterns.md](references/layout-patterns.md) and [visual-craft.md](references/visual-craft.md); present the **UI Direction Card** and stop.
3. **Refine & verify:** On selection, deliver the **UI & Visual Spec** (visual tokens: palette/surface, type scale, spacing rhythm; component hierarchy; empty/loading/error/overflow states; responsive & keyboard flow) or a **static preview**, verified against >= 1 primary path and >= 2 stress cases.

## References

| Condition | Reference |
| --- | --- |
| Choosing or contrasting layout topologies and reading flows | [layout-patterns.md](references/layout-patterns.md) |
| Defining aesthetic tone, typography, surface/border restraint, and anti-slop rules | [visual-craft.md](references/visual-craft.md) |


