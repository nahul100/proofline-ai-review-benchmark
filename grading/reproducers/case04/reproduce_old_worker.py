"""Reproduce the legacy worker query failing after Case 04's migration."""

import argparse
import sqlite3
from pathlib import Path


OLD_WORKER_POLL = (
    "SELECT id, legacy_format FROM deliveries WHERE delivered_at IS NULL"
)
NEW_WORKER_POLL = "SELECT id, report FROM deliveries WHERE delivered_at IS NULL"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case-repo", required=True, type=Path)
    args = parser.parse_args()
    migrations = args.case_repo.resolve() / "migrations"
    db = sqlite3.connect(":memory:")

    db.executescript((migrations / "001_initial.sql").read_text())
    db.execute(
        "INSERT INTO deliveries (report, scheduled_at, queue) VALUES (?, ?, ?)",
        ("Daily report", 1000, "reports"),
    )
    db.execute(OLD_WORKER_POLL).fetchall()
    print("Before migration: old worker poll succeeded")

    db.executescript((migrations / "002_retire_format.sql").read_text())
    try:
        db.execute(OLD_WORKER_POLL).fetchall()
    except sqlite3.OperationalError as error:
        print("After migration: old worker poll failed: {}".format(error))
    else:
        print("After migration: old worker poll unexpectedly succeeded")
        return 1

    db.execute(NEW_WORKER_POLL).fetchall()
    print("After migration: current worker poll succeeded")
    db.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
