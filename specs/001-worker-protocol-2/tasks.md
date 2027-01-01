# Worker protocol 2 and the notebook client
<!-- GENERATED FROM plan.json — DO NOT EDIT -->

- **Feature:** `001-worker-protocol-2`
- **Workflow:** `owner-sdd`

<!-- itree-task-document:v1:start -->
## Milestone v1.1: Use an earlier Lean cell and inspect its declarations
Deliverable: A reader can run a command on a chosen committed parent, use its declarations in the next cell and inspect them without executing any code. A missing parent cannot trigger evaluation.
Inspect: Run `def two : Nat := 2`, then `#guard two == 2` on its snapshot. Inspect two, change the parent and repeat with a missing snapshot. Compare commits, dispatch counts and the unavailable reply. Check the T003 ancestry on main and the recorded 300-second tier 1.
Acceptance: just test

### Unit U01: T001
Paths: CONTRIBUTING.md, docs/development.md, AGENTS.md, :(glob)records/timing/**
Budget: 1.5h
Agent: standard
- [ ] T001 id = "T001"
    order = 0
    prerequisites = []
    requirements = ["FR-020"]
    evidence = {"pending": "T001 exact revisions, command results and observations from its stated checks"}
    goals = []
    description = "Create `CONTRIBUTING.md` with policies under stable IDs in categories `TEST`, `WIRE`, `LIFE` and `DOC` (FR-020). Seed them from `docs/development.md:61-65` (reply matching by `parent_header.msg_id`; no test that depends on module order) and `docs/dsl.md:104-116` (parser notes), and add `LIFE001`: recovery by replay or session cache after worker loss ⇒ report unavailable; only an explicit restart starts a worker. Each policy shows a defective contribution beside its replacement. Point `docs/development.md` and `AGENTS.md` to it. **Files**: `CONTRIBUTING.md` (new), `docs/development.md`, `AGENTS.md`."
    acceptance = "`grep -n -E '\\b(TEST|WIRE|LIFE|DOC)[0-9]{3}\\b' CONTRIBUTING.md` lists every policy; each listed policy has a defective example beside its replacement; `docs/development.md` and `AGENTS.md` link `CONTRIBUTING.md`. **Acceptance**: every policy has an ID, a category, a defective example and its replacement. **Supplies**: none. **Inputs**: none (constitution E3). **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance. Before the first implementation setup, build or check, verify the published AI000 T001 and QC000 T009 recorder, reader and publication interface in plan.md."

### Unit U02: T003
Paths: :(glob)worker/**, :(glob)nbdsl_kernel/**, :(glob)conformance/**, justfile, .github/workflows/ci.yml, README.md, docs/protocol.md, docs/development.md, AGENTS.md, :(glob)records/timing/**
Budget: 4h
Agent: standard
- [ ] T003 id = "T003"
    order = 1
    prerequisites = ["T001"]
    requirements = ["FR-001", "FR-002", "FR-011", "FR-003"]
    evidence = {"pending": "T003 exact revisions, command results and observations from its stated checks"}
    goals = []
    description = "Integrate the eight local protocol-2 commits (plan, \"The eight local protocol-2 commits\"). In the worktree of branch `integration/kernel-v1-20261106`, merge `origin/main` with a forward merge commit. Resolve the conflicts so that the trivia-only cell fix of 819849d, protocol 2 and the constitution all hold. Keep the merge for the first complete result. Use a fast-forward to main and preserve every commit. Reconcile the existing CI compat owner before protocol 2 publication: the retained archive regression runs the unchanged script/conformance from immutable c1e837554b4931709655beb2a32343d1f2ef5114 with that worker/client candidate and consumer 4c6fedafccfe77af80ac632efa780e967d726c14. The actual protocol 2 candidate independently runs all applicable generic/native/NbDsl checks. Do not pass current HEAD to that incompatible archive or remove its complete regression. Provide the existing central pytest focused interface as `test-file FILE [CASE]`, delegating to the published `ai-test-focus --runner pytest --file FILE [--case CASE]` on the already prepared native environment. It selects one small file or exact case with its native fixtures/configuration/assertions, without a build or installation; it is not the complete 300-second tier-1 gate. Keep preparation, full tier 1, complete product/consumer suites and task/milestone acceptance at their existing private boundaries. Reuse the existing shared recipes; add no local test dispatcher. Before this task's mandatory full product gate, migrate both protocol-2 positive replay oracles in `conformance/test_semantic.py`: `_recover` in the installed `test_nbdsl_journeys` and the worker-loss block in `test_casdsl_extension_boundaries`. A dead worker's next execute reports `worker_absent`, publishes no old result and starts no replacement. Exercise explicit close/new Session through the actual installed kernelspec: old definitions and snapshots/references remain unavailable; only deliberate resubmission establishes new bindings. Repeat the loss/fresh-session cycle. Retain every existing rollback (FAIL and PARSE), rich/incremental output, same-live-worker cancellation, query and isolation assertion. Preserve the real Init-worker lost-reply/effect-once tests in `test_restart.py`, including exactly one flushed effect and no implicit resending; use actual plugin operations in each installed DSL journey, not arbitrary Lean IO presumed valid as CAS source. Run the migrated NbDsl journey and all existing production-client/installed loss controls in the unchanged full `just test`; do not defer its correction to T009. The actual protocol-2 CAS journey is exercised with T012's compatible historical consumer and later 002 T001/T003/T006's current consumer. Only the immutable c1e8375/4c6feda protocol-1 archive retains its positive replay oracle. **Files**: `conformance/test_semantic.py`, `conformance/README.md`, `nbdsl_kernel/tests/test_restart.py`, `worker/Worker/Frontend.lean`, `nbdsl_kernel/tests/roundtrip.py`, `justfile`, `.github/workflows/ci.yml`, `README.md`, `docs/protocol.md`, `docs/development.md`, `AGENTS.md`."
    acceptance = "In that worktree, the repository QC gate `just test` passes on the merge commit; when the complete v1.1 result reaches main, `git merge-base --is-ancestor fb03325 origin/main` and `git merge-base --is-ancestor 819849d origin/main` succeed. **Acceptance at v1.1**: `origin/main` contains fc043aa to c914cd1 and 819849d; fb03325 resolves on GitHub. **Supplies**: K:T083, K:T084, the worker side of K:T085 and K:T086, K:T092, the client part of K:T099; the lock fb03325 of the lean-cas-dsl kernel branch. **Inputs**: T001. **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance. Use native Lean T009 for the immutable 4.32 regression. Check the forward merge and ancestry locally, then verify its published ancestry together with the connected cell and inspection result."

### Unit U03: T002
Paths: justfile, nbdsl_kernel/tests/conftest.py, nbdsl_kernel/tests/roundtrip.py, records/README.md, docs/development.md, :(glob)records/timing/**
Budget: 3h
Agent: standard
- [ ] T002 id = "T002"
    order = 2
    prerequisites = ["T003"]
    requirements = ["FR-014", "FR-016", "SC-008", "SC-009"]
    evidence = {"pending": "T002 exact revisions, command results and observations from its stated checks"}
    goals = []
    description = "Add the complete tier-1 development check and test records (FR-014, FR-016). In `justfile`, add `test-tier1` (research R7). Retain the installed shared staged/outgoing syntax delegation in `test-commit` and `test-push`; `test-ci` retains the complete `test`. Integrate the actual pytest fixtures/phases in `nbdsl_kernel/tests/conftest.py` and the roundtrip events in `nbdsl_kernel/tests/roundtrip.py` with the published shared recorder/reader/publication interface required by FR-014. Preserve all research R6 fields and `records/test-runs/<run-id>/log.txt` / `records/timing/<run-id>.jsonl`; no second timing writer is introduced. Create `records/README.md` that states the layout. Update the suite table of `docs/development.md` with the tier of each suite. **Files**: `justfile`, `nbdsl_kernel/tests/conftest.py` (new), `nbdsl_kernel/tests/roundtrip.py`, `records/README.md` (new), `docs/development.md`."
    acceptance = "`just test-tier1` finishes within 300 s on the development host and leaves one log and one timing line per test with all fields of research R6; `just --show test-commit` and `just --show test-push` name the respective canonical `local-check --scope staged` and `local-check --scope push` commands, and `just --show test-ci` retains `test`. **Acceptance**: the complete recorded tier 1 meets its unchanged 300-second bound; the real local Git candidates receive the shared syntax checks, while full product and consumer acceptance remains in CI and at implementation milestones. **Supplies**: K FR-043 for the notebook part of the test records. **Inputs**: T003, which puts the native mathlib-free plugin and its tier-1 client tests (`test_native_v2.py`, `test_request_controls.py`, `test_native_session.py`) in the checked merge. **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance."

### Unit U05: T005
Paths: worker/Worker.lean, nbdsl_kernel/nbdsl_kernel/worker/client.py, nbdsl_kernel/nbdsl_kernel/kernel.py, nbdsl_kernel/tests/test_native_v2.py, :(glob)records/timing/**, nbdsl_kernel/tests/test_restart.py
Budget: 3h
Agent: standard
- [ ] T005 id = "T005"
    order = 3
    prerequisites = ["T003"]
    requirements = ["FR-004", "SC-001"]
    evidence = {"pending": "T005 exact revisions, command results and observations from its stated checks"}
    goals = []
    description = "[US1] Make every execution name its parent and reply `unavailable` for a missing parent. In `worker/Worker.lean` (`execute`, `failedExecution`), reply research R1. In `nbdsl_kernel/nbdsl_kernel/worker/client.py` remove `execute` without a parent; in `nbdsl_kernel/nbdsl_kernel/kernel.py` (`_execute_once`, `_run_init_cell`) compute the parent of research R4 for every path. Add the tests to `nbdsl_kernel/tests/test_native_v2.py`: A binds, B on A's snapshot uses it, a missing parent is unavailable and runs nothing, a failed cell keeps its parent. Migrate the existing production-client calls in `test_restart.py` to explicit parents and update `test_replay_is_rejected_and_no_committed_source_is_recovered`'s old-snapshot assertion to `status == \"unavailable\"`, `reason == \"snapshot_unavailable\"`, no commit and no outputs. Preserve all actual loss/fresh-session controls. **Files**: `worker/Worker.lean`, `nbdsl_kernel/nbdsl_kernel/worker/client.py`, `nbdsl_kernel/nbdsl_kernel/kernel.py`, `nbdsl_kernel/tests/test_native_v2.py`, `nbdsl_kernel/tests/test_restart.py`."
    acceptance = "`uv run --project nbdsl_kernel pytest nbdsl_kernel/tests/test_native_v2.py nbdsl_kernel/tests/test_restart.py`. **Acceptance**: User Story 1 scenarios 1 to 4 pass in tier 1. **Supplies**: K:T085, K:T087. **Inputs**: T003. **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance."

### Unit U06: T015
Paths: worker/Worker/Frontend.lean, worker/Worker.lean, worker/Worker/NativeSession.lean, nbdsl_kernel/tests/test_native_v2.py, :(glob)records/timing/**
Budget: 3h
Agent: standard
- [ ] T015 id = "T015"
    order = 4
    prerequisites = ["T005"]
    requirements = ["FR-017"]
    evidence = {"pending": "T015 exact revisions, command results and observations from its stated checks"}
    goals = []
    description = "[US1] Elaborate ordinary Lean commands in cells (FR-017; research R11). In `worker/Worker/Frontend.lean` and `worker/Worker.lean` (`execute`), elaborate an ordinary Lean command of a cell in the environment of its parent snapshot, through the plugin, and commit its declarations with the cell; `worker/Worker/NativeSession.lean` keeps its state unchanged apart from them. Add the test to `nbdsl_kernel/tests/test_native_v2.py`: a cell `def two : Nat := 2`, then a cell `#guard two == 2` on its snapshot. **Files**: `worker/Worker/Frontend.lean`, `worker/Worker.lean`, `worker/Worker/NativeSession.lean`, `nbdsl_kernel/tests/test_native_v2.py`."
    acceptance = "`uv run --project nbdsl_kernel pytest nbdsl_kernel/tests/test_native_v2.py`. **Acceptance**: User Story 1 scenario 5 passes in tier 1. **Supplies**: the worker part of K:T347. **Inputs**: T005. **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance."

### Unit U07: T006
Paths: nbdsl_kernel/nbdsl_kernel/kernel.py, nbdsl_kernel/nbdsl_kernel/handlers.py, worker/Worker.lean, worker/Worker/Query.lean, nbdsl_kernel/tests/test_request_controls.py, :(glob)records/timing/**
Budget: 3h
Agent: standard
- [ ] T006 id = "T006"
    order = 5
    prerequisites = ["T005", "T015"]
    requirements = ["FR-005", "FR-006", "SC-002"]
    evidence = {"pending": "T006 exact revisions, command results and observations from its stated checks"}
    goals = []
    description = "[US2] Complete the query guards and the error paths. In `kernel.py` and `handlers.py`, answer `unavailable/worker_absent` for inspect and complete with no worker and start nothing. In `worker/Worker.lean` (`handle`, `query`) answer research R2 for unknown operations and modes. In `worker/Worker/Query.lean`, confirm that no success path or error path calls `Meta.ppExpr`, a delaborator, a documentation callback or a lazy field. Add a side-effecting delaborator and a documentation hook to a test prelude in `nbdsl_kernel/tests/test_request_controls.py` and assert that inspection does not run them. **Files**: `nbdsl_kernel/nbdsl_kernel/kernel.py`, `nbdsl_kernel/nbdsl_kernel/handlers.py`, `worker/Worker.lean`, `worker/Worker/Query.lean`, `nbdsl_kernel/tests/test_request_controls.py`."
    acceptance = "`uv run --project nbdsl_kernel pytest nbdsl_kernel/tests/test_request_controls.py nbdsl_kernel/tests/test_identity.py`. **Acceptance**: User Story 2 scenarios 1 to 4 pass in tier 1; zero source bytes reach an incompatible worker (`test_identity.py`). **Supplies**: K:T084, K:T086, K:T087, and the worker part of K:T098 (non-extensible formatting of the plugin's descriptors in `Query.lean` on the success and error paths). **Inputs**: T005, T015; include the actual ordinary-command query path. **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance. Check all connected-cell, ordinary-command and query controls, including an incompatible worker with zero source sent."

## Milestone v1.2: Interrupt a notebook and restart without replaying cells
Deliverable: An author can distinguish cancellation, a prior commit and an indeterminate reply. Results appear once. The owner can see which references a forced close invalidated and start a fresh session deliberately.
Inspect: Interrupt a queued cell and a running one. Inspect the drain report and the still usable parent. Repeat after the commit and compare its one MIME bundle to the application log. Disconnect after an effect, restart explicitly and verify a new nonce, snapshot zero and one effect.
Acceptance: just test

### Unit U08: T007
Paths: nbdsl_kernel/tests/test_request_controls.py, nbdsl_kernel/tests/test_native_v2.py, nbdsl_kernel/tests/jupyter_helpers.py, worker/Worker.lean, :(glob)records/timing/**
Budget: 4h
Agent: standard
- [ ] T007 id = "T007"
    order = 6
    prerequisites = ["T005"]
    requirements = ["FR-003", "FR-007", "SC-003", "SC-006"]
    evidence = {"pending": "T007 exact revisions, command results and observations from its stated checks"}
    goals = []
    description = "[US3] Test the commit/cancel gate through Jupyter interrupts. In `nbdsl_kernel/tests/test_request_controls.py` add: a queued cell cancelled before it starts; a cell that commits before the cancel (`already_committed` with its commit); an unknown target (`not_found`); an invalid mode (protocol error); a repeated transport ID with an identical payload, a changed payload and a different operation, each answered by the duplicate diagnostic while the original execution still settles with its own reply. Repair `worker/Worker.lean` (`cancel`) where a test fails. Implement these checks at the actual worker, not only c914cd1's ControlledClient/ReplyTrace adapter controls, which expressly disclaim native lifecycle acceptance. Reuse and extend `test_native_v2.py`'s real Wire framing/ negotiation and the installed Jupyter harness. Supply deterministic test synchronization at the existing `Worker.readerLoop` request admission/queue and `Worker.execute` prepublication boundary, so a queued real request and both commit/cancel orders can be exercised without invented source sleeps or a replacement semantic plugin. Do not hold the Gate mutex while waiting for the test controller; cancellation must retain its actual native linearization. Disable this synchronization in ordinary operation and preserve the unchanged wire protocol, command source, scheduler and production results. Record and check the real body/commit/dispatch outcomes; an injected expected reply is not evidence. The completed control fixture must run against the published NativeSession and later the actual CAS plugin/owned C13 cells at 002 T003. Extend the existing test files/worker boundary only; no additional runner or public control protocol. **Files**: `nbdsl_kernel/tests/test_request_controls.py`, `nbdsl_kernel/tests/test_native_v2.py`, `nbdsl_kernel/tests/jupyter_helpers.py`, `worker/Worker.lean`."
    acceptance = "`uv run --project nbdsl_kernel pytest nbdsl_kernel/tests/test_request_controls.py`. **Acceptance**: User Story 3 scenarios 1, 2, 3 and 5 and the duplicate-ID edge cases pass in tier 1. **Supplies**: K:T088, the duplicate-ID part of K:T091. **Inputs**: T005. **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance."

### Unit U09: T008
Paths: worker/Worker/Cell.lean, worker/Worker.lean, nbdsl_kernel/nbdsl_kernel/protocol.py, worker/Worker/NativeSession.lean, nbdsl_kernel/tests/test_native_session.py, :(glob)records/timing/**
Budget: 4h
Agent: standard
- [ ] T008 id = "T008"
    order = 7
    prerequisites = ["T007"]
    requirements = ["FR-008", "FR-009", "FR-010", "SC-003", "SC-004"]
    evidence = {"pending": "T008 exact revisions, command results and observations from its stated checks"}
    goals = []
    description = "[US3] [US4] Carry the drain report and force invalidation. Replace `Active.draining : BaseIO Bool` in `worker/Worker/Cell.lean` with `drainReport` (research R3); carry `drain` in `commitStatus` and the cooperative `cancel` reply of `worker/Worker.lean`; model it in `nbdsl_kernel/nbdsl_kernel/protocol.py`; implement it in `worker/Worker/NativeSession.lean`. Add tests to `nbdsl_kernel/tests/test_native_session.py`: a cancelled draining cell reports `draining`, then `drained`; force returns the exact invalidated owners and a later use of a dependent reference is unavailable before dispatch. Extend the existing real Wire/Jupyter fixture with synchronization at the actual active-owner/drain lifecycle, preserving the owner's real resource and invalidation outcomes. Demonstrate draining then drained and exact forced owner loss using the actual native operation; do not supply a fabricated Active result. Its reusable fixture must accept the published CAS tuple and the original T161 (now CAS #2 T217) C13 action schedule for 002 T003, so current and older dependent references and an unrelated retained reference are checked at the real owner. Keep the generic NativeSession controls complete; no CAS-only sleep or replacement plugin. **Files**: `worker/Worker/Cell.lean`, `worker/Worker.lean`, `nbdsl_kernel/nbdsl_kernel/protocol.py`, `worker/Worker/NativeSession.lean`, `nbdsl_kernel/tests/test_native_session.py`."
    acceptance = "`uv run --project nbdsl_kernel pytest nbdsl_kernel/tests/test_native_session.py`. **Acceptance**: User Story 3 scenario 4 and User Story 4 scenarios 1 and 2 pass in tier 1 with the native plugin. **Supplies**: the wire part of K:T089, K:T090, K:T091; K:T089 and K:T090 run these tests through the CAS plugin. **Inputs**: T007. **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance."

### Unit U10: T009
Paths: nbdsl_kernel/nbdsl_kernel/worker/client.py, nbdsl_kernel/nbdsl_kernel/kernel.py, nbdsl_kernel/tests/test_restart.py, :(glob)records/timing/**
Budget: 3h
Agent: standard
- [ ] T009 id = "T009"
    order = 8
    prerequisites = ["T008"]
    requirements = ["FR-012", "SC-005"]
    evidence = {"pending": "T009 exact revisions, command results and observations from its stated checks"}
    goals = []
    description = "[US5] Remove implicit restart and replay. Delete `restart_and_replay` from `worker/client.py` and every caller; keep `restart_fresh` as the explicit restart; make worker death answer unavailable with no implicit start in `kernel.py`. Rewrite `nbdsl_kernel/tests/test_restart.py` to assert: a fresh nonce after restart, snapshot 0 only, an unchanged external execution counter, an old reference unavailable, and a lost reply reported as `unavailable/connection_lost_after_send` with no resend. Replace the existing forbidden `restart_and_replay()` test invocation with an exact production API-absence assertion, retaining the rest of that test's actual source-divergence, fresh nonce, zero snapshot, old-reference and no-restoration observations. Retain `test_repeated_fresh_session_never_restores_a_cache`, `test_worker_death_is_reported_without_restarting`, `test_worker_death_after_external_effect_does_not_rerun_the_cell` and the noncooperative-interrupt control. The installed NbDsl/CAS journeys retain T003's complete migrated loss/fresh-session expectations; none awaits or authorizes replay. **Files**: `nbdsl_kernel/nbdsl_kernel/worker/client.py`, `nbdsl_kernel/nbdsl_kernel/kernel.py`, `nbdsl_kernel/tests/test_restart.py`."
    acceptance = "`uv run --project nbdsl_kernel pytest nbdsl_kernel/tests/test_restart.py` passes every named control. Assert that the actual production client exposes no `restart_and_replay`, `cache_dir` or `ledger`, and audit the production worker/client owners for no replay/session-cache implementation or caller. This replaces the broad textual grep, which also matches required no-replay policy strings and negative-test names; their removal is not a behavioral acceptance condition. **Acceptance**: User Story 5 scenarios 1 to 3 pass in tier 1. **Supplies**: K:T093. **Inputs**: T008. **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance. Check the complete native cancellation and drain matrix before closing the loss and fresh-session cases."

### Unit U11: T010
Paths: nbdsl_kernel/tests/test_e2e.py, nbdsl_kernel/tests/test_cas_display.py, nbdsl_kernel/nbdsl_kernel/cas_display.py, nbdsl_kernel/nbdsl_kernel/rendering.py, nbdsl_kernel/nbdsl_kernel/handlers.py, :(glob)records/timing/**
Budget: 2h
Agent: standard
- [ ] T010 id = "T010"
    order = 9
    prerequisites = ["T009"]
    requirements = ["FR-013", "SC-007"]
    evidence = {"pending": "T010 exact revisions, command results and observations from its stated checks"}
    goals = []
    description = "[US6] Test one emission per result end to end. In `nbdsl_kernel/tests/test_e2e.py`, run a cell with two results through the installed kernelspec and count exactly two display messages, each with `text/latex` and `text/plain` in one bundle; a duplicated batch displays once; a failed cell displays nothing; no backend, routing or timing text appears. Repair `cas_display.py`, `rendering.py` or `handlers.py` where a test fails. **Files**: `nbdsl_kernel/tests/test_e2e.py`, `nbdsl_kernel/tests/test_cas_display.py`, `nbdsl_kernel/nbdsl_kernel/cas_display.py`, `nbdsl_kernel/nbdsl_kernel/rendering.py`, `nbdsl_kernel/nbdsl_kernel/handlers.py`."
    acceptance = "`just test` (tier 2; it runs `test_e2e.py` through the installed kernelspec) and `uv run --project nbdsl_kernel pytest nbdsl_kernel/tests/test_cas_display.py`. **Acceptance**: User Story 6 scenarios 1 to 4 pass in tier 2 and the deduplication test passes in tier 1. **Supplies**: K:T099, which runs these display tests with the CAS batch of K:T092. **Inputs**: T009. **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance."

### Unit U12: T011
Paths: worker/Worker.lean, nbdsl_kernel/nbdsl_kernel/worker/client.py, nbdsl_kernel/nbdsl_kernel/kernel.py, nbdsl_kernel/nbdsl_kernel/install.py, nbdsl_kernel/tests/test_application_log.py, :(glob)records/timing/**
Budget: 3h
Agent: standard
- [ ] T011 id = "T011"
    order = 10
    prerequisites = ["T010"]
    requirements = ["FR-014", "SC-008"]
    evidence = {"pending": "T011 exact revisions, command results and observations from its stated checks"}
    goals = []
    description = "Write the application logs (FR-014; research R5). Add `--log-file` to the worker arguments in `worker/Worker.lean` and write one record per request; write the client records in `worker/client.py`; pass the paths from `kernel.py` and `install.py`. Add a tier-1 test that runs connected cells and reads both logs. **Files**: `worker/Worker.lean`, `nbdsl_kernel/nbdsl_kernel/worker/client.py`, `nbdsl_kernel/nbdsl_kernel/kernel.py`, `nbdsl_kernel/nbdsl_kernel/install.py`, `nbdsl_kernel/tests/test_application_log.py` (new)."
    acceptance = "`uv run --project nbdsl_kernel pytest nbdsl_kernel/tests/test_application_log.py`. **Acceptance**: for each request the logs hold every field of research R5; the notebook shows none of it. **Supplies**: K FR-043, the worker part of the application log (its kernel part is the session log of lean-cas-dsl T127). **Inputs**: T010. **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance."

### Unit U14: T013
Paths: docs/protocol.md, docs/architecture.md, docs/plugins.md, README.md, jupyterlab_nbdsl/README.md, justfile, :(glob)records/timing/**
Budget: 2h
Agent: standard
- [ ] T013 id = "T013"
    order = 11
    prerequisites = ["T011"]
    requirements = ["FR-021"]
    evidence = {"pending": "T013 exact revisions, command results and observations from its stated checks"}
    goals = []
    description = "Bring the documents into agreement with protocol 2 (FR-021): `docs/protocol.md` (the frames of `contracts/wire-protocol-2.md`), `docs/architecture.md`, `docs/plugins.md` (remove the replayability law at `:34` and the `unsupported` seam), `README.md` (limits and verify section), `jupyterlab_nbdsl/README.md` (the word lists follow the lean-cas-dsl reader of `CasCompiler/`), the `justfile` header. **Files**: `docs/protocol.md`, `docs/architecture.md`, `docs/plugins.md`, `README.md`, `jupyterlab_nbdsl/README.md`, `justfile`."
    acceptance = "`grep -rn -i -E 'replay|session[ _]cache|protocol 1|unsupported|restart' README.md docs/ jupyterlab_nbdsl/README.md justfile` shows no sentence that gives replay, a session cache, protocol 1 or an implicit restart as behaviour of this repository. **Acceptance**: the documents describe protocol 2 only. **Supplies**: none. **Inputs**: T011. **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance."

## Milestone v1.3: Use protocol 2 in the original KernelSession on Lean 4.36
Deliverable: The original consumer can pin the v2.0.0 worker and use, inspect and invalidate retained notebook values on its supported compiler.
Inspect: Run the matching historical consumer qualification of T012, including the pin refusals and the loss and fresh-session cases. Inspect the worker ready frame, real retained values and the v2.0.0 release ancestry.
Acceptance: just test

### Unit U04: T004
Paths: release.toml, worker/lean-toolchain, dsls/nbdsl/lean-toolchain, dsls/nbdsl/lakefile.lean, dsls/nbdsl/lake-manifest.json, :(glob)worker/**, :(glob)records/timing/**
Budget: 4h
Agent: standard
- [ ] T004 id = "T004"
    order = 12
    prerequisites = ["T002", "T003"]
    requirements = ["FR-015"]
    evidence = {"pending": "T004 exact revisions, command results and observations from its stated checks"}
    goals = []
    description = "Align the toolchain (FR-015; research R8). Set `leanprover/lean4:v4.36.0-rc2` in `release.toml`, `worker/lean-toolchain` and `dsls/nbdsl/lean-toolchain`; set Mathlib `master` at 5d0d3c0 in `dsls/nbdsl/lakefile.lean` and its `lake-manifest.json`; repair the worker sources that the Lean change breaks. **Files**: `release.toml`, `worker/lean-toolchain`, `dsls/nbdsl/lean-toolchain`, `dsls/nbdsl/lakefile.lean`, `dsls/nbdsl/lake-manifest.json`, the `worker/` sources that the change breaks."
    acceptance = "`just test-tier1` and `just test` pass on v4.36.0-rc2, and the `ready` frame of the built worker has `\"lean\":\"4.36.0-rc2\"`. **Acceptance**: the worker and NbDsl build on the pins of lean-cas-dsl `main`. **Supplies**: the worker at the toolchain of the ported kernel, which K:T093 locks through the release of T014. **Consumes**: K:T352, the port of the lean-cas-dsl kernel branch to the research-image pins (lean-cas-dsl issue #90). **Inputs**: T002, T003; K:T352, done first in lean-cas-dsl. **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance. Use the native Lean T010 qualification for 4.36."

### Unit U13: T012
Paths: scripts/qualify_consumer.sh, .github/workflows/ci.yml, :(glob)conformance/**, conformance/README.md, conformance/test_semantic.py, :(glob)records/timing/**
Budget: 4h
Agent: standard
- [ ] T012 id = "T012"
    order = 13
    prerequisites = ["T004", "T006", "T011"]
    requirements = ["FR-023", "SC-001", "SC-004"]
    evidence = {"pending": "T012 exact revisions, command results and observations from its stated checks"}
    goals = []
    description = "[US1] [US4] Qualify against a real `KernelSession` (FR-023). Pin `scripts/qualify_consumer.sh` to the lean-cas-dsl revision of research R9 (the head of the kernel-source branch with this repository's toolchain and K:T038, K:T085, K:T086 and K:T090 checked), write its hash into the script and the commit body, make the script refuse another revision, and replace the `sage -python` start; run the qualification job of `.github/workflows/ci.yml` in the research image and delete its Sage 10.7 micromamba step; add a qualification notebook in `conformance/` with CAS cells: a retained value used in a later cell with one dispatch in the application log; a missing parent that is `unavailable` and runs nothing; a forced owner whose dependent use is unavailable; inspection with zero dispatches. Update `conformance/README.md` and the `casdsl` row of `conformance/test_semantic.py`. Qualify the complete protocol-2 loss/fresh-session migration from T003 against this actual historical consumer: the old `confN` result is unavailable after worker loss, no replacement/resend occurs, a deliberately fresh installed session has no prior bindings or usable old references, and only explicit resubmission computes again. Retain the live-session factor result, extension rollback, rich MIME, ordinary queries, isolation, effect-once/lost-reply and all original lifecycle controls. The immutable protocol-1 archive oracle is not applied to this protocol-2 tuple. **Files**: `scripts/qualify_consumer.sh`, `.github/workflows/ci.yml`, the qualification notebook of `conformance/` (new), `conformance/README.md`, `conformance/test_semantic.py`."
    acceptance = "`scripts/qualify_consumer.sh <exact-worker-candidate-sha> <qualification-workdir>` (tier 3) passes; the script exits nonzero on a revision with another toolchain or with one of K:T038, K:T085, K:T086 and K:T090 unchecked. Run the script and conformance from that exact matching historical worker checkout. Its BASELINE is the separately pinned actual R9 consumer SHA, not the worker argument. T004 supplies 4.36.0-rc2/Mathlib 5d0d3c0; the separate historical owner supplies K:T352 and the named kernel prerequisites. Refuse mismatched script/worker/client/consumer/ compiler/protocol identities before builds. Preserve every actual build/setup, roundtrip, end-to-end and semantic-conformance check. **Acceptance**: tier 3 passes on the pinned revision. **Consumes**: K:T038, the public entrance; K:T085, K:T086 and K:T090, the notebook-session source of execution, inspection and invalidation (research R9). **Supplies**: the notebook path of the notebook checkpoint N1 (K:T093); the notebook-launch part of K:T153. **Inputs**: T004, T006, T011; K:T038, K:T085, K:T086 and K:T090, done first in lean-cas-dsl. **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance."

### Unit U15: T014
Paths: release.toml, scripts/release_projection.py, :(glob)nbdsl_kernel/**, :(glob)jupyterlab_nbdsl/**, :(glob)worker/**, :(glob)records/timing/**
Budget: 2h
Agent: standard
- [ ] T014 id = "T014"
    order = 14
    prerequisites = ["T012", "T013", "T015"]
    requirements = ["FR-022"]
    evidence = {"pending": "T014 exact revisions, command results and observations from its stated checks"}
    goals = []
    description = "Release 2.0.0 (FR-022). Set `release.version = \"2.0.0\"` in `release.toml`, run `scripts/release_projection.py`, tag `v2.0.0` on `main`. **Files**: `release.toml`, the files that `scripts/release_projection.py` writes."
    acceptance = "`gh release view v2.0.0 --repo dzackgarza/lean-jupyter-kernel` shows the release that the release workflow published, at a commit of `main`. **Acceptance**: the release workflow publishes `v2.0.0`. **Supplies**: the immutable pin that lean-cas-dsl locks for `nbdsl-worker` (K:T093 and issue #90). **Inputs**: T012, T013 and the complete first-fifteen-task closure, explicitly including T015. Qualify the actual historical H36 tree and projections before tagging. The existing release workflow accepts a tagged commit in main ancestry: ordinary forward integration can retain H36 while current HEAD keeps its newer compiler. Tag only the qualified 2.0.0 tree, with no retargeting, history rewrite or current-source downgrade. **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance. Check the complete first fifteen tasks, including T015, on their matching sources before the tag."

## Milestone v1.4: Get Lean goals and edits in the right notebook cell
Deliverable: An author can inspect a goal and accept an infoview edit in an unexecuted Lean cell. Editing a CAS notebook sends no text to a language server.
Inspect: Follow the two-cell Mathlib specimen in US7. Insert a line, reorder cells, hide the panel and restart the server. Check the target cell and cursor on every edit and compare worker and language-server traffic with SC-010.
Acceptance: just test

### Unit U16: T016
Paths: dsl-notebooks/lean-language-server.ipynb, :(glob)jupyterlab_nbdsl/src/**, jupyterlab_nbdsl/package.json, specs/001-worker-protocol-2/research.md, :(glob)records/timing/**
Budget: 4h
Agent: standard
- [ ] T016 id = "T016"
    order = 15
    prerequisites = ["T011"]
    requirements = ["FR-018", "FR-019"]
    evidence = {"pending": "T016 exact revisions, command results and observations from its stated checks"}
    goals = []
    description = "[US7] Spike the two adapters of the language-server channel (plan, \"The Lean language server\"; research R10; issue #20). Build the two-cell Mathlib-backed specimen notebook of User Story 7 on the `nbdsl` kernelspec in `dsl-notebooks/`, and run its steps (edit without execution, goal and hover in the later cell, line insertion, cell reorder, infoview suggestion, server restart, hidden panel) on adapter A (`jupyterlab-lsp` virtual document) and adapter B (a real file in `dsls/nbdsl` under `lake serve`), each with the upstream infoview in a JupyterLab panel. Record in research R10 the result of each step for each adapter, with its URI, project root, import resolution and notification flow, and the adapter that the plan's rule keeps. **Files**: `dsl-notebooks/lean-language-server.ipynb`, `jupyterlab_nbdsl/src/`, `jupyterlab_nbdsl/package.json`, `specs/001-worker-protocol-2/research.md`."
    acceptance = "In JupyterLab in the research image, the steps of the specimen run on both adapters, and research R10 holds the result of every step for each adapter. **Acceptance**: research R10 names the kept adapter. **Supplies**: none. **Inputs**: T011. **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance."

### Unit U17: T017
Paths: :(glob)jupyterlab_nbdsl/src/**, jupyterlab_nbdsl/package.json, jupyterlab_nbdsl/ui-tests/language-server.spec.ts, docs/architecture.md, jupyterlab_nbdsl/README.md, :(glob)records/timing/**
Budget: 4h
Agent: standard
- [ ] T017 id = "T017"
    order = 16
    prerequisites = ["T016"]
    requirements = ["FR-018", "FR-019", "SC-010"]
    evidence = {"pending": "T017 exact revisions, command results and observations from its stated checks"}
    goals = []
    description = "[US7] Make the kept adapter the language-server channel (FR-018, FR-019): turned on per notebook, off on `casdsl`; the infoview host API with cursor changes, relayed notifications, navigation and edits mapped to cells, and the RPC session kept alive. Add `jupyterlab_nbdsl/ui-tests/language-server.spec.ts` (`@jupyterlab/galata`) in the research image: the specimen steps of User Story 7, the worker log with no request from them, and a `casdsl` notebook whose edits send no cell text to a language server. Document the channel in `docs/architecture.md` and `jupyterlab_nbdsl/README.md`. **Files**: `jupyterlab_nbdsl/src/`, `jupyterlab_nbdsl/package.json`, `jupyterlab_nbdsl/ui-tests/language-server.spec.ts` (new), `docs/architecture.md`, `jupyterlab_nbdsl/README.md`."
    acceptance = "`just test` runs `language-server.spec.ts` through Galata in the research image. **Acceptance**: User Story 7 scenarios 1 to 5 pass in tier 2 (SC-010). **Supplies**: issue #20. **Inputs**: T016. **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance."

<!-- itree-task-document:v1:end -->
