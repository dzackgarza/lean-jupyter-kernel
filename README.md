# lean-jupyter-kernel

[Architecture map](ARCHITECTURE.md) — implemented subsystems, source references, diagrams and machine-readable model.

A Jupyter kernel that runs Lean 4 cells against a persistent worker process.
Cells are ordinary Lean — the kernel never interprets DSL syntax.
Completion, hover, diagnostics, and document-order semantics are asked of the
Lean worker, not computed in Python.

A cell runs only when it is explicitly executed, on an explicit committed
parent snapshot of the live worker. Edited predecessors are not run
again, and no prefix, cache or replay recovers state after worker loss.
A cell commits only if it elaborates with no error-severity diagnostic;
a failed or cancelled cell publishes nothing. The rules are articles J3
and J4 of the [constitution](.specify/memory/constitution.md).

**Document-order semantics uses explicit committed parents.**
The notebook tracks whether a cell still has a committed snapshot for its
visible predecessors. Editing or moving a predecessor marks dependent cells
stale. Executing a dependent cell with a missing parent fails with
`SnapshotUnavailable`; it never executes another cell implicitly.
Users explicitly execute the changed predecessors. Unchanged committed
prefixes can be reused without rerunning them.

The execution-order REPL model remains available for clients without the
document comm. Each submitted cell names its current parent. Both modes use
the same snapshot DAG and atomic cell publication. Worker loss is a resource
failure, not authorization to recreate the session by replay or an olean
cache. Queries are inert and do not start a worker.

Consumed by:

- [lean-cas-dsl](https://github.com/dzackgarza/lean-cas-dsl) — a
  categorically organized computer algebra system
- [lean-lattices](https://github.com/dzackgarza/lean-lattices) — checked
  categories, structural functors, and operation graphs

## Current CAS integration work

[Feature 002](specs/002-cas-public-session/spec.md) and its
[eight owner-local tasks](specs/002-cas-public-session/tasks.md) specify integration
with the current [cas-dsl](https://github.com/dzackgarza/cas-dsl) public session.
Implementation starts after cas-dsl's core transport gate. Notebook T008 first
publishes the generic worker/plugin library on that gate's compiler/build tuple;
the separate CAS T173 implementer consumes it to build the public-session adapter.
Notebook T001–T007 then qualify the actual CAS plugin/profile and completed leaves.
The [worker protocol feature](specs/001-worker-protocol-2/tasks.md) retains all 17
requirements: complete twelve-task generic closure, full historical 4.36 release and
independent P3 language-server work. The unchanged4.32 archive, historical 4.36 and
current generic/installed-CAS routes use their own matching script/worker/consumer
sources; no current HEAD is substituted into an incompatible archive. Historical `lean-cas-dsl` pins do not establish a current
CAS integration. Separate implementers carry out prerequisites in their owning
repositories; this kernel carries requests and results without supplying CAS semantics.

## Install

Requires [elan](https://github.com/leanprover/elan), `uv`, and `just`.

```bash
just cache && just build
uv venv .venv && uv pip install -p .venv/bin/python -e 'nbdsl_kernel[test]' -e jupyterlab_nbdsl
.venv/bin/python -m nbdsl_kernel.install --project "$PWD/dsls/nbdsl"
PATH="$PWD/.venv/bin:$PATH" .venv/bin/jupyter labextension develop --overwrite jupyterlab_nbdsl
```

## Usage

```bash
jupyter lab dsl-notebooks/nbdsl-example.ipynb   # kernel: "NbDsl (Lean 4)"
```

The notebook demonstrates the reference DSL: checked categorical membership
(`let S3 := GrpCat.of (Equiv.Perm (Fin 3)) ∈ Groups`), transport conventions
(`prefer`), functor-path search (`#via`), and document-order cell semantics.

## Docs

| Doc | Contents |
| --- | --- |
| [docs/architecture.md](docs/architecture.md) | processes, worker internals, kernel modes, recovery, plugins |
| [docs/protocol.md](docs/protocol.md) | wire protocol: framing, ops, reply shapes |
| [docs/dsl.md](docs/dsl.md) | NbDsl language reference |
| [docs/plugins.md](docs/plugins.md) | plugin contract, laws, kernelspec knobs |
| [docs/deployment.md](docs/deployment.md) | install into a live Jupyter service |
| [docs/development.md](docs/development.md) | layout, gates, test suites, CI, ceilings |

## Verify

```bash
scripts/check.sh
```

Runs build, no-sorry scan, mypy, protocol roundtrip, Jupyter E2E, and sandbox
proof.

## Limits

- Cells are trusted — no sandbox certification for hostile notebooks (opt-in
  bubblewrap available).
- Snapshot memory grows with committed cells (no GC).
- Plugins prepare immutable extension-backed observation descriptors during
  authorized execution; the worker reads only committed descriptors.

## License

MIT
