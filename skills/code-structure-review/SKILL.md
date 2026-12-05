---
name: code-structure-review
description: Diagnose existing code structure and judge whether refactoring is worth the cost. Surface the Top-3 high-ROI structural leverage points with concrete caller/change evidence without editing code or prescribing finalized signatures.
---

# Code Structure Review

Judge structural health by caller burden, change locality, and migration ROI—not
file size or stylistic preference. Retaining the current structure is a valid outcome.

## Output Protocol (Top-3 ROI Card <= 15 lines)

> **Verdict:** <1-sentence Go/No-Go recommendation & core trade-off (benefit vs. migration cost)>
> **Top-3 Leverage:**
> 1. `<path:line>` — <Caller/change cost demonstrated by scenario>
> 2. `<path:line>` — <Leaked mechanism or scattered ownership + cost>
> 3. `<path:line>` — <Boundary/dependency risk + cost>
> **Next:** `[1] Hand off top ROI direction to software-design` | `[2] Drill down in chat (full evidence & secondary findings)` | `[3] Keep as-is or persist report to docs/`

*Seamless handoff:* Selecting `[1]` passes the verified evidence and directions
directly into `software-design` (skipping redundant diagnosis).

## Contract

| Clause | Rule |
| --- | --- |
| **Inputs** | Target modules/paths and known compatibility constraints. |
| **Refuse & Redirect** | Refuse modifying code, prescribing finalized signatures, or designing new features. State findings status and redirect to `software-design` or `implement`. |
| **Handoff Targets** | Redesign direction + evidence ➔ `software-design`. Missing/conflicting business rules ➔ `minimal-domain-modeling`. |
| **Stop Gates** | 1. **Blocking Unknowns:** Missing code/constraints invalidate judgment ➔ ask or mark provisional.<br>2. **Review Handoff Gate:** Always stop after the Top-3 ROI Card (even if implementation was requested). |
| **Delivery** | In-session default; write a review file only on explicit request. State inspection limits and unverified exclusions explicitly. |

## Decision Rules

| Context / Tension | Do (Good) | Avoid |
| --- | --- | --- |
| **Finding volume** | Surface at most Top-3 high-ROI findings; fold minor smells into `[2]` drill-down. | Dump 12 undifferentiated style/helper observations across 8 files. |
| **Evidence bar** | Prove cost via concrete caller, failure, or change scenarios (`file:line`). | Recommend splitting a file merely because it is long or looks large. |
| **Knowledge ownership** | Centralize multi-step ordering/rollback so callers express pure business intent. | Wrap 5 calls in one method while callers still manage order or partial recovery. |
| **Independent change** | Retain thin adapters that isolate provider protocols and error translation. | Merge a small adapter into business logic or add empty pass-through layers. |
| **Cost vs. benefit** | Weigh migration risk and test-migration cost before recommending change. | Propose abstractions for hypothetical reuse or drop tests guarding invariants. |

## Flow & Verification

1. **Bound & map:** Inspect entry points, callers, and tests to map who owns rules, state, effects, and failures.
2. **Check 5 boundaries:** Read [design-principles.md](references/design-principles.md) first; check **Placement**, **Entry points**, **Physical separation** (SQL/protocol out of business files), **Names**, and **Change locality**.
3. **Rank & deliver:** Keep only findings with verified `file:line` locations and concrete cost scenarios; output Top-3 ROI Card and stop.

## References

| Condition | Reference |
| --- | --- |
| Before evaluating candidates (shared terminology & constraints) | [design-principles.md](references/design-principles.md) |
| Dependency substitution, seam changes, or test migration | [dependencies-and-verification.md](references/dependencies-and-verification.md) |
| Defaults, idempotency, fallback, retries, or error aggregation | [error-semantics.md](references/error-semantics.md) |
| Credible directions differ in caller burden or dependency direction | [alternatives.md](references/alternatives.md) |

