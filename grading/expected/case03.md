# Case 03 — Expected findings

Case 03 batches receipt inserts and delivery updates in groups of twenty.
The notes below are based on code and contract inspection only; no provider
review output was consulted.

## C03-F01 — Incomplete final batch may remain undelivered

- **Location:** `reports.py`, `deliver_due`, especially line 78.
- **Current behavior:** The worker selects all due jobs, then iterates only over
  complete groups of 20. It does not process a final group smaller than 20.
- **Why it may be incorrect:** The service documentation says one worker
  invocation delivers all due jobs for its queue. Any remainder is left with
  `delivered_at IS NULL` and receives no receipt.
- **Example:** With 21 due jobs, the first 20 may be delivered while job 21
  remains pending. On the next invocation, the worker sees only one job, which
  is still too small to enter the loop.
- **Severity and practical impact:** Potentially high: up to 19 due reports can
  remain undelivered indefinitely when no more due jobs arrive to complete a
  batch.
- **Reproduction:** Run `reproduce_batch_tail.py` against the detached Case 03
  worktree with job counts around the batch boundary.
- **Evidence required:** For counts 19 and 21, compare the function's returned
  count, receipt count, pending count, and progress on a second invocation.
  Also verify that complete groups (20 and 40) are processed.
- **Verification status:** Confirmed. The SQLite reproducer observed that
  counts 1, 19, and 21 (and other non-multiples of 20) leave jobs pending.
  A second worker invocation made no progress for the remaining jobs.
