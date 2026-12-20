# Minimal Domain Modeling

**Agent Skills for the software development lifecycle, from clarifying business
intent to reviewing what changed.**

Carry the same business decision from the first conversation through design,
code, tests, and docs. Separate business concepts before choosing technical
structures, and keep the link between a confirmed rule and the code that
enforces it.

## Lifecycle

```mermaid
graph LR
    A["Clarify intent"] --> B["Design"]
    B --> C["Implement and verify"]
    C --> D["Review changes"]
    D --> E["Sync docs"]
```

## Choose a skill

| Lifecycle stage | Skill | Responsibility and outcome |
| --- | --- | --- |
| Clarify intent | [minimal-domain-modeling](skills/minimal-domain-modeling/SKILL.md) | Compare candidate abstractions using business scenarios; confirm concept boundaries, invariants, and their owners. |
| Diagnose existing code (when considering a refactor) | [code-structure-review](skills/code-structure-review/SKILL.md) | Use caller and change evidence to recommend where to refactor or what to leave alone, without deciding final interfaces. |
| Design the user experience (when UI is involved) | [ui-design](skills/ui-design/SKILL.md) | Refine layout and interactions through a preview or UI spec; flag new contract needs without changing business rules. |
| Design the software | [software-design](skills/software-design/SKILL.md) | Turn confirmed behavior into module boundaries, public interfaces, and failure contracts; plan migration where needed. |
| Implement & verify | [implement](skills/implement/SKILL.md) | Write code and tests within established or approved contracts; verify observable behavior. |
| Review changes | [semantic-diff](skills/semantic-diff/SKILL.md) | Explain what changed, whom it affects, and what risks remain; propose a commit message. |
| Sync & maintain docs | [documentation-management](skills/documentation-management/SKILL.md) | Sync authoritative docs, audit disagreements, and close temporary handoffs without treating current code as business intent. |
| Across all stages | [communication-policy](skills/communication-policy/SKILL.md) | Make conclusions, evidence, and uncertainty clear without taking over business or technical decisions. |

**Start where the decision is blocked.** Model unclear business rules, design
new technical contracts, or go straight to implementation for a requested change
within existing contracts. A design or review request alone does not authorize
code changes.

For example, confirm `[INV-01]`: each review slot has at most one active
assignment. Give an operation responsibility for enforcing it, test that a
second active assignment is rejected, and explain in the diff whether the
change preserves or revises the rule.

## Get Started

With Node.js, npm, and Git available, install the skill you need from your
target project's root:

```sh
npx skills add hancuke/minimal_domain_modeling --skill minimal-domain-modeling
```

Select your target agent during installation, then use its invocation mechanism
to load the skill. For an unclear requirement, ask:

> Reviewers can change before a request is decided. Compare ways to model that
> relationship using reassignment and parallel review. Help me identify what
> must always hold. Don't write code yet.

For a bounded change, install and start with `implement` instead:

> Show the existing assignment expiry time on the review screen. Use the
> current API and leave assignment behavior unchanged.

Installation does not guarantee automatic activation. See
[installation and activation](docs/installation.md) for standalone and
cross-skill setups, [persistent communication policy](docs/installation.md#activate-communication-policy-after-installation)
for `AGENTS.md` configuration, or [maintaining](docs/maintaining.md) for repository
and authoring guidance.
