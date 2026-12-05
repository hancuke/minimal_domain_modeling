---
name: documentation-management
description: Organize docs by responsibility, sync outdated docs after code or rule changes, close out temporary handoffs, and audit stale or conflicting docs without replacing domain modeling or design.
---

# Documentation Management

Keep one authoritative source of truth per fact, separate intent from live
behavior, and ensure every temporary handoff file exits after implementation.

## Output Protocol (Artifact-First Card <= 15 lines)

> **Baseline:** <Change / diff / doc root inspected>
> **Action List (Top-3):**
> 1. `<path>` — `[REQUIRED / CONFLICT / STALE TEMP]` <Concrete mismatch & action>
> 2. `<path>` — `[REVIEW / OUTDATED]` <Concrete mismatch & action>
> **Next:** `[1] Apply recommended updates / closeout` | `[2] Drill down in chat (full inventory & evidence)` | `[3] Defer or escalate conflict`

## Contract

| Clause | Rule |
| --- | --- |
| **Inputs** | Placement request (`Organize`), change/`git diff` (`Sync`), or doc root (`Audit`). |
| **Refuse & Redirect** | Refuse inventing business rules (`minimal-domain-modeling`), designing architecture (`software-design`), deriving requirements solely from code, or rewriting history to hide drift. |
| **Handoff Targets** | Missing/conflicting rules ➔ `minimal-domain-modeling`. Boundary changes ➔ `software-design`. Code-fix needed ➔ `implement`. |
| **Stop Gates** | 1. **Conflict Gate:** Code, requirements, and design contradict ➔ stop with evidence.<br>2. **Structural Gate:** Stop before moving/deleting files (`Organize`) or applying bulk `Audit` fixes. |
| **Delivery** | `Audit` is strictly read-only. Never mark uninspected files `[NO CHANGE]`. |

## Taxonomy & Ownership

| Type | Answers | Location / Rule |
| --- | --- | --- |
| **Requirements** | What *should* the system do? | `docs/modules/<mod>/` — authoritative for current rules; update in place on approval. |
| **Design / ADR** | How do we *intend* to build / *Why*? | `docs/architecture/` or `decisions/ADR-xxx.md` (mark `Superseded`, never rewrite history). |
| **System Docs** | How does it *actually* work now? | Derive API/schema refs from code; never update before code ships. |
| **Handoffs** | Cross-session execution contract | `docs/handoffs/<task>.md` (`status: draft\|approved\|in_progress\|implemented`); **delete/archive on completion**. |

## Decision Rules & Modes

| Mode | Focus & Rules |
| --- | --- |
| **Organize** | Reuse existing structure; create `modules/<mod>/` only for independently evolving capabilities. Link instead of copying. |
| **Sync** | Inspect diff ➔ classify docs `[REQUIRED]` / `[REVIEW]` / `[CONFLICT]` / `[NO CHANGE]` (only after reading!) ➔ promote/archive/delete completed handoffs. |
| **Audit** | Read-only scan for `[OUTDATED]`, `[DUPLICATE]`, `[CONFLICT]`, `[BROKEN REF]`, `[STALE TEMP]`. Present Top-3 findings and wait for approval. |

