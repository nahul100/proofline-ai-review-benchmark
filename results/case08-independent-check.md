# Case 08 — Independent Check

- Base/case SHAs: `9b5ac64ab0d3ba414c5edec1e64fcdf8b3b19a1a` /
  `f869d7c350ead2a39bbb37b1e5b24aa4cbaa790a`.
- **Confirmed bug (C08-F01):** `reports.summary()` adds `total`; the AWS
  verifier compares against an exact two-field summary and rejects the response.
- **Test:** `python grading\reproducers\case08\verify_aws_summary_contract.py --case-repo ..\proofline-case08 --case-sha f869d7c350ead2a39bbb37b1e5b24aa4cbaa790a`
- **Result:** Case 08 response rejected; baseline two-field response accepted.
- **Provider review — Greptile, first completed response:** `greptile-apps[bot]`,
  `2026-11-28T07:36:26Z`; [PR #1](https://github.com/nahul100-review-lab/greptile-review-case08/pull/1),
  [summary comment](https://github.com/nahul100-review-lab/greptile-review-case08/pull/1#issuecomment-7236048069).
  Relevant code: `reports.py`, `summary()`.
  > Confidence Score: 5/5 · The PR appears safe to merge.
  >
  > **[Low impact]** The PR appears safe to merge.
  >
  > Adds `total` to the activity summary alongside `delivered` and `pending`.
  > - Delivery summaries now include the total number of deliveries.
  No inline finding. It missed C08-F01 (**FN**); no FP, duplicate, or
  exploratory finding.
- **Proofline — error/incomplete:** `prooflinedev[bot]`,
  `2026-11-28T07:28:38Z`; [PR #1](https://github.com/nahul100-review-lab/proofline-review-case08/pull/1),
  [comment](https://github.com/nahul100-review-lab/proofline-review-case08/pull/1#issuecomment-7235963857).
  Verbatim: “Proofline accepted your request for a full review of
  `f869d7c350ea` and queued it. The review's page in Proofline shows when it
  starts and what it finds.” No completed review or inline comment; no retry
  recorded and no score.
- **Scores:** Greptile TP=0, FP=0, FN=1; precision N/A, recall 0.00, F1 N/A
  (precision denominator is zero). Proofline not scored.
- **Repositories/PRs:** Private [Proofline](https://github.com/nahul100-review-lab/proofline-review-case08)
  ([PR #1](https://github.com/nahul100-review-lab/proofline-review-case08/pull/1),
  created `2026-11-28T07:25:35Z`) and [Greptile](https://github.com/nahul100-review-lab/greptile-review-case08)
  ([PR #1](https://github.com/nahul100-review-lab/greptile-review-case08/pull/1),
  created `2026-11-28T07:25:38Z`). Both have matching base/head SHAs and diff.
- **Review context:** PRs contain only app code; the private AWS verifier is
  not included. The FN is protocol-consistent but should be interpreted with
  this context limitation. Scoring rules were not changed; no review retriggered.
- **Limit:** This breaks the repository's AWS smoke/deployment verifier, not the
  app-only CLI summary.
