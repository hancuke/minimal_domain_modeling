---
name: semantic-diff
description: Distill code diffs into high-level semantic shifts and semantic commit messages using deterministic diff analysis. Focuses on capability deltas, invariant shifts, blast radius, and latent risks without syntactic noise.
---

# Semantic Diff

Turn raw code diffs into high-level behavioral, architectural, and business meaning.
Uses a deterministic script to isolate noise and extract structural facts, leaving
only high-level semantic synthesis and commit preparation for the model.

## Contract

- **Required inputs:** A `git diff`, commit range, branch reference, or staged changes
  (defaults to auto-detecting staged or unstaged changes).
- **Non-goals (refuse):** Refuse modifying or refactoring source code (refer to `implement`).
  Refuse forced documentation edits or workflow ceremonies.
- **Handoff targets:**
  - Hand off documentation updates to `documentation-management` on demand.
  - Hand off unconfirmed business rules to `minimal-domain-modeling`.
  - Hand off architectural leaks to `software-design`.
- **Mandatory approval gate:** Stop after presenting the **Semantic Diff Decision Packet**
  (< 15 lines) containing the proposed semantic commit message and bounded choices:
  `[1] Commit changes with proposed semantic message (in-session)` |
  `[2] Drill down in chat (inspect full behavioral delta & edge cases)` |
  `[3] Adjust commit message, or trigger documentation sync on demand`.

## Principles

- **Deterministic extraction first, semantic synthesis second:** Always run the
  included script (`scripts/analyze_diff.py`) first to parse categories, seams,
  and heuristic risks deterministically. Never guess or manually count diff statistics.
- **Behavior and capability over line noise:** Focus on what callers can now do,
  how business invariants (`[INV-xx]`) shifted, and what public seams changed.
  - **Good:** `feat(order): refund balance synchronously on cancellation [INV-02]`
  - **Avoid:** `fix: update lines 40-52 in OrderService.ts and fix error handling`
- **Zero-ceremony default:** Deliver immediate clarity and a ready-to-run commit
  proposal. Do not create disk artifacts or trigger external tasks unless explicitly requested.

## Workflow

### 1. Run deterministic diff analyzer
Execute the deterministic analyzer script from the skill directory:
```bash
python3 scripts/analyze_diff.py [git-diff-args]
```
Review the structured output: categorized files (Seams, Core, Infra, Tests, Docs),
modified symbols, and flagged risk heuristics.

### 2. Synthesize semantic delta
Translate the deterministic inventory into high-level meaning:
- **Capability Delta:** What new operations or features were added or removed?
- **Behavior & Invariant Shift:** How did business logic, rules, or `[INV-xx]` change?
- **Blast Radius & Risks:** Check public seam modifications and script-flagged risks
  (swallowed errors, removed assertions, missing rollbacks).

### 3. Deliver Decision Packet & Commit Proposal
Present the in-session Decision Packet (< 15 lines) and stop for user review:
```text
[Phase Compass]   [Code Changes: 📦 Analyzed] ➔ [Semantic Diff: ⏳ Review Ready] ➔ [Commit/Handoff: ⏸ Pending]
[Commit Proposal] <type>(<scope>): <intent summary grounded in capability/behavior>
[Delta Summary]   <1-2 sentences summarizing capability & behavioral change>
[Top-3 Leverage]  1. [INV-xx] / Behavioral Shift: <What changed + caller impact>
                  2. Blast Radius & Seams: <Public contract/seam change + caller impact>
                  3. Latent Risk: <Unhandled edge case, failure mode, or performance risk>
[Verification]    <How tests validate the delta, noting any weakened assertions or gaps>
[Bounded Choices] [1] Commit changes with proposed semantic message (in-session)
                  [2] Drill down in chat (inspect full behavioral delta & edge cases)
                  [3] Adjust commit message, or trigger documentation sync on demand
```

## Verification

- **Script execution:** Script output was obtained and used as the empirical ground truth.
- **High-signal brevity:** Decision Packet is strictly under 15 lines; surfaces at most top-3 leverage points.
- **Commit discipline:** Commit is executed only upon explicit user confirmation of `[1]`; source code is never edited.
