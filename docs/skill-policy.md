# Skill Authoring Policy

Organize skill body content around executable behavioral constraints: establish
contracts upfront, guide decisions with principles, structure actions with
workflows, and verify observable outcomes.

## Body Structure: Contract - Principles - Workflow - Verification

| Section | Role | Key Content |
| --- | --- | --- |
| **Contract** | Boundaries & Gates | Required inputs, non-goals (what to refuse), handoff targets, and mandatory approval gates where the agent must stop. |
| **Principles** | Decision Rules | Domain invariants and orthogonal trade-offs, reinforced with matched Good / Avoid examples. |
| **Workflow** | Action & Artifacts | Sequenced steps (only when order matters), intermediate deliverables, and explicit stopping conditions. |
| **Verification** | Definition of Done | Observable evidence, concrete validation criteria, and delivery format constraints. |

Cross-cutting policy skills without a staged execution flow may omit
inapplicable sections (such as **Workflow**) and non-applicable contract clauses
rather than padding them.

## Writing rules

- **Invariants and gates over procedures**: Guide decisions with boundaries, invariants, and explicit approval gates. Use ordered steps only when sequence strictly matters.
- **Decision-ready gates over passive stops**: When triggering an approval gate or resolving blocking ambiguity, do not stop passively with raw text. Provide a 10-Second Cognitive Summary, an explicit default recommendation with rationale, and actionable user choices (`[1] Proceed`, `[2] Adjust`, `[3] Explore alternative`).
- **Constructive redirection over bare refusal**: When refusing non-goals, explain the boundary, state current deliverable readiness, and provide the exact prompt or command to transition to the appropriate target skill.
- **Traceable invariant lineage**: Tag business invariants and critical rules with durable identifiers (`[INV-01]`, `[RULE-01]`). Trace them continuously from domain modeling into software design seams, TDD test tiers, and implementation.
- **10-Second cognitive summaries & progressive disclosure**: Precede extensive models, designs, reviews, or test plans with a standardized, high-density summary card (< 10 lines). Offload full historical traces and heavy artifacts to durable files rather than flooding terminal context.
- **Fair Good / Avoid contrasts**: Compare Good and Avoid under identical conditions and isolate the decisive difference.
- **Core in main, detail lazy**: Keep essential permissions and boundaries in the main skill; offload infrequent details to references with explicit reading conditions.
- **High signal density**: Omit filler and narrative. State each requirement once; every sentence must directly constrain a decision or verify an outcome.
