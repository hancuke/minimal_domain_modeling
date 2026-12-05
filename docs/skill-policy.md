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
- **Decision-ready gates & Decision Packet Protocol**: When triggering an approval gate or resolving blocking ambiguity, stop with a compact **Decision Packet** (< 15 lines): state the phase status (**Phase**), core conflict (**Tension**), opinionated recommendation with rationale (**Recommend**), impact boundary (**Boundary**: public seams, `[INV-xx]`), and bounded choices (**Next**: `1.` Accept & proceed, `2.` Drill down in chat, `3.` Adjust or persist on demand).
- **Consequence tiers (consequential vs autonomous)**: Elevate only consequential decisions (business invariants, public seams, module boundaries, breaking changes, external dependencies). Keep mechanical execution (private helpers, local refactoring, internal syntax, test fixtures) autonomous without unnecessary interruptions.
- **Two-tier on-demand disclosure**: Maintain an in-session lightweight default without polluting the repository with unsolicited files. Offer details in two tiers: Tier 1 (drill-down walkthroughs or scenario proofs inside chat on demand), Tier 2 (persist full specifications or handoffs to files only upon explicit user request).
- **Rule of top-3 leverage**: When reporting diagnoses, reviews, or candidate findings, rank by cost/benefit and surface at most the top 3 high-leverage issues as primary decision items; fold secondary findings into on-demand drill-downs to prevent analysis paralysis.
- **Constructive redirection over bare refusal**: When refusing non-goals, explain the boundary, state current deliverable readiness, and provide the exact prompt or command to transition to the appropriate target skill.
- **Traceable invariant lineage**: Tag business invariants and critical rules with durable identifiers (`[INV-01]`, `[RULE-01]`). Trace them continuously from domain modeling into software design seams, TDD test tiers, and implementation.
- **Fair Good / Avoid contrasts**: Compare Good and Avoid under identical conditions and isolate the decisive difference.
- **Core in main, detail lazy**: Keep essential permissions and boundaries in the main skill; offload infrequent details to references with explicit reading conditions.
- **High signal density**: Omit filler and narrative. State each requirement once; every sentence must directly constrain a decision or verify an outcome.
