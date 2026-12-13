# Tasks: Worker protocol 2 and the notebook client

Use the actual current timing tuple from shared QC000 T009. Native Lean
feature001 T009 completely supplies4.32 before the retained immutable archive
regression in this feature's T003. Native T010 completely supplies4.36 before
this feature's T004, then T012/T014; native T008 retains its full historical
aggregate at its owner. The actual [native task source](https://github.com/dzackgarza/lean4/blob/68814bad22bbed9eaec1c31e5ca05108cb398334/specs/001-native-build-observations/tasks.md)
and [fixed historical qualifications](https://github.com/dzackgarza/lean4/blob/68814bad22bbed9eaec1c31e5ca05108cb398334/specs/001-native-build-observations/historical-qualification.md) preserve every source/tuple/control.
Current feature002 T008 uses native T007's initial T172 compiler/build tuple
and complete G12 below, including T003's retained4.32 regression. The separate
4.36 branch and native full T008 aggregate are not current-publication inputs.
These caller-specific prerequisites leave CAS T172 independent of older pins.

**Input**: [spec.md](spec.md), [plan.md](plan.md), [research.md](research.md),
[data-model.md](data-model.md), [contracts/wire-protocol-2.md](contracts/wire-protocol-2.md)

## Current consumer and owner boundary

The `K:` IDs and lean-cas-dsl pins below retain their historical meaning and all original
acceptance. They are not IDs in current cas-dsl. Current CAS integration is
[feature 002](../002-cas-public-session/tasks.md), whose implementation waits for
cas-dsl T172. Its T008 publishes the generic worker/library on that accepted compiler;
its T001–T007 then consume the actual current plugin/session and applicable leaves. External tasks
must exist and be decomposed at their owner, with a separate implementer assigned there.
A worker here does not carry out another repository's prerequisite itself.

## Execution order

Under the explicit constitution Work-order amendment, execute ready complete tasks by
the dependency table below. This replaces total document order while preserving all 17
IDs, states and complete acceptance. Generic G is T001/T003/T002/T005/T015/T006/T007/
T008/T009/T010/T011/T013. Feature002 T008 consumes all of G on the accepted current
compiler and publishes before CAS T173; the installed CAS receiver follows that
completed adapter. Historical T004/T012/T014 retain their full matching 4.36 route;
T016→T017 retains the full independent P3 branch after T011 and ready higher-priority
core/session work. Neither is a hidden generic-publication input.

Every task retains its files, real checks, full acceptance and public consumer.
Tests use real cells, production clients/installed kernels and actual worker/plugins.
Native/NbDsl paths qualify generic behavior; matching historical/current CAS tuples
supply their respective consumer tiers. Every external input has owner-local tasks
and a separate implementer. Use the [exact source tuple routes](../002-cas-public-session/research.md#executable-compatible-historical-and-current-qualification);
the script/conformance source, candidate-worker SHA and consumer SHA are distinct.

Before any first implementation setup/build/check, consume the actual shared
[AI feature000 T001](https://github.com/dzackgarza/ai/blob/main/specs/000-feedback-loop/tasks.md)
contract and [QC feature000 T009](https://github.com/dzackgarza/ai-review-ci/blob/main/specs/000-feedback-loop/tasks.md)
selected-core recorder/reader/publication release. T002's existing writer and
test-record acceptance use that same interface at the notebook's actual Lean and
Python boundaries; they do not introduce a second recorder. Its complete original
record fields, logs and tier requirements remain due. Normal authorized publication
retains the measured normalized history in `records/timing/`; the shared producer
does not wait for this notebook or for a future CAS plugin.

Format: `[ID] [Story] Description`. A task with no story serves every story. Task IDs are stable:
lean-cas-dsl names them, so a new task takes the next free ID at its place in the order.

## Phase 1: Contribution lessons, publication and records

**Acceptance**: All original contribution/publication/tier-record acceptance in this group remains required.

**Checkpoint**: run the existing private `just test-commit` gate before the workflow-owned commit, then `just test-push` before its publication. The focused acceptance below remains required; these gates do not replace it.

### Unit 1: T001
Paths: CONTRIBUTING.md, docs/development.md, AGENTS.md, :(glob)records/timing/**

- [ ] T001 Create `CONTRIBUTING.md` with policies under stable IDs in categories `TEST`,
  `WIRE`, `LIFE` and `DOC` (FR-020). Seed them from `docs/development.md:61-65` (reply matching
  by `parent_header.msg_id`; no test that depends on module order) and `docs/dsl.md:104-116`
  (parser notes), and add `LIFE001`: recovery by replay or session cache after worker loss ⇒
  report unavailable; only an explicit restart starts a worker. Each policy shows a defective
  contribution beside its replacement. Point `docs/development.md` and `AGENTS.md` to it.
  **Files**: `CONTRIBUTING.md` (new), `docs/development.md`, `AGENTS.md`.
  **Check**: `grep -n -E '\b(TEST|WIRE|LIFE|DOC)[0-9]{3}\b' CONTRIBUTING.md` lists every policy;
  each listed policy has a defective example beside its replacement; `docs/development.md` and
  `AGENTS.md` link `CONTRIBUTING.md`.
  **Acceptance**: every policy has an ID, a category, a defective example and its replacement.
  **Supplies**: none. **Inputs**: none (constitution E3).
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

### Unit 2: T003
Paths: :(glob)worker/**, :(glob)nbdsl_kernel/**, :(glob)conformance/**, justfile, .github/workflows/ci.yml, README.md, docs/protocol.md, docs/development.md, AGENTS.md, :(glob)records/timing/**

- [ ] T003 Land the eight local protocol-2 commits on `main` (plan, "The eight local
  protocol-2 commits"). In the worktree of branch `integration/kernel-v1-20261106`, merge
  `origin/main` with a forward merge commit. Resolve the conflicts so that the trivia-only cell
  fix of 819849d, protocol 2 and the constitution all hold. Push to `main` as a fast-forward;
  rewrite no commit.
  Reconcile the existing CI compat owner before protocol 2 publication: the retained
  archive regression runs the unchanged script/conformance from immutable
  c1e837554b4931709655beb2a32343d1f2ef5114 with that worker/client candidate and consumer
  4c6fedafccfe77af80ac632efa780e967d726c14. The actual protocol 2 candidate independently
  runs all applicable generic/native/NbDsl checks. Do not pass current HEAD to that
  incompatible archive or remove its complete regression.
  Provide the existing central pytest
  focused interface as `test-file FILE [CASE]`, delegating to the published
  `ai-test-focus --runner pytest --file FILE [--case CASE]` on the already prepared
  native environment. It selects one small file or exact case with its native
  fixtures/configuration/assertions, without a build or installation; it is not
  the complete 300-second tier-1 gate. Keep preparation, full tier 1, complete
  product/consumer suites and task/milestone acceptance at their existing private
  boundaries. Reuse the existing shared recipes; add no local test dispatcher.
  Before this task's mandatory full product gate, migrate both protocol-2 positive
  replay oracles in `conformance/test_semantic.py`: `_recover` in the installed
  `test_nbdsl_journeys` and the worker-loss block in `test_casdsl_extension_boundaries`.
  A dead worker's next execute reports `worker_absent`, publishes no old result and
  starts no replacement. Exercise explicit close/new Session through the actual
  installed kernelspec: old definitions and snapshots/references remain unavailable;
  only deliberate resubmission establishes new bindings. Repeat the loss/fresh-session
  cycle. Retain every existing rollback (FAIL and PARSE), rich/incremental output,
  same-live-worker cancellation, query and isolation assertion. Preserve the real
  Init-worker lost-reply/effect-once tests in `test_restart.py`, including exactly one
  flushed effect and no implicit resending; use actual plugin operations in each
  installed DSL journey, not arbitrary Lean IO presumed valid as CAS source.
  Run the migrated NbDsl journey and all existing production-client/installed loss
  controls in the unchanged full `just test`; do not defer its correction to T009.
  The actual protocol-2 CAS journey is exercised with T012's compatible historical
  consumer and later002 T001/T003/T006's current consumer. Only the immutable
  c1e8375/4c6feda protocol-1 archive retains its positive replay oracle.
  **Files**: `conformance/test_semantic.py`, `conformance/README.md`,
  `nbdsl_kernel/tests/test_restart.py`, `worker/Worker/Frontend.lean`, `nbdsl_kernel/tests/roundtrip.py`, `justfile`,
  `.github/workflows/ci.yml`, `README.md`, `docs/protocol.md`, `docs/development.md`, `AGENTS.md`.
  **Check**: in that worktree, the repository QC gate `just test` passes on the merge commit; after
  the push, `git merge-base --is-ancestor fb03325 origin/main` and
  `git merge-base --is-ancestor 819849d origin/main` succeed.
  **Acceptance**: `origin/main` contains fc043aa to c914cd1 and 819849d; fb03325 resolves on
  GitHub. **Supplies**: K:T083, K:T084, the worker side of K:T085 and K:T086, K:T092, the client
  part of K:T099; the lock fb03325 of the lean-cas-dsl kernel branch. **Inputs**: T001.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

### Unit 3: T002
Paths: justfile, nbdsl_kernel/tests/conftest.py, nbdsl_kernel/tests/roundtrip.py, records/README.md, docs/development.md, :(glob)records/timing/**

- [ ] T002 Add the complete tier-1 development check and test records (FR-014, FR-016).
  In `justfile`, add `test-tier1` (research R7). Retain the installed shared staged/outgoing
  syntax delegation in `test-commit` and `test-push`; `test-ci` retains the complete `test`.
  Integrate the actual pytest fixtures/phases in `nbdsl_kernel/tests/conftest.py` and
  the roundtrip events in `nbdsl_kernel/tests/roundtrip.py` with the published shared
  recorder/reader/publication interface required by FR-014. Preserve all research R6
  fields and `records/test-runs/<run-id>/log.txt` / `records/timing/<run-id>.jsonl`;
  no second timing writer is introduced. Create
  `records/README.md` that states the layout. Update the suite table of `docs/development.md`
  with the tier of each suite.
  **Files**: `justfile`, `nbdsl_kernel/tests/conftest.py` (new), `nbdsl_kernel/tests/roundtrip.py`,
  `records/README.md` (new), `docs/development.md`.
  **Check**: `just test-tier1` finishes within 300 s on the development host and leaves one log
  and one timing line per test with all fields of research R6; `just --show test-commit`
  and `just --show test-push` name the respective canonical `local-check --scope staged`
  and `local-check --scope push` commands, and `just --show test-ci` retains `test`.
  **Acceptance**: the complete recorded tier 1 meets its unchanged 300-second bound;
  the real local Git candidates receive the shared syntax checks, while full product and
  consumer acceptance remains in CI and at implementation milestones. **Supplies**: K FR-043 for the notebook part
  of the test records. **Inputs**: T003, which puts the native mathlib-free plugin and its tier-1
  client tests (`test_native_v2.py`, `test_request_controls.py`, `test_native_session.py`) on
  `main`.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

## Phase 2: Toolchain

**Acceptance**: The full original historical toolchain alignment acceptance remains required.

**Checkpoint**: run the existing private `just test-commit` gate before the workflow-owned commit, then `just test-push` before its publication. The focused acceptance below remains required; these gates do not replace it.

### Unit 4: T004
Paths: release.toml, worker/lean-toolchain, dsls/nbdsl/lean-toolchain, dsls/nbdsl/lakefile.lean, dsls/nbdsl/lake-manifest.json, :(glob)worker/**, :(glob)records/timing/**

- [ ] T004 Align the toolchain (FR-015; research R8). Set `leanprover/lean4:v4.36.0-rc2` in
  `release.toml`, `worker/lean-toolchain` and `dsls/nbdsl/lean-toolchain`; set Mathlib `master`
  at 5d0d3c0 in `dsls/nbdsl/lakefile.lean` and its `lake-manifest.json`; repair the worker
  sources that the Lean change breaks.
  **Files**: `release.toml`, `worker/lean-toolchain`, `dsls/nbdsl/lean-toolchain`,
  `dsls/nbdsl/lakefile.lean`, `dsls/nbdsl/lake-manifest.json`, the `worker/` sources that the
  change breaks.
  **Check**: `just test-tier1` and `just test` pass on v4.36.0-rc2, and the `ready` frame of the
  built worker has `"lean":"4.36.0-rc2"`.
  **Acceptance**: the worker and NbDsl build on the pins of lean-cas-dsl `main`. **Supplies**: the
  worker at the toolchain of the ported kernel, which K:T093 locks through the release of T014.
  **Consumes**: K:T352, the port of the lean-cas-dsl kernel branch to the research-image pins
  (lean-cas-dsl issue #90). **Inputs**: T002, T003; K:T352, done first in lean-cas-dsl.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

## Phase 3: User Story 1 - Connected cells that use retained results

**Acceptance**: All original connected-cell and ordinary-Lean-command scenarios pass.

**Checkpoint**: run the existing private `just test-commit` gate before the workflow-owned commit, then `just test-push` before its publication. The focused acceptance below remains required; these gates do not replace it.

### Unit 5: T005
Paths: worker/Worker.lean, nbdsl_kernel/nbdsl_kernel/worker/client.py, nbdsl_kernel/nbdsl_kernel/kernel.py, nbdsl_kernel/tests/test_native_v2.py, :(glob)records/timing/**, nbdsl_kernel/tests/test_restart.py

- [ ] T005 [US1] Make every execution name its parent and reply `unavailable` for a missing
  parent. In `worker/Worker.lean` (`execute`, `failedExecution`), reply research R1. In
  `nbdsl_kernel/nbdsl_kernel/worker/client.py` remove `execute` without a parent; in
  `nbdsl_kernel/nbdsl_kernel/kernel.py` (`_execute_once`, `_run_init_cell`) compute the parent of
  research R4 for every path. Add the tests to `nbdsl_kernel/tests/test_native_v2.py`: A binds,
  B on A's snapshot uses it, a missing parent is unavailable and runs nothing, a failed cell
  keeps its parent. Migrate the existing production-client calls in
  `test_restart.py` to explicit parents and update
  `test_replay_is_rejected_and_no_committed_source_is_recovered`'s old-snapshot
  assertion to `status == "unavailable"`, `reason == "snapshot_unavailable"`,
  no commit and no outputs. Preserve all actual loss/fresh-session controls.
  **Files**: `worker/Worker.lean`, `nbdsl_kernel/nbdsl_kernel/worker/client.py`,
  `nbdsl_kernel/nbdsl_kernel/kernel.py`, `nbdsl_kernel/tests/test_native_v2.py`,
  `nbdsl_kernel/tests/test_restart.py`.
  **Check**: `uv run --project nbdsl_kernel pytest nbdsl_kernel/tests/test_native_v2.py nbdsl_kernel/tests/test_restart.py`.
  **Acceptance**: User Story 1 scenarios 1 to 4 pass in tier 1. **Supplies**: K:T085, K:T087.
  **Inputs**: T003.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

### Unit 6: T015
Paths: worker/Worker/Frontend.lean, worker/Worker.lean, worker/Worker/NativeSession.lean, nbdsl_kernel/tests/test_native_v2.py, :(glob)records/timing/**

- [ ] T015 [US1] Elaborate ordinary Lean commands in cells (FR-017; research R11). In
  `worker/Worker/Frontend.lean` and `worker/Worker.lean` (`execute`), elaborate an ordinary Lean
  command of a cell in the environment of its parent snapshot, through the plugin, and commit its
  declarations with the cell; `worker/Worker/NativeSession.lean` keeps its state unchanged apart
  from them. Add the test to `nbdsl_kernel/tests/test_native_v2.py`: a cell `def two : Nat := 2`,
  then a cell `#guard two == 2` on its snapshot.
  **Files**: `worker/Worker/Frontend.lean`, `worker/Worker.lean`,
  `worker/Worker/NativeSession.lean`, `nbdsl_kernel/tests/test_native_v2.py`.
  **Check**: `uv run --project nbdsl_kernel pytest nbdsl_kernel/tests/test_native_v2.py`.
  **Acceptance**: User Story 1 scenario 5 passes in tier 1. **Supplies**: the worker part of
  K:T347. **Inputs**: T005.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

## Phase 4: User Story 2 - Inspection that executes nothing

**Acceptance**: All original inert success/error query and zero-source mismatch controls pass.

**Checkpoint**: run the existing private `just test-commit` gate before the workflow-owned commit, then `just test-push` before its publication. The focused acceptance below remains required; these gates do not replace it.

### Unit 7: T006
Paths: nbdsl_kernel/nbdsl_kernel/kernel.py, nbdsl_kernel/nbdsl_kernel/handlers.py, worker/Worker.lean, worker/Worker/Query.lean, nbdsl_kernel/tests/test_request_controls.py, :(glob)records/timing/**

- [ ] T006 [US2] Complete the query guards and the error paths. In `kernel.py` and
  `handlers.py`, answer `unavailable/worker_absent` for inspect and complete with no worker and
  start nothing. In `worker/Worker.lean` (`handle`, `query`) answer research R2 for unknown
  operations and modes. In `worker/Worker/Query.lean`, confirm that no success path or error
  path calls `Meta.ppExpr`, a delaborator, a documentation callback or a lazy field. Add a
  side-effecting delaborator and a documentation hook to a test prelude in
  `nbdsl_kernel/tests/test_request_controls.py` and assert that inspection does not run them.
  **Files**: `nbdsl_kernel/nbdsl_kernel/kernel.py`, `nbdsl_kernel/nbdsl_kernel/handlers.py`,
  `worker/Worker.lean`, `worker/Worker/Query.lean`, `nbdsl_kernel/tests/test_request_controls.py`.
  **Check**: `uv run --project nbdsl_kernel pytest nbdsl_kernel/tests/test_request_controls.py
  nbdsl_kernel/tests/test_identity.py`.
  **Acceptance**: User Story 2 scenarios 1 to 4 pass in tier 1; zero source bytes reach an
  incompatible worker (`test_identity.py`). **Supplies**: K:T084, K:T086, K:T087, and the worker
  part of K:T098 (non-extensible formatting of the plugin's descriptors in `Query.lean` on the
  success and error paths). **Inputs**: T005, T015; include the actual ordinary-command query path.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

## Phase 5: User Story 3 - Cancellation

**Acceptance**: All original cancellation, duplicate-ID, drain and force invalidation controls pass.

**Checkpoint**: run the existing private `just test-commit` gate before the workflow-owned commit, then `just test-push` before its publication. The focused acceptance below remains required; these gates do not replace it.

### Unit 8: T007
Paths: nbdsl_kernel/tests/test_request_controls.py, nbdsl_kernel/tests/test_native_v2.py, nbdsl_kernel/tests/jupyter_helpers.py, worker/Worker.lean, :(glob)records/timing/**

- [ ] T007 [US3] Test the commit/cancel gate through Jupyter interrupts. In
  `nbdsl_kernel/tests/test_request_controls.py` add: a queued cell cancelled before it starts; a
  cell that commits before the cancel (`already_committed` with its commit); an unknown target
  (`not_found`); an invalid mode (protocol error); a repeated transport ID with an identical
  payload, a changed payload and a different operation, each answered by the duplicate
  diagnostic while the original execution still settles with its own reply. Repair
  `worker/Worker.lean` (`cancel`) where a test fails.
  Implement these checks at the actual worker, not only c914cd1's
  ControlledClient/ReplyTrace adapter controls, which expressly disclaim native
  lifecycle acceptance. Reuse and extend `test_native_v2.py`'s real Wire framing/
  negotiation and the installed Jupyter harness. Supply deterministic test
  synchronization at the existing `Worker.readerLoop` request admission/queue and
  `Worker.execute` prepublication boundary, so a queued real request and both
  commit/cancel orders can be exercised without invented source sleeps or a
  replacement semantic plugin. Do not hold the Gate mutex while waiting for the
  test controller; cancellation must retain its actual native linearization.
  Disable this synchronization in ordinary operation and preserve the unchanged
  wire protocol, command source, scheduler and production results. Record and check
  the real body/commit/dispatch outcomes; an injected expected reply is not evidence.
  The completed control fixture must run against the published NativeSession and
  later the actual CAS plugin/owned C13 cells at002 T003. Extend the existing test
  files/worker boundary only; no additional runner or public control protocol.
  **Files**: `nbdsl_kernel/tests/test_request_controls.py`, `nbdsl_kernel/tests/test_native_v2.py`,
  `nbdsl_kernel/tests/jupyter_helpers.py`, `worker/Worker.lean`.
  **Check**: `uv run --project nbdsl_kernel pytest nbdsl_kernel/tests/test_request_controls.py`.
  **Acceptance**: User Story 3 scenarios 1, 2, 3 and 5 and the duplicate-ID edge cases pass in
  tier 1. **Supplies**: K:T088, the duplicate-ID part of K:T091. **Inputs**: T005.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

### Unit 9: T008
Paths: worker/Worker/Cell.lean, worker/Worker.lean, nbdsl_kernel/nbdsl_kernel/protocol.py, worker/Worker/NativeSession.lean, nbdsl_kernel/tests/test_native_session.py, :(glob)records/timing/**

- [ ] T008 [US3] [US4] Carry the drain report and force invalidation. Replace
  `Active.draining : BaseIO Bool` in `worker/Worker/Cell.lean` with `drainReport` (research R3);
  carry `drain` in `commitStatus` and the cooperative `cancel` reply of `worker/Worker.lean`;
  model it in `nbdsl_kernel/nbdsl_kernel/protocol.py`; implement it in
  `worker/Worker/NativeSession.lean`. Add tests to `nbdsl_kernel/tests/test_native_session.py`:
  a cancelled draining cell reports `draining`, then `drained`; force returns the exact
  invalidated owners and a later use of a dependent reference is unavailable before dispatch.
  Extend the existing real Wire/Jupyter fixture with synchronization at the
  actual active-owner/drain lifecycle, preserving the owner's real resource and
  invalidation outcomes. Demonstrate draining then drained and exact forced owner
  loss using the actual native operation; do not supply a fabricated Active result.
  Its reusable fixture must accept the published CAS tuple and the T161-owned
  C13 action schedule for002 T003, so current and older dependent references and
  an unrelated retained reference are checked at the real owner. Keep the generic
  NativeSession controls complete; no CAS-only sleep or replacement plugin.
  **Files**: `worker/Worker/Cell.lean`, `worker/Worker.lean`, `nbdsl_kernel/nbdsl_kernel/protocol.py`,
  `worker/Worker/NativeSession.lean`, `nbdsl_kernel/tests/test_native_session.py`.
  **Check**: `uv run --project nbdsl_kernel pytest nbdsl_kernel/tests/test_native_session.py`.
  **Acceptance**: User Story 3 scenario 4 and User Story 4 scenarios 1 and 2 pass in tier 1 with
  the native plugin. **Supplies**: the wire part of K:T089, K:T090, K:T091; K:T089 and K:T090 run
  these tests through the CAS plugin. **Inputs**: T007.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

## Phase 6: User Story 5 - Restart with no replay

**Acceptance**: Every original explicit restart/no-replay assertion passes.

**Checkpoint**: run the existing private `just test-commit` gate before the workflow-owned commit, then `just test-push` before its publication. The focused acceptance below remains required; these gates do not replace it.

### Unit 10: T009
Paths: nbdsl_kernel/nbdsl_kernel/worker/client.py, nbdsl_kernel/nbdsl_kernel/kernel.py, nbdsl_kernel/tests/test_restart.py, :(glob)records/timing/**

- [ ] T009 [US5] Remove implicit restart and replay. Delete `restart_and_replay` from
  `worker/client.py` and every caller; keep `restart_fresh` as the explicit restart; make worker
  death answer unavailable with no implicit start in `kernel.py`. Rewrite
  `nbdsl_kernel/tests/test_restart.py` to assert: a fresh nonce after restart, snapshot 0 only,
  an unchanged external execution counter, an old reference unavailable, and a lost reply
  reported as `unavailable/connection_lost_after_send` with no resend.
  Replace the existing forbidden `restart_and_replay()` test invocation with an
  exact production API-absence assertion, retaining the rest of that test's actual
  source-divergence, fresh nonce, zero snapshot, old-reference and no-restoration
  observations. Retain `test_repeated_fresh_session_never_restores_a_cache`,
  `test_worker_death_is_reported_without_restarting`,
  `test_worker_death_after_external_effect_does_not_rerun_the_cell` and the
  noncooperative-interrupt control. The installed NbDsl/CAS journeys retain T003's
  complete migrated loss/fresh-session expectations; none awaits or authorizes replay.
  **Files**: `nbdsl_kernel/nbdsl_kernel/worker/client.py`, `nbdsl_kernel/nbdsl_kernel/kernel.py`,
  `nbdsl_kernel/tests/test_restart.py`.
  **Check**: `uv run --project nbdsl_kernel pytest nbdsl_kernel/tests/test_restart.py`
  passes every named control. Assert that the actual production client exposes no
  `restart_and_replay`, `cache_dir` or `ledger`, and audit the production worker/client
  owners for no replay/session-cache implementation or caller. This replaces the
  broad textual grep, which also matches required no-replay policy strings and
  negative-test names; their removal is not a behavioral acceptance condition.
  **Acceptance**: User Story 5 scenarios 1 to 3 pass in tier 1. **Supplies**: K:T093.
  **Inputs**: T008.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

## Phase 7: User Story 6 - Automatic display once per event

**Acceptance**: All original once-per-event MIME and failure controls pass.

**Checkpoint**: run the existing private `just test-commit` gate before the workflow-owned commit, then `just test-push` before its publication. The focused acceptance below remains required; these gates do not replace it.

### Unit 11: T010
Paths: nbdsl_kernel/tests/test_e2e.py, nbdsl_kernel/tests/test_cas_display.py, nbdsl_kernel/nbdsl_kernel/cas_display.py, nbdsl_kernel/nbdsl_kernel/rendering.py, nbdsl_kernel/nbdsl_kernel/handlers.py, :(glob)records/timing/**

- [ ] T010 [US6] Test one emission per result end to end. In `nbdsl_kernel/tests/test_e2e.py`,
  run a cell with two results through the installed kernelspec and count exactly two display
  messages, each with `text/latex` and `text/plain` in one bundle; a duplicated batch displays
  once; a failed cell displays nothing; no backend, routing or timing text appears. Repair
  `cas_display.py`, `rendering.py` or `handlers.py` where a test fails.
  **Files**: `nbdsl_kernel/tests/test_e2e.py`, `nbdsl_kernel/tests/test_cas_display.py`,
  `nbdsl_kernel/nbdsl_kernel/cas_display.py`, `nbdsl_kernel/nbdsl_kernel/rendering.py`,
  `nbdsl_kernel/nbdsl_kernel/handlers.py`.
  **Check**: `just test` (tier 2; it runs `test_e2e.py` through the installed kernelspec) and
  `uv run --project nbdsl_kernel pytest nbdsl_kernel/tests/test_cas_display.py`.
  **Acceptance**: User Story 6 scenarios 1 to 4 pass in tier 2 and the deduplication test passes
  in tier 1. **Supplies**: K:T099, which runs these display tests with the CAS batch of K:T092.
  **Inputs**: T009.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

## Phase 8: Cross-cutting

**Acceptance**: All original logging, historical consumer qualification, documentation and release acceptance remains required; current CAS consumes generic prerequisites only by their actual inputs.

**Checkpoint**: run the existing private `just test-commit` gate before the workflow-owned commit, then `just test-push` before its publication. The focused acceptance below remains required; these gates do not replace it.

### Unit 12: T011
Paths: worker/Worker.lean, nbdsl_kernel/nbdsl_kernel/worker/client.py, nbdsl_kernel/nbdsl_kernel/kernel.py, nbdsl_kernel/nbdsl_kernel/install.py, nbdsl_kernel/tests/test_application_log.py, :(glob)records/timing/**

- [ ] T011 Write the application logs (FR-014; research R5). Add `--log-file` to the worker
  arguments in `worker/Worker.lean` and write one record per request; write the client records in
  `worker/client.py`; pass the paths from `kernel.py` and `install.py`. Add a tier-1 test that
  runs connected cells and reads both logs.
  **Files**: `worker/Worker.lean`, `nbdsl_kernel/nbdsl_kernel/worker/client.py`,
  `nbdsl_kernel/nbdsl_kernel/kernel.py`, `nbdsl_kernel/nbdsl_kernel/install.py`,
  `nbdsl_kernel/tests/test_application_log.py` (new).
  **Check**: `uv run --project nbdsl_kernel pytest nbdsl_kernel/tests/test_application_log.py`.
  **Acceptance**: for each request the logs hold every field of research R5; the notebook shows
  none of it. **Supplies**: K FR-043, the worker part of the application log (its kernel part is
  the session log of lean-cas-dsl T127). **Inputs**: T010.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

### Unit 13: T012
Paths: scripts/qualify_consumer.sh, .github/workflows/ci.yml, :(glob)conformance/**, conformance/README.md, conformance/test_semantic.py, :(glob)records/timing/**

- [ ] T012 [US1] [US4] Qualify against a real `KernelSession` (FR-023). Pin
  `scripts/qualify_consumer.sh` to the lean-cas-dsl revision of research R9 (the head of the
  kernel-source branch with this repository's toolchain and K:T038, K:T085, K:T086 and K:T090
  checked), write its hash into the script and the commit body, make the script refuse another
  revision, and replace the `sage -python` start; run the qualification job of
  `.github/workflows/ci.yml` in the research image and delete its Sage 10.7 micromamba step; add a
  qualification notebook in `conformance/` with CAS cells: a retained value used in a later cell
  with one dispatch in the application log; a missing parent that is `unavailable` and runs
  nothing; a forced owner whose dependent use is unavailable; inspection with zero dispatches.
  Update `conformance/README.md` and the `casdsl` row of `conformance/test_semantic.py`.
  Qualify the complete protocol-2 loss/fresh-session migration from T003 against this
  actual historical consumer: the old `confN` result is unavailable after worker loss,
  no replacement/resend occurs, a deliberately fresh installed session has no prior
  bindings or usable old references, and only explicit resubmission computes again.
  Retain the live-session factor result, extension rollback, rich MIME, ordinary
  queries, isolation, effect-once/lost-reply and all original lifecycle controls.
  The immutable protocol-1 archive oracle is not applied to this protocol-2 tuple.
  **Files**: `scripts/qualify_consumer.sh`, `.github/workflows/ci.yml`, the qualification notebook
  of `conformance/` (new), `conformance/README.md`, `conformance/test_semantic.py`.
  **Check**: `scripts/qualify_consumer.sh <exact-worker-candidate-sha> <qualification-workdir>` (tier 3) passes; the script exits
  nonzero on a revision with another toolchain or with one of K:T038, K:T085, K:T086 and K:T090
  unchecked.
  Run the script and conformance from that exact matching historical worker checkout.
  Its BASELINE is the separately pinned actual R9 consumer SHA, not the worker argument.
  T004 supplies4.36.0-rc2/Mathlib 5d0d3c0; the separate historical owner supplies K:T352
  and the named kernel prerequisites. Refuse mismatched script/worker/client/consumer/
  compiler/protocol identities before builds. Preserve every actual build/setup,
  roundtrip, end-to-end and semantic-conformance check.
  **Acceptance**: tier 3 passes on the pinned revision. **Consumes**: K:T038, the public entrance;
  K:T085, K:T086 and K:T090, the notebook-session source of execution, inspection and
  invalidation (research R9). **Supplies**: the notebook path of the notebook checkpoint N1
  (K:T093); the notebook-launch part of K:T153. **Inputs**: T004, T006, T011; K:T038, K:T085, K:T086
  and K:T090, done first in lean-cas-dsl.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

### Unit 14: T013
Paths: docs/protocol.md, docs/architecture.md, docs/plugins.md, README.md, jupyterlab_nbdsl/README.md, justfile, :(glob)records/timing/**

- [ ] T013 Bring the documents into agreement with protocol 2 (FR-021): `docs/protocol.md` (the
  frames of `contracts/wire-protocol-2.md`), `docs/architecture.md`, `docs/plugins.md` (remove
  the replayability law at `:34` and the `unsupported` seam), `README.md` (limits and verify
  section), `jupyterlab_nbdsl/README.md` (the word lists follow the lean-cas-dsl reader of
  `CasCompiler/`), the `justfile` header.
  **Files**: `docs/protocol.md`, `docs/architecture.md`, `docs/plugins.md`, `README.md`,
  `jupyterlab_nbdsl/README.md`, `justfile`.
  **Check**: `grep -rn -i -E 'replay|session[ _]cache|protocol 1|unsupported|restart' README.md
  docs/ jupyterlab_nbdsl/README.md justfile` shows no sentence that gives replay, a session cache,
  protocol 1 or an implicit restart as behaviour of this repository.
  **Acceptance**: the documents describe protocol 2 only. **Supplies**: none. **Inputs**: T011.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

### Unit 15: T014
Paths: release.toml, scripts/release_projection.py, :(glob)nbdsl_kernel/**, :(glob)jupyterlab_nbdsl/**, :(glob)worker/**, :(glob)records/timing/**

- [ ] T014 Release 2.0.0 (FR-022). Set `release.version = "2.0.0"` in `release.toml`, run
  `scripts/release_projection.py`, tag `v2.0.0` on `main`.
  **Files**: `release.toml`, the files that `scripts/release_projection.py` writes.
  **Check**: `gh release view v2.0.0 --repo dzackgarza/lean-jupyter-kernel` shows the release
  that the release workflow published, at a commit of `main`.
  **Acceptance**: the release workflow publishes `v2.0.0`. **Supplies**: the immutable pin that
  lean-cas-dsl locks for `nbdsl-worker` (K:T093 and issue #90). **Inputs**: T012, T013 and the complete first-fifteen-task closure,
  explicitly including T015. Qualify the actual historical H36 tree and projections
  before tagging. The existing release workflow accepts a tagged commit in main
  ancestry: ordinary forward integration can retain H36 while current HEAD keeps its
  newer compiler. Tag only the qualified2.0.0 tree, with no retargeting, history rewrite
  or current-source downgrade.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

## Phase 9: User Story 7 - The Lean language server in Lean notebook cells

**Acceptance**: The complete original language-server channel acceptance remains required.

**Checkpoint**: run the existing private `just test-commit` gate before the workflow-owned commit, then `just test-push` before its publication. The focused acceptance below remains required; these gates do not replace it.

### Unit 16: T016
Paths: dsl-notebooks/lean-language-server.ipynb, :(glob)jupyterlab_nbdsl/src/**, jupyterlab_nbdsl/package.json, specs/001-worker-protocol-2/research.md, :(glob)records/timing/**

- [ ] T016 [US7] Spike the two adapters of the language-server channel (plan, "The Lean language
  server"; research R10; issue #20). Build the two-cell Mathlib-backed specimen notebook of User
  Story 7 on the `nbdsl` kernelspec in `dsl-notebooks/`, and run its steps (edit without
  execution, goal and hover in the later cell, line insertion, cell reorder, infoview suggestion,
  server restart, hidden panel) on adapter A (`jupyterlab-lsp` virtual document) and adapter B (a
  real file in `dsls/nbdsl` under `lake serve`), each with the upstream infoview in a JupyterLab
  panel. Record in research R10 the result of each step for each adapter, with its URI, project
  root, import resolution and notification flow, and the adapter that the plan's rule keeps.
  **Files**: `dsl-notebooks/lean-language-server.ipynb`, `jupyterlab_nbdsl/src/`,
  `jupyterlab_nbdsl/package.json`, `specs/001-worker-protocol-2/research.md`.
  **Check**: in JupyterLab in the research image, the steps of the specimen run on both adapters,
  and research R10 holds the result of every step for each adapter.
  **Acceptance**: research R10 names the kept adapter. **Supplies**: none. **Inputs**: T011.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

### Unit 17: T017
Paths: :(glob)jupyterlab_nbdsl/src/**, jupyterlab_nbdsl/package.json, jupyterlab_nbdsl/ui-tests/language-server.spec.ts, docs/architecture.md, jupyterlab_nbdsl/README.md, :(glob)records/timing/**

- [ ] T017 [US7] Make the kept adapter the language-server channel (FR-018, FR-019): turned on per
  notebook, off on `casdsl`; the infoview host API with cursor changes, relayed notifications,
  navigation and edits mapped to cells, and the RPC session kept alive. Add
  `jupyterlab_nbdsl/ui-tests/language-server.spec.ts` (`@jupyterlab/galata`) in the research
  image: the specimen steps of User Story 7, the worker log with no request from them, and a
  `casdsl` notebook whose edits send no cell text to a language server. Document the channel in
  `docs/architecture.md` and `jupyterlab_nbdsl/README.md`.
  **Files**: `jupyterlab_nbdsl/src/`, `jupyterlab_nbdsl/package.json`,
  `jupyterlab_nbdsl/ui-tests/language-server.spec.ts` (new), `docs/architecture.md`,
  `jupyterlab_nbdsl/README.md`.
  **Check**: `just test` runs `language-server.spec.ts` through Galata in the research image.
  **Acceptance**: User Story 7 scenarios 1 to 5 pass in tier 2 (SC-010). **Supplies**: issue #20.
  **Inputs**: T016.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

## Dependencies

| Task | Complete inputs |
| --- | --- |
| T001 | none |
| T003 | T001; published QC009 and complete native Lean001 T0094.32 release before archive checks |
| T002 | T003 |
| T004 | T002, T003; historical K:T352; complete native Lean001 T0104.36 release |
| T005 | T003 |
| T015 | T005 |
| T006 | T005, T015 |
| T007 | T005 |
| T008 | T007 |
| T009 | T008 |
| T010 | T009 |
| T011 | T010 |
| T012 | T004, T006, T011; historical K:T038, T085, T086, T090 |
| T013 | T011 |
| T014 | T012, T013, T015; entire first-fifteen closure |
| T016 | T011; complete independent P3 branch |
| T017 | T016 |

T002/T006/T013/T015 contain the complete twelve-task generic closure. The new current
compiler producer is feature002 T008, not historical T004. Its complete publication
precedes CAS T173, whose completed publication precedes feature002 T001.
Historical4.36 release and P3 language-server acceptance remain complete obligations.
K:T085 consumes completed notebook T003 and T005; K:T086 consumes T003 and T006;
K:T090 consumes T008 with all predecessors. These are actual producer edges into
those separately implemented historical CAS tasks. Each then passes its complete
historical acceptance before T012. No historical K ID is renamed as current CAS. The shared
[DOT](../002-cas-public-session/dependencies.dot) shows these local branches;
external owners retain their actual full task graphs.

## Coverage

| Requirement | Tasks |
| --- | --- |
| FR-001, FR-002, FR-011 | T003 |
| FR-003 | T003, T007 |
| FR-004 | T005 |
| FR-005, FR-006 | T006 |
| FR-007 | T007 |
| FR-008, FR-009, FR-010 | T008 |
| FR-012 | T009 |
| FR-013 | T010 |
| FR-014 | T002, T011 |
| FR-015 | T004 |
| FR-016 | T002 |
| FR-017 | T015 |
| FR-018, FR-019 | T016, T017 |
| FR-020 | T001 |
| FR-021 | T013 |
| FR-022 | T014 |
| FR-023 | T012 |

| Success criterion | Tasks |
| --- | --- |
| SC-001 | T005, T012 |
| SC-002 | T006 |
| SC-003 | T007, T008 |
| SC-004 | T008, T012 |
| SC-005 | T009 |
| SC-006 | T007 |
| SC-007 | T010 |
| SC-008 | T002, T011 |
| SC-009 | T002 |
| SC-010 | T017 |
