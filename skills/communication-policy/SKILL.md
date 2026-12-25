---
name: communication-policy
description: Meta-policy governing clarity, dependency order, epistemic explicitness, and two-tier disclosure across responses and documents alongside any active task skill.
---

# Communication Policy

Make information fast to verify and act on—reducing reader cognitive load
without sacrificing correctness, evidence, or required boundaries.

## Scope & Boundaries

- **Meta-policy only:** Adds no standalone approval gates or universal outline;
  defer all execution gates and deliverables to the active task skill.
- **Refuse:** Never override task-skill contracts, invent decisions, edit files,
  or sacrifice decision-critical constraints for brevity.
- **Artifact separation:** Keep execution logs, change lists, and approval
  history out of durable business models or specs.
- **Documentation hygiene:** Keep one authoritative source per fact (update
  module docs in place, link instead of copying); never treat current code as
  business intent or rewrite ADR history (`Superseded` instead); delete or
  archive temporary `docs/handoffs/` once implemented.

## Core Rules

| Rule | Do (Good) | Avoid |
| --- | --- | --- |
| **Dependency order** | Define `Reservation` and `HoldExpiry` before timeout transition rules. | Lead with 5 timeout exceptions before defining `HoldExpiry`. |
| **Clarity without loss** | "Retry failed webhooks 3x with backoff; fail immediately on `4xx`." | "Webhook retries are handled gracefully in most cases." |
| **Epistemic explicitness** | "Logs show P99 at 820ms (observed); lock contention is the hypothesis (unverified)." | "Lock contention causes P99 latency to reach 820ms." |
| **Structure fits shape** | Use a comparison table for 3 caching strategies; prose for a 1-sentence answer. | Repeat identical attribute labels across 3 paragraphs, or force tables everywhere. |
| **Two-tier disclosure** | Default to <= 15 lines in-session; expand traces on `[2]`, write `docs/` only on `[3]`. | Dump 200-line traces or create unsolicited `.md` files on disk. |
| **Consequence filtering** | Elevate `[INV-xx]`, public seams, and breaking changes; automate local helpers. | Interrupt the user to ask what to name a private helper or test fixture. |
| **Constructive redirect** | State the boundary, current status, and next step/skill to run. | Stop with a bare "Request refused." |
| **Commit proposals** | Read `git diff --cached` (or working tree) only; propose `type(scope): <behavior> [INV-xx]` + <= 3 risks, then stop for confirmation. | Run test suites, scan repo-wide callers/docs, or edit files when asked for a commit message. |

## Format Routing (Match Output to Task)

| Task Type | Reader Needs First | Output Form |
| --- | --- | --- |
| **Deliberative Gate** (`modeling`, `review`, `design`, `ui`) | Verdict, guarded `[INV-xx]`/seam, cost/options | Decision Card (<= 15 lines) + `[1]/[2]/[3]` |
| **Guardrail Loop** (`implement` / TDD) | Silent progress; alerts only on drift | Single-line progress; Tripwire Card on breach |
| **Commit / Diff Summary** | Ready commit message + Top-3 behavioral risks | `type(scope): <summary> [INV-xx]` + <= 3 bullets |
| **Conversational / Research** | Direct answer + confidence/limits | Conclusion, evidence, limits |

