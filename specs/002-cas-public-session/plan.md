# Implementation Plan: The current CAS public session in a live notebook

Use the actual current timing tuple from shared QC000 T009. Complete native Lean001 T009 supplies 4.32 before the
retained immutable archive regression in notebook 001 T003; complete native T010 supplies 4.36 before 001 T004/T012/T014.
The actual [native task source](https://github.com/dzackgarza/lean4/blob/68814bad22bbed9eaec1c31e5ca05108cb398334/specs/001-native-build-observations/tasks.md) retains full T008 aggregate and [historical qualification](https://github.com/dzackgarza/lean4/blob/68814bad22bbed9eaec1c31e5ca05108cb398334/specs/001-native-build-observations/historical-qualification.md).
Current feature 002 T008 consumes native T007's initial T172 tuple and complete G12, including 001 T003's 4.32 archive regression.
The separate 4.36 branch and native full T008 aggregate are not current-publication prerequisites. All historical checks
remain complete at their owners; older compiler qualification does not gate CAS T172.

**Date**: 2026-12-12

**Spec**: [spec.md](spec.md)

**Status**: Planning only; no CAS plugin, worker protocol or notebook qualification is claimed implemented

## Technical context

Lean owns the existing worker and NbDsl reference consumer; Python owns the kernel/client and the existing TypeScript
package owns the notebook frontend. Keep their declared manifests and exact compatible compiler/package tuple. The
source-owner table below fixes project structure and public interfaces; existing native tests, conformance and canonical
timing records own validation.

## Ordering and allocation

The [current plan](plan.json) binds [issue 23](https://github.com/dzackgarza/lean-jupyter-kernel/issues/23) to two CAS plans. [CAS #2][core] supplies the compiled core at T172. [CAS #31][parent] supplies the adapter at T173, the committed observations, display and actual launch at T371 and the tagged plugin at T372. The [notebook controls](#installed-notebook-controls) retain the exact sources and cases used by both plans.

The coordinator creates a separate implementation assignment in this repository. For the generic feature 001
prerequisites, use the existing authenticated exact-task research assignment, bound to complete
T001/T003/T002/T005/T015/T006/T007/T008/T009/T010/T011/T013 and the full actual local dependency table in [feature 001
tasks](../001-worker-protocol-2/plan.md#dependencies). A feature-wide first-unchecked selection must not insert the
unrelated historical CAS toolchain/qualification tasks into T173's producer path. Those historical tasks retain their
full acceptance. The CAS plugin/session remains the work of a separate cas-dsl implementer; formal APIs and leaves have
separate implementers in their own repositories. A missing capability blocks its consuming task here until the owner's
decomposed task delivers it. Do not switch this repository's active feature ahead of the core gate.

## Actual matching routes and complete handoffs

Use the [complete research route table](research.md#executable-compatible-historical-and-current-qualification):
immutable 4.32 archive regression from its own script/conformance/worker checkout; full historical 4.36 T004→T012→T014
pair; current T008 generic/native/NbDsl tuple; then current installed CAS T001–T007 after T372 publishes the completed T173 and T371 adapter.
Existing CI/script, release.toml/projection and release ancestry own these routes. Worker-candidate and consumer SHAs
stay distinct; mismatches fail before builds. T003 repairs archive CI selection and migrates the complete installed
protocol-2 conformance before its full generic gate; T012 owns historical qualification; T008 owns current generic
qualification; T001 owns current CAS CI. Every protocol-2 path retains loss/unavailability, explicit fresh session,
invalid old references and zero implicit execution, with complete rollback/cancellation/ rich-output/isolation controls.
Only the immutable protocol-1 archive keeps replay. Historical K:T085 consumes 001 T003/T005, K:T086 consumes T003/T006 and
K:T090 consumes T008 with its closure; all three precede historical 012 without blocking current generic publication. No
historical acceptance disappears or becomes a false generic dependency.

The complete generic frontier is 001 T002/T006/T013/T015 with all predecessors, including T001 governance and T003
publication. T014 retains the complete historical first-fifteen closure; T016→T017 retains full P3 scope. The major
Work-order amendment and matching AGENTS/task table must be operative before execution.

## Reuse the existing worker and client

| Surface | Existing owner/files | Planned use |
| --- | --- | --- |
| Generic compiler-compatible producer | `worker/lean-toolchain`, `worker/lakefile.lean`, `worker/lake-manifest.json`, `worker/Worker/Cell.lean`, `worker/Worker/Output.lean`, `worker/Worker/NativeSession.lean`, `dsls/nbdsl/`, `release.toml` and `scripts/release_projection.py` | Port, build and publish the complete library/worker and compatible in-repo NbDsl reference consumer on T172's compiler/build tuple before the CAS adapter imports it; retain the actual native gates |
| Handshake and plugin startup | `worker/Worker/Protocol.lean`, `worker/Worker/Frontend.lean`, `nbdsl_kernel/nbdsl_kernel/worker/{client,resolve}.py`, `release.toml` | Validate one actual compatible plugin/toolchain/profile tuple before source |
| Execute and live document state | `nbdsl_kernel/nbdsl_kernel/{kernel,document,handlers}.py`, the feature 001 worker cell/plugin boundary | Forward verbatim source with selected parent and retain actual committed references |
| Query/lifecycle controls | `worker/Worker/Query.lean`, existing protocol and client handlers | Preserve the session's atomic outcomes, ownership, inert queries and no-replay rules |
| Display | `nbdsl_kernel/nbdsl_kernel/rendering.py` and feature 001's committed MIME path | Publish each actual result once; refresh retained output without execution |
| Real consumer qualification | `scripts/qualify_consumer.sh`, `conformance/`, `nbdsl_kernel/tests/` | Run installed-kernel multi-cell workflows and complete lifecycle controls with the real CAS |

The actual protocol-2 candidate exposes `Worker.Cell.Plugin` and `Worker.Cell.register` from `worker/Worker/Cell.lean`,
with output through `Worker.Output` ([source at
fb03325](https://github.com/dzackgarza/lean-jupyter-kernel/blob/fb033258b3d5b7ec6b0772857a2941c410e1f811/worker/Worker/Cell.lean)).
A single prelude module is selected by `--prelude-module` / `NBDSL_PRELUDE`. CAS producer T173 implements that adapter
in cas-dsl against the exact library published by this feature's T008, after 001:T008 adds the complete drain report. It
does not copy the historical `draining` callback or import modules compiled with the old compiler. Current T001 also
qualifies [leaf issue #10](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/10) through the installed kernel and
this same CAS-owned plugin/session launcher. Consume the published native invocation capability from leaves feature 000
T001 and the compatible manifest/witness tuple from feature 089 T006. Preserve the complete command and ordered arguments
and exclusive explicit selection; exercise the actual serving handshake and registered operation on every advertised
modular/classic Sage form. The native producer's publication does not wait for this consumer. Full issue closure joins
the native, CAS runner and notebook results. This remains after T173 and T008 and adds no notebook prerequisite before
CAS T171 or T172.

The adapter uses the library delivered in T008 and the backends of leaves 089 T006. CAS T372 records the exact versions in `releases/notebook-plugin.toml` and tags `core-notebook`. Notebook T001 checks that release through the installed kernel.

T004 preserves the full committed description through Observation.details/members, setObservations, Query, typed reply
and existing renderer: selected context and comparisons/operations/domains, hypotheses/formal evidence and native
availability. The actual public CAS observation is the content oracle. Missing evidence and native implementation remain
distinct. Extend the coarse historical renderer instead of computing descriptions on queries or requiring obsolete
packet fields. Every live, stale, missing and incompatible success/error path remains inert.

The generic producer takes the accepted compiler/build tuple and generic contract as inputs. The CAS startup `Profile`
and plugin-specific handshake belong to T173 and the subsequent T001 qualification, so they are not prerequisites of
T008.

Some protocol-2 paths are specified by feature 001 but are not on the inspected main revision. Land and verify those
required tasks first; do not infer implementation from their specification. Reconcile any stale replay/cache
descriptions through feature 001 T013. Extend its shared mechanisms instead of creating a CAS-specific evaluator, side
protocol, route finder or state-restoration path.

## Notebook outcomes

| Result | Tasks | Budget |
| --- | --- | --- |
| v1.1 Build a plugin against the working Lean notebook library | T008 | 4 h |
| v1.2 Continue a calculation across cells in an installed CAS notebook | T001, T002, T003, T004, T005, T006 | 21 h |
| v1.3 Use new mathematics and replacement backends in the same installed notebook | T007 | 4 h |

- **Plugin author.** T008 is usable by any plugin author. A fresh consumer imports the library on the selected compiler. The real worker and NbDsl exercise the complete reference contract before a CAS adapter exists.
- **Researcher.** T001–T006 form one installed session. Startup, parent selection, rollback, cancellation, inspection and display apply to the same values used in the four connected computations. Run the original T001/T002 and T003/T004/T005 checks as the capabilities become available. Publish all 17 assertions and the full controls on the same tuple in T006.
- **Extension author.** T007 establishes that the existing notebook still works after independent changes to mathematics and native implementations. Its fixed examples follow the freeze of the installed baseline and cover both directions of growth, an exchange and all negative and continuation cases.

### Order across repositories

1. Before T008 check the complete [worker dependencies](../001-worker-protocol-2/plan.md#dependencies) and their evidence on the exact checkout. The generic closure has twelve tasks, ending at T002, T006, T013 and T015 of feature 001. Check the native T007 release for CAS T172, including the compatible timing route. The historical 4.36 and P3 branches remain independent.
2. T008 supplies the library for CAS T173 and the later Python client. T001 takes the published CAS plugin through T372. T006 also requires the direct execution of the four connected calculations in CAS T176 and every actual input in the [workflow table](#exact-inputs-and-prepared-working-checks).
3. CAS T178 checks T006 and T052–T054 together and freezes the applicable baseline B. Keep the original accepted set, checked hashes and methodology for all trials. The original T181 independent source work now spans CAS T181, T373 and T374. Native authors use the exact held T374 revision verified by leaves 090 T004, after the independent formal definitions and before the native implementations. Give those authors only the completion identity and the approved public inputs. Retain the protected questions, expected judgements and continuations with their independent author.
4. T007 takes the completed formal 005 release T391, the native 090 release T003 and the published CAS T177 results. The independent CAS assessor then performs T055 and T056. The test author, the kernel and plugin owners, the formal and native implementers and the assessor retain their separate roles.
5. Match every supplying commit, source file, compiler, profile, package and consumer before use. Preserve all original inputs and rerun the affected checks on any change. The complete original version obligations remain with their owners. Each consumer takes the results it actually needs.

## Checks and completion

Extend the existing E2 user-path tests: a real notebook or production client, real worker and real plugin, matching
replies by `parent_header.msg_id`. Reuse the independent wire roundtrip oracle. Inspect actual selected values/maps and
observable dispatch/lifecycle behaviour; do not test a private helper call as a proxy for semantics. Respect tier 1's
300-second limit and the prescribed tiers 2/3 at milestone/handoff, with existing logs and timing records. No additional
administrative ledger is introduced. T008 uses the real mathlib-free `Worker.NativeSession` plugin and a fresh importing
Lean consumer on the selected compiler. Its acceptance proves that producer's complete build and generic controls; T001
later proves the actual CAS profile/plugin compatibility.

Publish the actual tested tuple in the existing consumer qualification/release docs. CAS T178 owns the complete
applicable B freeze after T006. Its independent formal/native trials and T177's full `trials` delivery precede T007;
T055/T056 assess the complete result afterward. General defects are repaired at their owner with the unchanged affected
trials rerun; preserve T108's valid unchanged-evidence rule and fresh choice/refreeze when B or hypotheses change.

## Constitution check

J1/J2 keep semantics and the plugin at the CAS owner. J3–J6 retain the live selected snapshot, exact lifecycle rules and
validated startup. J7/J8 retain one display and typed framing. J9 uses an actually matched toolchain. The amended Work
order requires separate owner implementers and makes this feature's core gate binding; historical consumer pins remain
provenance rather than a current-session implementation claim.

[core]: https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md
[parent]: https://github.com/dzackgarza/cas-dsl/blob/main/specs/003-version-3/tasks.md

The [checked dependency graph](dependencies.dot) records the exact owner-task prerequisites. The existing Spec Kit task
files remain the allocation and completion authority.

## Installed notebook controls

The [original checklist](https://github.com/dzackgarza/lean-jupyter-kernel/blob/6fee3be127954adc644bc1e4de9b1e79f500ff7e/specs/002-cas-public-session/tasks.md) fixes the inputs, roles, exact commands and controls. The [task list](tasks.md) retains per-task checks and file ownership. The following tables give the cases in readable form.

The original independent C13 source assignment in T161 corresponds to the [current session statements](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/statements/v1.15.md) of CAS #2 T217. Keep the original typed examples, including the two distinct projection results, their target objects and the names in the table below. Check the current T170 and T218 source files separately. In that example the two components of `Ua(1)` both have index 1 in their respective targets and the components of `d(2)` have indices 1 and 2. Compare the two target objects and retained occurrences even when the indices agree.

CAS #31 T253 fixes [the plugin transcripts](https://github.com/dzackgarza/cas-dsl/blob/main/specs/003-version-3/records/V3-BASE.md). The ten lifecycle actions, observations of the ring and map, and the display of two projection maps are additional controls on the installed plugin. Preserve the C13 projection values as well as the two maps in the display transcript. The current adapter uses T173 for session execution and T371 for observations, launcher and display.

## Existing qualification commands

The commands and full control sets below are private implementation-unit and
milestone acceptance. They do not authorize an edit-loop suite or a manual hook
run. Focused feedback uses feature 001 T003's shared pytest `test-file FILE [CASE]`
entry on one affected prepared exact case, with no build or installation and
without changing its native fixtures or assertions. Preserve complete unit acceptance, the private `just test-commit` and the private `just test-push` before each completed outcome is published. Focused checks establish only their named cases.

On the exact generic candidate, use existing `just build`, the completed
feature 001 `just test-tier1`, and the full `just test` at their assigned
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
E2E and semantic check. T001 and T002 add its exact launch cases to that real script;
T003–T005 add its exact inspection, lifecycle and display cases. T006 adds the complete
fixed workflow suite, and T007 adds all frozen trial cases. Each invocation uses the same
qualified consumer environment. The actual script validates the worker/script/client/
consumer and native-source identities first, then uses an explicit file/node selection:
the old `-k casdsl` filter must not silently deselect new filenames. Missing or mismatched
`CONFORMANCE_CAS_DSL` is a qualification error, not the optional external-test skip.
Record native pytest collection and individual results; a zero selection, skipped
required case or aggregate zero exit without the required cases fails qualification.
These exact future selectors are implementation obligations, not existing or passing
tests. Do not run them for this planning contribution.


## Exact inputs and prepared working checks

The actual common first-use task sources are AI000 T001 at
`13063431db02a0c52812f2eb9c3099fe02ccdf28` and QC000 T009 at
`08c71b2c6fb1488c3f25a7fecf3c348e1c4e5e8f`. They identify real receiving tasks,
not completed implementation releases. Before execution, consume their published
compatible recorder/reader/publication tuple. Every future case below uses that same
reader and the real installed kernel, retaining native fixture setup/teardown and
nested observations. No second writer, test dispatcher or semantic plugin is added.

The original CAS task and quickstart source is
`cas-dsl@d0767faf41fb8f15acdbf80053ef76795c5162f8/specs/001-categorical-research-language/`.
It fixes T176/T178/T181/T177 and the C13 source/action/output identities below.
The actual native090 task source is
`lean-cas-dsl-leaves@c9ee0a9ea511c9d8db212ea0e322fcf2619067a3/specs/090-independent-extension-trials/tasks.md`.
Its T001 and T002 take the protected source approval recorded in T004 at the held CAS T374 commit. Both tasks and the full formal 005 T391 release precede T003. These source pins identify
complete planned producers, not qualified implementation releases.

The following original owner phases specify the mathematical inputs to CAS T176. Use the exact current versions that its qualification identifies. Consume each complete qualified constructor/action interface and its actual
transitive inputs; the original full-version release obligations remain due. A task
source pin proves task existence, not the availability of its future implementation.

| Original workflow | Native constructor/action phases and actual inputs | Formal phases and generated contract |
| --- | --- | --- |
| Integer/modular arithmetic, then rational division/reuse | `020-rings T001/T002`; `023-fields T001/T002` for rational division | formal009 T021/T022 and T045/T046; contract001 T034/T023 |
| Finite pullback followed by product | complete narrow `001-sets T022/T023/T024`, with `006-subobjects-sets T012`; actual FiniteSets graph/refinement/created-cone `005-finite-sets T001/T002` | formal001 T434–T436 and T395/T396; formal005 T192–T194 input; completed typed core map/reply forms |
| Rational matrix iteration | complete narrow `025-modules-r T010/T011/T012` | formal009 T174–T176; contract001 T023/T027/T032/T033, retaining T027's full formal001 T374–T376 matrix/row/companion contract |
| F9 presentation transport and inverse comparison | `022-commutative-rings T004/T005`; constructors consume `021-commutative-monoids T007` and `022 T001`; actions consume `022 T002/T004` | formal009 T036/T037; contract001 T034 element operations and completed typed core exact-map/reply forms |

Native task source:
`lean-cas-dsl-leaves@b92c5124c764831d71a930b52c61650629e86d8d/specs/`;
contract source:
`lean-cas-dsl-leaf-contracts@892c5954f1317762567c720880b9db523f8d9606/specs/001-released-contract-v2/tasks.md`.
CAS T176 records the actual qualified source tuple and complete phase closure for
these interfaces. The matrix is not a substitute for that qualification. No gcd
action, whole native Modules version or whole Fields@1 is inferred from a name;
F9's `back` is the published inverse comparison, not multiplicative inversion.

Each working command is the existing `just test-file FILE CASE` delegated to the
shared prepared pytest route, on the exact already prepared environment. It performs
no dependency installation, compiler build, consumer checkout or release preparation.
A working test must collect and execute its exact case with its real fixture;
it cannot replace the full unit/milestone acceptance. These selector names are future
tests to implement at the stated existing owner, not claims about today's tree.

| Task | Exact prepared working command | Fixed real observation |
| --- | --- | --- |
| T008 | `just test-file conformance/test_worker_library.py test_published_worker_library_imports` | Run the already prepared exact-compiler fresh import source for Worker.Cell/Worker.Output against the published library; declarations typecheck, and an incompatible compiler/library tuple is refused before source. No Lake build/cache/install is hidden in this case. |
| T001 | `just test-file conformance/test_cas_launch.py test_notebook_uses_published_manifest_invocation` | The selected advertised invocation preserves its exact executable/argv and serves the real handshake and registered operation through the delivered kernel/CAS path; the full milestone also covers every advertised modular/classic form and rejection control. |
| T002 | `just test-file conformance/test_cas_session.py test_retained_point_uses_selected_projection` | The owned C13 three-cell schedule returns r=(1,b), then p0(r)=1 and p1(r)=b on the explicit retained parent, without redispatching old cells. |
| T003 | `just test-file conformance/test_cas_session.py 'test_installed_cas_lifecycle[C13.failed-cell-rollback]'` | The fixed false cell fails; temporary is unbound, a(t)=(1,b) remains usable, and the failed cell publishes no result. |
| T004 | `just test-file conformance/test_cas_inspection.py test_selected_context_comparisons_and_operations` | P/Q/P switches the entire committed observation and completion, with no semantic callback or implicit start. |
| T005 | `just test-file conformance/test_cas_session.py test_two_projection_results_display_once` | The fixed C13 first/second projection occurrences produce exactly two display messages, one complete supplied bundle per result; duplicate delivery adds none. |
| T006 | `just test-file conformance/test_cas_workflows.py test_original_arithmetic_integer` | The exact original `v1.additional.arithmetic.integer` input 17−29 in ℤ yields −12 through the installed current session. |
| T007 | `just test-file conformance/test_cas_trials.py 'test_installed_frozen_trial[new-construction]'` | The single independently fixed post-T178 formal005 T373/T374 source question and its returned-value continuation agree with CAS T177's exact `FullExtensionAcceptance.lean new-construction` oracle. No trial choice or redefinition occurs here. |

T008's focused fixture invokes the actual prepared Lean import command and records
its native result through the existing shared boundary; it is not a Python signature
mock. Compiler/library preparation and the full source build remain its separate
complete prerequisites and acceptance. Each task retains its full checks in [tasks.md](tasks.md).

### T003 lifecycle and ownership

| Case ID | Actual source/control and required outcome |
| --- | --- |
| `C13.failed-cell-rollback` | `failed-cell.cas` fails its fixed false assertion; `use-temporary-binding.cas` rejects the unbound temporary, while `use-retained-map.cas` still yields a(t)=(1,b). Parent retained, no commit/result/output from the failed cell. |
| `C13.selected-projections` | `projection-reuse.cas` applies the actual published h/k/projection comparisons; the fixed equalities hold on the same retained map. |
| `C13.deferred-capture` | `deferred-map.cas` then `use-deferred-map.cas` returns d(u)=(1,c) and d(t)=(1,b) after releasing the caller alias, preserving the actual captured owner. |
| `C13.cancel-before-commit` | Gate the actual `canceled-cell.cas` at the real prepublication boundary, cancel and drain it; `use-canceled-binding.cas` rejects unbound canceled, while the old d(t)=(1,b) remains usable. No committed result or output. |
| `queued-cancel` | The 001 T007 real queue control admits the actual C13 cell but cancels it before its body starts; no source/provider body, commit or output executes, and the explicit parent remains usable. |
| `commit-cancel-race` | Complete the same actual cell's commit first, then cancel its request ID: already_committed carries that exact snapshot/receipt; its committed output/state is not rolled back or emitted twice. |
| `draining` | The 001 T008 real native lifecycle control reports draining, then drained after actual resource settlement. A timeout is not proof of cancellation, drain or rollback. |
| `forced-owner-current`, `forced-owner-older` | Force the actual designated owner using 001 T008's real lifecycle control. The returned invalidated-owner set is exact; dependent references from both current and older committed snapshots are unavailable before dispatch, while an unrelated retained value remains usable. |
| `stale-snapshot` | The fixed absent/invalidated snapshot is unavailable with snapshot_unavailable, zero execution/output, and no implicit worker start. |
| `unknown-cancel`, `invalid-cancel-mode` | The real protocol returns not_found for an unknown target and the specified protocol error for an invalid mode; neither fabricates a commit/cancellation or changes an unrelated request. |
| `duplicate-identical`, `duplicate-changed`, `duplicate-operation` | Reuse the original actual transport ID with identical source, changed source, and a different operation. Each receives the duplicate_request_id diagnostic; only the original request settles with its own real reply/receipt and executes once. |
| `lost-reply-after-send` | Break the actual reply connection after the fixed real request was sent and its real native operation was observed. The caller reports unavailable/connection_lost_after_send with the proper indeterminate distinction, sends no retry, and does not fabricate a result from a late reply. Native observations show one original dispatch; retain the separate existing real Init-worker flushed-effect-once regression. |
| `C13.close-restart` | Close/lose the actual worker and use caller-held old references plus `use-lost-binding.cas`: stale use fails, d is unbound, no replacement/replay occurs. Explicit close/new installed Session has a new nonce and snapshot 0, rejects all old references, and only deliberate `retained-map.cas` resubmission constructs fresh values. Repeat the loss/fresh-session cycle. |

### T006 connected calculations

| Source/identity | Fixed actual observation |
| --- | --- |
| `01-selected-arithmetic.cas`: `v1.additional.arithmetic.integer` | 17−29 in ℤ = −12 |
| `v1.additional.arithmetic.integer_reuse` | square of that retained integer =144 |
| `v1.additional.arithmetic.quotient` | divide the retained144 by35 in ℚ =144/35 |
| `v1.additional.arithmetic.rational_reuse` | subtract9/7 from that quotient =99/35 |
| `v1.additional.arithmetic.exact_rescaling` | multiply that result by35/33 =3 |
| `v1.additional.arithmetic.selected_modulus` | 17−29 in ℤ/5 =3 |
| `v1.additional.arithmetic.modular_reuse` | square of that retained residue =4 |
| `v1.additional.arithmetic.modular_rescaling` | add2 to that residue =1 |
| `02-finite-pullback.cas`: `v1.finite.pullback` | f:Fin3→Fin2 sends0↦0,1↦1,2↦1; g:Fin2→Fin2 sends0↦1,1↦0. Actual pullback points are(0,1),(1,0),(2,0), cardinal3, with the actual selected projection maps. |
| `v1.finite.result_reuse` | The retained pullback P×P in Sets has cardinal9; later operations use P's actual values/projections, not a replacement carrier of size3. |
| `03-matrix-iteration.cas`: `v1.additional.matrix.first_application` | M=[1,2,−1;0,1,3;2,−1,1] in Mat₃(ℚ), v0=(2,−1,3): Mv0=(−3,8,8). |
| `v1.additional.matrix.second_application` | Apply the same retained M to that returned vector: (5,32,−6). |
| `v1.additional.matrix.third_application` | Apply M again to that returned vector: (75,14,−28). |
| `04-presentation-transport.cas`: `v1.transport.forward` | For a=1+2generator(F9x), the actual translation x↦y+2 returns b=2+2generator(F9y). |
| `v1.transport.computed_square` | b*b in the target presentation =generator(F9y)+2. |
| `v1.transport.computed_return` | The actual inverse comparison applied to that returned target square =generator(F9x). |
| `v1.transport.source_square` | a*a in the retained source presentation =generator(F9x), with x²=2 and y²=2y+1. |

Source blobs in the same order are `7937e97364a205d236903a4205037a447acb5008`,
`7ba4e3890b0f7e3e359eee6955675aa71d1d766d`,
`526b2b3bd682c85199610dd668f5422be61d854b` and
`5bce9edf4620a1d96538f6fb2c743139e82718ad`.
The eight arithmetic, two finite, three matrix and four transport identities
are an exact required set, not minimum counts that other assertions may replace.
