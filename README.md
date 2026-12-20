# Minimal Domain Modeling

**Agent Skills for the software development lifecycle, from clarifying business
intent to reviewing what changed.**

Carry the same business decision from the first conversation through design,
code, tests, and docs. Separate business concepts before choosing technical
structures, and keep the link between a confirmed rule and the code that
enforces it. Domain modeling is the semantic starting point, not a mandatory
step: if the rule is clear and the change stays within existing contracts,
start with `implement`.

## Lifecycle

Start where the next decision is blocked. Solid arrows show typical handoffs;
dotted arrows show where to return when evidence changes the decision.

```mermaid
flowchart TD
    model["Clarify business meaning"] -->|"Confirmed concepts and invariants"| design["Design software boundaries"]
    design -->|"Approved interfaces and failure behavior"| build["Implement and verify"]
    build -->|"Diff and verification evidence"| diff["Review behavioral changes"]
    build -->|"Change evidence"| docs["Sync docs and close handoffs"]
    diff -->|"Doc drift"| docs
    review["Diagnose existing code"] -->|"Evidence and redesign direction"| design
    ui["Explore and prototype UI"] -->|"New interface or state contract"| design
    ui -->|"Existing contracts suffice"| build

    review -.->|"Disputed business rule"| model
    ui -.->|"Changes a business rule"| model
    design -.->|"Unresolved business rule"| model
    build -.->|"Unclear or changing business rule"| model
    build -.->|"Technical contract or dependency must change"| design
    diff -.->|"Unconfirmed business rule"| model
    diff -.->|"Leaking technical boundary"| design
    docs -.->|"Conflicting business intent"| model
    docs -.->|"Conflicting technical contract"| design
    docs -.->|"Code diverges from an agreed contract"| build
```

The developer confirms consequential decisions; the agent carries out approved
work and pauses if new evidence challenges an agreed boundary. A design or
review request alone does not authorize code changes.

## One invariant across the lifecycle

Suppose a request can stay pending while its reviewer changes. A conversation
about reassignment and parallel review leads the team to distinguish the
request, its review slots, and the assignments filling those slots.

1. **Model:** Confirm `[INV-01]`: each review slot has at most one active assignment. Parallel review is allowed across distinct slots.
2. **Design:** Give one assignment operation responsibility for that invariant. Define what it returns when a slot is already occupied.
3. **Implement and verify:** Test that a second active assignment to the same slot is rejected and that an expired assignment can be replaced.
4. **Review and sync:** Explain in the diff that reassignment after expiry is now supported while `[INV-01]` still holds. Update the authoritative guide only if its account of reassignment is now stale.

## Choose a skill

| Start here when... | Skill | What you get |
| --- | --- | --- |
| Business concepts or rules are unclear | [minimal-domain-modeling](skills/minimal-domain-modeling/SKILL.md) | Agreed concept boundaries, scoped invariants, and their owners |
| You're unsure whether existing code is worth restructuring | [code-structure-review](skills/code-structure-review/SKILL.md) | Evidence and a prioritized redesign direction, or a case for leaving it alone |
| You need to decide how a screen should work and feel | [ui-design](skills/ui-design/SKILL.md) | A visual preview or UI spec, with any new contract needs called out |
| Modules, public interfaces, or failure behavior must be decided | [software-design](skills/software-design/SKILL.md) | A design proposal that ties interfaces to business rules and explains migration impact |
| The design is approved or the change fits existing contracts | [implement](skills/implement/SKILL.md) | Code and verification evidence, with test-first development when appropriate |
| You need to explain what a diff changes and who it affects | [semantic-diff](skills/semantic-diff/SKILL.md) | Behavioral changes, risks, and a commit proposal |
| Docs may be stale or a temporary handoff is complete | [documentation-management](skills/documentation-management/SKILL.md) | An evidence-backed sync, audit, or closeout plan |

[Communication policy](skills/communication-policy/SKILL.md) applies across the
lifecycle, not as a separate stage. See the [installation guide](docs/installation.md#activate-communication-policy-after-installation)
for persistent activation through `AGENTS.md` where supported.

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
cross-skill setups, or [maintaining](docs/maintaining.md) for repository and
authoring guidance.
