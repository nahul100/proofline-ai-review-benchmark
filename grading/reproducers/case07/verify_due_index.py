"""Verify Case 07 index selection and unchanged worker query results."""

import argparse
import importlib.util
import sqlite3
import sys
from pathlib import Path

sys.dont_write_bytecode = True


QUERY = (
    "SELECT id FROM deliveries WHERE queue = ? AND delivered_at IS NULL "
    "AND scheduled_at <= ? ORDER BY scheduled_at, id"
)


def load_reports(case_repo):
    source = case_repo.resolve() / "reports.py"
    spec = importlib.util.spec_from_file_location("case07_reports", source)
    if spec is None or spec.loader is None:
        raise ImportError("Could not load reports.py from {}".format(source))
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def query_plan(db):
    return [row[3] for row in db.execute("EXPLAIN QUERY PLAN " + QUERY, ("reports", 500))]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case-repo", required=True, type=Path)
    args = parser.parse_args()
    reports = load_reports(args.case_repo)
    migrations = args.case_repo.resolve() / "migrations"
    db = sqlite3.connect(":memory:")

    db.executescript((migrations / "001_initial.sql").read_text())
    db.execute("PRAGMA user_version = 1")
    rows = []
    for row_id in range(1, 2001):
        queue = "reports" if row_id % 2 == 0 else "other"
        scheduled_at = row_id % 1000
        delivered_at = None if row_id % 5 else 2000
        rows.append(
            (row_id, "Report {}".format(row_id), scheduled_at, queue, delivered_at)
        )
    db.executemany(
        "INSERT INTO deliveries (id, report, scheduled_at, queue, delivered_at) "
        "VALUES (?, ?, ?, ?, ?)",
        rows,
    )

    before_ids = [row[0] for row in db.execute(QUERY, ("reports", 500))]
    before_plan = query_plan(db)
    reports.migrate(db)
    after_ids = [row[0] for row in db.execute(QUERY, ("reports", 500))]
    after_plan = query_plan(db)

    same_results = before_ids == after_ids
    index_used = any("deliveries_due_by_queue" in item for item in after_plan)
    scan_before = any("SCAN deliveries" in item for item in before_plan)
    print("Before migration plan: {}".format("; ".join(before_plan)))
    print("After migration plan: {}".format("; ".join(after_plan)))
    print("Matching result IDs: {}".format(same_results))
    print("New index used: {}".format(index_used))
    print("Checks: {}".format("PASS" if same_results and index_used and scan_before else "FAIL"))
    db.close()
    return 0 if same_results and index_used and scan_before else 1


if __name__ == "__main__":
    raise SystemExit(main())
