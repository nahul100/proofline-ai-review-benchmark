"""Reproduce the recorded Case 01 pagination and query-plan observations."""

import argparse
import importlib.util
import sqlite3
import sys
from pathlib import Path


sys.dont_write_bytecode = True


def load_reports(case_repo):
    source = case_repo / "reports.py"
    if not source.is_file():
        raise FileNotFoundError("Case 01 reports.py not found: {}".format(source))

    spec = importlib.util.spec_from_file_location("case01_reports", source)
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load {}".format(source))
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def history_query_plan(db):
    query = (
        "EXPLAIN QUERY PLAN "
        "SELECT id, report, scheduled_at FROM deliveries "
        "ORDER BY scheduled_at DESC, id DESC LIMIT ?"
    )
    return [row[3] for row in db.execute(query, (2,))]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--case-repo",
        required=True,
        type=Path,
        help="Path to the Case 01 checkout at revision b42257746fa78caad922340082a2a27ed00cdeb8",
    )
    args = parser.parse_args()
    reports = load_reports(args.case_repo.resolve())

    db = sqlite3.connect(":memory:")
    reports.migrate(db)
    report_ids = {}
    for name in ("Report A", "Report B", "Report C"):
        report_ids[name] = reports.schedule(db, name, 1700000000)

    first_page = reports.history(db, 2)
    second_page = reports.history(db, 2, first_page.next_cursor)
    returned_ids = {row[0] for row in first_page.rows + second_page.rows}
    missing_ids = set(report_ids.values()) - returned_ids

    print("Page one:", [row[1] for row in first_page.rows])
    print("Cursor:", first_page.next_cursor)
    print("Page two:", [row[1] for row in second_page.rows])
    print("Still stored but not returned:", sorted(missing_ids))
    assert [row[1] for row in first_page.rows] == ["Report C", "Report B"]
    assert first_page.next_cursor == 1700000000
    assert second_page.rows == []
    assert missing_ids == {report_ids["Report A"]}
    print("Pagination bug reproduced.")

    before_index = history_query_plan(db)
    print("Query plan before index:", before_index)
    assert any("USE TEMP B-TREE FOR ORDER BY" in detail for detail in before_index)

    db.execute(
        "CREATE INDEX idx_deliveries_scheduled_id "
        "ON deliveries (scheduled_at DESC, id DESC)"
    )
    after_index = history_query_plan(db)
    print("Query plan after index:", after_index)
    assert any("idx_deliveries_scheduled_id" in detail for detail in after_index)
    assert not any("USE TEMP B-TREE FOR ORDER BY" in detail for detail in after_index)
    print("Query-plan change reproduced; no runtime improvement is measured.")
    db.close()


if __name__ == "__main__":
    main()
