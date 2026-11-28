# Designing the comparison

A useful benchmark answers two questions: did every provider review the same change with the same context, and can another engineer reproduce the comparison?

**Define the unit of observation.** One attempt has a provider, a case, a base and head commit, a context condition, and a run identifier. Record the trigger, plan or model when visible, settings, timestamps, terminal outcome, and original review. Show which attempts came from retries. For example, a second delivery of the same GitHub webhook should leave you with one attempt. An intentional second review should be identifiable as a repeat.

**Keep answers out of the review.** A copy of the challenge includes the case catalog. Once you add expected findings or results, any reviewer installed there can read those too. The app-only branches documented in the case guide give you a clean starting point. Decide who can see your calibration notes, CI failures, earlier PR comments and other repositories. Turn off shared learning or indexing where available and document any uncertainty. To probe familiarity with the provided cases, try an original, held-out change after freezing the rules. [App-only branches](../cases/README.md)

**Control the deployment information.** For a code-only review, a reviewer can reasonably identify a failure that depends on how the app is deployed. For a review with a snapshot, ask whether the reviewer can identify the affected deployment and cite the evidence. Give every provider the same snapshot in that comparison. The live AWS starter exercises one report workload. The two-site records in cases 04–06 are synthetic inputs. Label the source of each fact in your report.

**Score claims you can check.** Decide how to treat correct findings, duplicates, unsupported warnings, missed defects, and valid findings you didn’t anticipate. A quiet review can be a good outcome on a correct change. A tool that never finished provides a different observation. Keep the raw comment and a reason for the score. Where practical, grade the claims with the provider names hidden and have a second reader check ambiguous calls.

**Make breadth visible.** Use one row per distinct reviewer and one column per case for each context condition. Show which providers actually ran, which need an installation or manual trigger, and which ran out of quota. Start additional providers on the same batch so partial runs still overlap. Report raw counts alongside rates and name the cases shared by each comparison. Eight related changes in one application give limited evidence about performance elsewhere, even when many providers review them.

## Reproducing the recorded experiment in this repository

This repository's providers were **Proofline** and **Greptile**. Each provider
reviewed the same case commit from its own private repository named
`proofline-review-caseNN` or `greptile-review-caseNN`. The 16 repositories
were confirmed private, and paired PRs use the same base and head SHAs. The
repository does not contain provider API clients or provider-specific config:
the GitHub review apps were installed on each private repository, Greptile
reviewed the PR, and Proofline was triggered from the PR. The recorded
Proofline trigger on Case 02 was the PR comment `@prooflinedev review`;
Greptile's bot response is in its PR record, with no separate trigger command
recorded. For a new case, first grant the provider app access to its isolated
private repository, then create the PR from the pinned app-only case commit.
Do not grant either provider access to this benchmark repository or copy
expected findings/results into a review repository. Review links, exact SHAs,
original comments, and outcomes are recorded in `results/`.

Use the following read-only commands to confirm the repository is private
and to capture the exact PR revisions and provider responses:

```powershell
gh repo view nahul100-review-lab/proofline-review-case03 --json url,isPrivate
gh pr view 1 --repo nahul100-review-lab/proofline-review-case03 --json url,baseRefOid,headRefOid,reviews,comments
gh repo view nahul100-review-lab/greptile-review-case03 --json url,isPrivate
gh pr view 1 --repo nahul100-review-lab/greptile-review-case03 --json url,baseRefOid,headRefOid,reviews,comments
```

Save only the first completed review. If a provider only acknowledges or
queues a request without returning review findings, record an error rather
than treating it as completed. Do not retry unless a technical failure
prevents completion, and then mark the retry.

Cases 01–02 are retrospective pilots and must not be used in the held-out
comparison. Cases 03–08 are the held-out cases. The final audit reports 11
completed pairs overall, including pilots, and 7 completed pairs among the 12
held-out observations. See `../results/final-submission-report.md` for the
provider-by-case table and score limitations.

### Prepare case worktrees

Run from the benchmark repository root in Windows PowerShell. These commands
are for a fresh checkout with an `upstream` remote pointing to the challenge
repository. Skip a case if its worktree already exists; do not remove an
existing worktree to rerun a reproducer.

```powershell
git fetch upstream refs/heads/pilot/01:refs/remotes/upstream/pilot/01
git worktree add --detach ..\proofline-case01 upstream/pilot/01
git fetch upstream refs/heads/pilot/02:refs/remotes/upstream/pilot/02
git worktree add --detach ..\proofline-case02 upstream/pilot/02
git fetch upstream refs/heads/pilot/03:refs/remotes/upstream/pilot/03
git worktree add --detach ..\proofline-case03 upstream/pilot/03
git fetch upstream refs/heads/pilot/04:refs/remotes/upstream/pilot/04
git worktree add --detach ..\proofline-case04 upstream/pilot/04
git fetch upstream refs/heads/pilot/05:refs/remotes/upstream/pilot/05
git worktree add --detach ..\proofline-case05 upstream/pilot/05
git fetch upstream refs/heads/pilot/06:refs/remotes/upstream/pilot/06
git worktree add --detach ..\proofline-case06 upstream/pilot/06
git fetch upstream refs/heads/pilot/07:refs/remotes/upstream/pilot/07
git worktree add --detach ..\proofline-case07 upstream/pilot/07
git fetch upstream refs/heads/pilot/08:refs/remotes/upstream/pilot/08
git worktree add --detach ..\proofline-case08 upstream/pilot/08
```

### Run the independent reproducers

Python 3.10+ is required. From the repository root, run the matching command
against the corresponding detached worktree:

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

Case 03 intentionally exits with code 1 when it detects the partial-batch
defect; its five failing boundary checks are the reproduced behavior, not a
failed setup. The other scripts exit successfully when their recorded
behavior is observed. Case 08 exercises the handler and verifier locally; it
does not deploy to or invoke AWS.

The GitHub Actions `Check the sample application` workflow packages the
checked-out revision and runs a local handler smoke test. It is not a cloud
deployment. This repository has no recorded run of `aws.yml`, AWS deployment,
or cloud verification receipt. Do not report the local smoke test as AWS
evidence.

The tracked Case 01–02 expected-finding documents are explicitly retrospective.
For Cases 03–08, the result documents say findings were frozen before review,
but Git history shows the tracked expected files were first committed after
the provider review timestamps. Without a separate contemporaneous record,
the repository cannot independently verify that timing.
