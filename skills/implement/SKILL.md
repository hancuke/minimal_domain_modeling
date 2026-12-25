---
name: implement
description: Implement approved software designs or bounded code changes (including test-first TDD loops). Preserve module boundaries, separate business intent from technical mechanisms, and interrupt only on contract/test tripwires.
---

# Implement

Execute approved designs or bounded changes autonomously within established
seams. Keep business operations separate from technical I/O, and interrupt the
developer **only** when a boundary or test tripwire fires.

## Output Protocol (Autonomous Progress + Tripwire Card)

- **Normal execution (silent & compact):** Align once on `Code Placement Map` (or `Slice Backlog` in TDD mode) if creating multi-responsibility code, then execute autonomously and emit single-line progress:
  > `[1/3] ✓ Empty cart checkout rejected (semantic red -> green)`
- **Tripwire fired (stop immediately):**
  > ⚠️ **Tripwire: <Unapproved Design / Design Drift / Test Immutability>**
  > **Expected Contract:** <Agreed seam or `[INV-xx]`> · **Observed Conflict:** <What broke>
  > **Impact:** <Callers/files affected>
  > **Next:** `[1] Route the conflict to the owning skill` | `[2] Adjust locally if all contracts and frozen assertions still hold` | `[3] Inspect conflict lines`

For `[1]`, take any missing, disputed, or changing business rule to
`minimal-domain-modeling`. Take missing design approval or changes to public
interfaces, dependency direction, or failure behavior to `software-design`.
If a frozen test exposes a conflict, inspect the assertion and route the
underlying contract question; do not weaken the test to proceed.

## Contract

| Clause | Rule |
| --- | --- |
| **Inputs** | Approved software design, or bounded change with established contracts/conventions. |
| **Refuse & Redirect** | Refuse coding without an implementation request or missing required design approval. Refuse redesigning public seams or inventing `[INV-xx]` rules (`software-design` / `minimal-domain-modeling`). |
| **Handoff Targets** | Public seam, dependency direction, or failure-contract changes ➔ `software-design`. Missing, disputed, or changing business rules ➔ `minimal-domain-modeling`. |
| **Tripwire Gates** | 1. **Unapproved Gate:** Missing required design approval ➔ redirect to `software-design`.<br>2. **Design Drift Gate:** Code discovery forces public seam / `[INV-xx]` change ➔ stop with Tripwire Card.<br>3. **Test Immutability (TDD):** Never weaken frozen assertions to pass. |
| **Scope** | Private helpers, local loops, naming, and test fixtures are strictly autonomous. Do not create duplicate handoff docs. |

## Decision Rules

| Context / Tension | Do (Good) | Avoid |
| --- | --- | --- |
| **Intent vs. mechanism** | `orders/place-order.ts` coordinates `pricing-policy.ts` and `order-store.ts`; `postgres-order-store.ts` owns SQL. | Put `placeOrder`, pricing, and SQL queries in `order-service.ts` as private helpers. |
| **Placement & cohesion** | Group capabilities under `orders/`; keep cohesive pure helpers with their owner. | Scatter logic across global `services/`, `repositories/`, `utils/`, or empty facades. |
| **Seam integrity** | Expose `placeOrder` with typed business errors; hide transaction steps behind storage seams. | Expose low-level persistence steps or leak provider error codes to callers. |
| **TDD & testing** | Test observable behavior through public seams with minimal fixtures and literal expectations. | Mock internal collaborators, mirror production math in assertions, or backfill tests after bulk coding. |

## Flow & Verification

1. **Validate contract & map placement:** Confirm design approval and check existing callers/tests against assumptions. Present a concise `Code Placement Map` (and `Slice Backlog` if working test-first) only for multi-responsibility changes.
2. **Execute autonomously:** Implement the smallest coherent change (or run [tdd-loop.md](references/tdd-loop.md) for test-first work). Stop only if a Tripwire fires.
3. **Verify behavior & boundaries:** Run tests, type-checks, and linters; inspect actual imports to confirm zero SQL/protocol leaks into business entry points. If public/external entrypoints (API, CLI, schema, or env vars in `README.md`) changed, sync those entrypoint docs (leave internal module details to code and types); if executing from a temporary `docs/handoffs/<task>.md`, delete or archive it on completion. Report changed files, check outputs, and any unverified limits.

## References (Test-First Mode)

| Condition | Reference |
| --- | --- |
| Working test-first or reproducing bugs via Red-Green-Refactor | [tdd-loop.md](references/tdd-loop.md) |
| Isolating external networks/storage without mocking internals | [mocking.md](references/mocking.md) |
| Examples across 3 test contract tiers and anti-tautology checks | [tests.md](references/tests.md) |

