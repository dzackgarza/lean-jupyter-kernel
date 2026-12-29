<!-- GENERATED FROM plan.json — DO NOT EDIT -->

# Tasks: Worker protocol 2 and the notebook client

- **Feature:** `001-worker-protocol-2`
- **Workflow:** `owner-sdd`

## Milestone v1.0: Tasks: Worker protocol 2 and the notebook client
- **Deliverable:** Tasks: Worker protocol 2 and the notebook client
- **Inspect:** `see plan.md`
- **Acceptance:** `just test`
- **Budget:** 17h

### U01 (T001) — 1h [standard]
- [ ] T001 Create `CONTRIBUTING.md` with policies under stable IDs in categories `TEST`,
  - Acceptance: see spec.md and plan.md

### U02 (T003) — 1h [standard]
- [ ] T003 Land the eight local protocol-2 commits on `main` (plan, "The eight local
  - Acceptance: see spec.md and plan.md

### U03 (T002) — 1h [standard]
- [ ] T002 Add the tier-1 gate and the test records (FR-014, FR-016). In `justfile`, add
  - Acceptance: see spec.md and plan.md

### U04 (T004) — 1h [standard]
- [ ] T004 Align the toolchain (FR-015; research R8). Set `leanprover/lean4:v4.36.0-rc2` in
  - Acceptance: see spec.md and plan.md

### U05 (T005) — 1h [standard]
- [ ] T005 [US1] Make every execution name its parent and reply `unavailable` for a missing
  - Acceptance: see spec.md and plan.md

### U06 (T015) — 1h [standard]
- [ ] T015 [US1] Elaborate ordinary Lean commands in cells (FR-017; research R11). In
  - Acceptance: see spec.md and plan.md

### U07 (T006) — 1h [standard]
- [ ] T006 [US2] Complete the query guards and the error paths. In `kernel.py` and
  - Acceptance: see spec.md and plan.md

### U08 (T007) — 1h [standard]
- [ ] T007 [US3] Test the commit/cancel gate through Jupyter interrupts. In
  - Acceptance: see spec.md and plan.md

### U09 (T008) — 1h [standard]
- [ ] T008 [US3] [US4] Carry the drain report and force invalidation. Replace
  - Acceptance: see spec.md and plan.md

### U10 (T009) — 1h [standard]
- [ ] T009 [US5] Remove implicit restart and replay. Delete `restart_and_replay` from
  - Acceptance: see spec.md and plan.md

### U11 (T010) — 1h [standard]
- [ ] T010 [US6] Test one emission per result end to end. In `nbdsl_kernel/tests/test_e2e.py`,
  - Acceptance: see spec.md and plan.md

### U12 (T011) — 1h [standard]
- [ ] T011 Write the application logs (FR-014; research R5). Add `--log-file` to the worker
  - Acceptance: see spec.md and plan.md

### U13 (T012) — 1h [standard]
- [ ] T012 [US1] [US4] Qualify against a real `KernelSession` (FR-023). Pin
  - Acceptance: see spec.md and plan.md

### U14 (T013) — 1h [standard]
- [ ] T013 Bring the documents into agreement with protocol 2 (FR-021): `docs/protocol.md` (the
  - Acceptance: see spec.md and plan.md

### U15 (T014) — 1h [standard]
- [ ] T014 Release 2.0.0 (FR-022). Set `release.version = "2.0.0"` in `release.toml`, run
  - Acceptance: see spec.md and plan.md

### U16 (T016) — 1h [standard]
- [ ] T016 [US7] Spike the two adapters of the language-server channel (plan, "The Lean language
  - Acceptance: see spec.md and plan.md

### U17 (T017) — 1h [standard]
- [ ] T017 [US7] Make the kept adapter the language-server channel (FR-018, FR-019): turned on per
  - Acceptance: see spec.md and plan.md
