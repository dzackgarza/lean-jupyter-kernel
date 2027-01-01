# Feature Specification: The current CAS public session in a live notebook

**Created**: 2026-12-12

**Status**: Specified; implementation blocked by the CAS core transport gate

**Implementation owner**: `lean-jupyter-kernel`, with a separately assigned implementer

**Parent**: [cas-dsl #31, T055][parent]

## Purpose and priority

Connect the actual public session supplied by current `cas-dsl` to the installed Lean
Jupyter kernel, and complete T055's live connected workflows, lifecycle controls and
frozen extension/replacement qualification. Work starts only after [cas-dsl T172][core]
has proved the core mechanism. The real mathematics needed by the complete connected
workflows remains downstream leaf work; it is not a prerequisite promoted into that gate.
After the gate, the notebook owner first publishes its generic worker and plugin
library on the accepted compiler/build tuple. The CAS adapter author can then compile
against that exact interface, and this repository can qualify the resulting live CAS.

This feature follows the existing [worker protocol 2 feature][worker]. Its generic worker,
client, cancellation, query and display requirements remain due. Feature 001's historical
`lean-cas-dsl` task IDs and revision pins record that consumer's requirements; they do not
name current cas-dsl tasks or prove that a current CAS session exists. This feature owns
current CAS qualification and the actual compatible revisions to be selected when ready.
All protocol-2 qualifications use the complete migrated loss/explicit-fresh-session
conformance, preserving rollback, cancellation, rich output, isolation and all original
assertions. Worker loss never restores a binding or reexecutes a cell. The positive
replay oracle remains only in its immutable protocol-1 archive route.

## Semantic boundary

The CAS plugin comes from a separate cas-dsl implementer. This repository sends cell
text verbatim and presents the public session's results. It chooses no category, route,
constructor argument, provider, implicit coercion or mathematical meaning. For F:C→D,
CAS constructs every target argument by composing public methods guaranteed for every
C object, with its declared action on morphisms. The notebook supplies no inheritance,
transport packet, cached constructor input or provenance to make that composition work.
Retained live results and committed snapshots preserve execution ownership across cells;
they are not an alternative implementation of categorical transport.

## Owner responsibilities and prerequisites

| Repository | Required work and separate owner |
| --- | --- |
| `cas-dsl` | Complete #2 T172. Supply the session, transactions, owned values and introspection through #31 T173, T371 and T372. Run T176 on the connected examples and T178 and T177 on the baseline and extensions. Independently assess T055 and T056. |
| `lean-categories` | Formal definitions/APIs and checked derived definitions used by the parent workflows and extension trials, under its own decomposed tasks |
| `lean-cas-dsl-leaves` | Complete actual engine-backed category interfaces used by the selected workflows and replacement trial, under its own decomposed tasks |
| `lean-jupyter-kernel` | Publish the compiler-compatible generic worker/plugin library through [T008](tasks.md), then implement T001–T007 against the actual CAS adapter; transport through the real worker, install the kernel, and qualify the live notebook path |

The coordinator must dispatch an implementer in each required owner. A notebook task
does not authorize its implementer to make the upstream change itself. The dependent
task remains blocked until the actual prerequisite is supplied; a mock session, copied
evaluator or report of a missing API cannot satisfy it.

## User Scenarios & Testing

### User Story 1 — Use earlier CAS results in a later cell (P1 after the core gate)

A researcher starts the actual compatible CAS kernel, binds a result, and uses
it in a later cell on its chosen committed parent.
**Independent acceptance**: installed-kernel cells perform successive nonidentity
operations on retained values; an incompatible tuple receives zero source and a missing
parent executes nothing. Compare the complete manifest executable/ordered argv and
actual imported Sage location/version/PID, including spaces. Reject invalid/conflicting
explicit selection without imports, fallback or dispatch even with a valid ambient
interpreter; distinguish missing aggregate from missing inner dependency. Each advertised
form must serve the handshake and a registered operation (FR-001/FR-002).

### User Story 2 — Inspect and control the same live session (P1 after the core gate)

The researcher inspects the committed context, sees each committed mathematical
result once, and cancels, closes or explicitly restarts the session.
**Independent acceptance**: every lifecycle/query/display control in FR-003–FR-005
holds with real CAS values. Switch between two committed parents with distinct contexts
and comparisons and require the complete observation and completion to follow that
selection. Live, stale, missing and incompatible queries invoke no semantic callback or
implicit worker startup; `is_complete` remains syntax-only.

### User Story 3 — Complete the original notebook qualification (P2 after the core gate)

The researcher completes the original connected mathematical workflows and an
independent author extends or replaces a participant through its public API.
**Independent acceptance**: all original FR-006/FR-007 workflows, assertions and
frozen trials pass with zero accommodating edits and full owner prerequisites.

### Edge cases

The defining controls include an incompatible tuple receiving zero source; a missing
parent executing nothing; failed/cancelled work preserving its parent without output;
lost workers/replies never causing implicit replay; and missing formal evidence
remaining distinct from missing native implementation (FR-001–FR-005).

## Requirements

### Functional requirements

- **FR-001 — Actual compatible implementation.** Pin and validate the real CAS plugin,
  worker/client revisions and compatible Lean/toolchain/profile tuple. Complete the
  existing validated handshake before any source is sent. Use the public session API
  exported by those revisions; do not presume an archived symbol exists in the new CAS.
  Preserve [leaf issue #10][leaf-launch]'s complete published manifest invocation through
  the actual CAS-owned plugin/session launcher: the exact executable and ordered argv,
  including argument boundaries and paths or arguments containing spaces. Report the
  actual imported Sage location, version and serving process PID. Explicit interpreter
  selection is exclusive and validated before engine imports: an invalid or conflicting
  explicit choice fails even when an ambient valid interpreter is available, with zero
  engine import, fallback or dispatch. Distinguish a missing Sage aggregate from a
  missing inner dependency of an installed aggregate. The installed-kernel path must
  answer the real leaf handshake and execute a registered operation on each advertised
  modular/classic Sage form; import-only or no-serving success fails qualification.
  Keep configuration, protocol, unavailable-implementation and computational failures
  distinct. The notebook introduces no second interpreter selector or leaf launcher.
- **FR-002 — One live session.** A successful cell's named bindings and actual result
  occurrences are usable from subsequent cells on their selected committed parent.
  Later use performs the selected operation on the same retained mathematical values;
  it does not replay preceding cells or reconstruct them from text, storage recipes or
  private backend fields. Cell source reaches Lean unchanged. Source: CAS FR-007/008.
- **FR-003 — Atomic execution and lifecycle.** Failed/cancelled cells publish no result
  and preserve their parent. Cancellation, draining, forced invalidation, stale owners,
  stale snapshots, duplicate IDs, lost replies and explicit restart satisfy constitution
  J3–J6 and feature 001's complete controls. No implicit retry, replay, revival, migration
  or restart is introduced. Required qualifications and unavailable states are retained.
- **FR-004 — Inert discovery and inspection.** Discovery, completion and inspection expose
  the selected context/endpoints/comparisons, applicable public operations/domains,
  declaration/definition and source attribution, hypotheses and required/discharged/
  missing formal evidence, and actual native realization status. Missing evidence stays
  distinct from missing implementation. CAS commits this complete public description
  through Worker.Cell.Observation details/members and setObservations during authorized
  execution. The existing Query/typed-client/renderer preserves it on the selected parent
  without historical packet expectations or mathematical inference. Qualification uses
  two actually committed snapshots with distinct contexts and comparisons; switching
  the selected parent changes the entire observation and completion accordingly.
  Include fully realized, unresolved-evidence and missing-native-binding values.
  Queries execute no user-extension, documentation, delaborator or lazy-provider callback,
  native computation, leaf dispatch or elaborate-and-discard operation. A stale, missing
  or incompatible parent/endpoint starts no worker and invokes no such callback; an
  incompatible endpoint receives zero source. Syntax-completeness (`is_complete`) is
  syntax-only and does not request these descriptions or invoke semantic callbacks.
  CAS cell text never reaches the Lean LSP channel.
- **FR-005 — Mathematical display.** Each committed result event gives one automatic
  MIME bundle with supplied mathematical LaTeX and a usable plain text form. The client
  preserves the result's qualifications, publishes no failed/cancelled output, and
  deduplicates by result/batch identity. Refresh executes nothing; diagnostics are opt-in.
- **FR-006 — Original connected workflows.** Run at least four connected real-engine
  workflows across three mathematical areas, preserving all 17 original connected
  assertions and every parent T055 lifecycle/cancellation/inspection/stale-owner control.
  Use the exact [historical notebook][original-notebook] and four pinned assertion
  sources listed below; the required counts are 8 + 2 + 3 + 4.
  Use the actual installed worker, actual CAS plugin and completed leaves. The parent
  acceptance is authoritative; toy examples, one-cell replicas and cardinality-only
  observations do not replace it. Source: CAS T055 and SC-004.
- **FR-007 — Frozen generic extension and replacement.** Freeze the applicable actual
  implementation tuple and run all original independent extension/replacement trials
  with zero accommodating edits. In both directions of CAS FR-009, a new structural
  category reaches an unchanged old consumer, and a newly checked derived definition
  runs on old eligible values with unchanged primitive registrations. A failure is
  repaired at its actual owner and the complete frozen trial is rerun; no trial is weakened.
- **FR-008 — Compiler-compatible generic producer.** Before the CAS adapter is compiled,
  port, build and publish the complete generic `Worker.Cell`/`Worker.Output` library and
  worker executable on the compiler/build tuple accepted by CAS T172. Preserve the
  published plugin, drain, lifecycle, query and protocol contracts. A fresh consumer
  imports that library, and the actual generic native plugin passes its startup and
  lifecycle controls on the same compiler. Wrong compiler/protocol/plugin tuples send
  zero source. Preserve the in-repository NbDsl reference consumer on that tuple,
  including necessary source/compiler/Mathlib alignment, release projections and
  the full existing native build/check/conformance gates. Consume complete feature001
  T001/T003/T002/T005/T015/T006/T007/T008/T009/T010/T011/T013. Retain the exact 4.32
  archive regression and historical 4.36 T004/T012/T014 route through their own script,
  worker/client and consumer tuples. Before the first actual setup, build or check,
  consume published [AI000 T001][timing-policy] and [QC000 T009][timing-release]:
  the shared recorder, reader and durable publication route, including every actual
  setup/test/computation/nested event. Reuse that route; add no second timing writer.
  [Native Lean T009 and T010][older-native] qualify 4.32 before feature 001 T003 and 4.36 before T004, T012 and T014 respectively. Native T008 retains the complete historical assessment.
  The current candidate runs complete generic/native/NbDsl gates before its CAS adapter
  exists; T001–T007 later qualifies that published adapter. No pass discharges another
  route. Supply the exact worker/library revision and build tuple to the separate CAS
  adapter implementer. This producer needs no CAS adapter, future CAS startup `Profile`
  or downstream mathematical workload; T001 qualifies those actual CAS artifacts after
  T372 publishes the adapter from T173 and T371. An old source signature or an `.olean` built with another compiler
  does not satisfy this requirement.
### Key entities

- **Live result occurrence:** the actual owned mathematical value produced by a committed cell.
- **Committed parent:** the explicit live-session snapshot on which the next cell or inert query acts.
- **Public observation:** committed context, operation, evidence and realization information, read without computation.
- **Qualified tuple:** the distinct source, compiler, library, worker/client, plugin and consumer revisions actually checked together.

## Success Criteria

- **SC-001:** The installed current session completes the four original connected workflows and all 17 assertions, with actual later-cell reuse and every parent T055 control.
- **SC-002:** Every required failure/lifecycle/query/display case has the FR-001–FR-005 result, including zero implicit execution and exactly one display per committed result event.
- **SC-003:** Every original frozen extension/replacement trial passes with zero accommodating edits and all public defining-map/continuation checks.
- **SC-004:** Each required archive, historical, generic-current and installed-current qualification runs on its actual compatible tuple. Before its first actual setup/build/check it consumes the published AI000 T001/QC000 T009 recorder, reader and durable publication route; 4.32 and 4.36 callers first consume their native T009 and T010 qualifications respectively. Each handoff consumes its complete published prerequisites, with no second recorder.


### Fixed connected-workflow sources

The original notebook and statements are pinned to archived `lean-cas-dsl` revision
`db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43`. They fix the original mathematical
questions, intermediate reuse and expected answers; their historical runtime, private
names and launch scripts do not prescribe the new implementation. Preserve all 17
assertion identities and expectations through the actual current public session.

| Workflow | Exact source | Assertions |
| --- | --- | --- |
| Selected integer, rational and modular arithmetic | [01-selected-arithmetic.cas][original-arithmetic] | 8 |
| Selected finite pullback and later product | [02-finite-pullback.cas][original-pullback] | 2 |
| Three successive applications of the selected rational matrix | [03-matrix-iteration.cas][original-matrix] | 3 |
| Nonidentity finite-field presentation transport, target multiplication and reverse comparison | [04-presentation-transport.cas][original-transport] | 4 |

The [six-cell notebook][original-notebook] has one code cell invoking these four
sources. It supplies historical source organization; current qualification must
perform actual connected multi-cell execution through the live public session.
Its stale relative documentation link is not an acceptance source. These 17 assertions remain
required alongside the parent task's full defining-map, lifecycle, inspection and
independent-extension controls; they do not replace those additional obligations.

### Complete public qualification

The installed-kernel suite exercises the real user path, with externally observable
cell results, selected endpoints, dispatch controls and ownership failures. Existing
feature 001 tests are extended or reused; no mocked protocol success or second notebook
semantics constitutes qualification. Its test tiers, timing bounds and existing records
remain in force. The independent assessor runs the original CAS trials on the frozen tuple.

All eight owner-local tasks must pass. Parent T055 closes only when these notebook
changes, the CAS session, complete real leaf workflows and all original independent
trials jointly pass. Writing this specification or passing a generic NbDsl example
establishes neither the CAS integration nor functorial transport.

## Assumptions

The scope is the existing Linux shared math container (constitution E5). The actual
current session API is supplied by its separately qualified CAS owner; no archived
symbol, compiler pin or completed prerequisite is assumed.

[core]: https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/tasks.md
[parent]: https://github.com/dzackgarza/cas-dsl/blob/main/specs/003-version-3/tasks.md
[worker]: ../001-worker-protocol-2/spec.md
[original-notebook]: https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/notebooks/kernel-v1.ipynb
[original-arithmetic]: https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/examples/kernel-v1/01-selected-arithmetic.cas
[original-pullback]: https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/examples/kernel-v1/02-finite-pullback.cas
[original-matrix]: https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/examples/kernel-v1/03-matrix-iteration.cas
[original-transport]: https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/examples/kernel-v1/04-presentation-transport.cas

[leaf-launch]: https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/10

[timing-policy]: https://github.com/dzackgarza/ai/blob/main/specs/000-feedback-loop/tasks.md
[timing-release]: https://github.com/dzackgarza/ai-review-ci/blob/main/specs/000-feedback-loop/tasks.md
[older-native]: https://github.com/dzackgarza/lean4/blob/68814bad22bbed9eaec1c31e5ca05108cb398334/specs/001-native-build-observations/tasks.md
