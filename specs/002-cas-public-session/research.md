# Design basis: the current CAS public session

## Assignment and gate

This feature supplies the notebook side of current cas-dsl feature001 T055.
Implementation starts after its complete core transport gate T172. The notebook
owner first publishes the generic worker and plugin library on T172's actual
compiler/build tuple through this feature's T008. The CAS-owned adapter producer
T173 consumes that publication; current CAS qualification then consumes the adapter
and the required workload/category implementations. It uses that one live checked
CAS session; it does not add semantic interpretation
to this repository. The full original T055 acceptance remains due: at least
four connected real-engine workflows across three areas, all 17 connected
assertions, lifecycle and inert inspection, then the frozen independent
extension and replacement trials with zero accommodating edits.

This is a planning change. It does not establish that current main already has
the required plugin, session or qualification, and it changes no kernel source.
At this design stage, CAS T172/T173 and this feature's T001–T008 are proposed
receiving allocations, not task-bearing implementation releases. The CAS source
baseline is `596dd9c79968ab2f09dc456cc23774d530891cf6`; its existing T055 is the
parent demand. Before final plan publication, verify the actual owning task
artifacts and their task-bearing revisions after the proper specification and
plan stages. Neither a design-only commit nor a generated task list establishes
that any implementation prerequisite passed.

## Existing notebook sources

The source baseline is `c1e837554b4931709655beb2a32343d1f2ef5114`. Its constitution,
README, justfile, feature001 specification/plan/tasks, `docs/architecture.md`
and `docs/plugins.md` define the current owner boundary and recorded remaining
work. Feature001 T003 explicitly owns publication of the existing protocol-2
candidate commits. Its historical `K:` IDs and lean-cas-dsl pins remain those
historical requirements, not identifiers in the new cas-dsl repository.

The actual plugin declaration is inspected in
[`worker/Worker/Cell.lean` at fb03325][cell], blob
`1ccd7774008c68259a85f1201ca710573c1219c8`. It imports `Worker.Output` and defines
the following public boundary:

| Declaration | Existing responsibility |
| --- | --- |
| `Worker.Cell.Plugin` | `startup`, `begin`, `close` supplied by the selected semantic owner |
| `Worker.Cell.Active` | Active-cell `prepare`, `commit`, `cancel`, `force` and historical `draining` operations |
| `Worker.Cell.register` | Register the single selected plugin, without owning its semantic state |
| `Worker.Cell.setObservations` / `getObservations` | Inert committed observations for query handling |
| `Worker.Output` | Output values passed through preparation and publication |

The actual loader selects one prelude module through `--prelude-module` or
`NBDSL_PRELUDE`. Feature001 T008 replaces historical `Active.draining` with the
accepted drain report. The current CAS adapter must target that published
interface; copying the old field would be an incompatible implementation.
Feature001 T013 owns removal of the old replayability law and unsupported seam
from plugin/operator documentation.

The inspected baseline's [`worker/lean-toolchain`][worker-toolchain] selects
Lean 4.32.0. Its [`worker/lakefile.lean`][worker-lakefile] builds the `Worker`
library and interpreter-enabled worker executable. `Worker.Cell` imports Lean,
`Std.Sync.Mutex` and `Worker.Output`; its public plugin operations use Lean's
command-elaboration and cancellation types. Their source declarations and old
compiled modules do not establish compatibility with a different compiler.
Constitution J9 therefore requires a complete source build and fresh importing
consumer on the eventual accepted tuple. Historical feature001 T004 retains
its original 4.36.0-rc2 consumer obligation; it does not supply this future tuple.

The baseline [justfile](https://github.com/dzackgarza/lean-jupyter-kernel/blob/c1e837554b4931709655beb2a32343d1f2ef5114/justfile)
builds both the worker and `dsls/nbdsl`, then checks release projections, native
roundtrips and installed-NbDsl conformance. The existing
[release projection producer](https://github.com/dzackgarza/lean-jupyter-kernel/blob/c1e837554b4931709655beb2a32343d1f2ef5114/scripts/release_projection.py)
owns the worker/NbDsl package and compiler fields, the Python and JupyterLab package
versions and `Worker.ReleaseInfo`. No supported separate-artifact route removes
those existing gates. The complete T008 producer therefore includes any necessary
in-repo NbDsl source/compiler/Mathlib alignment and uses that existing projection
mechanism; it must pass the full native gates on its published tuple. This does
not add historical CAS qualification or a future CAS startup Profile as an input.

## Actual leaf invocation through the notebook

[Leaf issue #10](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/10)
requires the complete manifest command plus ordered arguments to survive through
the runner, tests and notebook. At the inspected notebook baseline
`c1e837554b4931709655beb2a32343d1f2ef5114`,
[`kernel.py`](https://github.com/dzackgarza/lean-jupyter-kernel/blob/c1e837554b4931709655beb2a32343d1f2ef5114/nbdsl_kernel/nbdsl_kernel/kernel.py)
constructs `WorkerClient` from the project and selected prelude.
[`worker/client.py`](https://github.com/dzackgarza/lean-jupyter-kernel/blob/c1e837554b4931709655beb2a32343d1f2ef5114/nbdsl_kernel/nbdsl_kernel/worker/client.py)
launches the resolved worker with its fd/prelude arguments and the environment
obtained by [`worker/resolve.py`](https://github.com/dzackgarza/lean-jupyter-kernel/blob/c1e837554b4931709655beb2a32343d1f2ef5114/nbdsl_kernel/nbdsl_kernel/worker/resolve.py)'s
`lake env printenv`. It does not invoke a CAS runner executable or parse the leaf
manifest itself. The current [qualification script](https://github.com/dzackgarza/lean-jupyter-kernel/blob/c1e837554b4931709655beb2a32343d1f2ef5114/scripts/qualify_consumer.sh)
still selects archived lean-cas-dsl `4c6fedafccfe77af80ac632efa780e967d726c14`.
Feature001 T003 publishes historical protocol-2 commits; its T012 separately
repairs that historical consumer qualification. Neither is evidence of current
manifest passthrough.

The complete current receiver is feature002 T001. It consumes the actual native
invocation/selection capability from leaves feature000 T001 and the compatible
published manifest/witness tuple from feature089 T006, after CAS T173 and the
compiler-compatible notebook T008 producer. Its installed-kernel controls use
the CAS-owned plugin/session and the same native launcher as the real runner.
For each advertised modular/classic Sage combination, require the actual service
handshake and registered operation, and compare executable/ordered argv, imported
Sage path/version and process identity with the selected tuple. Invalid explicit
selection must fail despite an available alternative; conflicting choices and
import-only/non-serving scripts must fail distinctly. Preserve aggregate-import
versus installed-dependency failure distinctions. No notebook-owned selector or
second launcher is introduced. Native publication remains independent of this
consumer; full issue closure joins native, runner and notebook acceptance.
This downstream notebook qualification does not become an entry condition of
CAS T171/T172.

## Producer and consumer design

The generic notebook prerequisites T003, T008 and T013 follow their actual local
inputs. In particular T013 follows T011 and may be published before historical
CAS qualification T012/T014. Those historical tasks retain their complete
acceptance. They define and publish the generic source interface; this feature's
T008 additionally ports, builds and publishes that complete interface and the
generic worker on T172's actual compiler/build tuple. T008 consumes their full
local dependency closure and feature001 T002's tier-1 check route. It proves
fresh `Worker.Cell`/`Worker.Output` imports and the existing generic native-plugin
startup, lifecycle and incompatible-tuple controls before publishing the exact
worker/library revision for the CAS adapter author. Its input is the compiler
and build tuple plus the generic plugin contract, not the CAS startup `Profile`
that T173 has yet to produce. This complete producer does not wait for the
current CAS adapter, its mathematical workflows or the qualification that
consumes it.

The shared [timing-history requirement][timing-policy] applies from the first
actual setup/build/check. The proposed AI feature000 T001 and QC feature000 T009
producer tasks supply the complete selected Lean/Python recorder, reader and
durable publication interface before these generic implementation checks begin.
The initial core qualification is the actual4.37 tuple, not evidence for the
older notebook compilers. Before generic feature001 T003's4.32 checks or T004's
preserved4.36 checks, separately assigned native Lean feature001 T008 must
publish and qualify that exact additional compiler/Mathlib/observation tuple
against the same shared interface. This owner consumes the real compatible
release; no version-name substitution or unqualified binary is sufficient.
Those later caller qualifications do not block CAS T172.
Existing notebook feature001 T002 retains its complete log/record acceptance and
uses that shared interface; it does not implement another recorder. The producer
uses existing native fixtures and does not depend on the notebook or CAS adapter.
These task references are proposed allocations at this design stage, not a claim
that the missing shared capability is already implemented.

A separate cas-dsl implementer supplies T173: a prelude module implementing the
T008-published `Worker.Cell.Plugin` interface on the actual CAS session, with owned
values, semantic transactions, inspection and lifecycle. A separate notebook
implementer consumes that exact compatible tuple in this feature. The notebook
uses the existing client, kernelspec, worker and conformance tests; it does not
reimplement the CAS evaluator, retain constructor arguments for transport, replay
lost semantic state or silently restart a failed worker.

The first qualification proves real connected calls, later reuse of returned
values and exact parent snapshots. The same live path then proves atomic
failure/cancellation, force/close/restart invalidation, inert inspection and one
display per committed result event. The final qualification executes all
original workflows and assertions, freezes the implementation tuple, and gives
new independent authors the public interface for the original extension and
replacement trials. Required changes to a frozen participant invalidate that
trial; they are repaired before a new independent attempt.

## Alternatives and completion

Binding current CAS to the old named `KernelSession` without inspecting its
actual current public API would mistake a historical name for a producer.
Implementing a local semantic adapter/evaluator would split ownership. Replaying
cells or cached constructor payloads would violate both the session semantics
and public-only functorial transport. The selected approach reuses the existing
generic plugin boundary and gives the missing adapter a concrete CAS owner.

The later specification/plan/task stages retain all original feature001 IDs and
acceptance, clarify its separate-owner dependency rule, and place current CAS
integration in feature002 T001–T007 and the preceding compiler-compatible generic
worker publication in T008. Each task names actual producer/consumer
inputs, public behavior and completion, without claiming a documentation change
delivers the session or closes T055.

## Original connected acceptance sources

The historical six-cell [kernel-v1 notebook][original-notebook] and the four
[kernel-v1 statement files][original-statements] are pinned to
`lean-cas-dsl@db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43`. The files contain
8 selected-arithmetic, 2 finite-pullback, 3 matrix-iteration and 4
presentation-transport assertions. They supply the exact original statement
identities, expected answers and connected intermediate uses. The notebook
contains one bulk-harness code cell, so it is not itself evidence of the
current required multi-cell session. Retain those 17 assertions while
qualifying actual multi-cell execution and all parent lifecycle and frozen
trial controls. Neither the old launch script nor its stale derivation link
is an implementation requirement for the new public session.

[cell]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/fb03325/worker/Worker/Cell.lean
[worker-toolchain]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/c1e837554b4931709655beb2a32343d1f2ef5114/worker/lean-toolchain
[worker-lakefile]: https://github.com/dzackgarza/lean-jupyter-kernel/blob/c1e837554b4931709655beb2a32343d1f2ef5114/worker/lakefile.lean
[timing-policy]: https://github.com/dzackgarza/ai/blob/7c57ecc7b8669ebaa945657e5e60df0f0761d3fb/spec-kit/workflows/README.md
[original-notebook]: https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/notebooks/kernel-v1.ipynb
[original-statements]: https://github.com/dzackgarza/lean-cas-dsl/tree/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/examples/kernel-v1

The [checked dependency graph](dependencies.dot) records this owner slice, including the complete receiving leaf/notebook closure. Full formal and category prerequisites remain at their existing owners.

The native additional-caller owner is the proposed receiving task T008 in
[lean4 feature001](https://github.com/dzackgarza/lean4/tree/cas-native-build-observations/specs/001-native-build-observations).
Its actual task-bearing source and qualified release are required before use;
this reference does not claim implementation or publication at this design stage.


## Existing local hook migration

At source `c1e837554b4931709655beb2a32343d1f2ef5114`, the root
`test-commit: test` runs both builds and the full Mathlib roundtrip even though
the then-current constitution E4 specifies tier 1 only. The actual shared
[QC constitution R5][shared-gate-authority] and
[public local-check command][shared-local-command] now assign staged/outgoing
candidate syntax to local hooks, with full suites in CI and at product milestones.
The public command is installed and independent of a full CI profile.
[Issue 353][shared-polyglot] is still open for the polyglot CI profile; no new
profile declaration or private checker is introduced here.

The authorized correction reconciles constitution J2/E4, existing FR-016/T002,
the old research/quickstart and development guide, and delegates the two local
recipes to the canonical installed commands. Every existing `build`, `test`,
`test-ci`, conformance command and CI job is retained. The complete 300-second
tier-1 obligation, the 300-second worker readiness oracle and every full product
and consumer test remain unchanged. Their actual execution belongs to the
specified implementation and compatibility milestones; a documentation commit
does not establish them. The earlier failed readiness records remain private
evidence and are not reclassified as successful checks.

[shared-gate-authority]: https://github.com/dzackgarza/ai-review-ci/blob/f433d939f06253434270c5ca7d2b1ebfce971904/.specify/memory/constitution.md#r5-gate-tiers-have-fixed-scopes
[shared-local-command]: https://github.com/dzackgarza/ai-review-ci/blob/f433d939f06253434270c5ca7d2b1ebfce971904/README.md#qc-contract
[shared-polyglot]: https://github.com/dzackgarza/ai-review-ci/issues/353
