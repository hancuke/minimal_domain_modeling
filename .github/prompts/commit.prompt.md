---
description: Propose a semantic commit message from current git diff without running tests or scanning the repo.
---

Inspect `git diff --cached` (or unstaged `git diff` if nothing is staged) using `--stat` and relevant hunks.

Rules:
- Read-only: do not run test suites, scan repo-wide callers/docs, or edit files.
- Output 1 Conventional Commit proposal: `<type>(<scope>): <capability/behavior summary> [INV-xx]`
- Output up to 3 concise bullets for key behavioral changes, risks, or untouched test/doc signals.
- Stop and wait for confirmation before running `git commit`.
