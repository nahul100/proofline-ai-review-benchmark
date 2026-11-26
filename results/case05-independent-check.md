# Case 05 — Independent Check and Reviews

- Base/case SHAs: `9b5ac64ab0d3ba414c5edec1e64fcdf8b3b19a1a` /
  `1f6f2a4d891c1481ae09c816fac4edcf361c45f1`.
- **Expected bug C05-F01 — confirmed:** Cedar rejects requests over 40 rows;
  Case 05 sends 50-row batches.
- **Test:** `python grading\reproducers\case05\reproduce_archive_limit.py --case-repo ..\proofline-case05`
  — Cedar rejected 50 rows and accepted only 20; baseline and Elm delivered
  all 70.

## Reviews

- **Proofline — error/incomplete:** `prooflinedev[bot]`, `2026-11-26T17:06:17Z`
  ([comment](https://github.com/nahul100-review-lab/proofline-review-case05/pull/1#issuecomment-7198506013)).
  Comment text (verbatim; HTML marker omitted):
  > Proofline accepted your request for a full review of [`1f6f2a4d891c`](https://github.com/nahul100-review-lab/proofline-review-case05/commit/1f6f2a4d891c1481ae09c816fac4edcf361c45f1) and queued it. The review's page in Proofline shows when it starts and what it finds.
  >
  > [View review in Proofline](https://proofline.sh/orgs/by-id/01a20ccc-3a61-72e3-8884-74463b605886/reviews/01a218d2-795f-7644-a3f2-6e8f48a83bc6)
  No formal review or inline comment exists; linked review is unavailable. No
  retry recorded; no score.
- **Greptile — completed, first response:** `greptile-apps[bot]`,
  `2026-11-26T17:12:40Z`
  ([comment](https://github.com/nahul100-review-lab/greptile-review-case05/pull/1#issuecomment-7198657124)).
  No formal review object or inline comment. Summary excerpt, verbatim:
  > Confidence Score: 5/5 · The PR appears safe to merge.
  >
  > **[Low impact]** The PR appears safe to merge.
  >
  > Increases `EXPORT_BATCH_SIZE` from 25 to 50 to reduce archive requests.
  > - Archive requests can now carry up to 50 delivery records.
  >
  > The signed retrigger link was omitted. Relevant code: `reports.py`,
  > `EXPORT_BATCH_SIZE`.

Greptile’s safe-to-merge assurance is contradicted by C05-F01 (**False
positive**) and it missed C05-F01 (**FN**). No duplicate or exploratory
finding.

## Scores and coverage

| Provider | TP | FP | FN | Precision | Recall | F1 | Outcome |
|---|---:|---:|---:|---:|---:|---:|---|
| Proofline | — | — | — | N/A | N/A | N/A | error: no completed result available |
| Greptile | 0 | 1 | 1 | 0.00 | 0.00 | N/A | completed |

Greptile F1 is N/A because `precision + recall` is zero. Scoring follows
`docs/scoring-protocol.md`; `docs/results.md` is absent.

**Limitation:** The Cedar deployment snapshot was not included in either PR.
The finding depends on that receiver configuration. The review inputs were
identical, but this limits the comparison. No review was retriggered.
