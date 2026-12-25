---
name: software-design
description: Design module boundaries, minimal public seams, and failure contracts from a domain model, UI contract, confirmed requirements, or code-review findings. Present the design for approval before handing off to implement.
---

# Software Design

Turn confirmed business behavior into semantic module layouts, minimal caller
seams, and reliable persistence and failure contracts. Minimize what callers
must know.

## Output Protocol (Seam Decision Card <= 15 lines)

> **Verdict:** <Recommended seam & module layout in 1 sentence>
> **Caller Seam:** `<entryPoint(args)>` protecting `[INV-xx]` · hides `<complexity callers avoid>`
> **Layout & Persistence:** <Domain directory layout (`Caller ➔ Operation ➔ StorePort`) + `[INV-xx]` concurrency guard>
> **Impact & Baseline:** <Callers/files affected + why this beats the simpler baseline>
> **Next:** `[1] Approve & proceed to implement` | `[2] Drill down in chat (caller examples, layout & persistence)` | `[3] Adjust seams or persist to docs/handoffs/`

*On-demand expansion:* On `[2]` or `[3]`, present in outside-in order:
1. **Caller Usage Examples** (success + typed rejection/failure, noting what callers do not manage)
2. **Directory & Dependency Map** (semantic layout + unidirectional dependencies)
3. **Persistence & Invariant Enforcement** (durable facts/evidence, `[INV-xx]` guards, recovery owner)

*Seamless handoff:* If implementation was also requested, `[1]` transitions
directly to `implement`; otherwise stop cleanly. Local internal details never
trigger re-approval.

## Contract

| Clause | Rule |
| --- | --- |
| **Inputs** | Domain model (`[INV-xx]`, retention obligations), UI data-shape contract, confirmed requirements, or `code-structure-review` diagnosis. |
| **Refuse & Redirect** | Refuse writing code without design approval, standalone reviews with no target-design intent (`code-structure-review`), or inventing business rules (`minimal-domain-modeling`). |
| **Handoff Targets** | Approved layout + seams + persistence/error contracts + migration plan ➔ `implement`. Unresolved business rules ➔ `minimal-domain-modeling`. |
| **Stop Gates** | 1. **Business Ambiguity Gate:** Missing/conflicting business rules or retention obligations materially change structure ➔ stop and clarify.<br>2. **Design Approval Gate:** Stop with Seam Decision Card before any code edits. |
| **Delivery** | In-session default. Create `docs/handoffs/<task>.md` only on `[3]` or explicit request; record a concise `docs/decisions/ADR-xxx.md` (marking superseded ones `Superseded`) only for consequential, hard-to-reverse boundary decisions on request. |

## Decision Rules

| Context / Tension | Do (Good) | Avoid |
| --- | --- | --- |
| **Semantic layout** | Group capabilities by business concept (e.g., `review-assignments/assign-reviewer.ts`, `assignment-store.ts`). | Scatter logic across global `services/`, `repositories/`, `models/`, or `utils/`. |
| **Caller-first examples** | Validate interface depth with concrete caller snippets (normal call + typed rejections) hiding orchestration and I/O. | Judge seams from abstract method signatures alone or force callers to manage transactions. |
| **Persistence & concurrency** | Map retention obligations to store ports; enforce `[INV-xx]` with transactions, unique constraints, or conditional writes. | Leak ORM/SQL shapes into business code or rely on in-memory `if` checks for concurrent invariants. |
| **Invariant protection** | Map `[INV-xx]` to public seams and typed business errors (`PaymentAlreadyProcessedError`). | Expose `saveTransaction()` and rely on callers to check double-charge rules. |
| **Deep modules** | Expose `processOrder(orderId)` hiding inventory, tax, and persistence ordering. | Expose 4 step methods forcing callers to manage transactions and rollback. |
| **Regular flow** | Separate format parsing, eligibility rules, and storage into clear steps. | Mix DB queries and logging inside eligibility logic, or name things `processData`. |
| **Necessary structure** | Use a simple decision table or conditional before reaching for factories, registries, or state frameworks. | Build a plugin registry or Command forwarding wrappers for a few fixed cases. |

## Flow & Verification

1. **Intake & bound:** Reuse `code-structure-review` evidence if supplied; otherwise inspect callers/tests and `minimal-domain-modeling` outputs (`[INV-xx]`, retention obligations) to separate business constraints from legacy choices.
2. **Design outside-in (caller ➔ layout ➔ persistence):**
   - Draft **caller usage examples** (success + typed business rejection) and state what complexity callers no longer manage.
   - Define a **semantic directory structure** and unidirectional dependency flow (`Caller ➔ Operation ➔ StorePort ➔ Adapter`).
   - Specify **persistence & failure boundaries**: durable facts/evidence, `[INV-xx]` concurrency guards, and error/retry/recovery ownership.
3. **Challenge & verify:** Trace >= 1 success path and >= 2 failure/concurrency scenarios against a simpler baseline; plan caller migration, then present the Seam Decision Card.

## References (Optional Cross-Skill Enhancements)

If an optional cross-skill reference is absent (standalone install), apply the
Decision Rules above and mark affected judgments provisional without blocking.

| Condition | Reference |
| --- | --- |
| Design involves persistence, retention obligations, concurrency guards, or side-effect recovery | [persistence-and-boundaries.md](references/persistence-and-boundaries.md) |
| Operation legality depends on lifecycle state or scattered transitions | [state-and-transitions.md](references/state-and-transitions.md) |
| Consequential module boundaries or dependency isolation | [design-principles.md](../code-structure-review/references/design-principles.md) |
| Dependency substitution, seam changes, or test migration | [dependencies-and-verification.md](../code-structure-review/references/dependencies-and-verification.md) |
| Defaults, idempotency, fallback, retries, or error aggregation | [error-semantics.md](../code-structure-review/references/error-semantics.md) |
| Alternatives requested or designs differ consequentially | [alternatives.md](../code-structure-review/references/alternatives.md) |

