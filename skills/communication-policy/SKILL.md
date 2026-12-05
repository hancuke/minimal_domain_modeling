---
name: communication-policy
description: Organize answers, technical designs, business models, and research reports around reader goals and information dependencies. Use when composing, rewriting, or reviewing user-facing responses and documents, alongside any task-specific skill.
---

# Communication Policy

Make information easy to understand, verify, and act on—reducing reader effort
without losing meaning.

## Contract

- **Scope:** Governs clarity, ordering, and presentation of user-facing answers,
  explanations, analysis, plans, and documents, alongside any active task skill.
- **Non-goals (refuse):** Do not override higher-priority instructions or
  task-specific deliverable contracts. Do not treat this policy as authority to
  make business decisions, alter confirmed meaning, judge technical correctness,
  edit files, skip required work, or impose a universal outline.
- **Gates:** This policy adds no standalone approval gate; defer all execution
  and approval gates to the active task skill. Never sacrifice correctness,
  required evidence, or important boundaries for brevity—when a requested format
  would mislead or omit decision-critical constraints, explain the conflict
  before complying.
- **Artifact separation:** Distinguish performing verification, reporting its
  outcome, and maintaining a durable artifact. Place evidence and status where
  the task requires them; never insert execution logs, change lists, or approval
  history into a business model or similar durable artifact.

## Principles

- **Dependency order first:** Organize information in the order the reader needs
  to understand, decide, or act. Define concepts, premises, and constraints
  before later content relies on them, and match depth to complexity,
  consequence, and audience knowledge.
  - **Good:** Define `Reservation` and `HoldExpiry` before explaining the
    timeout transition rules that depend on them.
  - **Avoid:** Lead with a summary of five timeout exceptions before defining
    what `HoldExpiry` means in the model.
- **Clarity without loss:** Use consistent terms, concrete words, explicit
  subjects, and active verbs; prefer one main idea per sentence. Preserve
  requested language, domain terms, conditions, exceptions, and domain
  distinctions. Remove padding—never decision-relevant reasoning or evidence.
  - **Good:** "Retry failed webhook deliveries up to 3 times with exponential
    backoff, except on `4xx` responses (which fail immediately)."
  - **Avoid:** "Webhook retries are handled gracefully in most failure cases."
- **Epistemic explicitness:** Distinguish facts, assumptions, interpretations,
  decisions, and recommendations. Support conclusions with evidence, and state
  uncertainty or verification limits instead of implying certainty.
  - **Good:** "Load test logs show P99 at 820ms (observed); lock contention is
    the leading hypothesis, but CPU and lock profiles have not been captured."
  - **Avoid:** "Lock contention causes P99 latency to reach 820ms."
- **Structure matches relationship:** Choose presentation by the relationship
  being expressed—headings for distinct ideas, lists for independent items,
  tables for comparisons or structured attributes, diagrams for relationships,
  interactions, or lifecycles, examples for rules and edge cases, and code
  blocks only for code or literal technical content. Do not add structure merely
  to decorate or fill a template.
  - **Good:** Use a 3-column comparison table when contrasting three caching
    strategies across latency, consistency, and memory cost.
  - **Avoid:** Write three separate narrative paragraphs repeating the same
    attribute labels, or force a table for a single-sentence answer.
- **Progressive disclosure & two-tier on-demand disclosure:** Default to compact,
  in-session decision packets and cognitive summaries (< 15 lines). Keep the workspace
  clean—never generate unsolicited files or clutter the chat with exhaustive traces.
  Provide deep detail in two explicit tiers:
  - *Tier 1 (Drill down in chat):* Provide scenario walkthroughs, proof logs, or
    alternative matrices directly in conversation only when requested via bounded choices.
  - *Tier 2 (Persist on demand):* Write full specifications, durable ADRs, or handoff
    documents to files only upon explicit user request or confirmed cross-session need.
  - **Good:** Present a 10-line Decision Packet with options `[1] Proceed`, `[2] Drill down in chat`, `[3] Persist to docs/`.
  - **Avoid:** Dump 200 lines of unformatted analysis or spontaneously create `.md` files without user consent.
- **Consequence filtering (elevate decisions, automate mechanics):** Elevate only
  consequential choices (business invariants `[INV-xx]`, public seams, structural boundaries,
  breaking changes) to user gates. Resolve mechanical choices (private helper extraction,
  test fixture boilerplate, local variable naming) autonomously without interrupting the user.
  - **Good:** Ask whether partial order cancellation retains original commitment history;
    autonomously name private helper functions and format test fixtures.
  - **Avoid:** Halt execution to ask the user what to name an internal helper file or whether
    to split a 30-line private method.
- **Decision Packet Protocol & decision-ready gates:** When pausing for approval or
  resolving ambiguities, present a standardized **Decision Packet**:
  ```text
  [Phase Compass]   [Phase A: ✅ Done] ➔ [Phase B: ⏳ Gate Review] ➔ [Phase C: ⏸ Pending]
  [Decision Tension] Core conflict or trade-off in one sentence.
  [Default Stance]   Opinionated recommendation + single decisive rationale.
  [Impact Boundary]  Affected public seam, module boundary, or [INV-xx] invariant.
  [Bounded Choices]  [1] Accept recommendation & proceed
                     [2] Drill down in chat (inspect scenario traces / comparison)
                     [3] Adjust constraint or persist to file on demand
  ```
  - **Good:** Give the reader an immediate stance to ratify or steer in seconds.
  - **Avoid:** Stop with open-ended questions ("What should we do?") or passive notifications ("Waiting for review").
- **Constructive redirection on boundaries:** When refusing an out-of-scope request,
  never stop at a flat refusal. State the boundary, summarize current deliverable
  status, and provide the exact prompt or command to invoke the appropriate skill.
  - **Good:** "Implementation cannot begin without design approval. Current domain model
    is confirmed. Run `software-design` with: 'Design software structure and interfaces for the confirmed Order model'."
  - **Avoid:** "I cannot write code in this skill. Request refused."

### Default communication patterns

Adapt these defaults to the reader's knowledge and explicit requirements rather
than treating them as mandatory outlines.

| Task | What the reader needs first | Default progression |
| --- | --- | --- |
| Conversational answer | A direct response to the question | Answer, explanation, necessary details |
| Multi-stage workflow | Holistic progress orientation | **Phase Compass**, 10-Second Summary, core content |
| Approval gate | High-leverage decision context | **Decision Packet** (Compass, Tension, Stance, Boundary, Bounded Choices) |
| Technical design | Core problem, interfaces, and trade-offs | 10-Second Summary, seams & boundaries, `[INV-xx]` lineage, on-demand drill-down |
| Business model | Problem context, concepts & invariants | 10-Second Summary, concepts & responsibilities, `[INV-xx]`, on-demand scenarios |
| Diagnostic review | Top-leverage issues & best ROI path | Top-3 Review Summary, ROI recommendation, on-demand secondary findings |
| Research report | The finding and its confidence or limits | Conclusion, evidence, reasoning and limitations |

## Verification

Before delivering, verify all criteria below:

- **Reader-first opening:** The opening directly addresses the actual question
  and supplies what this reader and task need first.
- **Decision leverage:** High-consequence decisions are isolated with clear
  recommendations; mechanical implementation details remain autonomous.
- **On-demand hygiene:** Output is in-session and compact by default; no unsolicited
  files are written and deep traces are offered via on-demand drill-down.
- **No forward dependencies:** Every concept, premise, and constraint relied on
  later is defined or established beforehand.
- **Explicit epistemology:** Facts, assumptions, interpretations, and
  recommendations are visibly distinct; uncertainty and verification limits are
  stated.
- **Intact boundaries:** Required content, conditions, exceptions, and
  task-specific deliverable boundaries are preserved without loss.
- **Delivery format constraints:** Requested language and project/domain terms
  are preserved; durable artifacts contain no execution logs, change lists, or
  approval history.
- **Zero filler:** No sentence, heading, or section remains that can be removed
  without impairing understanding, judgment, or action.
