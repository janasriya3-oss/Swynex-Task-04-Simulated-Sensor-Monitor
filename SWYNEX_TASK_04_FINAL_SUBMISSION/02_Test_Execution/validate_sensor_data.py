#!/usr/bin/env python3
"""Validate the Task 04 simulated sensor monitor practice data.

Rules are documented assumptions for this prototype, not rules supplied by a real
hardware device or client:
- Required fields: sample_id, timestamp, sensor, value, threshold, status.
- sensor must be voltage/current/temperature.
- status must be open/pending/closed.
- timestamp must be ISO-8601 (Z accepted).
- value and threshold must be finite, non-negative numbers.
"""
import argparse, csv, json, math
from datetime import datetime
from pathlib import Path

FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
SENSORS = {"voltage", "current", "temperature"}
STATUSES = {"open", "pending", "closed"}

def validate_record(row):
    errors = []
    if not isinstance(row, dict):
        return ["record must be a JSON object"]
    for field in FIELDS:
        if field not in row or row[field] is None or str(row[field]).strip() == "":
            errors.append(f"{field}: missing or empty")
    if errors:
        return errors
    if str(row["sensor"]).strip().lower() not in SENSORS:
        errors.append("sensor: unsupported value")
    if str(row["status"]).strip().lower() not in STATUSES:
        errors.append("status: unsupported value")
    try:
        ts = str(row["timestamp"]).replace("Z", "+00:00")
        datetime.fromisoformat(ts)
    except Exception:
        errors.append("timestamp: invalid ISO-8601 value")
    for field in ("value", "threshold"):
        try:
            number = float(row[field])
            if not math.isfinite(number):
                errors.append(f"{field}: must be finite")
            elif number < 0:
                errors.append(f"{field}: must be non-negative")
        except Exception:
            errors.append(f"{field}: must be numeric")
    return errors

def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="../04_Source_and_Reference/practice-data.csv")
    parser.add_argument("--tests", default="test-input.json")
    parser.add_argument("--output", default="execution-results.csv")
    args = parser.parse_args()
    rows = read_csv(args.input)
    results = []
    invalid_count = 0
    for idx, row in enumerate(rows, 1):
        errs = validate_record(row)
        invalid_count += bool(errs)
    results.append({
        "test_id":"DATASET","test_case":"Supplied practice-data.csv (24 records)",
        "expected":"All 24 records satisfy documented schema and constraints",
        "observed":f"{len(rows)} records checked; {invalid_count} invalid record(s)",
        "pass_fail":"PASS" if len(rows)==24 and invalid_count==0 else "FAIL",
        "evidence":"Run log: execution-log.txt"
    })
    payload = json.loads(Path(args.tests).read_text(encoding="utf-8"))
    for case in payload["cases"]:
        errs = []
        for record in case["input"]:
            errs.extend(validate_record(record))
        if case["test_id"] == "T01":
            expected_ok = True
            observed = "Valid record accepted" if not errs else "Errors: " + "; ".join(errs)
        elif case["test_id"] == "T02":
            expected_ok = False
            observed = "Missing value rejected: " + "; ".join(errs)
        else:
            expected_ok = False
            observed = "Negative value rejected: " + "; ".join(errs)
        actual_ok = (len(errs) == 0)
        passed = (actual_ok == expected_ok)
        results.append({
            "test_id":case["test_id"],"test_case":case["test_case"],
            "expected":"Accept valid input" if expected_ok else "Reject invalid input",
            "observed":observed,"pass_fail":"PASS" if passed else "FAIL",
            "evidence":"Run log: execution-log.txt; input: test-input.json"
        })
    with open(args.output,"w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=["test_id","test_case","expected","observed","pass_fail","evidence"])
        writer.writeheader(); writer.writerows(results)
    print(f"Dataset records checked: {len(rows)}")
    print(f"Dataset invalid records: {invalid_count}")
    for r in results:
        print(f'{r["test_id"]}: {r["test_case"]} => {r["pass_fail"]} | {r["observed"]}')
    print(f"Results written to: {args.output}")
if __name__ == "__main__":
    main()
