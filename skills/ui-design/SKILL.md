---
name: ui-design
description: Propose 2-3 structurally distinct UI layout options with ASCII wireframes and trade-offs, then refine the chosen option into an implementation-ready UI spec while preserving business rules and data contracts.
---

# UI Design

Turn a user task and its data shape into comparable layout topologies, let the
user choose the trade-off, and specify states cleanly before any code is written.

## Output Protocol (Layout Options Card)

> **Verdict:** Recommend **Option A (<Name>)** because <1-sentence task/data-shape rationale>
> **Options:** 2–3 compact ASCII wireframes (or 1 default + 1 alternative for small controls) + comparison table (`Option | Optimizes For | Trade-off | Narrow Screen`)
> **Data & Seam Needs:** <Data shape / API expectations passed downstream to `software-design`>
> **Next:** `[1] Accept Option A & generate UI spec` | `[2] Drill down in chat (edge states & keyboard flow)` | `[3] Pick alternative or persist spec to docs/`

## Contract

| Clause | Rule |
| --- | --- |
| **Inputs** | User task, key actions, data cardinality/shape (or domain model), optional platform/viewport constraints. |
| **Refuse & Redirect** | Refuse writing code, altering `[INV-xx]` rules, polishing CSS before layout selection, or proposing fake options differing only in decoration. |
| **Handoff Targets** | Missing business rules ➔ `minimal-domain-modeling`. API/state contracts implied by UI ➔ `software-design`. Approved UI spec ➔ `implement`. |
| **Stop Gates** | 1. **Ambiguity Gate:** Missing cardinality (e.g. 3 vs. 300 items) or tasks materially change layout ➔ stop and clarify.<br>2. **Selection Gate:** Stop after presenting Layout Options Card; stop again after delivering refined UI spec. |
| **Delivery** | In-session default; write a spec file under `docs/` only on explicit request. Keep small controls small. |

## Decision Rules

| Context / Tension | Do (Good) | Avoid |
| --- | --- | --- |
| **Priority & order** | Put status, key risk fields, and primary Approve/Reject actions above the fold. | Render fields in DB-column order with primary actions buried at the bottom. |
| **Information shape** | Use aligned table rows when users compare items across amount, owner, and due date. | Turn comparable items into tall multi-line cards that break column scanning. |
| **Visual emphasis** | Give one primary action strong emphasis; group fields with spacing and alignment. | Style every button filled or wrap every group in heavy borders and shadows. |
| **Real alternatives** | Contrast table + slide-over drawer vs. persistent master-detail split view. | Present 3 options differing only in corner radius, accent color, or sidebar width. |

## Flow & Verification

1. **Frame task & data shape:** Capture primary task, cardinality, comparison needs, and required states (empty, loading, error, overflow).
2. **Propose distinct options:** Consult [layout-patterns.md](references/layout-patterns.md) for multi-region screens; present ASCII wireframes, table, and Layout Options Card, then stop.
3. **Refine selected option:** After selection, specify component hierarchy, all edge/error states, responsive degradation, keyboard focus order, and visual verification checks; walk through >= 1 primary path and >= 2 stress cases.

## References

| Condition | Reference |
| --- | --- |
| Choosing or contrasting layout topologies for a new feature or multi-region screen | [layout-patterns.md](references/layout-patterns.md) |

