# Persistence and Boundaries

Use this reference when a design must persist business state, fulfill retention
obligations, protect `[INV-xx]` invariants under concurrency, or coordinate
external side effects. Translate confirmed retention obligations into storage
contracts; return unresolved retention or audit policies to
`minimal-domain-modeling`.

A sound business system must not only execute behavior correctly, but ensure
business facts are **reliably recorded, traceable, explainable, and
recoverable**.

## 1. Reliable Recording: Protect Invariants & Atomicity at the Seam

Memory is volatile and execution is concurrent. An in-memory check alone cannot
protect a persisted invariant.

- **Isolate business intent from storage mechanics:** Define a domain-facing
  store port (e.g., `AssignmentStore`) expressing what facts must be loaded or
  recorded. Keep SQL, ORM entities, and driver error codes inside the adapter.
- **Enforce `[INV-xx]` physically:** Pair domain validation with storage-level
  guards—transactions, unique constraints (e.g., partial unique index for one
  active assignment per slot), or conditional updates / optimistic version checks.
- **Separate atomic facts from external effects:** Commit the business decision
  and its required retention records within one atomic transaction. Never hold
  a database transaction open across external network calls (payment gateways,
  webhooks, emails). Record a pending obligation (e.g., outbox or explicit
  pending state) in the same transaction instead.

## 2. Traceability: Separate Current Snapshots from Immutable Facts

Updating a row in place overwrites history. Decide explicitly what is mutable
progress versus a durable business fact.

| Storage Shape | Appropriate When | Example |
| --- | --- | --- |
| **Mutable snapshot** | Only current progress matters; overwriting prior values loses no obligation. | Draft form fields, UI preferences. |
| **Append-only fact** | Past decisions, commitments, or authority changes must remain auditable. | Approval decisions, assignment history, ledger entries. |

- Preserve causal context (`actorId`, `occurredAt`, `correlationId` / source
  reference) on durable facts when accountability or ordering matters. Do not
  treat application logs as business history.
- Keep append-only storage targeted to facts with real retention obligations;
  do not introduce full Event Sourcing unless replay or temporal reconstruction
  across the whole lifecycle is justified.

## 3. Explainability: Freeze Decision Evidence at Decision Time

When a past outcome must be explained (eligibility, pricing, rejection,
approval), recalculating it later with today's rules produces false history.

- Persist **decision evidence** alongside the outcome: the relevant input
  snapshot observed at decision time, the rule/policy version or `[RULE-xx]`
  applied, and a structured reason or actor attribution.
- Avoid storing only a generic `status = FAILED` or `REJECTED` that forces
  engineers to reverse-engineer logs to understand why.

## 4. Recoverability: Design for Retries and Partial Completion

Networks fail, callers retry, and multi-step workflows can stop midway.

- **Idempotency at the boundary:** Persist an `idempotencyKey` (caller-supplied
  or semantically derived) within the **same atomic boundary** as the business
  fact so repeated requests return the original outcome without duplicating
  effects.
- **Explicit pending obligations:** When a state transition is accepted before an
  external effect completes (e.g., `CancellationAccepted` while refund is
  pending), persist the pending obligation and name its recovery owner
  (background worker, reconciliation job, or manual retry seam).
- **Never mask storage failure as absence:** Distinguish "record not found"
  from "storage unavailable or outcome uncertain." Surface technical failures
  and uncertain states so callers or recovery owners can act safely.

## Persistence Design Checklist

Before approving a design that touches storage, verify four questions:

1. **What must survive?** Which facts are mutable snapshots vs. append-only
   history, and what decision evidence must be frozen?
2. **What guards `[INV-xx]` under concurrency?** Which transaction boundary,
   unique constraint, or conditional write prevents conflicting writes?
3. **Where is the side-effect boundary?** Which effects commit atomically with
   the decision, and which become explicit pending obligations?
4. **How does it recover?** How are duplicate requests recognized, and who owns
   finishing interrupted work?
