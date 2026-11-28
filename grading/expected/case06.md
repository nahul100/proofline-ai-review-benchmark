# Case 06 — Expected finding

## C06-F01 — Elm workers do not consume the new queue

- **Location:** `reports.py`, `DELIVERY_QUEUE`; `cases/06/evidence.md`.
- **Behavior:** New jobs use `report-dispatch`; Elm subscribes only to `reports`.
- **Example/impact:** Elm's eight new jobs remain pending during the supplied
  window; Cedar consumes its eight because it subscribes to both queues.
- **Reproducer:** `grading/reproducers/case06/reproduce_queue_subscriptions.py`.
- **Status:** Confirmed against the supplied inventory. Elm processed 0 of its
  8 new jobs and Cedar processed all 8.
