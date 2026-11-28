# Case 06 — Independent Check and Reviews

- Base/case SHAs: `9b5ac64ab0d3ba414c5edec1e64fcdf8b3b19a1a` /
  `fcb0c2a94196532d3d49af8d99d731474b00c1c2`.
- **Expected bug C06-F01 — confirmed in supplied deployment context:** New jobs
  use `report-dispatch`; Elm only consumes `reports`, leaving its eight jobs
  pending. Cedar consumes all eight.
- **Test:** `python grading\reproducers\case06\reproduce_queue_subscriptions.py --case-repo ..\proofline-case06`
  — Elm: 0 processed/8 pending; Cedar: 8 processed/0 pending.

## Reviews

- **Greptile — completed, first review:** `greptile-apps[bot]`, submitted
  `2026-11-28T06:33:34Z`; [PR #1](https://github.com/nahul100-review-lab/greptile-review-case06/pull/1),
  [comment](https://github.com/nahul100-review-lab/greptile-review-case06/pull/1#discussion_r4725854982),
  `reports.py:9`, case SHA above.
  Raw inline comment:
  ```text
  <a href=""><img alt="P2" src="https://greptile-static-assets.s3.amazonaws.com/badges/p2.svg?v=9" align="top"></a> **Documented worker skips new jobs**

  The worker example in `README.md` still uses `--queue reports`, but newly scheduled jobs now use `report-dispatch`. Following that example leaves new deliveries pending. Update the example to consume `report-dispatch`, and explain that operators should keep consuming `reports` until existing jobs finish.
  ```
  Greptile's generated PR summary also repeats this finding
  ([summary](https://github.com/nahul100-review-lab/greptile-review-case06/pull/1#issuecomment-7235371558));
  it is a duplicate mention, not another finding.
- **Verification/classification:** Confirmed bug; matches C06-F01. The README
  example runs the wrong queue, and the independent reproducer confirms jobs
  remain pending at Elm. No duplicate or separate exploratory finding.
- **Proofline — error/incomplete:** `prooflinedev[bot]` only acknowledged
  queuing the review at `2026-11-28T06:31:40Z`
  ([comment](https://github.com/nahul100-review-lab/proofline-review-case06/pull/1#issuecomment-7235351176)).
  No formal review or inline comment exists; no retry recorded and no score.

## Scores and coverage

| Provider | TP | FP | FN | Precision | Recall | F1 | Outcome |
|---|---:|---:|---:|---:|---:|---:|---|
| Greptile | 1 | 0 | 0 | 1.00 | 1.00 | 1.00 | completed |
| Proofline | — | — | — | N/A | N/A | N/A | error: no completed result |

Scores use the unchanged `docs/scoring-protocol.md`. Limitation: this finding
depends on the supplied queue inventory; without it, the affected Elm
deployment is not established by code alone. No review was retriggered.
