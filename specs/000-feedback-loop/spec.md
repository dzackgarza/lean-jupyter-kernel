# Feature Specification: Feedback loop of work on lean-jupyter-kernel

**Feature Branch**: `000-feedback-loop`
**Created**: 2026-12-16
**Status**: Draft
**Input**: The shared constitution defaults in [dzackgarza/ai `spec-kit/workflows/README.md`](https://github.com/dzackgarza/ai/blob/main/spec-kit/workflows/README.md) require one specification per Spec Kit setup for the feedback loop of work on the repository: what the focused loop runs, its process bound, how each run records its timing, and the triage of a loop that gets slow. This repository's constitution states the obligations in E1 (the tier 1 contents and its 300-second limit; tiers 2 and 3), E4 (hooks that run no build, test suite or type analysis; full tiers at milestones and in CI), E6 (a durable log per test run under `records/test-runs/`), E7 (timing records as JSON lines under `records/timing/`) and E8 (the triage table). Feature 001 FR-014 owns the implementation of the logs and timing records through the shared recorder release. This specification records which command implements each obligation at the measured revision and which are not yet met; it does not restate the constitution.

## Current state (measured at 08d2147)

| Command | What it runs | Bound |
|---|---|---|
| `just cache` | `lake exe cache get` in `dsls/nbdsl` | none |
| `just build` | `lake build nbdsl_worker` in `worker/`; `lake build NbDsl` in `dsls/nbdsl` (Mathlib) | none |
| `just test` (also `test-ci`) | `build`, then `release_projection.py check`, the no-`sorry` scans of `worker/` and `dsls/nbdsl`, the boundary grep, strict mypy over `nbdsl_kernel`, the core-only and full protocol roundtrips, an isolated kernel install with `test_worker_resolve`, `test_identity`, `test_restart`, `test_inspect`, `test_roundtrip_cleanup`, and `conformance/test_semantic.py -k nbdsl` | none |
| `just conformance-external` | `conformance/test_semantic.py -k casdsl` (tier 3) | none |
| `just test-commit` / `just test-push` (hooks) | `ai-review-ci local-check --scope staged` / `--scope push` | shared QC |
| CI (`.github/workflows/ci.yml`, on push) | jobs for the core worker and core-only roundtrip, the NbDsl build with Mathlib cache, mypy, full roundtrip, `test_e2e`, `test_clean_install`, the installed-kernel tests and `_conformance`, a consumer job and a frontend job | GitHub job limits |

The last eight CI runs on `main` succeeded, each in about 4 to 6 minutes (08d2147: 5 min 4 s). `records/` does not exist; no command writes a test-run log or timing record. The Lean and Python checks were not run here (no prepared Mathlib cache).

## User Scenarios & Testing

### User Story 1 - Run tier 1 as one command within 300 seconds (Priority: P1)

**Acceptance Scenarios**:

1. **Given** a change to the worker or client, **When** the agent runs the tier 1 command, **Then** it runs exactly the E1 tier 1 set (mathlib-free worker build, boundary check, no-`sorry` scan of `worker/`, strict mypy, core-only roundtrip, client tests against the mathlib-free worker) and finishes within 300 seconds. *Current state: not met (FR-001).*
2. **Given** one failing client behavior, **When** the agent runs one client test against the mathlib-free worker, **Then** only that test runs, under a process bound, with its log retained. *Current state: not met (FR-002).*

### User Story 2 - Hooks stay cheap; tiers 2 and 3 run at milestones and in CI (Priority: P1)

**Acceptance Scenarios**:

1. **Given** a commit or push, **When** the hooks run, **Then** they inspect the Git candidate and run no build, install or suite. *Current state: met.*
2. **Given** a push, **When** CI runs, **Then** the tier 2 product checks pass. *Current state: met.*

### User Story 3 - Each run leaves a log and timing record (Priority: P2)

**Acceptance Scenarios**:

1. **Given** any test run, **When** it ends, **Then** a log exists under `records/test-runs/` and a timing record per test under `records/timing/` with run, revision, environment, input and phases. *Current state: not met; owned by feature 001 FR-014 (FR-003).*

## Requirements

- **FR-001**: A public command MUST run the E1 tier 1 set and nothing from tier 2, and MUST complete within 300 seconds. *Current state: not met. `just test` builds NbDsl with Mathlib and runs the full roundtrip, installed-kernel tests and conformance, which E1 assigns to tier 2; no recipe runs tier 1 alone. E1's tier 1 also names "the client tests that drive the mathlib-free worker"; the docstrings of `test_restart.py` ("The worker package is its own Lean project and its prelude is `Init`") and `test_inspect.py` ("mathlib-free") mark those two files as such tests, and `just test` runs them only after the NbDsl build and the install of `dsls/nbdsl`.*
- **FR-002**: A focused command MUST run one test file or case under the shared 60-second process bound without preparing dependencies. *Current state: not met; no such recipe exists. The shared [`ai-test-focus`](https://github.com/dzackgarza/ai-review-ci) runner is the shared form.*
- **FR-003**: Test-run logs and timing records MUST be written to `records/test-runs/` and `records/timing/` (constitution E6, E7) through the shared recorder release named in feature 001 FR-014. *Current state: not met; neither directory exists. The shared defaults' timing location in the repository versus the shared recorders' location outside Git is [dzackgarza/ai#84](https://github.com/dzackgarza/ai/issues/84); this repository's constitution already chooses the repository.*
- **FR-004**: The hooks MUST delegate to `ai-review-ci local-check` and run no build, install, suite, type analysis or performance check (E4). *Current state: met.*
- **FR-005**: CI MUST run tier 2 on every push; tier 3 runs at consumer qualification against the declared compatible dependency tuple (E1, E4). *Current state: tier 2 met; tier 3 is `just conformance-external` plus the CI consumer job.*

## Success Criteria

- **SC-001**: The tier 1 command completes within 300 seconds on the development host.
- **SC-002**: One client test returns a verdict within 60 seconds after preparation.
- **SC-003**: Every test run leaves a log and timing records in `records/`.

## Assumptions

- The E1 lists define tier membership; this specification adds no tier content. Where the E1 list names a class of test (client tests against the mathlib-free worker) that the repository does not yet separate, FR-001 cites only the files whose own text places them in tier 1.
