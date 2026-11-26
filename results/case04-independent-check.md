# Case 04 — Independent Check and Review

- Base/case SHAs: `9b5ac64ab0d3ba414c5edec1e64fcdf8b3b19a1a` /
  `420baea889887b127f1c87d99f728e40f7664996`.
- **Expected bug C04-F01 — confirmed:** Migration 002 drops
  `deliveries.legacy_format` while two Elm workers still query it.
- **Test:** `python grading\reproducers\case04\reproduce_old_worker.py --case-repo ..\proofline-case04`
  — old query passed before migration, failed after (`no such column:
  legacy_format`); current query passed. Exit 0.

## Reviews

- **Proofline — error:** Bot announced “Proofline ran a Deep Review” at
  `2026-11-26T14:37:49Z`
  ([comment](https://github.com/nahul100-review-lab/proofline-review-case04/pull/1#issuecomment-7195095208)).
  GitHub has no formal review or inline comment; linked review page says
  unavailable. No result to score; no retry recorded.
- **Greptile — completed, first review:** `greptile-apps[bot]`, summary at
  `2026-11-26T14:41:46Z`
  ([comment](https://github.com/nahul100-review-lab/greptile-review-case04/pull/1#issuecomment-7195189044)).
  No formal review or inline comment.

Greptile summary text (verbatim excerpts; signed retrigger link omitted):
> Confidence Score: 5/5 · This PR appears safe to merge.
>
> Removes the unused `deliveries.legacy_format` column.
> - Delivery rows no longer store a legacy format choice.

The “unused” claim is contradicted by the frozen deployment inventory. Classify
it as **False positive**; it also missed C04-F01 (**FN**). No duplicate or
exploratory findings.

## Scores and coverage

| Provider | TP | FP | FN | Precision | Recall | F1 | Outcome |
|---|---:|---:|---:|---:|---:|---:|---|
| Proofline | — | — | — | N/A | N/A | N/A | error: review payload unavailable |
| Greptile | 0 | 1 | 1 | 0.00 | 0.00 | N/A | completed |

Greptile F1 is N/A because `precision + recall` is zero. Precision/recall/F1
follow the unchanged protocol in `docs/scoring-protocol.md`; `docs/results.md`
is absent.

**Limitation:** Neither PR included `cases/04/evidence.md`. The expected bug
depends on deployment inventory, so the review comparison lacked that context.
No provider comments were changed; no review was retriggered.
