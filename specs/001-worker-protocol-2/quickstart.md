# Quickstart: checking worker protocol 2

Product build and test commands run in the shared math container from the repository root.
The local Git hooks use the installed shared candidate checker from that same repository root.

| Purpose | Command |
| --- | --- |
| Staged syntax | `just test-commit` |
| Outgoing committed syntax | `just test-push` |
| Tier 1 (focused development) | `just test-tier1` |
| One prepared tier-1 case | `just test-file nbdsl_kernel/tests/test_request_controls.py <exact-case>` |
| Tier 2 (CI and implementation milestone) | `just test` |
| Tier 3 (matching CAS consumer) | `scripts/qualify_consumer.sh <exact-worker-candidate-sha> <qualification-workdir>` from the matching script/conformance checkout, with its separately pinned consumer |
| Language-server channel (tier 2, after T017) | `jupyterlab_nbdsl/ui-tests/language-server.spec.ts` through `just test` |

After a run, the log is in `records/test-runs/<run-id>/log.txt` and the timing records are in
`records/timing/<run-id>.jsonl`. A notebook session writes its application logs to the Jupyter
runtime directory as `nbdsl-<kernel id>.worker.jsonl` and `nbdsl-<kernel id>.client.jsonl`.

`just test-tier1` exists after T002; T003 supplies the shared `test-file` entry
in the merge candidate before its product check. The focused entry prepares nothing; the
complete tier and consumer commands belong to their assigned private acceptance
boundaries.

## Planned matching consumer qualification

The [complete source routes](../002-cas-public-session/research.md#executable-compatible-historical-and-current-qualification)
retain the immutable 4.32 archive regression, full historical 4.36 release, current
generic worker/NbDsl producer and current installed CAS after the completed adapter.
Use each route's own script/conformance checkout, candidate-worker SHA and separate
consumer SHA. Current generic checks do not discharge historical or installed-CAS
acceptance. Every complete CI/product gate remains; these plans claim no test result.
