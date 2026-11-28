# AI Review Benchmarks

## Project Links

**Main Benchmark Repository:** [https://github.com/nahul100/proofline-ai-review-benchmark](https://github.com/nahul100/proofline-ai-review-benchmark)

**GitHub Reviewer Organization:** [https://github.com/nahul100-review-lab](https://github.com/nahul100-review-lab)

**Final Submission PR:** <a href="https://github.com/nahul100/proofline-ai-review-benchmark/pull/3">https://github.com/nahul100/proofline-ai-review-benchmark/pull/3</a>

## This repository's experiment

This private copy evaluated **Proofline** and **Greptile** on eight review
cases. Cases 01–02 were pilots and are excluded from the fresh comparison.
Across the held-out Cases 03–08, 7 of 12 provider-case reviews completed:
Greptile completed all six; Proofline completed Case 03 and had errors on
Cases 04–08. No quota stops or unattempted cases were recorded.

No AWS deployment or cloud invocation was completed. The repository has local
CI and smoke-test evidence only. The expected-finding files for Cases 01–02
are retrospective; the tracked Case 03–08 expected files were committed after
the provider review timestamps, so the repository cannot independently prove
their pre-review freeze time.

See the [final submission audit](results/final-submission-report.md) for the
coverage table, reported scores, limitations, and exact reproduction commands.
The registered scoring rules are in [docs/scoring-protocol.md](docs/scoring-protocol.md);
the experiment procedure and commands are in [docs/experiment.md](docs/experiment.md).

