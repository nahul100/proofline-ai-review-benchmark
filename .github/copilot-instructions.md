# Proofline AI Review Benchmark instructions

## Project rules

1. Cases 01 and 02 are pilot cases and must remain excluded from the primary benchmark comparison.
2. Cases 03–08 are the held-out evaluation cases.
3. The scoring protocol in `docs/results.md` is registered. Do not change its categories, formulas, or rules after seeing reviewer outputs.
4. Keep benchmark code, expected findings, grading notes, and results in this private repository only.
5. Never copy grading notes, expected findings, previous provider comments, or benchmark code into a provider's review repository.
6. Use a separate private GitHub review repository for every provider and every case (for example, `proofline-review-case03` and `greptile-review-case03`).
7. Every provider reviewing the same case must receive the same base commit, head commit, code diff, and context.
8. Record the exact base SHA and head SHA for every review.
9. Capture the first completed review. Retry only when a technical failure prevents a review from completing, and mark retries clearly.
10. Record each provider-case outcome as `completed`, `quota stop`, `error`, or `unattempted`.
11. Independently verify every expected or reviewer-discovered bug. A reviewer's claim is not proof.
12. Do not invent test results, review comments, commit hashes, timestamps, or links.
13. Mark findings discovered only after provider reviews began as exploratory. Do not silently add them to the pre-registered scoring denominator.
14. Count duplicate comments about the same underlying issue only once.
15. Keep evidence for each finding: original review comment, PR link, relevant code, reproducer/test, verification result, and scoring reason.
16. Do not claim a performance improvement based only on a query plan; runtime claims require runtime measurements.
17. Before any GitHub repository creation, push, PR creation, or reviewer trigger, show the exact action and ask for approval.
18. Never run destructive Git commands such as `reset --hard`, `clean -fd`, force push, or delete a worktree without explicit approval.
19. Do not commit or push changes automatically. The user stages and commits with VS Code Source Control.
20. Use Windows PowerShell-compatible commands.

## Case workflow

For every case, work sequentially:

A. Inspect the case and its source code.
B. Establish expected findings before provider reviews.
C. Reproduce and test each expected finding.
D. Freeze the grading notes.
E. Prepare isolated provider repositories and PRs.
F. Collect the first provider reviews.
G. Independently verify all reviewer claims.
H. Update the case results and provider coverage table.
