---
name: quality-pass
description: "Use to review and simplify a branch before a pull request."
version: 1.0.0
author: Rita Bot contributors
license: MIT
---

# Quality pass

Make the branch's changes as small and clean as possible while preserving intended behavior.

## Required skills

- Ponytail's `ponytail-review`.
- `thermo-nuclear-code-quality-review`.
- pstack's `no-comments`.
- pstack's `blast-radius`.

Locate these skills through the current environment's skill discovery mechanism and read their instructions before using them.
Do not assume a particular home directory, plugin cache path, or agent application.
If a required skill is unavailable, identify the missing dependency and ask the user to provide or install it before proceeding.
Apply each skill within the branch scope below.

## Scope

- Determine the intended merge target from the user's instructions, existing pull request, or repository configuration.
  If it cannot be determined, ask before reviewing.
  Use `git diff <base>...HEAD` for committed changes, and include staged, unstaged, and relevant untracked files.
- Read nearby code to understand the changes, but limit edits to the branch's changed code.
  Report findings that require changes outside that scope instead of fixing them.
- Skip generated files and migrations during cleanup.
  Report confirmed risks in those files without rewriting them.
- Preserve the user's existing work and intentional design decisions.
- Add or update tests when needed to verify a behavioral fix, within the agreed scope.
  Keep disposable proof scripts outside the repository.

## Steps

1. **Start three review subagents in parallel.**
   Give each subagent the same base reference, changed-file list, intended behavior, and relevant design decisions.
   Each must review committed and uncommitted changes without editing files or changing Git state.
   Require findings to be verified against the code and returned with a file and line reference, the problem, and a concrete fix.
   If subagents are unavailable, perform the three reviews sequentially.
   - **Unnecessary code:** Follow Ponytail's `ponytail-review` with target `branch`.
     Do not run `ponytail-audit`, which scans the whole repository.
     Find redundant logic, unused additions, avoidable abstractions, existing helpers that can replace new code, and real bugs.
     Preserve behavior and avoid speculative simplification.
   - **Structure:** Follow `thermo-nuclear-code-quality-review` on the diff.
     Find unclear responsibilities, excessive coupling, duplication, and unnecessary complexity introduced by the changes.
     Prefer the smallest correction that improves clarity and maintainability.
     List findings requiring changes outside the diff separately.
   - **Comments:** Follow pstack's `no-comments`, scoped to added or changed comments.
     Remove comments that merely repeat the code or are stale or misleading.
     Keep comments explaining intent, constraints, non-obvious behavior, and required documentation or tool directives.
     Recommend keep, delete, or rewrite, including replacement text where needed.
2. **Collect all three reviews before editing.**
   Keep the checkout unchanged while reviewers are reading it.
   Consolidate overlapping findings and reject suggestions that conflict with intended behavior or lack supporting evidence.
3. **Apply accepted fixes.**
   Keep changes within scope and preserve unrelated work.
   Report out-of-scope findings separately.
4. **Check the impact of the final diff.**
   Follow pstack's `blast-radius` on the final diff after the review fixes are applied.
   Trace affected callers, interfaces, data flows, and configuration.
   Check compatibility, error handling, and relevant edge cases.
   Fix confirmed risks within scope and distinguish verified conclusions from assumptions.
5. **Run relevant checks.**
   Follow the repository's documented lint, formatting, type-checking, and test commands.
   Choose checks appropriate to the changed behavior and run any required project checks.
   Report failures and checks that could not run.
   Commit or push only when the user has requested it as part of the task.
6. **Verify the changed behavior.**
   Exercise the affected flow in an available local or test environment using the project's existing tools.
   For UI changes, inspect the affected screens and relevant display sizes.
   For API, CLI, or background behavior, verify the relevant inputs, outputs, and side effects.
   Fix failures within scope and repeat the affected checks.
   If runtime verification is unavailable or does not apply, explain why and state what was verified instead.

## Report

Keep it short and plain:

- Diff size before and after, including uncommitted changes when present.
- What the reviews changed and why.
- Impact checks and verification results, with evidence where available.
- Any remaining uncertainty, failed or unavailable checks, and out-of-scope findings.
