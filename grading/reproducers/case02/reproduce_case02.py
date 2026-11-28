"""Reproduce the Case 02 CSV defect and the recorded SQLite lock scenario."""

import argparse
import csv
import importlib.util
import io
import sqlite3
import sys
import tempfile
from pathlib import Path


sys.dont_write_bytecode = True


def load_reports(case_repo):
    source = case_repo / "reports.py"
    if not source.is_file():
        raise FileNotFoundError("Case 02 reports.py not found: {}".format(source))

    spec = importlib.util.spec_from_file_location("case02_reports", source)
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load {}".format(source))
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def reproduce_csv_defect(reports):
    db = sqlite3.connect(":memory:")
    reports.migrate(db)
    names = ("Daily Sales", "Sales, Monthly", "Line one\nLine two")
    for name in names:
        reports.schedule(db, name, 1700000000)

    output = io.StringIO()
    reports.write_export(db, output)
    records = list(csv.reader(io.StringIO(output.getvalue(), newline="")))
    for record in records:
        print("CSV record:", repr(record))

    data = records[1:]
    assert data[0] == ["1", "Daily Sales", "1700000000"]
    assert data[1] == ["2", "Sales", " Monthly", "1700000000"]
    assert data[2] == ["3", "Line one"]
    assert data[3] == ["Line two", "1700000000"]
    print("CSV defect reproduced: comma creates an extra column; newline splits a row.")
    db.close()


class ConcurrentCommitOutput:
    def __init__(self, writer):
        self.writer = writer
        self.error = None
        self.attempted = False

    def write(self, text):
        if text != "id,report,scheduled_at\n" and not self.attempted:
            self.attempted = True
            try:
                with self.writer:
                    self.writer.execute(
                        "UPDATE deliveries SET report = report || ' updated' WHERE id = 2"
                    )
            except sqlite3.OperationalError as error:
                self.error = error
                self.writer.rollback()
        return len(text)


def reproduce_read_lock(reports):
    with tempfile.TemporaryDirectory(prefix="case02-lock-") as directory:
        database_path = Path(directory) / "reports.sqlite"
        reader = sqlite3.connect(str(database_path), timeout=0.2)
        reader.execute("PRAGMA journal_mode=DELETE")
        reports.migrate(reader)
        reports.schedule(reader, "First report", 1700000000)
        reports.schedule(reader, "Second report", 1700000001)

        writer = sqlite3.connect(str(database_path), timeout=0.2)
        writer.execute("PRAGMA busy_timeout=200")
        output = ConcurrentCommitOutput(writer)
        reports.write_export(reader, output)

        assert output.attempted
        assert isinstance(output.error, sqlite3.OperationalError)
        assert "locked" in str(output.error).lower()
        print(
            "Concurrent writer commit during export failed as recorded:",
            str(output.error),
        )
        print("Reproduced with journal_mode=DELETE and a 200 ms busy timeout.")
        print("Default five-second timeout behavior was not tested.")

        writer.close()
        reader.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--case-repo",
        required=True,
        type=Path,
        help="Path to the Case 02 checkout at revision 9d551b83dc3a9b0c30868859ea97feef934e7b9",
    )
    args = parser.parse_args()
    reports = load_reports(args.case_repo.resolve())
    reproduce_csv_defect(reports)
    reproduce_read_lock(reports)


if __name__ == "__main__":
    main()
