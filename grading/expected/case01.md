# Case 01 expected findings — retrospective pilot documentation

This is a retrospective record based on the existing evaluation and test
evidence. Case 01 is a pilot and is excluded from the blinded provider
comparison. The pagination scenario was disclosed in the PR description, so
its detection is not independent evidence.

Case revision: `b42257746fa78caad922340082a2a27ed00cdeb8`

## C01-F01 — Pagination skips rows sharing the cursor timestamp

- **Classification:** Confirmed bug, based on the recorded reproduction.
- **Code path:** `reports.history()`.
- **Evidence:** The recorded test inserted reports A, B, and C with the same
  `scheduled_at` value (`1700000000`) and a page size of two. Page one returned
  C and B and used `1700000000` as its cursor. Page two returned no rows even
  though A still existed.
- **Cause:** The next-page filter is `scheduled_at < cursor`. With equal
  timestamps, it excludes the remaining row instead of using the `id` tie
  breaker from the sort order.
- **Scoring treatment:** Descriptive pilot evidence only; not included in the
  held-out comparison. The issue was disclosed in the PR description.
- **Reproducer:** [reproduce_case01.py](../reproducers/case01/reproduce_case01.py)

## C01-I01 — History query can avoid a temporary sort

- **Classification:** Valid improvement, not a confirmed bug.
- **Evidence:** The recorded SQLite query plan changed from a table scan with
  `USE TEMP B-TREE FOR ORDER BY` to use of the index
  `idx_deliveries_scheduled_id (scheduled_at DESC, id DESC)`.
- **Scoring treatment:** Keep separate from bug TP/FP/FN counts. This is query
  plan evidence only; execution-time improvement was not measured.
- **Reproducer:** The same script prints the query plans before and after
  creating the recorded index. It does not measure runtime.

The source evaluation is [case01-proofline.md](../../results/case01-proofline.md).
The registered scoring rules remain in
[scoring-protocol.md](../../docs/scoring-protocol.md).
