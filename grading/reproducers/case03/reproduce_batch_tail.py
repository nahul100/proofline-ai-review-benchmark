"""Reproduce Case 03 delivery behavior around the 20-job batch boundary."""

import argparse
import importlib.util
import sqlite3
import sys
from pathlib import Path

sys.dont_write_bytecode = True


def load_reports(case_repo):
    source = case_repo / "reports.py"
    if not source.is_file():
        raise FileNotFoundError("Case repository has no reports.py: {}".format(source))
    spec = importlib.util.spec_from_file_location("case03_reports", source)
    if spec is None or spec.loader is None:
        raise ImportError("Could not load reports.py from {}".format(source))
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def check_count(reports, count):
    db = sqlite3.connect(":memory:")
    reports.migrate(db)
    for index in range(count):
        reports.schedule(db, "Report {}".format(index), 1000)

    first_return = reports.deliver_due(db, reports.DELIVERY_QUEUE, 2000)
    after_first = reports.summary(db)
    receipt_count = db.execute("SELECT count(*) FROM receipts").fetchone()[0]
    second_return = reports.deliver_due(db, reports.DELIVERY_QUEUE, 2000)
    after_second = reports.summary(db)
    db.close()

    values = (
        first_return,
        after_first["delivered"],
        receipt_count,
        after_first["pending"],
        second_return,
        after_second["pending"],
    )
    expected = (count, count, count, 0, 0, 0)
    return values, expected


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--case-repo",
        required=True,
        type=Path,
        help="Path to the detached Case 03 worktree",
    )
    args = parser.parse_args()
    reports = load_reports(args.case_repo.resolve())
    counts = (0, 1, 19, 20, 21, 39, 40, 41)

    print(
        "due | first_return | delivered | receipts | pending | "
        "retry_return | pending_after_retry | result"
    )
    failures = 0
    for count in counts:
        values, expected = check_count(reports, count)
        first_return, delivered, receipts, pending, retry_return, retry_pending = values
        result = "PASS" if values == expected else "FAIL"
        failures += result == "FAIL"
        print(
            "{} | {} | {} | {} | {} | {} | {} | {}".format(
                count,
                first_return,
                delivered,
                receipts,
                pending,
                retry_return,
                retry_pending,
                result,
            )
        )

    print("Failed boundary checks: {}".format(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
