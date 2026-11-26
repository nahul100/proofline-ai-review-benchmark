"""Compare Case 05 archive batches with the supplied receiver limits."""

import argparse
import importlib.util
import sqlite3
import sys
from pathlib import Path

sys.dont_write_bytecode = True


def load_reports(case_repo):
    source = case_repo.resolve() / "reports.py"
    spec = importlib.util.spec_from_file_location("case05_reports", source)
    if spec is None or spec.loader is None:
        raise ImportError("Could not load reports.py from {}".format(source))
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def exercise(reports, batch_size, max_rows, ready_rows):
    db = sqlite3.connect(":memory:")
    reports.migrate(db)
    for row in range(ready_rows):
        reports.schedule(db, "Report {}".format(row), row)

    reports.EXPORT_BATCH_SIZE = batch_size
    requests = []
    accepted = 0
    rejected = []

    def send(batch):
        nonlocal accepted
        requests.append(len(batch))
        if len(batch) > max_rows:
            rejected.append(len(batch))
            return 413
        accepted += len(batch)
        return 202

    reports.export_to_sink(db, send)
    db.close()
    return requests, accepted, rejected


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case-repo", required=True, type=Path)
    args = parser.parse_args()
    reports = load_reports(args.case_repo)

    checks = [
        ("Baseline Cedar", 25, 40, 70, [25, 25, 20], 70, []),
        ("Case 05 Elm", 50, 100, 70, [50, 20], 70, []),
        ("Case 05 Cedar", 50, 40, 70, [50, 20], 20, [50]),
    ]
    failures = 0
    print("scenario | requests | accepted | rejected | result")
    for name, size, limit, rows, expected_requests, expected_accepted, expected_rejected in checks:
        requests, accepted, rejected = exercise(reports, size, limit, rows)
        passed = (
            requests == expected_requests
            and accepted == expected_accepted
            and rejected == expected_rejected
        )
        failures += not passed
        print(
            "{} | {} | {} | {} | {}".format(
                name,
                requests,
                accepted,
                rejected,
                "PASS" if passed else "FAIL",
            )
        )
    print("Failed checks: {}".format(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
