# TDD Execution Loop (Red -> Green -> Refactor)

Use this test-first execution engine inside `implement` when building features
test-first or reproducing defects.

## Entry Alignment (Once per Batch)

Before writing the first test, establish a 3–5 item **Slice Backlog** (business
intent only), public seam, and dependency isolation strategy per
[mocking.md](mocking.md). Confirm unestablished seams once, then run slices
autonomously without per-slice stop gates.

## Autonomous Slice Loop

For each slice in the backlog:

1. **Red (Semantic Red):** Write one focused test against the public seam using
   minimal fixtures per [tests.md](tests.md) and independent ground-truth
   literals (never mirror production calculations). Run the test runner and
   confirm **Semantic Red**: an assertion failure or missing domain error, not a
   syntax/import/type error. Freeze the test under the **Test Immutability Tripwire**.
2. **Green (Minimal Code):** Write only enough production code to pass the
   failing test. Run the test suite to confirm green.
3. **Refactor (In the Green):** Clean up local names, duplication, and mechanics
   while tests stay green. Prune redundant scaffolding tests subsumed by
   higher-tier invariant tests (`[INV-xx]`). Re-run tests and emit one progress
   line: `[i/N] ✓ <slice intent> (semantic red -> green)`.

## Tripwires (Interrupt Only When Triggered)

- **Test Immutability Tripwire:** Never weaken, loosen, or skip a frozen test to
  make implementation pass. If a test flaw is found, stop with a Tripwire Card
  explaining the flaw and proposed fix before touching the test.
- **Stuck Loop Tripwire:** If 3 consecutive fix attempts fail to turn a test
  green, stop and report the blocker.
- **Design Drift Tripwire:** If passing the test requires altering a public
  seam or `[INV-xx]` invariant, escalate via `implement`'s Design Drift Gate.
