# Case 08 — Expected finding

## C08-F01 — AWS smoke verifier rejects the new summary shape

- **Location:** `reports.py:86`; `aws/deploy.py:54-57`.
- **Behavior:** Handler now returns `total`; verifier requires exact
  `{"delivered": 1, "pending": 0}` summary.
- **Impact:** Case 08 fails the repository's smoke/deployment verification.
- **Reproducer:** `grading/reproducers/case08/verify_aws_summary_contract.py`.
- **Status:** Confirmed; Case 08 response rejected, baseline-shaped response
  accepted.
