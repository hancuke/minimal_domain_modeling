# Minimal Domain Modeling

**Logical design first. If you haven't decided what to build, don't start
implementing it.**

## Core Philosophy

**The fundamental problem in software design is managing complexity.**

Complexity makes systems hard to understand and modify. The goal is to minimize complexity through:
- Strategic (not tactical) programming
- Deep modules with simple interfaces
- Information hiding
- Eliminating special cases and exceptions
- Good names and obvious code
- Clear abstractions


Use AI to clarify intent, expose tradeoffs, and produce information-dense outputs
that help you make decisions, not simply generate more code.

Establish the business concepts, responsibilities, rules, and intended behavior
before choosing technical structures. If these are already clear, proceed without
unnecessary modeling.

This repository provides portable Agent Skills for that work, from clarifying
business meaning to designing software and implementing agreed changes.

## Choose by Decision Bottleneck

Pick the entry point matching your current decision bottleneck—not a rigid pipeline.
Local changes with clear behavior and established contracts go straight to `implement`.

| Stage | Your Bottleneck / Question | Skill | Interaction Mode |
| --- | --- | --- | --- |
| **1. Clarify** | Business concepts are tangled, or `[INV-xx]` invariants are unclear | [minimal-domain-modeling](skills/minimal-domain-modeling/SKILL.md) | **Dialogue:** Compare models and challenge rules; confirm at design handoff |
| **2. Diagnose** | Existing code feels tangled—is refactoring worth the migration cost? | [code-structure-review](skills/code-structure-review/SKILL.md) | **Gate:** Stops with Top-3 ROI Card |
| **2. Design** | Need clean module boundaries, minimal public seams, and failure contracts | [software-design](skills/software-design/SKILL.md) | **Gate:** Stops with Seam Decision Card |
| **2. UI** | Need comparable UI layout options, hierarchy, and interaction states | [ui-design](skills/ui-design/SKILL.md) | **Gate:** Stops with Layout Options Card |
| **3. Build** | Contracts are clear—write code and tests (supports TDD red-green-refactor) | [implement](skills/implement/SKILL.md) | **Autonomous:** Single-line progress; interrupts only on drift/test tripwires |
| **4. Ship** | Distill code diffs into semantic shifts, risks, and commit messages | [semantic-diff](skills/semantic-diff/SKILL.md) | **Artifact:** Commit draft + Top-3 risks |
| **4. Sync** | Keep project docs aligned with code, or close out temporary handoffs | [documentation-management](skills/documentation-management/SKILL.md) | **Artifact / Gate:** Sync list; stops on conflicts |

*Background policy:* [communication-policy](skills/communication-policy/SKILL.md)
is designed to be mounted once in `AGENTS.md` (see [installation guide](docs/installation.md))
rather than invoked manually per task.

When the goal or consequential design decisions are unresolved, clarify them
before implementation. Design and review requests alone do not authorize code
changes.

## Get Started

With Node.js, npm, and Git available, run this from your target project's root:

```sh
npx skills add hancuke/minimal_domain_modeling --skill minimal-domain-modeling
```

Select your target agent during installation. Load the installed skill using
that agent's invocation mechanism, then provide your requirement. For example:

> Help me clarify this requirement before implementation. Identify the essential
> concepts, responsibilities, business rules, and unresolved decisions. Do not
> write code yet.
>
> Requirement: [describe the problem and desired outcome]

Installation does not guarantee automatic activation. See the
[installation guide](docs/installation.md) for activation, other skills and their
dependencies, global installation, and upgrades.

## Further Reading

- [Installation and activation](docs/installation.md)
- [Repository maintenance and authoring sources](docs/maintaining.md)
- [Skill authoring policy](docs/skill-policy.md)
