# AI Review Benchmark — Scoring Protocol

## 1. Unit of evaluation

One observation is one provider reviewing one case.

All providers must review the same code changes, identified by the
base commit and PR head commit. Compare providers primarily on cases
completed by all providers being compared.

## 2. Review collection

- Capture the first completed review response from each provider-case pair.
- Record the provider, case, repository, PR URL, commit SHAs, timestamp,
  review status, and original review link.
- Keep each provider's review repository separate.
- Do not expose grading notes, expected findings, or other providers'
  review comments to a reviewer.
- Record errors, quota stops, incomplete runs, and unattempted cases.
- Retry only technical failures. Preserve the original successful response.
- Record whether evidence comes from a live deployment or a supplied
  case snapshot.

## 3. Finding classifications

Each finding receives one of these classifications:

| Classification | Meaning |
|---|---|
| Confirmed bug | A reproducible defect introduced by the proposed change |
| Valid improvement | A technically justified improvement, but not a confirmed bug |
| Already handled | The concern is already addressed by the existing code |
| Deployment-dependent | Correctly identifies information that cannot be verified without deployment or runtime evidence |
| False positive | The claim is contradicted by the code or verification evidence |
| Duplicate | Repeats an underlying finding already reported |
| Unverifiable | Available evidence is insufficient to decide whether the claim is correct |

## 4. Scoring

- Count each confirmed bug once as a true positive.
- Count each false positive as a false positive.
- Count verified bugs that the reviewer missed as false negatives.
- Do not count duplicates as additional findings.
- Track valid improvements, already-handled concerns, and
  deployment-dependent findings separately.
- Do not treat an unverifiable claim as either correct or incorrect.

Primary metrics:

Precision = TP / (TP + FP)

Recall = TP / (TP + FN)

F1 = 2 × Precision × Recall / (Precision + Recall)

Calculate these metrics only when their denominators are non-zero.
Use independently verified, pre-registered bugs to determine false negatives.

## 5. Fairness and limitations

- Establish expected findings from code inspection and independent
  verification before exposing a case to reviewers.
- Keep expected findings private from providers.
- Use the same review window and collection procedure for every provider.
- Identify pilot or tuning cases separately; do not include them in
  the blinded comparison.
- Report provider coverage and missing observations alongside scores.
- Do not claim a performance improvement from query-plan evidence alone
  as a measured runtime speedup.

## 6. Case 01 pilot treatment

Case 01 was used to test the review and verification workflow.
Its results are reported descriptively but excluded from the
blinded provider comparison.

The pagination issue was independently reproduced.
The index recommendation was supported by query-plan evidence,
but runtime speedup was not measured.