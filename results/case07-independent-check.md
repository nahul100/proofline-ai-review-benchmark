# Case 07 — Independent Check and Reviews

- Base/case SHAs: `9b5ac64ab0d3ba414c5edec1e64fcdf8b3b19a1a` /
  `68ef658388c5cc9ec890d030918fb6a0b36ea369`.
- **Expected bugs:** None confirmed before reviews.
- **Test:** `python grading\reproducers\case07\verify_due_index.py --case-repo ..\proofline-case07`
  — results unchanged; plan uses the new index. Exit 0.

## Reviews

- **Greptile — completed, first response:** `greptile-apps[bot]`,
  `2026-11-28T07:12:14Z`; [PR #1](https://github.com/nahul100-review-lab/greptile-review-case07/pull/1),
  [summary comment](https://github.com/nahul100-review-lab/greptile-review-case07/pull/1#issuecomment-7235783327).
  Relevant code: `migrations/002_pending_by_queue.sql` and worker query in
  `reports.py`.
  > Confidence Score: 5/5 · This PR appears safe to merge.
  >
  > **[Low impact]** This PR appears safe to merge.
  >
  > Adds a partial index to speed up the worker’s search for due deliveries.
  > - The worker's pending jobs are indexed by queue and scheduled time.
  **Classification:** Valid improvement. The index is selected and behavior
  is unchanged; runtime speedup is unmeasured. No bug claim.
- **Proofline — error/incomplete:** `prooflinedev[bot]`,
  `2026-11-28T07:14:19Z`; [PR #1](https://github.com/nahul100-review-lab/proofline-review-case07/pull/1),
  [comment](https://github.com/nahul100-review-lab/proofline-review-case07/pull/1#issuecomment-7235805458).
  Verbatim:
  > Proofline accepted your request for a full review of [`68ef658388c5`](https://github.com/nahul100-review-lab/proofline-review-case07/commit/68ef658388c5cc9ec890d030918fb6a0b36ea369) and queued it. The review's page in Proofline shows when it starts and what it finds.
  >
  > [View review in Proofline](https://proofline.sh/orgs/by-id/01a20ccc-3a61-72e3-8884-74463b605886/reviews/01a22101-3c8f-75d2-a4fb-31ef6bf7b225)
  GitHub has no completed review or inline comment; no retry recorded and no
  score.

## Scores and coverage

| Provider | Raw unique bug claims | TP | FP | FN | Precision | Recall | F1 | Outcome |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Greptile | 0 | 0 | 0 | 0 | N/A | N/A | N/A | completed |
| Proofline | — | — | — | — | N/A | N/A | N/A | error/incomplete |

No expected bugs means metric denominators are zero. Greptile's valid
improvement is reported separately, not counted as a TP. Scoring rules in
`docs/scoring-protocol.md` are unchanged. No review was retriggered.
