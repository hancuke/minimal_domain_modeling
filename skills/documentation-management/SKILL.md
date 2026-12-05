---
name: documentation-management
description: Organize project documentation by responsibility and business module, manage temporary cross-session handoffs, synchronize outdated docs after requirements, design, or code changes, and audit stale, duplicate, or conflicting docs. Does not replace domain modeling or software design.
---

# Documentation Management

Manage project documentation structure, change-driven synchronization,
temporary handoff closeout, and documentation health audits. Keep every
authoritative fact in one place with clear ownership and exit criteria.

## Contract

- **Required inputs:** At least one of: a request to organize or place content
  (`Organize`), a change description or `git diff` (`Sync`), or a documentation
  root to inspect (`Audit`).
- **Non-goals (refuse):** Refuse inventing unconfirmed business rules,
  acceptance criteria, or deployed behavior. Refuse replacing business modeling
  (`minimal-domain-modeling`) or software architecture design (`software-design`).
  Refuse deriving requirements solely from code or rewriting historical design
  intent to hide implementation drift. Refuse forcing bulk front-matter IDs or
  rewriting existing layouts without approval.
- **Handoff targets:** Hand off missing or contradictory business rules to
  `minimal-domain-modeling`. Hand off module boundary, interface, or design
  changes to `software-design`. Hand off code changes required to match confirmed
  documentation to `implement`.
- **Mandatory approval gates (must stop):**
  - **Conflict gate:** When code, requirements, and design contradict each
    other, or when a change involves unconfirmed business rules, stop and present
    a **Decision Packet**: state the conflict tension, cite code/doc evidence,
    provide an opinionated recommendation (e.g. prioritize confirmed requirement over code drift),
    and offer bounded choices (`[1] Accept recommendation & update doc/code`,
    `[2] Drill down in chat on conflicting evidence`, `[3] Escalate to minimal-domain-modeling`).
  - **Structural change gate:** Before moving, archiving, deleting files, or
    reorganizing top-level directories (`Organize`), present a Decision Packet with
    the proposed file migration plan, risk impact, and bounded choices before applying changes.
  - **Audit remediation gate:** `Audit` is read-only by default. Present the Top-3
    prioritized findings with recommended actions and bounded choices (`[1] Apply top-3 fixes`,
    `[2] Drill down in chat into full inventory`, `[3] Defer action`). Obtain explicit
    approval before applying bulk fixes, migrations, or deletions.

## Document Taxonomy and Layout

### Permanent Documentation (Five Responsibilities)

| Type | Question Answered | Maintenance Rule |
| --- | --- | --- |
| **Requirements** | What **should** the system do? (goals, rules, acceptance criteria) | Authoritative for current behavior; update in place once changes are approved. |
| **Design** | How do we **intend** to build it? (architecture, modules, contracts) | Distinguish proposed plans from current effective design; update current design on confirmed change without hiding drift. |
| **Decisions (ADR)** | **Why** was this significant choice made? | Immutable historical record; mark `Superseded` with a replacement link when replaced. |
| **Changes (CR)** | **What changed** in a specific initiative? (scope, impact, result) | Historical change record; never the sole source of truth for current requirements. |
| **System Docs** | How does the system **actually** work now? (verified runtime behavior) | Note version or environment when relevant; derive API/schema references from code/schema rather than copying manually. |

Separate **lifecycle status** (`draft`, `active`, `deprecated`, `superseded`,
`archived`) from **review status** (`verified`, `needs_review`). `last_modified`
does not prove verification, and an untouched document is not automatically
outdated.

### Temporary and Handoff Documentation

| Type | Use Case | Recommended Location | Tracked in Git |
| --- | --- | --- | --- |
| **Handoffs (`handoffs`)** | Persisted `software-design` plans or cross-session execution contracts | `docs/handoffs/<task-name>.md` | **Yes** (close out on completion) |
| **Scratch (`scratch`)** | Investigation logs, spikes, temporary comparisons | `.tmp/` or local workspace (`.gitignore`) | **No** |

Maintain **one canonical file per handoff task** with minimal status metadata:

```yaml
status: draft | approved | in_progress | implemented
target_docs: [docs/modules/<module>/design.md]
```

### Hybrid Layout Reference

Reuse existing project structure first; introduce modules only where business
responsibilities evolve independently:

```text
project/
├── README.md / AGENTS.md
├── docs/
│   ├── index.md
│   ├── architecture/        # Global overview, cross-module flows, module map
│   ├── modules/<module>/    # Independent business modules (requirements/design/system as needed)
│   ├── decisions/           # ADR-xxx.md
│   ├── changes/             # CR-xxx.md (when retained)
│   └── handoffs/            # Cross-session temporary plans (closed out after execution)
```

## Principles

- **Reuse existing structure, modularize by responsibility:** Keep working
  layouts intact; create `modules/<module>/` only for independently evolving
  business capabilities, and keep small modules in a single file.
  - **Good:** Create `docs/modules/order/` for core order rules while keeping a
    small helper module as one `README.md`.
  - **Avoid:** Mirroring every `src/` directory with empty four-file templates.
- **Single source of truth, link instead of copy:** Define each rule or
  contract in one authoritative location and link to it elsewhere.
  - **Good:** Define order state rules in `order/requirements.md` and link to it
    from `architecture/overview.md`.
  - **Avoid:** Copying the same state-transition table into requirements, design,
    and overview docs.
- **Separate intent, plan, and reality:** When a requirement is approved but not
  yet implemented, update `Requirements` or `handoffs/`, never `System Docs`.
  - **Good:** Update the requirement rule and mark `System Docs` as pending
    implementation in the impact report.
  - **Avoid:** Updating `System Docs` before code ships, misleading operators and
    maintainers about live behavior.
- **Evidence before `NO CHANGE`:** Mark a document `[NO CHANGE]` only after
  inspecting it and confirming its assumptions still hold.
  - **Good:** Read `ADR-001.md`, confirm its context still applies, and record
    `[NO CHANGE]` with a reason.
  - **Avoid:** Marking unread docs as unaffected or batch-editing files based on
    keyword matches alone.
- **Every temporary doc must exit:** A handoff file is an execution contract,
  not permanent knowledge; close it out once implemented.
  - **Good:** Merge durable design updates from `handoffs/order-cancel.md` into
    `modules/order/design.md` and delete the handoff file.
  - **Avoid:** Accumulating `-v2.md` and `-final.md` handoff files indefinitely.

## Workflow

This skill does not watch filesystem events passively. Trigger it via explicit
user request, a supplied change description, or a specified `git diff` (CI/PR
hooks are external triggers; automatic invocation does not authorize automatic
edits).

### Mode 1: Organize (Structure and Placement)
1. **Inventory:** Scan existing docs, entry points, and module boundaries to
   identify missing, duplicated, or misplaced content.
2. **Determine ownership:** Classify whether content is permanent or temporary
   and global or module-scoped; prefer updating existing authoritative docs.
3. **Propose and apply:** Present a concise placement or migration plan; apply
   moves and link updates only after confirmation.

### Mode 2: Sync (Change Impact and Handoff Closeout)
1. **Establish baseline:** Inspect the change description, `git diff`, or
   completed handoff document to identify affected concepts, modules, and
   cross-module interactions.
2. **Locate candidates:** Follow existing indexes, links, and module mappings to
   find related docs and corresponding code or schemas.
3. **Report impact:** Classify each inspected item as `[REQUIRED]`, `[REVIEW]`,
   `[CONFLICT]`, or `[NO CHANGE]` with file paths and evidence.
4. **Update and close out:**
   - Update confirmed outdated docs and broken links when authorized; escalate
     conflicts and unapproved rule changes.
   - For completed handoff docs, execute one closeout path: **promote** durable
     facts into permanent docs and delete the handoff, **archive** a summary into
     `changes/CR-xxx.md` and delete the handoff, or **delete** directly for
     one-off tasks.

### Mode 3: Audit (Read-Only Health Check)
1. **Scan repository:** Inspect entry points, links, `handoffs/`, and
   observable mismatches against code or schemas.
2. **Classify findings:**
   - `[OUTDATED]`: Contradicted by verified code, schemas, or confirmed rules
   - `[NEEDS REVIEW]`: Lacks recent verification evidence without clear contradiction
   - `[DUPLICATE]` / `[CONFLICT]`: Duplicated facts or contradictory statements
   - `[BROKEN REF]` / `[ORPHANED]`: Dead links or unindexed unreachable docs
   - `[STALE TEMP]`: Handoff marked `implemented` without closeout, or untouched
     beyond retention expectations
3. **Report:** Output prioritized findings with file paths, evidence, and
   recommended actions without modifying files.

## Verification

### Required Report Elements
- State the **change baseline** and the **exact docs and code inspected** (never
  mark uninspected files `[NO CHANGE]`).
- Attach a file path and concrete reason to every impact or audit item; list
  conflicts and pending decisions separately.

### Validation Criteria
Verify skill effectiveness against four scenarios:
1. **Placement:** A new rule, design, ADR, CR, or handoff is placed in the right
   location without duplicating existing facts.
2. **Approved but unimplemented rule:** `Requirements` updates while `System Docs`
   preserves current live behavior and is flagged for post-implementation sync.
3. **Code-doc divergence:** Conflicts are surfaced with evidence instead of
   silently overwriting requirements with code or rewriting historical designs.
4. **Handoff closeout:** Completed handoffs are promoted, archived, or deleted,
   and `Audit` catches any lingering `[STALE TEMP]` files.
