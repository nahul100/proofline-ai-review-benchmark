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
