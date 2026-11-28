# Case 02 expected findings — retrospective pilot documentation

This is a retrospective record based on the existing evaluation and test
evidence. Case 02 is a pilot and is excluded from the blinded provider
comparison. This document does not establish that the finding was written
down before reviews began or change the historical scoring denominator.

Case revision: `9d551b83dc3a9b0c30868859ea97feef934e7b9`

## C02-F01 — CSV fields containing commas or newlines are malformed

- **Classification:** Confirmed bug, based on the recorded `csv.reader` test.
- **Code path:** `reports.write_export()`.
- **Evidence:** The recorded test exported `Daily Sales`, `Sales, Monthly`, and
  `Line one` followed by a newline and `Line two`. Reading the output with
  Python's `csv.reader` produced three columns for the ordinary name, four
  columns for the comma-containing name, and two malformed records for the
  newline-containing name.
- **Cause:** The implementation joins values with commas and writes a newline
  directly instead of using CSV quoting rules.
- **Scoring treatment:** The existing evaluation treats this as the primary
  Case 02 finding. Case 02 remains a pilot and is excluded from the blinded
  comparison. This document is retrospective; it does not change or expand
  the recorded score.
- **Reproducer:** [reproduce_case02.py](../reproducers/case02/reproduce_case02.py)

## Exploratory finding — SQLite read lock during streaming export

The existing evaluation records a separate Greptile-discovered lock conflict:
in file-backed SQLite rollback-journal mode, a concurrent writer's commit
returned `database is locked` while the export cursor remained active. That
test used a 200 ms busy timeout. It did not establish behavior with SQLite's
default five-second timeout.

This finding was discovered after provider reviews began, so it remains
exploratory and excluded from the primary scoring denominator. The reproducer
also exercises this specific 200 ms configuration; it is not evidence about
the default timeout.

The source evaluation is
[case02-independent-check.md](../../results/case02-independent-check.md).
The registered scoring rules remain in
[scoring-protocol.md](../../docs/scoring-protocol.md).
