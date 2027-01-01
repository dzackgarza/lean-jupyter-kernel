# AGENTS.md

Use the [shared math container](https://github.com/dzackgarza/ai-review-ci/blob/main/SAGE-CONTAINER.md#use-the-image)
(`ghcr.io/dzackgarza/sage:develop`) for Lean/elan, Sage with mypy, GAP,
Julia/Oscar, Macaulay2, and Singular. The guide covers image pull/run commands,
CI use, and the host launchers.

Read the [constitution](.specify/memory/constitution.md) before any change. It
states the roles, the permitted inputs and the rules. Work follows the task list
of the active feature in `specs/` in document order.
`.specify/feature.json` names the feature whose first unchecked task comes first
in that execution order; set it with `jq` when that feature changes.

# Memory

Memories live in the shared memory database, not in files.

- Search before changing architecture: `memory search "<task or subsystem>"`. Read a hit with `memory show`.
- Store a durable repo-specific lesson as a claim, finding or handoff:
  `memory add KIND --title TITLE --repo OWNER/REPO`, with the text on stdin.
