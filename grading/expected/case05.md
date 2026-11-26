# Case 05 — Expected finding

## C05-F01 — Cedar rejects the oversized archive request

- **Location:** `reports.py`, `EXPORT_BATCH_SIZE`; `cases/05/evidence.md`.
- **Behavior:** Case 05 raises batch size from 25 to 50. Cedar rejects requests
  over 40 rows, and its scheduler submits 70 ready rows.
- **Example:** The first 50-row request is rejected in full; those rows are not
  accepted by the archive receiver.
- **Impact:** Archive export can be incomplete at Cedar.
- **Reproducer:** `grading/reproducers/case05/reproduce_archive_limit.py`.
- **Status:** Confirmed. The Cedar receiver rejected the 50-row request; the
  25-row baseline and Elm's 50-row requests were accepted.
