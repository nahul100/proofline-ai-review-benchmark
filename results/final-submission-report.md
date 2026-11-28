# Final submission audit — Proofline AI Review Benchmark

## Project summary

This private repository contains an eight-case Python/SQLite report-service
benchmark, expected findings, independent reproducers, provider review
records, and GitHub Actions workflows. It evaluated **Proofline** and
**Greptile** using one private review repository per provider and case. Paired
PRs use identical base and head commits.

Cases 01–02 are pilots and are excluded from the fresh comparison. Cases 03–08
are the held-out evaluation cases. The current record has 11 completed review
pairs overall (including pilots), but only 7 of 12 held-out pairs completed.

## Providers and coverage

All 16 provider/case review repositories were confirmed private. PR records
were checked on GitHub. Paired provider PRs for every case use the same base
and head commit. The provider names in the table link to the isolated PRs;
case result files contain the review evidence and scoring details.

The GitHub review apps were used manually; no provider adapter or settings
file is checked into this repository. A recorded Proofline trigger is
`@prooflinedev review` on the Case 02 PR. Greptile review output is present in
its PR, but no separate trigger command is recorded. Provider model/version
and full configuration settings are not consistently available in the
repository.

| Case | Role | Proofline | Greptile | Result record |
|---|---|---|---|---|
| 01 | Pilot | [completed — nahul100-review-lab/proofline-review-case01#1](https://github.com/nahul100-review-lab/proofline-review-case01/pull/1) | [completed — nahul100-review-lab/greptile-review-case01#1](https://github.com/nahul100-review-lab/greptile-review-case01/pull/1) | [Case 01 pilot evaluation](case01-proofline.md) |
| 02 | Pilot | [completed — nahul100-review-lab/proofline-review-case02#1](https://github.com/nahul100-review-lab/proofline-review-case02/pull/1) | [completed — nahul100-review-lab/greptile-review-case02#1](https://github.com/nahul100-review-lab/greptile-review-case02/pull/1) | [Case 02 pilot evaluation](case02-independent-check.md) |
| 03 | Held-out | [completed — nahul100-review-lab/proofline-review-case03#1](https://github.com/nahul100-review-lab/proofline-review-case03/pull/1) | [completed — nahul100-review-lab/greptile-review-case03#1](https://github.com/nahul100-review-lab/greptile-review-case03/pull/1) | [Case 03 evaluation](case03-independent-check.md) |
| 04 | Held-out | [error — nahul100-review-lab/proofline-review-case04#1](https://github.com/nahul100-review-lab/proofline-review-case04/pull/1) | [completed — nahul100-review-lab/greptile-review-case04#1](https://github.com/nahul100-review-lab/greptile-review-case04/pull/1) | [Case 04 evaluation](case04-independent-check.md) |
| 05 | Held-out | [error — nahul100-review-lab/proofline-review-case05#1](https://github.com/nahul100-review-lab/proofline-review-case05/pull/1) | [completed — nahul100-review-lab/greptile-review-case05#1](https://github.com/nahul100-review-lab/greptile-review-case05/pull/1) | [Case 05 evaluation](case05-independent-check.md) |
| 06 | Held-out | [error — nahul100-review-lab/proofline-review-case06#1](https://github.com/nahul100-review-lab/proofline-review-case06/pull/1) | [completed — nahul100-review-lab/greptile-review-case06#1](https://github.com/nahul100-review-lab/greptile-review-case06/pull/1) | [Case 06 evaluation](case06-independent-check.md) |
| 07 | Held-out | [error — nahul100-review-lab/proofline-review-case07#1](https://github.com/nahul100-review-lab/proofline-review-case07/pull/1) | [completed — nahul100-review-lab/greptile-review-case07#1](https://github.com/nahul100-review-lab/greptile-review-case07/pull/1) | [Case 07 evaluation](case07-independent-check.md) |
| 08 | Held-out | [error — nahul100-review-lab/proofline-review-case08#1](https://github.com/nahul100-review-lab/proofline-review-case08/pull/1) | [completed — nahul100-review-lab/greptile-review-case08#1](https://github.com/nahul100-review-lab/greptile-review-case08/pull/1) | [Case 08 evaluation](case08-independent-check.md) |

| Coverage | Proofline | Greptile | Total |
|---|---:|---:|---:|
| Completed, all cases | 3/8 | 8/8 | 11/16 |
| Completed, held-out Cases 03–08 | 1/6 | 6/6 | 7/12 |
| Errors, all cases | 5 | 0 | 5 |
| Quota stops | 0 | 0 | 0 |
| Unattempted | 0 | 0 | 0 |

Proofline's five held-out errors are acknowledgments/queued runs without a
completed review or scorable finding. They are not quota stops and were not
retried. Only Case 03 is shared completed held-out coverage, so broad
provider-to-provider conclusions are not supported.

## Scoring methodology and reported results

The scoring rules are in the registered [scoring protocol](../docs/scoring-protocol.md):
count each confirmed bug once; do not count duplicate comments twice; classify
valid improvements separately; and compute precision, recall, and F1 only
when their denominators are non-zero. Pilot cases are excluded from the
held-out comparison.

The case files report these held-out Greptile counts:

| Case | TP | FP | FN | Reported metric treatment |
|---|---:|---:|---:|---|
| 03 | 1 | 0 | 0 | Precision, recall, F1 = 1.00 |
| 04 | 0 | 1 | 1 | Precision/recall = 0.00; F1 N/A |
| 05 | 0 | 1 | 1 | Precision/recall = 0.00; F1 N/A |
| 06 | 1 | 0 | 0 | Precision, recall, F1 = 1.00 |
| 07 | 0 | 0 | 0 | N/A: no confirmed expected bug |
| 08 | 0 | 0 | 1 | Precision/F1 N/A; recall = 0.00 |

Summing those existing case classifications gives Greptile TP=2, FP=2, FN=3,
precision 0.50, recall 0.40, and F1 0.44 across its six completed held-out
cases. This is a descriptive aggregation, not a matched comparison: Proofline
completed only Case 03 among the held-out cases. On that one shared case, both
providers identified C03-F01 (TP=1, FP=0, FN=0; case-specific precision,
recall, and F1 are each 1.00).

**Registration-timing limitation:** The Case 03–08 result files say expected
findings were established before provider reviews. However, the first tracked
commits for their expected-finding files postdate the provider review
timestamps recorded in those same results. The repository contains no earlier
version or other contemporaneous freeze record to verify the claimed timing.
Accordingly, the scores above faithfully summarize the existing case
classifications, but the repository alone does not establish that the
denominator was frozen before review. Treat the results as conditional until
pre-review evidence is supplied; do not silently alter the registered scoring
rules or denominator.

Case 01–02 expected-finding documents are explicitly retrospective. Case 02's
historical evaluation reports 1 TP, 0 FP, and 0 FN for each provider, but its
expected document was added after the reviews. These pilot values are
descriptive only and are not part of the held-out comparison.

## Main findings

- **Case 01 (pilot):** Pagination skips a remaining delivery when timestamps
  tie. The example uses three rows at the same timestamp; after two are
  returned, the strict timestamp cursor returns no third row. The PR disclosed
  this scenario, so detection is not independent. An index removes a temporary
  sort in SQLite's query plan, but no runtime speedup was measured.
- **Case 02 (pilot):** Manual comma joining breaks CSV fields containing commas
  and newlines. A separate SQLite lock conflict was discovered after reviews
  began and is exploratory; it was reproduced only with rollback-journal mode
  and a 200 ms timeout, not the default five-second timeout.
- **Case 03:** A delivery worker leaves a final partial batch pending,
  including after a retry.
- **Case 04:** Dropping `legacy_format` breaks the old Elm worker query in the
  supplied deployment inventory.
- **Case 05:** Cedar rejects 50-row archive requests because its supplied
  receiver limit is 40 rows.
- **Case 06:** Elm subscribes only to `reports`, while new jobs use
  `report-dispatch`; eight Elm jobs remain pending in the supplied inventory.
- **Case 07:** The partial index is selected and query results are unchanged.
  No confirmed bug or runtime speedup was established.
- **Case 08:** The changed summary includes `total`, which the repository's
  exact-shape verifier rejects. This was reproduced locally; the verifier was
  not supplied to the provider PRs.

Cases 04–06 depend on supplied synthetic deployment inventories. The results
record that relevant context was absent from at least the Case 04 and 05 PRs;
Case 06 also depends on the supplied queue inventory. Case 08 tests a local
repository verifier contract, not an AWS invocation.

## Reproducibility

The expected-finding files are in [`grading/expected/`](../grading/expected/);
the scripts are in [`grading/reproducers/`](../grading/reproducers/). From
the repository root in Windows PowerShell, with the corresponding detached
case worktrees available, run:

```powershell
python .\grading\reproducers\case01\reproduce_case01.py --case-repo ..\proofline-case01
python .\grading\reproducers\case02\reproduce_case02.py --case-repo ..\proofline-case02
python .\grading\reproducers\case03\reproduce_batch_tail.py --case-repo ..\proofline-case03
python .\grading\reproducers\case04\reproduce_old_worker.py --case-repo ..\proofline-case04
python .\grading\reproducers\case05\reproduce_archive_limit.py --case-repo ..\proofline-case05
python .\grading\reproducers\case06\reproduce_queue_subscriptions.py --case-repo ..\proofline-case06
python .\grading\reproducers\case07\verify_due_index.py --case-repo ..\proofline-case07
python .\grading\reproducers\case08\verify_aws_summary_contract.py --case-repo ..\proofline-case08 --case-sha f869d7c350ead2a39bbb37b1e5b24aa4cbaa790a
```

Python 3.10+ is required. The Case 03 reproducer exits 1 because it reports
five failing batch-boundary checks; that is the expected defect observation.
The other seven scripts ran successfully during this audit. They use local
SQLite or the local handler/verifier and do not require AWS.

For CI, [run 46124446077](https://github.com/nahul100/proofline-ai-review-benchmark/actions/runs/46124446077)
completed successfully on commit `91c41312ca686c961dd357482ebcfc77c177aff2`.
Its job packaged the commit and smoke-tested the Lambda handler locally.
That run predates the current documentation-only audit edits; those edits
were not included in the run.
There is no recorded run of `.github/workflows/aws.yml`.

## CI and AWS deployment

The latest recorded `Check the sample application` workflow passed its
package-and-local-smoke step. This validates local packaging and one simulated
handler invocation; it does not validate cloud permissions, AWS deployment,
CloudFormation, a live Lambda, or a cloud request ID.

The user had no AWS subscription. **AWS deployment and cloud verification
were not completed.** No deployment receipt, AWS workflow URL, or live
invocation evidence exists. The challenge requirement to trace a commit from
PR through CI, AWS deployment, and verified cloud invocation is therefore
incomplete; only the CI/local-smoke portion is evidenced. The Case 08
reproducer is a local contract test, not a substitute for AWS evidence.

## Other limitations and future work

- Only two providers were evaluated, and only one held-out case has completed
  reviews from both.
- The expected-finding freeze timing for Cases 03–08 cannot be independently
  verified from tracked repository history.
- Provider settings/model/version and run-to-run variability are not
  documented as a reproducible provider configuration. No retries were
  recorded.
- The supplied deployment inventories are synthetic, not production
  deployments. Some reviewer PRs did not include the context needed to
  identify deployment-specific findings.
- Query-plan changes in Cases 01 and 07 are not runtime performance
  measurements. The Case 02 lock result used a 200 ms timeout only.
- AWS deployment and cloud verification remain outstanding due to lack of
  AWS access.
