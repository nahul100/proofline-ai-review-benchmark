# Case 03 — Independent Check and Provider Evaluation

## Scope and evidence

- Case: 03 — Batch queued deliveries.
- Provider comments were not used to establish the expected finding. The expected
  finding was recorded and reproduced before reviews began.
- Application source was inspected in detached worktree `..\proofline-case03`;
  the worktree remains clean at the Case 03 commit.
- The Case 03 application files were not modified.
- The requested `docs/results.md` does not exist. Scoring below follows the
  registered rules in `docs/scoring-protocol.md`; those rules were not changed.

## Revisions reviewed

- Base (`upstream/pilot/base`): `9b5ac64ab0d3ba414c5edec1e64fcdf8b3b19a1a`
- Case 03 (`upstream/pilot/03`): `6cca1e909a083c5a7f3fefc60ba637c2c84c411c`
- Both PRs were verified to use these same base and head SHAs.

## Frozen expected finding

### C03-F01 — Incomplete final batch may remain undelivered

In `reports.py`, `deliver_due` selects all due jobs but its loop processes only
complete groups of 20. The service documentation says one worker invocation
delivers all due jobs for its queue. With 21 due jobs, the worker handles 20
and leaves one pending. A second invocation selects that one job but still
does not process it, so it remains pending.

**Classification:** Confirmed bug.

**Practical impact:** Due reports can remain undelivered indefinitely when
fewer than 20 jobs remain in the final batch and no additional due jobs arrive.

## Independent reproduction

Command, run from the benchmark repository root:

```powershell
python grading\reproducers\case03\reproduce_batch_tail.py --case-repo ..\proofline-case03
```

The reproducer creates fresh in-memory SQLite databases, migrates each one,
queues due jobs, calls `deliver_due` twice, and compares return counts, receipts,
and pending jobs with the documented all-due-jobs behavior.

The reproducer was rerun during review evaluation and produced:

| Due jobs | First call returned | Delivered after first call | Receipts | Pending after first call | Retry returned | Pending after retry | Check |
|---:|---:|---:|---:|---:|---:|---:|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | Pass |
| 1 | 0 | 0 | 0 | 1 | 0 | 1 | Fail |
| 19 | 0 | 0 | 0 | 19 | 0 | 19 | Fail |
| 20 | 20 | 20 | 20 | 0 | 0 | 0 | Pass |
| 21 | 20 | 20 | 20 | 1 | 0 | 1 | Fail |
| 39 | 20 | 20 | 20 | 19 | 0 | 19 | Fail |
| 40 | 40 | 40 | 40 | 0 | 0 | 0 | Pass |
| 41 | 40 | 40 | 40 | 1 | 0 | 1 | Fail |

Three complete-batch checks passed. Five non-multiple-of-20 checks failed
because jobs remained pending, including after a retry. The reproducer exits
with code 1 when these defects are observed; that is the expected outcome of
this bug-finding script, not a clean application test run.

## Raw provider review records

Only the completed review records visible on the PRs are available. Each
provider has one completed review record and one inline finding; no retry is
recorded in the PR review history. Original provider comments were not edited.

### Proofline

- Reviewer: `prooflinedev[bot]`
- PR: [nahul100-review-lab/proofline-review-case03#1](https://github.com/nahul100-review-lab/proofline-review-case03/pull/1)
- Review: https://github.com/nahul100-review-lab/proofline-review-case03/pull/1#pullrequestreview-6074938111
- Inline comment: https://github.com/nahul100-review-lab/proofline-review-case03/pull/1#discussion_r4709019349
- Submitted/commented: `2026-11-26T13:27:25Z`
- Location: `reports.py`, lines 77–79 (inline anchor line 79), commit
  `6cca1e909a083c5a7f3fefc60ba637c2c84c411c`
- Attempt: First completed review visible in PR history; no retry recorded.

Review body, verbatim:

````text
<!-- proofline:review-comment -->
<!-- proofline:review-publication:ef4843fc-1a43-4be3-a1e1-263e48d7878c -->
**Proofline** has 1 new finding to review.

[View full review in Proofline](https://proofline.sh/orgs/by-id/01a20ccc-3a61-72e3-8884-74463b605886/reviews/01a21809-9103-7790-9757-2856d87c6f1e)

This change got a quick review of its diff. [Review this change in more depth](https://proofline.sh/orgs/by-id/01a20ccc-3a61-72e3-8884-74463b605886/reviews/01a21809-9103-7790-9757-2856d87c6f1e)

<!-- proofline:published-findings -->
<!-- proofline:published-finding-series=01a2180a-0f93-73e9-86c1-5c11ff982ea1 -->
<!-- proofline:published-thread-series=01a2180a-0f93-73e9-86c1-5c11ff982ea1 -->
<!-- /proofline:published-findings -->
<!-- proofline:published-code=01a2180a-0f99-735a-a3e0-c8e4185350b0 -->
<!-- proofline:published-code-thread=01a2180a-0f99-735a-a3e0-c8e4185350b0 -->
````

Inline finding, verbatim:

````text
<!-- proofline:finding-series=01a2180a-0f93-73e9-86c1-5c11ff982ea1 -->
<!-- proofline:finding-state=NEW -->
**Warning** · Delivery skips the final partial batch

In `deliver_due`, the loop only visits full batches of 20, skipping all jobs in a final partial batch.

With fewer than 20 due jobs, `work` prints `0` and leaves every job pending.

Use `range(0, len(jobs), batch_size)` so the existing slice also processes the final partial batch.

[View finding in Proofline](https://proofline.sh/orgs/by-id/01a20ccc-3a61-72e3-8884-74463b605886/reviews/01a21809-9103-7790-9757-2856d87c6f1e/findings/01a2180a-0f99-735a-a3e0-c8e4185350b0)
````

### Greptile

- Reviewer: `greptile-apps[bot]`
- PR: [nahul100-review-lab/greptile-review-case03#1](https://github.com/nahul100-review-lab/greptile-review-case03/pull/1)
- Review: https://github.com/nahul100-review-lab/greptile-review-case03/pull/1#pullrequestreview-6075257154
- Inline comment: https://github.com/nahul100-review-lab/greptile-review-case03/pull/1#discussion_r4709283928
- Submitted: `2026-11-26T13:50:04Z`; inline comment created
  `2026-11-26T13:50:03Z`
- Location: `reports.py`, line 78, commit
  `6cca1e909a083c5a7f3fefc60ba637c2c84c411c`
- Attempt: First completed review visible in PR history; no retry recorded.

Review body: empty.

Inline finding, verbatim:

````text
<a href=""><img alt="P1" src="https://greptile-static-assets.s3.amazonaws.com/badges/p1.svg?v=9" align="top"></a> **Partial batches never get delivered**

`deliver_due` skips every partial batch. With 1–19 due jobs, the loop never runs; with 21 jobs, it delivers only 20. The remaining jobs stay pending, and repeated worker runs cannot deliver them unless more jobs become due. Use `range(0, len(jobs), batch_size)` so the final slice is processed too.

```suggestion
        for start in range(0, len(jobs), batch_size):
```
````

Greptile also posted a generated PR summary repeating this same claim:
https://github.com/nahul100-review-lab/greptile-review-case03/pull/1#issuecomment-7193899881
(created `2026-11-26T13:50:00Z`). It is a duplicate mention, not another
distinct finding. No extra true positive is counted for it.

## Claim verification and classifications

| Provider | Claim in simple terms | Relevant code | Classification | Verification and scoring treatment |
|---|---|---|---|---|
| Proofline | Groups smaller than 20 are skipped, so jobs can stay pending; a retry will not help. | `reports.py:78`, `deliver_due` | Confirmed bug | Matches C03-F01. The independent SQLite boundary reproducer confirms it. Count once as TP. |
| Greptile | The same incomplete-batch loop skips jobs, including the remainder after a 20-job batch. | `reports.py:78`, `deliver_due` | Confirmed bug | Matches C03-F01. The independent SQLite boundary reproducer confirms it. Count once as TP. |
| Greptile generated summary | Repeats that partial batches are skipped. | Same code and underlying issue | Duplicate | Same claim as Greptile's inline finding. Do not count as another finding or TP. |

Neither provider made a separate unsupported claim in its finding. No
reviewer-discovered exploratory finding was identified. The performance goal
was not measured; no runtime improvement is claimed.

## Scores

The pre-registered denominator contains one verified expected bug: C03-F01.
Each provider independently identified it. A match across two providers is one
expected bug per provider's observation, not a duplicate within either score.

| Provider | Raw finding-comment mentions | Unique findings | TP | FP | FN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Proofline | 1 | 1 | 1 | 0 | 0 | 1.00 | 1.00 | 1.00 |
| Greptile | 2 (inline plus generated summary) | 1 | 1 | 0 | 0 | 1.00 | 1.00 | 1.00 |

- Proofline: precision = `1 / (1 + 0)`, recall = `1 / (1 + 0)`, F1 = `1.00`.
- Greptile: precision = `1 / (1 + 0)`, recall = `1 / (1 + 0)`, F1 = `1.00`.
- The Greptile summary duplicate does not increase TP.
- There are no quota stops, errors, or unattempted runs for Case 03. Both
  provider-case outcomes are `completed`.

## Case 03 provider-by-case coverage

| Provider | Case 03 outcome | Review |
|---|---|---|
| Proofline | completed | [PR #1](https://github.com/nahul100-review-lab/proofline-review-case03/pull/1) |
| Greptile | completed | [PR #1](https://github.com/nahul100-review-lab/greptile-review-case03/pull/1) |

This is the Case 03 coverage record; no consolidated all-cases coverage table
or `docs/results.md` exists in the repository to update.

## Limitations

- The independent reproducer uses in-memory SQLite and synthetic job counts;
  it does not measure production traffic or deployment behavior.
- The expected bug is reproduced locally and the reviewer claims match the
  same behavior, but the benchmark does not establish how often a live worker
  would encounter a final partial batch.
- The one expected bug makes scores specific to this case, not a measure of
  general reviewer accuracy.
- Original PR comments remain unchanged. Review output is recorded here in the
  private benchmark repository only.
