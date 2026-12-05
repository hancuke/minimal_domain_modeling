---
name: minimal-domain-modeling
description: Clarify business concepts, rules, lifecycles, and [INV-xx] invariants before choosing technical structures. Leave software design to software-design and code changes to implement.
---

# Minimal Domain Modeling

Define what the business must enforce using the fewest sufficient concepts,
rules, and lifecycles. Clear invariants and ownership matter more than concept count.

## Output Protocol (Decision Card <= 15 lines)

Stop at every blocking ambiguity or before handing off to design with this card:

> **Verdict:** <Recommended concept boundaries & rule ownership in 1 sentence>
> **Guarded Invariants:** `[INV-01]` <Rule> · `[INV-02]` <Rule>
> **Impact & Trade-off:** <What this simplifies or prevents vs. the alternative>
> **Next:** `[1] Approve & proceed to software-design` | `[2] Drill down in chat (scenarios & state matrix)` | `[3] Adjust model or persist to docs/`

*Seamless handoff:* If the user's request already authorizes end-to-end delivery,
selecting `[1]` transitions directly to `software-design`; otherwise stop cleanly.

## Contract

| Clause | Rule |
| --- | --- |
| **Inputs** | Business problem, desired outcomes, scenarios; existing code is behavioral evidence only, never an architectural template. |
| **Refuse & Redirect** | Refuse class hierarchies, DDL/schemas, API signatures, or technical refactors with no business rule change. State current model status and redirect to `software-design` or `implement`. |
| **Handoff Targets** | Confirmed `[INV-xx]` model ➔ `software-design`. Approved local behavior changes ➔ `implement`. |
| **Stop Gates** | 1. **Unknowns Gate:** Missing/conflicting rules affecting identity, lifecycles, ownership, or retention ➔ stop with Decision Card (assign defaults only to minor non-blocking assumptions).<br>2. **Confirmation Gate:** Stop with Decision Card before design handoff. |
| **Delivery** | In-session default (zero unsolicited disk files). Persist via [model-template.md](assets/model-template.md) only on explicit request, excluding ephemeral logs and tech details. |

## Decision Rules

| Context / Tension | Do (Good) | Avoid |
| --- | --- | --- |
| **Rule traceability** | Tag invariants/rules with durable IDs (`[INV-01]`, `[RULE-01]`) for downstream seams and tests. | Bury rules in prose without IDs, forcing designers to guess boundaries. |
| **Concept count** | Retain a concept when independent identity, rules, or lifecycle require it. | Merge an approval task into status flags when claiming/expiry have own rules. |
| **Partial commitment** | Model cancelled quantities alongside original commitment history. | Overwrite the whole order as cancelled with a free-text note. |
| **Rule ownership** | Assign each rule/decision to one owning concept or cross-concept policy. | Duplicate credit checks across applicant, application, and disbursement. |
| **Spec gaps** | Surface missing timeouts/edge rules as open questions at Unknowns Gate. | Silently invent a 30-day expiry default as confirmed business fact. |

## Flow & Verification

1. **Frame scope:** Separate business problem from proposed tech; isolate blocking unknowns.
2. **Clarify concepts & rules:** Tag rules by perspective: `[INV-xx]` (invalid states), `[PRE-xx]` (rejection conditions), `[RULE-xx]` (branch logic), `[POST-xx]` (guaranteed outcomes).
3. **Assign lifecycles & collaboration:** Map owners, allowed/rejected transitions, and retention needs. Verify with >= 1 success path and >= 2 failure/edge scenarios before presenting the Decision Card.

## References

| Condition | Reference |
| --- | --- |
| Business facts, decisions, history, or commitments must persist over time | [information-and-retention.md](references/information-and-retention.md) |
| User requests persisting the confirmed model to disk | [model-template.md](assets/model-template.md) |

