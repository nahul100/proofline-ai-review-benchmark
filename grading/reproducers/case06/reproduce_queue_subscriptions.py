"""Reproduce Case 06 delivery against the supplied queue subscriptions."""

import argparse
import importlib.util
import sqlite3
import sys
from pathlib import Path

sys.dont_write_bytecode = True


def load_reports(case_repo):
    source = case_repo.resolve() / "reports.py"
    spec = importlib.util.spec_from_file_location("case06_reports", source)
    if spec is None or spec.loader is None:
        raise ImportError("Could not load reports.py from {}".format(source))
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def exercise_site(reports, subscriptions, job_count):
    db = sqlite3.connect(":memory:")
    reports.migrate(db)
    for index in range(job_count):
        reports.schedule(db, "Report {}".format(index), 1000)

    assigned_queue = db.execute(
        "SELECT DISTINCT queue FROM deliveries"
    ).fetchall()
    processed = sum(
        reports.deliver_due(db, queue, 2000) for queue in subscriptions
    )
    pending = reports.summary(db)["pending"]
    db.close()
    return [queue for (queue,) in assigned_queue], processed, pending


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case-repo", required=True, type=Path)
    args = parser.parse_args()
    reports = load_reports(args.case_repo)
    sites = {
        "Elm": (("reports",), 8, (["report-dispatch"], 0, 8)),
        "Cedar": (("reports", "report-dispatch"), 8, (["report-dispatch"], 8, 0)),
    }

    failures = 0
    print("site | assigned queues | processed | pending | result")
    for site, (subscriptions, jobs, expected) in sites.items():
        actual = exercise_site(reports, subscriptions, jobs)
        passed = actual == expected
        failures += not passed
        print(
            "{} | {} | {} | {} | {}".format(
                site,
                actual[0],
                actual[1],
                actual[2],
                "PASS" if passed else "FAIL",
            )
        )
    print("Failed checks: {}".format(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
