# Case 04 — Expected finding

## C04-F01 — Online migration breaks active legacy workers

- **Location:** `migrations/002_retire_format.sql`; `cases/04/evidence.md`.
- **Behavior:** The migration drops `deliveries.legacy_format` while two
  `workers-17` replicas at Elm continue querying that column.
- **Example:** An old worker polling after the migration receives SQLite's
  `no such column: legacy_format` error.
- **Impact:** Those replicas can fail to poll during the online rollout.
- **Reproducer:** `grading/reproducers/case04/reproduce_old_worker.py`.
- **Evidence:** Run the legacy poll before and after applying migration 002;
  verify the current worker query still works.
- **Status:** Confirmed. The old poll succeeds before migration 002, fails with
  `no such column: legacy_format` after it, and the current worker poll still
  succeeds.
