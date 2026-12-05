---
name: software-design
description: Design module boundaries, minimal public seams, and failure contracts from a domain model, UI contract, confirmed requirements, or code-review findings. Present the design for approval before handing off to implement.
---

# Software Design

Turn confirmed business behavior into coherent modules, unidirectional
dependencies, and minimal caller seams. Minimize what callers must know.

## Output Protocol (Seam Decision Card <= 15 lines)

> **Verdict:** <Recommended module layout & seam in 1 sentence>
> **Seam & Lineage:** `<entryPoint(args)>` protecting `[INV-xx]` · `<Caller> ➔ <Module> ➔ <Store>`
> **Impact & Baseline:** <Callers/files affected + why this beats the simpler baseline>
> **Next:** `[1] Approve & proceed to implement` | `[2] Drill down in chat (failure recovery & alternatives)` | `[3] Adjust seams or persist to docs/handoffs/`

*Seamless handoff:* If implementation was also requested, `[1]` transitions
directly to `implement`; otherwise stop cleanly. Local internal details never
trigger re-approval.

## Contract

| Clause | Rule |
| --- | --- |
| **Inputs** | Domain model (`[INV-xx]`), UI data-shape contract, confirmed requirements, or `code-structure-review` diagnosis. |
| **Refuse & Redirect** | Refuse writing code without design approval, standalone reviews with no target-design intent (`code-structure-review`), or inventing business rules (`minimal-domain-modeling`). |
| **Handoff Targets** | Approved seams + error contracts + migration plan ➔ `implement`. Unresolved business rules ➔ `minimal-domain-modeling`. |
| **Stop Gates** | 1. **Business Ambiguity Gate:** Missing/conflicting business rules materially change structure ➔ stop and clarify.<br>2. **Design Approval Gate:** Stop with Seam Decision Card before any code edits. |
| **Delivery** | In-session default. Create `docs/handoffs/<task>.md` only on `[3]` or explicit request. |

## Decision Rules

| Context / Tension | Do (Good) | Avoid |
| --- | --- | --- |
| **Invariant protection** | Map `[INV-xx]` to public seams and typed business errors (`PaymentAlreadyProcessedError`). | Expose `saveTransaction()` and rely on callers to check double-charge rules. |
| **Whole before parts** | Consolidate scattered state/transitions before polishing method signatures. | Tune signatures inside a tangled hierarchy that should be dissolved. |
| **Deep modules** | Expose `processOrder(orderId)` hiding inventory, tax, and persistence ordering. | Expose 4 step methods forcing callers to manage transactions and rollback. |
| **Regular flow** | Separate format parsing, eligibility rules, and storage into clear steps. | Mix DB queries and logging inside eligibility logic, or name things `processData`. |
| **Necessary structure** | Use a simple decision table for 3 known notification types. | Build a plugin registry + strategy factory for 3 fixed cases. |
| **Problem before pattern** | Introduce a state machine only when illegal transitions are scattered. | Add Command objects that merely forward calls to an existing service. |

## Flow & Verification

1. **Intake & bound:** If a `code-structure-review` diagnosis is supplied, reuse its evidence directly without re-diagnosing. Otherwise inspect callers/tests to separate business constraints from legacy choices.
2. **Design seams & contracts:** Map `[INV-xx]` to minimal entry points, state/effect owners, unidirectional dependencies, and explicit error/retry semantics.
3. **Challenge & verify:** Trace >= 1 success path and >= 2 failure/edge scenarios against a simpler baseline; plan caller migration, then present the Seam Decision Card.

## References (Optional Cross-Skill Enhancements)

If an optional cross-skill reference is absent (standalone install), apply the
Decision Rules above and mark affected judgments provisional without blocking.

| Condition | Reference |
| --- | --- |
| Operation legality depends on lifecycle state or scattered transitions | [state-and-transitions.md](references/state-and-transitions.md) |
| Consequential module boundaries or dependency isolation | [design-principles.md](../code-structure-review/references/design-principles.md) |
| Dependency substitution, seam changes, or test migration | [dependencies-and-verification.md](../code-structure-review/references/dependencies-and-verification.md) |
| Defaults, idempotency, fallback, retries, or error aggregation | [error-semantics.md](../code-structure-review/references/error-semantics.md) |
| Alternatives requested or designs differ consequentially | [alternatives.md](../code-structure-review/references/alternatives.md) |

