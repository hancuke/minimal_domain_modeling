---
name: tdd
description: Test-driven development engine for AI agents. Use when implementing features or fixes test-first, reproducing bugs via failing tests, or executing verified red-green-refactor loops. Enforces test immutability, seam-based behavior verification, and physical red confirmation before writing code.
---

# Test-Driven Development

Test-Driven Development (TDD) turns approved design contracts and business rules
into executable physical constraints through a disciplined **Red → Green → Refactor**
vertical slice loop.

This skill is the execution standard for test-first implementation. It defines
contract protection tiers, hard approval gates against agent assertion-weakening,
and concrete rules to eliminate implementation-coupled and tautological tests.

## Contract

- **Required inputs:**
  - An approved software design with minimal interfaces and placement from
    `software-design` or `implement`;
  - Or confirmed business rules, invariants, or scenarios from
    `minimal-domain-modeling`;
  - Or an established bug reproduction scenario with clear expected behavior.
- **Non-goals (refuse):**
  - Refuse testing without pre-agreed public seams or against arbitrary internal
    implementation details.
  - Refuse horizontal bulk testing (writing all tests first, then all code) and
    test-after bulk coding (writing implementation first, then backfilling tests).
  - Refuse testing private methods, internal collaborator interactions, or
    asserting on internal call sequences and counts.
  - Refuse modifying or weakening existing test assertions when an implementation
    fails to pass.
- **Handoff targets:**
  - Return material changes to module boundaries, interfaces, dependency
    direction, or failure semantics to `software-design`.
  - Return missing or contradictory business rules to `minimal-domain-modeling`.
  - Hand off whole-module structural assessment and cross-boundary hygiene to
    `code-structure-review`.
- **Mandatory approval gates (must stop):**
  - **Seam & Protection Gate:** Before writing any test, establish a concise
    **Slice Backlog** (3–5 vertical slices, business intent only) and present a
    **Decision Packet** (Phase Compass, Slice Backlog, Seam, Protection Tier, and Given-When-Then
    scenario). Provide bounded choices (`[1] Approve & execute slice loop`, `[2] Adjust seam or scenario in chat`,
    `[3] Reorder slices`). Confirm unestablished seams or ambiguous tiers with the user before proceeding.
  - **Real-Red Verification Gate:** After writing a failing test, physically
    execute the test runner. Verify **Semantic Red** over mere structural failure:
    the failure message must be an assertion failure or handled domain exception
    demonstrating the missing business behavior, not an unhandled syntax error,
    import failure, or unexpected `TypeError: undefined is not a function`.
  - **Test Immutability Gate:** Once a test is confirmed red and execution
    advances to implementation, the test code is frozen. The agent must never
    alter assertions, loosen thresholds, or skip tests to make the implementation
    pass. If a test flaw is discovered, stop and present a Decision Packet explaining
    the exact flaw, recommended fix, and bounded choices before altering the test.

## Principles

- **Seams over internals:** Verify observable behavior through public module
  interfaces. Internal classes, helpers, and state storage may be rewritten
  completely without breaking tests.
  - **Good:** Call `checkout(cart, payment)` and assert the returned order status
    is `confirmed`.
  - **Avoid:** Mock `paymentProcessor.charge` and assert that it was called once
    with specific internal arguments.
- **Tracer bullets over horizontal slicing:** Implement one vertical slice at a
  time: one seam, one failing test, minimal passing code, and immediate local
  cleanup. What each cycle teaches guides the next slice. Maintain a compact
  **Slice Backlog** (3–5 items) to keep scope bounded and progress visible.
  - **Good:** Write one test for empty cart rejection, make it pass, clean up,
    then write the test for single-item checkout.
  - **Avoid:** Generate 20 test cases covering the entire checkout workflow upfront
    against imagined internal components before implementing anything.
- **Zero fixture noise (minimal data):** Populate only the properties and state
  directly relevant to the behavior being asserted. Hide unrelated boilerplate
  behind defaults or factories to keep causal relationships immediately readable.
  - **Good:** `{ cart: [{ price: 10 }], payment: validPayment }` when testing price calculation.
  - **Avoid:** Specifying 20 irrelevant user/item metadata fields (`avatarUrl`, `zipCode`, `tags`)
    that distract from the rule under test.
- **Every test protects an explicit contract:** Classify each test into one of
  three quality tiers:
  1. *Business Invariants & Rules:* Human-owned truths that cannot be violated
     (e.g., an order cannot be paid twice).
  2. *System Properties:* Reliability and consistency guarantees under stress
     (e.g., idempotency, concurrency safety, rollback on partial failure).
  3. *Implementation Constraints:* Local technical correctness of complex
     algorithms, parsers, and data adapters.
  - **Good:** Name and structure the test around a domain invariant: `test("cancelled order cannot be shipped")`.
  - **Avoid:** Write generic structure-checking tests that verify property bags or
    trivial getters/setters solely to increase coverage.
- **Independent ground truth (anti-tautology):** Expected values must come from
  known literals, specifications, or worked examples. A test must never mirror
  the production algorithm to calculate expected results.
  - **Good:** `expect(calculateDiscount(cart)).toBe(15.00)` using a worked example.
  - **Avoid:** `expect(calculateDiscount(cart)).toBe(cart.items.reduce(...) * rate)`.
- **Micro-refactor in the green zone:** Refactoring is an immediate step in the
  loop, not a deferred chore. Eliminate local code smells, dead branches, and
  obscure names while all tests are green. Structural changes crossing module
  boundaries remain subject to the *Design drift gate*.
  - **Good:** Extract a pure mathematical calculation from an entry-point function
    immediately after its test passes.
  - **Avoid:** Leave duplicated logic and unclear variable names in place with a
    plan to "refactor later during review".

## Workflow

### 1. Identify seam, slice plan, and target contract
- Inspect the approved design or reproduction request. Establish or update the
  **Slice Backlog** (3–5 vertical slices, business intent only).
- Select the next uncompleted slice.
- Define the public seam (API entry point or module boundary).
- Select the dependency substitution strategy per [mocking.md](mocking.md):
  isolate external networks or storage only; do not mock internal components.
- State the protection tier (Business Invariant, System Property, or
  Implementation Constraint).
- Present the **Decision Packet & Slice Summary**:
  ```text
  [Phase Compass]  [Implement: ⏳ TDD Loop] ➔ Slice 1/3
  [Slice Backlog]  1. [ ] Empty cart checkout rejected (Current)
                   2. [ ] Single item checkout confirmed
                   3. [ ] Order already paid error [INV-01]
  [Public Seam]    `payOrder(orderId, payment)` protecting Tier 1 [INV-01]
  [Given-When-Then]- Given: An order in 'paid' status
                   - When:  `payOrder` is called again
                   - Then:  Throws `OrderAlreadyPaidError`; no new transaction
  [Bounded Choices][1] Approve & run Red ➔ Green ➔ Refactor loop
                   [2] Drill down in chat (adjust Given-When-Then or seam)
                   [3] Reorder slice backlog
  ```
- *Intermediate deliverable:* Decision Packet with Slice Backlog and declared seam.
- *Stopping condition:* The seam and protection goal are unambiguous; the
  Seam & Protection Gate is satisfied.

### 2. Red Phase: Author test and verify physical failure
- Author a single, focused test case asserting expected observable behavior
  per [tests.md](tests.md) using minimal fixtures.
- Run the test suite via the project's test command.
- Inspect the output: confirm **Semantic Red** (the failure is an explicit
  assertion error or missing domain exception expressing absent behavior, not a
  syntax error, import failure, or unintended `TypeError: undefined is not a function`).
- Freeze the test file under the *Test Immutability Gate*.
- *Intermediate deliverable:* Executed failing test with confirmed semantic failure log.
- *Stopping condition:* Real-Red Verification Gate passes; failure proves the
  test is sensitive to the missing capability.

### 3. Green Phase: Implement minimal passing code
- Write only enough production code to satisfy the failing test.
- Resist adding speculative edge cases, parameter configurations, or helper
  methods not required by the current test.
- Run the test suite and confirm it turns green without breaking existing tests.
- *Intermediate deliverable:* Passing test suite and minimal code diff.
- *Stopping condition:* All relevant tests pass; no extra untested logic exists.

### 4. Refactor & Clean-up Phase
- While tests are green, perform local refactoring:
  - Improve variable and helper naming to express domain intent.
  - Remove duplication and consolidate branching.
  - Ensure technical mechanics (e.g. SQL, serialization) do not leak into
    business workflow functions.
- **Prune and consolidate tests:** If higher-tier business invariant tests fully
  subsume early, low-tier scaffolding or trivial boundary tests, prune the redundant
  scaffolding tests while keeping domain contracts intact.
- Run the [tests.md](tests.md) quality checklist: remove redundant assertions,
  verify no tautological checks, remove fixture noise, and confirm no internal mocks were introduced.
- Re-run tests to verify that behavior is preserved.
- Mark the current slice `[x]` in the Slice Backlog.
- *Intermediate deliverable:* Clean, cohesive code, lean test suite, and verified green status.
- *Stopping condition:* Code is clean, tests pass without warnings, ready for
  the next vertical slice.

## Verification

### Observable evidence
- Slice Backlog progression (e.g. 1 of 3 complete, 2 of 3 complete).
- 10-Second Cognitive Summary Card for each completed vertical slice.
- Physical terminal execution logs showing both:
  1. The initial Semantic Red failure message demonstrating missing behavior.
  2. The subsequent Green passing status.
- Unified diff showing:
  - The focused test verifying behavior via public seams with minimal fixtures.
  - The minimal production implementation strictly bounded by the test.
  - No assertion tampering in frozen tests.

### Validation criteria
- **Seam integrity:** Tests interact strictly through public interfaces; zero
  mocking of internal collaborators or access to private properties.
- **Contract protection:** Every test maps to a declared Business Invariant,
  System Property, or Implementation Constraint.
- **Cognitive clarity:** Minimal fixture noise; tests state business causality directly.
- **Suite leanliness:** Subsumed intermediate scaffolding tests pruned; no tautological checks.
- **Immutability compliance:** Test expectations were not downgraded, relaxed, or
  bypassed to accommodate implementation difficulties.
- **Anti-tautological ground truth:** All expected values are fixed literals or
  independent specifications, not dynamically computed by mirroring production logic.

## References

| Condition | Reference |
| --- | --- |
| System boundaries, dependency injection, and test doubles | [mocking.md](mocking.md) |
| Concrete examples across 3 contract tiers and anti-patterns | [tests.md](tests.md) |
| Dependency classification (In-process, Local-substitutable, Remote, True external) | [dependencies-and-verification.md](../code-structure-review/references/dependencies-and-verification.md) |
| Concurrency, idempotency, retries, and error semantics | [error-semantics.md](../code-structure-review/references/error-semantics.md) |

