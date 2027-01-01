> **Planning migration — Spec Kit and itree**
>
> Select the work-unit issue with itree. Use Spec Kit to plan and execute the work.
> The issue body and comments hold the current plan, tasks, progress and evidence.
> Earlier instructions that assign this work to vault cards or a separate task list
> identify records to migrate. Match each obligation to its owning issue. Preserve
> task IDs, order, prerequisites, acceptance criteria and evidence. Verify the transfer
> on the issue before retiring the old tracker. An open obligation stays open.

# AGENTS.md

Use the [shared math container](https://github.com/dzackgarza/ai-review-ci/blob/main/SAGE-CONTAINER.md#use-the-image)
(`ghcr.io/dzackgarza/sage:develop`) for Lean/elan, Sage with mypy, GAP,
Julia/Oscar, Macaulay2, and Singular. The guide covers image pull/run commands,
CI use, and the host launchers.

Read the [constitution](.specify/memory/constitution.md) before any change. It
states the roles, the permitted inputs and the rules. Work follows the selected
feature's complete dependency table under the constitution's Work order. Use the
existing authenticated exact-task assignment for a ready complete unit; do not infer
predecessor completion or select an unrelated first-unchecked historical task.
The native workflow owns the selected feature binding. Preserve every historical
and current acceptance obligation and dispatch external prerequisites to separate
implementers at their actual repositories.

# Memory

Memories live in the shared memory database, not in files.

- Search before changing architecture: `memory search "<task or subsystem>"`. Read a hit with `memory show`.
- Store a durable repo-specific lesson as a claim, finding or handoff:
  `memory add KIND --title TITLE --repo OWNER/REPO`, with the text on stdin.

Use Spec Kit to plan each itree work unit. Its GitHub issue owns the current plan, tasks and progress.
