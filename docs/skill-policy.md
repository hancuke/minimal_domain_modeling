# Skill Authoring Policy

Organize every skill around **human-agent decision division** so developers
control consequential boundaries without drowning in process ceremony or
narrative prose.

## Skill Archetypes

Choose the archetype that matches how humans and agents share decisions; never
force one rigid template onto all skills.

| Archetype | Skills | Interaction Model | Default Output Protocol |
| --- | --- | --- | --- |
| **1. Deliberative Gate** | `minimal-domain-modeling`, `code-structure-review`, `software-design` | Agent frames trade-offs and recommends a stance; human decides before downstream work. Domain modeling explores alternatives in chat before asking for confirmation. | **Decision Card** (<= 15 lines): Verdict, Guarded Contract/Impact, Alternative/Options, `Next [1]/[2]/[3]`. For domain modeling, use the card at design handoff, not during exploration. |
| **2. Design Studio** | `ui-design` | Senior-designer lead: diagnose/subtract first, take an opinionated structural + aesthetic stance, and calibrate via visual preview. | **Opinionated Proposal & Prototype Critique**: Top-3 diagnosis or stance + 1 contrast, followed by lightweight preview rounds. |
| **2. Guardrail Loop** | `implement` (includes TDD execution mode) | Align once on placement/backlog; execute autonomously in silence; interrupt **only** on tripwires. | **Single-line progress** (`[1/3] ✓ ...`); **Tripwire Card** only on drift, missing seam, or test tampering. |
| **3. Distill & Act** | `semantic-diff`, `documentation-management` | Extract verified facts from diffs or docs; present ready-to-run artifacts and bounded actions. | **Artifact-First Card**: Ready artifact (commit/sync list), Top-3 risks, `Next [1]/[2]/[3]`. |
| **4. Meta-Policy** | `communication-policy` | Cross-cutting output rules; no standalone workflow or approval gates. | **Output Checklist & Format Routing** (loaded via `AGENTS.md`). |

## Standard SKILL.md Skeleton (Target: 70–100 Lines)

Keep main `SKILL.md` files compact and scannable. State each rule once.

1. **Frontmatter (`name`, `description`)**: One-line trigger and outcome.
2. **Output Protocol (Top-level)**: Show the exact card/progress format upfront when it governs the interaction. For domain modeling, lead with exploration and place the card at the handoff it governs.
3. **Contract Table**: Compact 4-row table covering `Inputs`, `Refuse & Redirect`, `Handoff Targets`, and `Stop / Tripwire Gates` (plus the single delivery rule: in-session default, write to `docs/` only on request).
4. **Decision Rules Matrix**: Replace prose paragraphs with `Context / Tension | Do (Good) | Avoid` rows.
5. **Flow & Tripwires**: Minimal ordered steps (or autonomous loop + tripwire triggers).
6. **Lazy References**: Condition-to-file table pointing to `references/`.

For `minimal-domain-modeling`, organize the main text around discovery, challenge,
and confirmation rather than a contract matrix or a fixed sequence of steps.

## Writing & Interaction Rules

- **Consequence filtering:** Elevate only consequential choices (business invariants `[INV-xx]`, public seams, module boundaries, breaking changes, test immutability). Execute local mechanics autonomously without asking.
- **Seamless handoff on `[1]`:** When the user's original request already authorizes end-to-end delivery and they choose `[1] Approve & proceed`, transition directly to the next phase instead of making them copy-paste prompts. Stop cleanly only when the user requested review/design only.
- **Two-tier on-demand disclosure:** Keep default responses <= 15 lines in-session with zero unsolicited disk files. Provide Tier 1 (scenario traces, edge cases) in chat on `[2]`, and Tier 2 (durable files under `docs/`) on `[3]` or explicit request. In domain modeling, bring discriminating scenarios into the exploratory conversation without waiting for `[2]`.
- **Rule of Top-3 leverage:** Never dump more than 3 primary findings or risks; fold secondary observations into Tier-1 drill-downs.
- **Traceable invariant lineage:** Tag business rules (`[INV-xx]`, `[RULE-xx]`) and carry them from domain modeling into design seams, TDD assertions, semantic diffs, and docs.
- **Graceful degradation for optional cross-skill refs:** Skills must remain usable if installed standalone; if an optional cross-skill reference is missing on disk, apply core principles and mark affected judgments provisional.
- **High signal density:** Omit filler, narrative transitions, and duplicated delivery clauses across sections.

