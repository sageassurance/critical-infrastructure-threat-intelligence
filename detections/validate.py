"""Validate the defensive SQL detections against offline synthetic telemetry."""

import csv
import sqlite3
from contextlib import closing
from pathlib import Path


def main():
    detections = Path(__file__).resolve().parent
    fixture = detections.parent / "evidence" / "telemetry.csv"
    with fixture.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        columns = reader.fieldnames
        rows = [tuple(row[column] for column in columns) for row in reader]

    fixture_ids = {row[0] for row in rows}
    if len(fixture_ids) != len(rows):
        raise ValueError("Duplicate fixture event IDs")

    column_definitions = ", ".join(f'"{column}" TEXT NOT NULL' for column in columns)
    parameters = ", ".join("?" for _ in columns)
    with closing(sqlite3.connect(":memory:")) as database:
        database.execute(f"CREATE TABLE telemetry ({column_definitions})")
        database.executemany(f"INSERT INTO telemetry VALUES ({parameters})", rows)
        with (detections / "expected.csv").open(newline="", encoding="utf-8") as handle:
            cases = list(csv.DictReader(handle))

        expected_rules = {case["rule_id"] for case in cases}
        actual_rules = {path.stem for path in detections.glob("*.sql")}
        if not cases or len(cases) != len(expected_rules) or expected_rules != actual_rules:
            raise ValueError("Detection files and expected cases must match one to one")

        for case in cases:
            rule_id = case["rule_id"]
            positive = case["positive_event_id"]
            negative = case["negative_event_id"]
            if not {positive, negative} <= fixture_ids or positive == negative:
                raise ValueError(f"{rule_id}: invalid fixture references")
            query = (detections / f"{rule_id}.sql").read_text(encoding="utf-8")
            matches = [row[0] for row in database.execute(query)]
            if matches != [positive]:
                raise AssertionError(f"{rule_id}: expected {[positive]}, got {matches}")
            print(f"{rule_id}: PASS ({positive} matched, {negative} excluded)")


if __name__ == "__main__":
    main()
