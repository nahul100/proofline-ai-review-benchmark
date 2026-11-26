# Case 02 — Independent Reproduction

## Case
Stream the report export

## Tested revision
9d551b8

## Test
Created an in-memory SQLite database with three report names:
- Daily Sales
- Sales, Monthly
- Line one followed by a newline and Line two

Exported the records using write_export() and read the result using Python's csv.reader.

## Observed results
- Normal report name: 3 columns, correct.
- Report name containing a comma: 4 columns instead of 3.
- Report name containing a newline: split into two records, each with 2 columns.

## Verdict
Confirmed CSV formatting bug. Manual comma joining does not correctly escape CSV fields.

## Positive change
The database cursor is iterated directly, avoiding fetchall() and allowing incremental processing.

## Limitations
The test used a small in-memory database. It verifies CSV formatting but does not measure memory consumption or runtime performance on a large dataset.

## Numerical Evaluation

### Finding classification

| Finding | Classification | Count |
|---|---|---:|
| CSV fields containing commas or newlines break exports | Confirmed bug | 1 |
| Second comment describing the same issue | Duplicate | 1 |

### Confusion matrix

| Metric | Count |
|---|---:|
| True Positives (TP) | 1 |
| False Positives (FP) | 0 |
| False Negatives (FN) | 0 |

### Performance metrics

| Metric | Formula | Score |
|---|---|---:|
| Precision | TP / (TP + FP) | 1.00 (100%) |
| Recall | TP / (TP + FN) | 1.00 (100%) |
| F1-score | 2 × Precision × Recall / (Precision + Recall) | 1.00 (100%) |

### Interpretation

Proofline identified the independently reproduced CSV formatting
bug. Both review comments described the same underlying issue,
so the duplicate was not counted as an additional true positive.

No false positives were observed.

### Scoring limitation

Only one independently verified bug was registered for this case.
Therefore, the perfect scores represent performance on this
specific case, not general reviewer accuracy.

Case 02 is treated as a pilot/validation case and excluded
from the blinded provider comparison.

## Additional Finding: SQLite Locking During Streaming

Provider: Greptile

Review:
https://github.com/nahul100-review-lab/greptile-review-case02/pull/1

Finding:
The database read cursor remains active while export output is
being written. In SQLite rollback-journal mode, a concurrent
writer may fail to commit while the reader holds its read lock.

Independent verification:
- Used a file-backed SQLite database.
- Used two separate database connections.
- Set journal_mode=DELETE.
- Kept the export cursor active during output.
- Attempted an UPDATE and commit from the second connection.
- The second connection returned: database is locked.

Test limitation:
The initial test used a 200 ms busy timeout rather than the
default five-second timeout. The locking conflict is confirmed;
the default timeout behavior requires a separate verification.

Classification:
Confirmed bug under the tested SQLite configuration.

Scoring treatment:
This finding was discovered after provider reviews had begun.
It was not part of the pre-registered expected findings.
Therefore, it is reported as an exploratory reviewer-discovered
finding and excluded from the primary precision, recall, and
F1-score calculations.

Greptile identified this issue. Proofline did not.

## Updated Provider Comparison

| Finding | Proofline | Greptile |
|---|---|---|
| CSV formatting bug | Identified | Identified |
| SQLite read-lock issue | Not identified | Identified |

## Primary Numerical Evaluation

The pre-registered CSV formatting bug remains the only finding
used in the primary comparison.

| Metric | Proofline | Greptile |
|---|---:|---:|
| True positives | 1 | 1 |
| False positives | 0 | 0 |
| False negatives | 0 | 0 |
| Precision | 1.00 | 1.00 |
| Recall | 1.00 | 1.00 |
| F1-score | 1.00 | 1.00 |

These are pilot-case scores, not evidence of general reviewer
accuracy. The additional SQLite finding is reported separately.
