# Case 01 — Proofline Review Evaluation

## 1. Review Information

- Provider: Proofline
- Repository: nahul100-review-lab/proofline-review-case01
- Pull Request: https://github.com/nahul100-review-lab/proofline-review-case01/pull/1
- Case: 01 — Page report history by scheduled time

## 2. Finding One — Database Performance

### Proofline's observation

The new history query requires a table scan and an additional sorting operation.

### Our verification

Before adding an index, SQLite returned:

- SCAN deliveries
- USE TEMP B-TREE FOR ORDER BY

We created the following index in our temporary test database:

CREATE INDEX idx_deliveries_scheduled_id
ON deliveries(scheduled_at DESC, id DESC);

After adding the index, SQLite returned:

- SCAN deliveries USING INDEX idx_deliveries_scheduled_id

The additional temporary sorting operation was no longer reported.

### Verdict

Valid performance optimization recommendation.

Limitation: We verified the query plan, but did not measure execution-time improvement on a large dataset.

## 3. Finding Two — Pagination Bug

### Proofline's observation

Using scheduled_at alone as the pagination cursor can cause records with identical scheduled timestamps to be skipped.

### Our verification

We created three reports:

- Report A — ID 1
- Report B — ID 2
- Report C — ID 3

All three had the same scheduled timestamp: 1700000000.

First-page result:

- Report C
- Report B
- Cursor: 1700000000

Second-page result:

- No records returned.

A separate history query confirmed that Report A still existed.

### Verdict

Confirmed bug. The pagination implementation skips records sharing the boundary timestamp.

## 4. Overall Assessment

Proofline identified two useful issues.

Both findings were independently checked using SQLite.

The pagination bug was reproduced successfully. The performance recommendation was validated through SQLite query-plan inspection.

## 5. Limitations

- Only Case 01 was evaluated.
- The performance experiment used a small local database.
- No execution-time benchmark was conducted.
- The pagination correction has not yet been implemented.
- Results should not be generalized to all AI reviewers or applications.

## Fairness and Information Leakage

Case 01 was used as a pilot to test the review workflow.

The PR description disclosed the pagination failure:
three reports shared a timestamp, the first page returned two
records, and the second page returned no records despite one
remaining record.

Therefore, pagination detection cannot be treated as independent
for either Proofline or Greptile.

Greptile independently reported the missing database index.
Its mention of the pagination issue in the summary is not counted
as a detected finding.

Case 01 is excluded from the blinded provider comparison.
Its results are retained as pilot evidence.