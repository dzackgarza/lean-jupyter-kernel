# Quickstart: checking worker protocol 2

Product build and test commands run in the shared math container from the repository root.
The local Git hooks use the installed shared candidate checker from that same repository root.

| Purpose | Command |
| --- | --- |
| Staged syntax | `just test-commit` |
| Outgoing committed syntax | `just test-push` |
| Tier 1 (focused development) | `just test-tier1` |
| One tier-1 module | `uv run --project nbdsl_kernel pytest nbdsl_kernel/tests/test_request_controls.py` |
| Tier 2 (CI and implementation milestone) | `just test` |
| Tier 3 (CAS consumer) | `scripts/qualify_consumer.sh <lean-cas-dsl revision>` |
| Language-server channel (tier 2, after T017) | `jupyterlab_nbdsl/ui-tests/language-server.spec.ts` through `just test` |

After a run, the log is in `records/test-runs/<run-id>/log.txt` and the timing records are in
`records/timing/<run-id>.jsonl`. A notebook session writes its application logs to the Jupyter
runtime directory as `nbdsl-<kernel id>.worker.jsonl` and `nbdsl-<kernel id>.client.jsonl`.

`just test-tier1` exists after task T002.
