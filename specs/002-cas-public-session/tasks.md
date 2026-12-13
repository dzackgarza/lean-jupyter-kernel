# Tasks: The current CAS public session in a live notebook

Before any actual implementation setup/build/check, consume the published
AI000 T001 policy and QC000 T009 recorder, reader and durable publication tuple.
Use that same interface at the actual notebook Lean/Python boundaries; add no
second timing writer. The retained immutable 4.32 archive regression owned by
feature001 T003 also consumes lean4 feature001 T008's compatible native release
before its first use. The same owner qualifies 4.36 before historical
feature001 T004/T012/T014. Current feature002 T008 consumes T172's actual
compiler/build tuple and its compatible native release. These caller-specific
prerequisites do not relabel current generic protocol2 work as the archive or
make older compiler qualifications prerequisites of CAS T172.

**Input**: [spec.md](spec.md), [plan.md](plan.md), existing feature 001 and cas-dsl T055.

**Owner**: a separately assigned `lean-jupyter-kernel` implementer.

**Status**: all implementation tasks are unchecked and gated after cas-dsl [T172][core].

## External ownership and prerequisites

Parent [cas-dsl T055][parent] consumes T001–T007 below, after T008 supplies the generic
worker/library that the separate cas-dsl T173 adapter implementer must import.
A separate cas-dsl implementer
supplies the public session and plugin; separate formal and leaf implementers supply
the actual category APIs, real engines and trial extensions. Their owner-local tasks
must exist and pass before their consuming notebook task starts. This worker does not
leave this repository to implement an upstream prerequisite. Existing feature 001's
local IDs are written `001:Tnnn`; external CAS IDs are always repository-qualified.

## Existing qualification commands

The commands and full control sets below are private implementation-unit and
milestone acceptance. They do not authorize an edit-loop suite or a manual hook
run. Focused feedback uses feature001 T003's shared pytest `test-file FILE [CASE]`
entry on one affected prepared exact case, with no build or installation and
without changing its native fixtures or assertions. The complete acceptance
remains required at the assigned unit/milestone; a passing focused case cannot
close it. This planning contribution uses its own frozen research-plan commit
and publication route, without running future implementation checks.

On the exact generic candidate, use existing `just build`, the completed
feature001 `just test-tier1`, and the full `just test` at their assigned
milestones. They retain their actual native/installed-NbDsl checks and limits.
In the separately prepared fresh consumer, `lake env lean Main.lean` must
import the released `Worker.Cell` and `Worker.Output` and check the public
`Worker.Cell.Plugin` and `Worker.Cell.register` declarations from that tuple.
The future fixture lives at `conformance/worker_library_consumer/`; existing
foreign-compiler oleans cannot satisfy it.

Current CAS qualification uses the existing
`scripts/qualify_consumer.sh <exact-worker-candidate-sha> <qualification-workdir>`
from the matching worker/script/conformance checkout, after T001 pins its
actual separate CAS consumer. Retain every existing build, setup, roundtrip,
E2E and semantic check. Unit2 adds its exact launch cases to that real script;
Unit3 adds its exact inspection cases. Their own pytest invocations use the
same qualified consumer environment and must collect every named selector:
the old `-k casdsl` filter must not silently deselect these new filenames.
A zero-selection exit cannot discharge a task. These fixture/selection edits
are future implementation work, not tests claimed present or passing today.

### Unit 1: T008 — Publish the compatible generic worker and plugin library
Paths: .github/workflows/ci.yml, scripts/qualify_consumer.sh, release.toml, scripts/release_projection.py, worker/lean-toolchain, worker/lakefile.lean, worker/lake-manifest.json, :(glob)worker/Worker/**, worker/Worker.lean, :(glob)dsls/nbdsl/**, nbdsl_kernel/pyproject.toml, jupyterlab_nbdsl/package.json, :(glob)nbdsl_kernel/nbdsl_kernel/worker/**, :(glob)nbdsl_kernel/tests/**, :(glob)conformance/**, docs/plugins.md, docs/development.md, README.md, :(glob)records/timing/**

**Acceptance**: The complete generic worker and public plugin library are published at an exact revision built with T172's compiler/build tuple; a fresh importer and the real generic native-plugin controls pass before the CAS adapter is compiled.

**Checkpoint**: run the existing private `just test-commit` gate before the workflow-owned commit, then `just test-push` before its publication. Preserve the existing tier limits and canonical timing records.

- [ ] T008 [US1] Port, build and publish the generic `Worker.Cell`/`Worker.Output`
  library, worker executable and native plugin on the compiler/build tuple accepted
  by cas-dsl feature001 T172. Use the published feature001 generic interface, including
  its complete drain report and corrected plugin laws; repair source incompatibilities
  in this repository while preserving those contracts. Pin the exact compiler,
  package/library and worker/client revision in the existing release/build docs and
  manifests, so the separate T173 implementer can compile its adapter against them.
  Align the in-repository NbDsl reference consumer's source, compiler and Mathlib
  pins where needed for that same tuple, and use the existing release-projection
  producer for its package/toolchain metadata. Preserve the reference consumer's
  actual behavior and the complete unchanged native build/check/conformance gates.
  **Check**: build the library and executable from source on that compiler; a fresh
  consumer imports `Worker.Cell` and `Worker.Output` and compiles against the published
  plugin interface; the real `Worker.NativeSession` plugin passes the existing tier-1
  startup, explicit-parent, cancellation/drain and lifecycle controls. Wrong compiler,
  protocol or plugin tuples send zero source. Existing prebuilt modules from another
  compiler and a source-signature check alone fail acceptance. Both worker and NbDsl
  builds, release-projection agreement and all existing native/installed-NbDsl gates
  pass on the published tuple. At the existing CI/script owners preserve immutable
  c1e8375 script/conformance/worker/client +4c6feda consumer 4.32 regression and the
  complete separate historical 4.36 route. Run all current generic/native/NbDsl gates
  on this actual current candidate, never substitute it into the archive. Verify
  script/conformance SHA, worker/Python resolution, compiler/Mathlib, protocol and
  consumer identity; deliberate mixed pairs fail before builds. A fresh importing
  consumer uses the actual published library, not an old olean. Generic acceptance
  closes neither historical T004/T012/T014 nor the later installed-CAS receiver.
  **Depends**: cas-dsl
  feature001 T172's actual tuple and complete generic closure `001:T001/T003/T002/
  T005/T015/T006/T007/T008/T009/T010/T011/T013`, whose frontier is `001:T002/T006/
  T013/T015`. Preserve all predecessors and the explicit governing-order amendment. This producer consumes
  the generic plugin contract, not the CAS adapter or its future startup `Profile`;
  it does not wait for cas-dsl T173, T055, historical `001:T004`/`001:T012`/`001:T014`,
  or downstream mathematical workflows. **Supplies**: cas-dsl feature001 T173's actual
  worker/plugin-library compilation prerequisite. **Commit gate**: `just test-commit`
  (private), in addition to this task's stated acceptance.

### Unit 2: T001, T002 — Integrate the real public session
Paths: .github/workflows/ci.yml, scripts/qualify_consumer.sh, release.toml, worker/lean-toolchain, worker/lakefile.lean, worker/lake-manifest.json, :(glob)nbdsl_kernel/nbdsl_kernel/**, :(glob)nbdsl_kernel/tests/**, :(glob)conformance/**, :(glob)records/timing/**

**Acceptance**: An actual compatible CAS plugin starts and connected cells use retained values on their explicit selected parent without replay or a local interpreter.

**Checkpoint**: run the existing private `just test-commit` gate before the workflow-owned commit, then `just test-push` before its publication. The focused acceptance below remains required; these gates do not replace it.

- [ ] T001 [US1] Wire and pin the actual CAS plugin, worker/client and Lean/profile tuple in
  `scripts/qualify_consumer.sh`, the existing release/toolchain manifests and kernelspec
  configuration. Consume the public API exported by the completed current cas-dsl
  revision, rather than presuming the archived `CasRuntime.KernelSession` symbol. Make
  the qualification command select/refuse revisions consistently and validate the
  existing protocol handshake before any source. Extend the existing compatible-
  consumer CI/script for the actual current CAS pair only after T173's own complete
  adapter/native-launch qualification and publication. Retain exact historical 4.32/
  4.36 routes; never substitute current HEAD into an incompatible consumer. Its actual
  protocol-2 conformance consumes the migrated T003 generic loss/fresh-session contract,
  with no positive replay oracle imported from the immutable protocol-1 archive.
  **Check**: the installed kernel starts
  the real compatible CAS session; wrong toolchain/profile/protocol/plugin tuples are
  rejected with zero source sent. **Depends**: cas-dsl feature001 T172 and T173
  complete published revision of the actual public-session plugin, and T008's exact compatible
  worker/library publication. Qualify the actual CAS startup profile and plugin on that
  tuple; historical `001:T004` retains its separate original consumer obligation.
  Consume leaves [feature000 T001][native-launch] and [feature089 T006][native-release]'s
  actual published invocation/manifest tuple. Through the installed kernelspec and
  CAS-owned plugin/session, preserve the manifest executable and complete ordered
  argument vector byte-for-byte; do not shell-split executable-path shorthands,
  retain stale distribution flags, override the parent's choice or implement another
  leaf launcher. Resolve an explicit choice exclusively before engine imports.
  **Exact additional controls**: implement
  `conformance/test_cas_launch.py::test_manifest_invocation_modular_and_classic`
  using each actually advertised native combination: compare executable/ordered argv
  with the selected manifest and verify the imported Sage path/version and serving
  PID of the actual launched service. Require the real service handshake and invoke
  the published native conformance operation.
  Modular Sage uses its Sage-capable Python/script-as-`__main__` route; classic Sage
  uses the verified interpreter or valid `sage -python` prefix. Preserve argument
  boundaries for executable/script paths containing spaces.
  `test_invalid_explicit_interpreter_never_falls_back` covers a missing executable,
  a selected interpreter lacking the required aggregate despite a usable ambient
  interpreter, and conflicting explicit choices; each fails startup before
  any engine import, dispatch or fallback, even with a usable ambient choice. Distinguish a missing supported aggregate from a missing
  dependency inside an installed aggregate.
  `test_import_only_leaf_does_not_qualify` uses an importable zero-exit script that
  never serves: absence of the real protocol response fails qualification.
  `test_notebook_uses_published_manifest_invocation` checks that these same controls
  run through the delivered kernel/CAS path, with no testing-only launcher.
  Extend the actual `scripts/qualify_consumer.sh` pytest selections to run these
  future cases on that same pinned tuple, retaining all existing checks and each
  named case outcome; an aggregate exit or deselected case is insufficient.
  Startup/configuration, protocol, unavailable-implementation and computational
  outcomes remain distinct. These complete native producers precede their consumer;
  neither waits for notebook acceptance. Full issue #10 closes only after its native,
  CAS runner and installed-notebook controls all pass.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

- [ ] T002 [US1] Complete the current CAS execute path in
  `nbdsl_kernel/nbdsl_kernel/{kernel,document,handlers}.py` and the existing worker plugin
  boundary. Forward verbatim source and an explicit committed parent; later cells use
  the actual earlier bindings/result occurrences without prefix execution or recipe
  reconstruction. Add real installed-kernel cells to `conformance/` and extend
  `nbdsl_kernel/tests/test_e2e.py`. **Check**: two successive nonidentity operations on
  retained values use the correct selected context/endpoints; earlier work is not
  re-dispatched; missing parents execute nothing. **Depends**: T001 and `001:T005`/
  `001:T009` explicit-parent/no-replay mechanisms. **Supplies**: CAS FR-007/008, T055.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

### Unit 3: T003, T004, T005 — Complete lifecycle, inspection and display
Paths: :(glob)worker/Worker/**, worker/Worker.lean, :(glob)nbdsl_kernel/nbdsl_kernel/**, :(glob)nbdsl_kernel/tests/**, :(glob)conformance/**, scripts/qualify_consumer.sh, :(glob)records/timing/**

**Acceptance**: Every named lifecycle, inert-query and once-per-committed-result display behavior holds through the installed kernel and actual current CAS session.

**Checkpoint**: run the existing private `just test-commit` gate before the workflow-owned commit, then `just test-push` before its publication. The focused acceptance below remains required; these gates do not replace it.

- [ ] T003 [US2] Exercise and repair current CAS lifecycle transport in the existing worker/
  client handlers, `nbdsl_kernel/tests/test_restart.py`, and the real CAS conformance
  path. Cover failed cells, cooperative cancellation, commit/cancel races, draining,
  forced owner loss, stale dependent references from current and older snapshots,
  unrelated usable values, stale snapshots, duplicate IDs, lost replies after send and
  explicit fresh restart. Migrate the old `test_casdsl_extension_boundaries` loss/replay
  block through the current public CAS API: a lost worker yields no old result or
  replacement; a deliberately fresh installed session has no prior user definitions
  or usable old references; only deliberate resubmission executes. Preserve all
  extension rollback, rich-output, same-worker cancellation, query and session-isolation
  observations, and the real lost-reply/effect-once distinction. **Check**: every applicable feature 001 lifecycle assertion
  passes with the actual CAS; no staged output leaks, failed/cancelled cells preserve
  their parent, stale uses dispatch nothing, lost replies are indeterminate with no
  resend, restart/replay never occurs implicitly. **Depends**: T002 and `001:T007`–
  `001:T009` lifecycle mechanisms; CAS supplies the actual owners/transaction semantics.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

- [ ] T004 [US2] Complete current CAS discovery, completion and inspection
  through `worker/Worker/Query.lean`, existing client handlers and
  `nbdsl_kernel/tests/test_inspect.py`. Keep `is_complete` syntax-only: it requests
  no committed description, semantic callback or implicit worker startup.
  Discovery, completion and inspection read only the actual public session's committed
  observations through Worker.Cell.Observation.details/members, setObservations and
  Query. Preserve selected context/endpoints/comparisons, applicable operations/domains,
  public declaration/definition and source attribution, hypotheses and
  required/discharged/missing evidence, and separate native realization
  status. CAS prepares them during authorized execution; the notebook validates,
  transports and renders all fields without interpreting mathematics. Replace old
  hasPacket/stored-data expectations with the actual public observation schema;
  detail levels/hover must not discard required content.
  Add future installed controls in `conformance/test_cas_inspection.py`:
  `test_selected_context_comparisons_and_operations` creates two actually committed
  parents P and Q with distinct contexts and comparison descriptions, then selects
  P, Q and P again. At each selection require the entire observation and completion
  to equal that parent's committed public content, retaining every field and P's
  earlier state. A response always taken from the newest parent fails;
  `test_formal_obligations_are_distinct_from_missing_realization` uses a real unresolved
  formal obligation and separately absent native binding and requires visibly distinct
  answers; `test_inspection_success_and_errors_are_inert` covers real live/stale/
  missing/incompatible workers with zero dispatch/elaboration/implicit startup and
  zero user-extension, documentation, delaborator or lazy-provider callbacks.
  Its syntax-only `is_complete` control leaves those callbacks and description
  lookup untouched, including with no worker present.
  Add those exact selectors to `scripts/qualify_consumer.sh` using its same
  qualified consumer environment, retaining the complete earlier checks and
  individual outcomes. Never elaborate
  candidate source or invoke a lazy field/provider/extension. **Check**: live, missing,
  stale and incompatible-worker cases produce zero computations/dispatches and no
  implicit worker start; incompatible endpoints and the Lean LSP receive zero CAS
  source bytes; query success/error paths are equally inert. **Depends**: T003 and
  `001:T006` query guards. **Supplies**: CAS FR-008 and T055 inert discovery controls.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

- [ ] T005 [US2] Complete current CAS automatic display through
  `nbdsl_kernel/nbdsl_kernel/rendering.py` and the existing committed MIME path; extend
  the installed-kernel conformance assertions. **Check**: each committed result appears
  once with its supplied LaTeX and usable plain text in one MIME bundle and all required
  qualifications; failed/cancelled cells display nothing; duplicate batch delivery and
  refresh cause neither duplicate display nor execution; diagnostics remain opt-in.
  **Depends**: T004 and `001:T010` display mechanism. The renderer supplies no mathematical
  interpretation, backend computation or categorical route selection.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

### Unit 4: T006, T007 — Complete original CAS qualification
Paths: :(glob)conformance/**, scripts/qualify_consumer.sh, release.toml, README.md, docs/protocol.md, docs/plugins.md, docs/architecture.md, :(glob)records/timing/**

**Acceptance**: All original four workflows/three areas/17 assertions and complete frozen independent extension/replacement trials pass without accommodating changes.

**Checkpoint**: run the existing private `just test-commit` gate before the workflow-owned commit, then `just test-push` before its publication. The focused acceptance below remains required; these gates do not replace it.

- [ ] T006 [US3] Extend the actual CAS qualification notebook and `conformance/test_semantic.py`
  to execute every original T055 connected workflow through the installed worker and
  real leaves, using the authoritative CAS fixtures/expected assertions unchanged.
  Use the [four fixed statement sources and original notebook](spec.md#fixed-connected-workflow-sources)
  at `lean-cas-dsl@db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43`: arithmetic (8),
  finite pullback (2), matrix iteration (3) and presentation transport (4) assertions.
  Run at least four connected workflows across three areas with all 17 original
  connected assertions and the complete lifecycle/cancellation/inspection/stale-owner
  controls, including the complete migrated protocol-2 loss/fresh-session journey.
  Preserve all 17 connected assertions; no archive replay expectation is applied to
  this actual current tuple. **Check**: `scripts/qualify_consumer.sh` on the selected actual tuple and the
  full prescribed notebook suite pass on real mathematical values and nonidentity maps;
  no toy replacement, mocked session or shortened acceptance. **Depends**: T005,
  `001:T011`/`001:T013` logging/documentation work, and the
  parent workflows' completed formal/leaf prerequisites from separate owner workers.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

- [ ] T007 [US3] Freeze the tested compatible tuple in the existing release/consumer docs
  and qualification configuration; supply it to the separate cas-dsl independent
  assessor for every original extension and replacement trial. Include both FR-009
  directions: a new structural category used by the unchanged old consumer, and a new
  checked derived definition on old eligible values with unchanged primitive registrations.
  **Check**: all original independent trials pass with zero accommodating edits to the
  frozen mathematics, kernel, leaves or acceptance; fix any general mechanism defect
  at its owner and rerun the unchanged trials. Update `conformance/README.md`, README and
  protocol/plugin docs to the actual tested public session. **Depends**: T006 and separate
  formal/leaf/CAS trial implementers. **Exit**: this feature closes only with the complete
  notebook qualification; parent cas-dsl T055 closes on its own complete independent checks.
  **Commit gate**: `just test-commit` (private), in addition to this task's stated acceptance.

## Requirement coverage and unchanged obligations

| Requirement | Tasks |
| --- | --- |
| FR-001 | T001, T007 |
| FR-002 | T002, T006 |
| FR-003 | T003, T006 |
| FR-004 | T004, T006 |
| FR-005 | T005, T006 |
| FR-006 | T006 |
| FR-007 | T007 |
| FR-008 | T008 |

Feature 001 remains the owner of its generic protocol controls, wire oracle, test tiers,
ordinary Lean command support, logs, timing and separate Lean-only language-server channel.
None of its task IDs or acceptance requirements is removed or marked complete here.
Planning completion is not implementation completion; every checkbox above remains open.

[core]: https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md#core-transport-gate
[parent]: https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md

The [checked dependency graph](dependencies.dot) records the exact owner-task prerequisites. The existing Spec Kit task files remain the allocation and completion authority.

[native-launch]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/000-feedback-loop/tasks.md
[native-release]: https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/089-core-transport-witnesses/tasks.md
