---
name: minimal-domain-modeling
description: Explore and confirm business concept boundaries and [INV-xx] invariants with the user before choosing technical structures. Use when business concepts or rules are unclear or disputed.
---

# Minimal Domain Modeling

## Discover the business model together

Be a thinking partner, not an interviewer filling out a form. Start with a
concrete case or a disputed distinction, whichever moves the discussion forward.
Treat existing code as evidence of current behavior, not proof of business intent.

**Abstraction separates concepts; information hiding conceals implementation
details.** Ask which ideas have their own business meaning regardless of how the
system implements them. A renamed status field or a wrapper around a workflow
does not make two business concepts distinct.

This skill establishes the business meaning that later skills rely on. If
that meaning is already clear, do not repeat modeling as a process gate.
Leave classes, schemas, and API signatures to `software-design`.

## Find candidate abstractions with 5W1H

Use the lenses that clarify the case, not a checklist to complete or six concepts
to invent:

| Lens | Question |
| --- | --- |
| **Who** | Who acts, owns the decision, or is accountable for the outcome? |
| **What** | What is acted on, decided, promised, or tracked? |
| **When** | What triggers it, and when does its effect begin or end? |
| **Where** | In which business context, channel, or jurisdiction does it apply? |
| **Why** | What goal, obligation, or policy explains it? |
| **How** | What is the current mechanism? If it changes, what still means the same thing? |

Prefer the smallest model that preserves the distinctions the business relies on.
A split earns its place when one concept can vary independently and that variation
changes a decision, responsibility, lifecycle, or obligation. Test a proposed
split against a simpler alternative using the same case.

For example, does `Pending approval` tell us who can act? Compare a single
request status with a request plus a review assignment. If a reviewer can lose
authority and someone else can take over while the request stays pending,
Who and When expose a lifecycle that the status alone cannot explain.

## Challenge boundaries and invariants together

Ask in both directions: **What unacceptable state does this model allow? What
legitimate case would the proposed invariant forbid?** State the candidate as
something that must always hold within a defined scope. Name the responsible
concept or cross-concept policy. An admission condition, branch rule, or success
guarantee is not necessarily an invariant.

In the approval case, suppose we propose at most one active assignment per
request and review stage. If parallel review is legitimate, ask whether the
business requires distinct review slots, whether exclusivity applies per slot,
or whether there is no exclusivity rule at all. A counterexample can narrow an
invariant, overturn it, or reveal a missing concept.

In chat, offer a working hypothesis and the case that best distinguishes the
alternatives. Ask the user the focused business question that would settle the
difference, and keep exploring what does not depend on the answer. Do not invent
rules, force a verdict each round, or test to a fixed scenario count.

## Confirm and hand off

Confirm the consequential boundaries and invariants with the user. Give
confirmed invariants stable `[INV-xx]` IDs, with their scope and owner. Use
`[RULE-xx]` for other confirmed rules downstream work must trace. Keep unresolved
choices explicit; do not hand off a model that depends on one as confirmed.

At a design handoff, use a Decision Card (<= 15 lines):

> **Verdict:** <Recommended boundaries and why they matter>
> **Guarded Invariants:** `[INV-01]` <Rule, scope, and owner>
> **Impact & Trade-off:** <Case that distinguishes the strongest alternative>
> **Next:** `[1] Approve & proceed to software-design` | `[2] Explore a disputed case` | `[3] Adjust the model or request persistence`

If the request already authorizes end-to-end delivery, `[1]` transitions directly
to `software-design`. Approved local behavior changes that need no new design
can go to `implement`. Keep the model in chat unless persistence is explicitly
requested; on `[3]` or explicit persistence, update the authoritative module doc
(`docs/modules/<mod>.md`) in place using [model-template.md](assets/model-template.md),
stating each fact once without task change logs.

## References

| Condition | Reference |
| --- | --- |
| Business facts, decisions, history, or commitments must persist over time | [information-and-retention.md](references/information-and-retention.md) |
| User requests persisting the confirmed model to disk | [model-template.md](assets/model-template.md) |

