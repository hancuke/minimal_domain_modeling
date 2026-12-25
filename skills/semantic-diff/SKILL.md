---
name: semantic-diff
description: Distill code diffs into capability deltas, [INV-xx] shifts, blast radius, and ready-to-run commit messages using deterministic diff analysis.
---

# Semantic Diff

Turn raw `git diff` output into high-signal behavioral meaning and a ready
commit proposal. Lead with the artifact and Top-3 risks—skip line-count noise.

## Output Protocol (Artifact-First Card <= 15 lines)

> **Proposed Commit:** `<type>(<scope>): <capability/behavior summary>`
> **Top-3 Shifts & Risks:**
> 1. `[INV-xx]` / Behavior: <What changed + caller impact>
> 2. Blast Radius (`<file:line>`): <Public seam change or doc drift>
> 3. Risk / Verification: <Flagged risk (swallowed error, weakened test) or test status>
> **Next:** `[1] Commit with this message` | `[2] Drill down in chat (full behavioral delta)` | `[3] Adjust message, sync affected docs, or close handoffs`

## Contract

| Clause | Rule |
| --- | --- |
| **Inputs** | `git diff`, commit range, branch ref, or staged/unstaged changes (auto-detected). |
| **Refuse & Redirect** | Refuse editing source code (`implement`) or deriving unconfirmed business rules solely from code (`minimal-domain-modeling`). |
| **Handoff Targets** | Architectural leak ➔ `software-design`. Unconfirmed or conflicting business rules ➔ `minimal-domain-modeling`. |
| **Stop Gate** | Stop after presenting the Artifact-First Card; execute `git commit` only on `[1]`, and sync affected docs / close completed `docs/handoffs/` only on `[3]` (or explicit request). |
| **Delivery** | In-session default; never create unsolicited disk files. On `[3]`, update authoritative module/entrypoint docs in place and delete/archive completed `docs/handoffs/`. |

## Decision Rules

| Context / Tension | Do (Good) | Avoid |
| --- | --- | --- |
| **Empirical baseline** | Run `python3 scripts/analyze_diff.py [args]` first for seams & risk flags. | Guess or manually count diff hunks without running the script. |
| **Commit framing** | `feat(order): refund balance synchronously on cancellation [INV-02]` | `fix: update lines 40-52 in OrderService.ts` |

## Flow

1. Run `python3 scripts/analyze_diff.py [git-diff-args]` from the skill directory to extract categorized files, modified symbols, and risk heuristics.
2. Synthesize capability delta, `[INV-xx]` shifts, public seam blast radius, doc drift (affected `docs/modules/`, entrypoint docs, or completed `docs/handoffs/`), and verification gaps.
3. Present the Artifact-First Card (<= 15 lines, <= 3 items) and stop for confirmation. On `[3]`, sync confirmed doc updates in place and delete or archive completed temporary handoffs.

