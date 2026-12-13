# Design basis: the current CAS public session

## Assignment, sources and completion

This feature supplies the notebook side of current cas-dsl feature001 T055.
Its implementation starts after the complete core transport gate T172.
Notebook T008 first publishes the complete generic worker and plugin library on
that gate's actual compiler/build tuple. The separate CAS T173 implementer
compiles and qualifies its adapter against that publication, publishes it, and
only then does notebook T001 qualify the installed CAS path. All original T055
work remains: four connected real-engine workflows across three areas, all 17
assertions, complete lifecycle and inspection controls, and the frozen independent
extension and replacement trials without accommodating edits.

The notebook source baseline is `c1e837554b4931709655beb2a32343d1f2ef5114`.
The current actual planning source is `171aecab967fc5e2a7dd9a55cc8bbe663917f525`;
its predecessor `3e873b2b9f7f99ae0806193231c933c9edab74c3` made the ordinary
shared local-hook migration. The actual CAS task-bearing correction
[`1bdc27a230e49de10eb0ffd803baf454cea5545f`][cas-tasks] removes the T173/T001
publication cycle and specifies the complete inspection handoff. These are
planning sources, not implementation releases. Notebook T001–T008 and the
cross-owner work must be promoted through their own specification/task stages
and actually implemented, qualified and published before use.

## Existing public notebook boundary

Feature001 T003 owns forward publication of the eight existing protocol-2
commits and the trivia fix. Their source is inspectable but is not on the
baseline's public implementation. Historical `K:` task IDs remain obligations
of archived lean-cas-dsl; they are never aliases for current cas-dsl IDs.

The actual [`Worker.Cell` source at fb033258][cell], blob
`1ccd7774008c68259a85f1201ca710573c1219c8`, declares:

| Existing declaration | Responsibility |
| --- | --- |
| `Plugin.startup`, `begin`, `close` | The selected semantic owner's startup profile and active-cell transaction |
| `Active.prepare`, `commit`, `cancel`, `force` | Preparation, atomic publication and lifecycle |
| Historical `Active.draining` | Replaced by feature001 T008's complete drain report |
| `Observation.name/type/doc/details/members` | Committed public description and completion data |
| `setObservations` / `getObservations` | Store/read observations in the committed environment |
| `Worker.Output` | Supplied output values; no notebook semantic interpretation |

The prelude is selected by `--prelude-module` or `NBDSL_PRELUDE`.
`Worker.Cell` imports Lean, `Std.Sync.Mutex` and `Worker.Output`; its
operations use command-elaboration, environment and cancellation types.
Consequently its source signature or an old `.olean` cannot qualify a new
compiler. Baseline [worker toolchain][worker-toolchain] is 4.32.0; the
[worker package][worker-lakefile] builds both library and executable.

The [existing justfile][justfile] builds worker and NbDsl and runs release
projection, native roundtrip, installed-client/NbDsl and conformance checks.
The [release projection owner][projection] derives both package/toolchain
files, Python/JupyterLab versions and `Worker.ReleaseInfo` from each
checkout's `release.toml`. Retain that owner, its checked projections and the
actual Mathlib lock; there is no compiler-neutral worker binary or new
multi-version release registry.

## Complete generic closure and the governing order amendment

The current constitution's Work order is literal feature001 document order;
its existing dependency table does not override it. This design requires an
explicit major constitution amendment, followed by matching AGENTS, old
spec/plan/tasks and new spec/plan/tasks at their proper gates. The amended rule
selects an authorized owner work unit whose complete declared predecessors
are published; the task tables and checked DOT determine prerequisites.
It does not authorize skipping a prerequisite, changing a checklist state or
self-delegating an external task. Until that amendment is actually adopted,
this proposed graph is not execution authority.

The complete generic closure G is exactly these twelve existing tasks:

| Feature001 tasks | Complete retained capability |
| --- | --- |
| T001, then T003 | Contributor policies, all eight protocol-2 commits, trivia fix, ordinary forward integration and original ancestry/QC acceptance |
| T002 | Complete recorded tier 1, shared local hooks and unchanged full product gates |
| T005, T015 | Explicit parents, missing-parent/failure behavior and ordinary Lean commands committed through the plugin |
| T006 | All inert-query, absent/incompatible-worker and zero-source controls |
| T007, T008, T009 | Cancel/commit, duplicate IDs, complete drain/force, explicit fresh restart and no resend/replay |
| T010, T011, T013 | Installed-client whole-batch display, complete application logs and corrected public documentation |

T003 explicitly follows T001. T005 precedes T015, and the completed ordinary
command path precedes T006's inspection of that path. The original
T005→T007→T008→T009→T010→T011→T013 chain remains. Thus new002 T008 consumes
001:T002, T006, T013 and T015 with their complete predecessors; naming only
T003/T008/T013 would omit actual obligations. G is qualified through the real
native plugin and NbDsl, without requiring the future CAS adapter.

Every other feature001 obligation remains complete and unchecked.
Historical T004 consumes T002/T003 plus old K:T352; T012 consumes T004,
T006/T011 and old K:T038/T085/T086/T090; T014 consumes T012/T013 and the
entire first fifteen-task closure, including T015. T016's two complete
language-server spikes follow T011; T017 follows T016 and retains every real
Galata/editor and zero-CAS-source requirement. This P3 branch is independent
of the CAS adapter and historical release. It is scheduled after ready
core/session work, rather than being silently dropped. No generic task waits
for new T173, new T055 or notebook002 T001. Separate implementers deliver
all external inputs at their actual owners. Historical K:T085 consumes completed
notebook001 T003/T005; K:T086 consumes T003/T006; K:T090 consumes T008 and its
full predecessors. They perform their own checks after those actual publications,
then supply T012. These outgoing producer edges add no historical CAS prerequisite
to the independent generic current library.

## Executable compatible historical and current qualification

The existing [qualification script][qualify] takes a **worker candidate SHA**
as its first argument and separately pins a **consumer BASELINE SHA**.
It rewrites both the consumer's Lean worker and Python package pins, verifies
the resolved worker SHA, runs the real consumer build/setup, roundtrip,
end-to-end and CAS conformance, and checks unchanged consumer HEAD/allowed
dirty paths. Its `KERNEL_REPO` and conformance source come from the script's
own checkout. The [current CI job][ci] passes HEAD into archived 4.32
consumer `4c6fedafccfe77af80ac632efa780e967d726c14`; after porting HEAD
to another protocol/compiler, that is an incompatible pair.

Reuse those actual script, CI, release and projection owners to qualify the following
historical and current source tuples. No current candidate is tested by substituting it
into a historical consumer with a different compiler/protocol.

| Route and owning task | Exact candidate/consumer selection | Complete qualification |
| --- | --- | --- |
| Retained 4.32 archive regression, T003 CI reconciliation | Worker/client/script/conformance all from immutable `c1e837554b4931709655beb2a32343d1f2ef5114`; consumer is the script's exact `4c6fedafccfe77af80ac632efa780e967d726c14`; original 4.32/Mathlib lock | Run that checkout's unchanged `scripts/qualify_consumer.sh c1e837554b4931709655beb2a32343d1f2ef5114 <workdir>` and all original checks; matching declared pins are not a claim it already passes |
| Historical 4.36 release, T004→T012→T014 | T004's worker/NbDsl tuple is 4.36.0-rc2 / Mathlib `5d0d3c0c77dbf2374216ade5470667f31eaa8786`; a separate historical implementer first completes K:T352; T012 pins the actual R9 kernel-source consumer after K:T038/T085/T086/T090 | Both full T004 gates, actual ready version, and all T012 retained-value, missing-parent, force/invalidation and inert-inspection cases; then all first fifteen tasks before release 2.0.0 |
| Current generic producer,002 T008 | Exact current candidate worker/client/NbDsl plus T172's accepted compiler/build tuple and actual compatible Mathlib lock | Every G behavior requalified on this tuple; both builds, projection, complete tiers1/2, installed native/NbDsl and fresh library importer; no future CAS Profile input |
| Current installed CAS,002 T001–T007 | T008's published worker/library, independently completed CAS T173 plugin/session and complete published native leaves | Actual current compatible-consumer CI and installed-kernel qualification, every original workflow/control and independent frozen trial |

The historical 4.36 consumer is **not** archived 4c6feda ported by this
repository. [Feature001 research R9][legacy-research] selects the real
`integration/kernel-v1-20261106` source or main after PR87, with its matching
compiler and complete named historical tasks. Its full immutable SHA is
recorded separately from the candidate-worker argument; no moving branch
serves as the eventual qualification pin.

At T003, reconcile the existing CI compat owner to run the retained archive
pair from its own immutable checkout, while the actual new protocol-2
candidate runs all applicable generic/native/NbDsl gates. T004/T012's
implementation branch runs the full historical 4.36 qualification from that
candidate and its pinned matching consumer. T008 preserves the archive
regression and executes all generic/native/NbDsl checks on its **own** new
candidate. T001 adds the complete current CAS pair at the same existing
script/CI owners after T173 publishes it. The original consumer obligations
remain required at their real historical/current milestones; none is deleted,
reported passed from another tuple, or replaced by a generic test.

Use ordinary immutable Git checkouts/worktrees and the existing script's
candidate argument, source pin and environment. Check script/conformance,
worker/Python dependency resolutions, compiler, Mathlib, protocol and consumer
HEAD as one actual route. Before builds, mismatched compiler/protocol, a
different resolved worker, an unqualified historical consumer or substitution
of current HEAD into an old route must fail. Preserve every command's native
outcome, per-case result and timing evidence. There is no optional success,
`continue-on-error`, silent skip or new compatibility registry.

Historical H36 is a real fully qualified source commit, not an invented
release marker. [The existing release workflow][release] checks that the
tagged SHA is an ancestor of main and that **that commit's** release.toml
matches the tag. Ordinary forward integration can retain H36's ancestry and
publish v2.0.0 there while current HEAD retains its newer pins. Do not rewrite
history, retarget a release or downgrade current HEAD. If H36 is not complete,
T004/T012/T014 remain open; they are not a prerequisite of the independent
complete generic T008 producer. Current T008 publishes its own qualified
source/package tuple through the existing release/projection owner.

## Protocol-2 conformance before the first product gate

The actual [c914cd1 conformance source][protocol2-conformance], blob
`55c039f32eb62879ba3a7160fb13bafb1ba47d66`, still contains two protocol-1 recovery
oracles: `_recover` kills the NbDsl worker and expects the next execute to recover
the old committed result; `test_casdsl_extension_boundaries` does the same for
`confN`. The [same branch's full gate][protocol2-gate] actually runs the installed
NbDsl journey. This contradicts that branch's [kernel][protocol2-kernel]
`_ensure_worker` and [client][protocol2-client] no-replay behavior; merely changing
the external archive CI selection cannot make this gate pass.

**Feature001 T003 owns the complete protocol-2 conformance migration before its
mandatory full `just test` and publication.** Replace these positive replay
expectations in the protocol-2 checkout, not in the immutable protocol-1 archive.
Retain the installed kernelspec and actual worker/plugin path, parent-message
matching, existing time bounds and one live full-prelude worker at a time.
Preserve every rollback, parser failure, cancellation, rich-output, query and
fresh-session isolation assertion. In particular, cancellation keeps the committed
state only while its original worker survives; this is not a recovery oracle.

| Control | Fixed required result |
| --- | --- |
| Original live-worker journeys | `_rollback` for FAIL and PARSE, `_output`, `_cancel` and `_lean_queries` retain their complete original observations and no-leak checks |
| Worker loss, then attempted execute | The existing Jupyter error reports worker_absent; publish no computed result and start no replacement. Preserve the existing live query controls; T006 supplies the full inert-query domain before generic publication |
| Explicit fresh kernel/session | A new session has no old user definitions or usable old snapshot/reference; only deliberate resubmission can create new bindings; repeat the loss/fresh-session cycle |
| External effect before a lost reply | Exactly one already flushed effect remains; connection_lost_after_send is indeterminate, later use is worker_absent, and no cell is resent or implicitly executed |

The existing [production-client and installed loss tests][protocol2-loss-tests]
already supply concrete source controls: `test_replay_is_rejected_and_no_committed_source_is_recovered`,
`test_repeated_fresh_session_never_restores_a_cache`,
`test_worker_death_is_reported_without_restarting` and
`test_worker_death_after_external_effect_does_not_rerun_the_cell`. The latter
records exactly one `effect` line through real Lean IO before killing its owned
worker. Keep this installed Init-worker control in the existing full gate. Migrate
the NbDsl/CAS journeys through their actual public plugin operations and retained
results, without assuming that a CAS DSL accepts arbitrary Lean IO. Do not replace
the installed journey with a mocked restart or client-only test.
The conformance helper currently has close/new Session, not an existing
same-manager restart test. Extend the actual explicit fresh-session path and
retain the existing real `restart_fresh` nonce/snapshot controls.

T003's gate does not wait for future T009. Each later contract change must keep
these complete controls executable at its own checkpoint: T005's missing-parent
status change updates the old-snapshot assertion in `test_restart.py` to the
authoritative unavailable outcome, preserving its reason and zero outputs/commit;
T009 removes the forbidden replay stub and its test invocation while preserving
the actual no-restoration/fresh-restart/effect-once controls. Neither deletes
behavioral coverage merely because an obsolete method disappeared. Its final
absence check targets the production replay API/cache/ledger implementation, not
legitimate no-replay protocol strings, documentation or negative-test names.

Historical T012 applies the same complete loss/fresh-session migration to its
actual protocol-2 CAS consumer; current002 T001–T007 does so for the current
public CAS path, retaining extension rollback, rich output, isolation, queries
and every original connected assertion/trial. The positive replay oracle is
retained only in the immutable c1e8375/4c6feda protocol-1 archive regression.
No required product command, suite or time bound is weakened or skipped.

## Complete producer, adapter and installed consumer

New T008 ports and requalifies all of G, the worker executable, public
`Worker.Cell`/`Worker.Output` library and in-repository NbDsl on T172's
actual tuple. A fresh importing consumer compiles against the real plugin
library; the native plugin exercises startup, commands, explicit parents,
failure, cancellation/drain, inert queries, display and logging. Wrong
compiler/protocol/plugin receives zero source. Old compiled modules and
signature-only checks fail acceptance.

Actual [CAS T173 at 1bdc27a][cas-tasks] consumes that **published complete**
producer and leaves089 T006. Its own real adapter/launcher controls establish
and publish the complete plugin before notebook T001 starts. Notebook T001
then verifies the installed kernelspec against that publication. It cannot
be part of T173's prepublication acceptance. The following connected-cell,
lifecycle/display and full-workflow tasks retain their original dependency
order; current T055 closes only on all of them and its independent trials.

## Complete committed inspection without query execution

The [actual Query source][query] reads `Cell.getObservations` from the
selected committed environment, returns the matching observation's
`name/type/doc/details`, and includes `members` in completion.
The [client handler][handlers] receives typed `InspectOk.details` and
passes it to the existing [inspection renderer][display]; this provides the
existing transport and display extension point. That historical renderer shows
source/runtime/candidate fields, including an old `hasPacket`/stored-data branch;
it does not yet display the complete mathematical evidence distinction. The
current receiver must replace that obsolete expectation with the actual public
observation schema and render every required field. An inert UI description is
not a packet of constructor inputs and never participates in transport.

CAS T153/T173 must prepare the full public description during authorized
semantic execution and commit it through `setObservations`. Include the
selected category/object/map context and endpoints; public declaration/definition
and source attribution; chosen comparisons and their public identities; available public operations and their actual domains;
hypotheses, proved/assumed/unresolved obligations and evidence; and the actual
native realization status. Missing formal evidence and missing native
implementation are distinct facts, not one unavailable flag. No provenance,
remembered constructor arguments or private backend representation supplies
transport semantics.

Notebook T004 carries and renders that complete committed content through
`Observation.details/members`, typed client fields and the existing MIME
path. Extend the present renderer where it would discard a required field.
Fixed acceptance compares every required field with the committed CAS
observation for: a live fully realized object/map, an object with unresolved
formal obligations, a formally supported operation lacking a native binding,
two different selected contexts/comparisons, and stale/missing/incompatible
workers. Completion exposes the supplied operations on the selected context.
Changing the selected committed parent changes the observation accordingly.
Success and every error path perform zero elaboration, extension callbacks,
leaf dispatch or implicit worker startup; no CAS text reaches the Lean LSP.
The query does not create a missing description lazily. These are real
installed-path tests with actual public observations, not fabricated kernel
semantic fixtures.

## Actual native invocation

[Leaf issue 10][leaf-launch] requires executable plus the complete ordered argv
to survive through native service, runner and notebook. At the baseline,
`kernel.py` constructs WorkerClient; `worker/client.py` launches the worker
with fd/prelude arguments and `worker/resolve.py` obtains `lake env printenv`.
The notebook does not parse leaf manifests or launch a second CAS runner.

T001 consumes leaves000 T001's complete invocation/selection capability and
leaves089 T006's published manifest/witness tuple, after CAS T173 and notebook
T008. Through the installed kernel and CAS-owned plugin/launcher, qualify each
advertised modular/classic Sage combination using the actual service handshake
and registered operation. Compare executable, ordered argv, imported Sage
path/version and process identity. Preserve path/argument boundaries, including
spaces. Invalid/conflicting explicit selections fail despite available
alternatives, with no import/fallback/dispatch; import-only or non-serving
scripts fail qualification. Distinguish missing aggregates from dependencies
missing inside an installed aggregate and configuration/protocol/computation
outcomes. Native publication precedes its consumer; full issue closure joins
native, CAS runner and installed-notebook results without a reverse edge.

## Timing, feedback and the existing local gate

Before the first actual setup/build/check, consume AI000 T001 and the complete
QC000 T009 recorder/reader/durable-publication interface. Native Lean001 T008
must separately qualify each actually used older 4.32/4.36 tuple before those
callers execute; initial core 4.37 qualification does not establish that.
These complete additional-caller tasks do not block T172. Notebook001 T002
uses the shared interface for its full records; it creates no second recorder.
These are future receiving requirements, not claims of existing implementation.

The actual [shared QC constitution R5][shared-gate-authority] and
[local-check command][shared-local-command] assign staged/outgoing syntax
checks to local Git hooks. The authorized 3e873b2 migration reconciled J2/E4,
FR-016/T002 and existing docs and delegated the two recipes to those commands.
Every full build/test/CI/consumer obligation remains. The complete tier1 and
worker readiness bounds remain 300 seconds. Earlier failed readiness evidence
is not reclassified as passing, and documentation commits establish no product
acceptance. [Issue353][shared-polyglot] remains the separate full polyglot CI
profile; no private checker or false profile declaration was introduced.

## Original acceptance, alternatives and later stages

The original [six-cell notebook][original-notebook] and [four statement files][original-statements]
at `lean-cas-dsl@db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43` fix 8 arithmetic,
2 finite-pullback, 3 matrix-iteration and 4 presentation-transport assertions.
The old notebook has one bulk-harness code cell; it is not evidence of current
multi-cell execution. Retain all 17 statements, expected results and intermediate
uses in actual connected cells, plus every lifecycle, inspection and frozen
extension/replacement requirement. Stale derivation links and old launcher
names are not replacement architecture.

A local CAS evaluator, implicit replay, cached constructor payloads or a
copied historical session would defeat the requested public-only composition.
Selecting incompatible worker/consumer HEADs would make qualification
impossible. The chosen route reuses existing plugin/query, CI/script and
release owners, makes all actual prerequisites explicit, and preserves every
historical and current acceptance at its correct complete task.

The later constitution/specification/plan/task stages must make the order,
tuple routes and full inspection handoff operative together. Preserve all
17 feature001 IDs and states and all eight feature002 tasks. The
[checked dependency graph](dependencies.dot) records this proposed complete
owner slice; the existing owner task files remain allocation/completion
authority. Writing or reviewing these documents closes no implementation task.

[cell]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/fb033258b3d5b7ec6b0772857a2941c410e1f811/worker/Worker/Cell.lean
[query]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/fb033258b3d5b7ec6b0772857a2941c410e1f811/worker/Worker/Query.lean
[handlers]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/fb033258b3d5b7ec6b0772857a2941c410e1f811/nbdsl_kernel/nbdsl_kernel/handlers.py
[display]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/fb033258b3d5b7ec6b0772857a2941c410e1f811/nbdsl_kernel/nbdsl_kernel/cas_display.py
[worker-toolchain]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/c1e837554b4931709655beb2a32343d1f2ef5114/worker/lean-toolchain
[worker-lakefile]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/c1e837554b4931709655beb2a32343d1f2ef5114/worker/lakefile.lean
[justfile]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/c1e837554b4931709655beb2a32343d1f2ef5114/justfile
[projection]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/c1e837554b4931709655beb2a32343d1f2ef5114/scripts/release_projection.py
[qualify]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/c1e837554b4931709655beb2a32343d1f2ef5114/scripts/qualify_consumer.sh
[ci]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/c1e837554b4931709655beb2a32343d1f2ef5114/.github/workflows/ci.yml
[release]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/c1e837554b4931709655beb2a32343d1f2ef5114/.github/workflows/release.yml
[legacy-research]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/c1e837554b4931709655beb2a32343d1f2ef5114/specs/001-worker-protocol-2/research.md#r9-consumer-qualification-revision
[cas-tasks]: https://github.com/dzackgarza/cas-dsl/blob/1bdc27a230e49de10eb0ffd803baf454cea5545f/specs/001-categorical-research-language/tasks.md
[leaf-launch]: https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/10
[shared-gate-authority]: https://github.com/dzackgarza/ai-review-ci/blob/f433d939f06253434270c5ca7d2b1ebfce971904/.specify/memory/constitution.md#r5-gate-tiers-have-fixed-scopes
[shared-local-command]: https://github.com/dzackgarza/ai-review-ci/blob/f433d939f06253434270c5ca7d2b1ebfce971904/README.md#qc-contract
[shared-polyglot]: https://github.com/dzackgarza/ai-review-ci/issues/353
[original-notebook]: https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/notebooks/kernel-v1.ipynb
[original-statements]: https://github.com/dzackgarza/lean-cas-dsl/tree/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/examples/kernel-v1

[protocol2-conformance]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/c914cd1a56601cda5886c8d34eaee3350a371bfe/conformance/test_semantic.py
[protocol2-gate]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/c914cd1a56601cda5886c8d34eaee3350a371bfe/justfile
[protocol2-kernel]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/c914cd1a56601cda5886c8d34eaee3350a371bfe/nbdsl_kernel/nbdsl_kernel/kernel.py
[protocol2-client]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/c914cd1a56601cda5886c8d34eaee3350a371bfe/nbdsl_kernel/nbdsl_kernel/worker/client.py
[protocol2-loss-tests]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/c914cd1a56601cda5886c8d34eaee3350a371bfe/nbdsl_kernel/tests/test_restart.py
