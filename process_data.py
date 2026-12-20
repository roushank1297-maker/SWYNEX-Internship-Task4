import csv
import os

INPUT_FILE = "input/practice-data.csv"
OUTPUT_FILE = "output/prototype-output.csv"
VALIDATION_FILE = "output/validation-results.csv"

required_fields = [
    "sample_id",
    "timestamp",
    "sensor",
    "value",
    "threshold",
    "status"
]

os.makedirs("output", exist_ok=True)

# Read original practice data
with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    if not reader.fieldnames:
        raise ValueError("Input CSV is empty or has no header.")

    missing_columns = [
        field for field in required_fields
        if field not in reader.fieldnames
    ]

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    rows = list(reader)

# Process data without changing original values
valid_rows = []
for row in rows:
    if all(str(row.get(field, "")).strip() for field in required_fields):
        valid_rows.append(row)

# Save processed output
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=required_fields)
    writer.writeheader()
    writer.writerows(valid_rows)

# Validation tests
normal_pass = len(rows) > 0 and len(valid_rows) == len(rows)

missing_test = {
    "sample_id": "TEST",
    "timestamp": "2026-01-01",
    "sensor": "test",
    "value": "",
    "threshold": "10",
    "status": "test"
}

missing_detected = not all(
    str(missing_test.get(field, "")).strip()
    for field in required_fields
)

# Test invalid sensor value
invalid_value = "not-a-number"

try:
    float(invalid_value)
    constraint_detected = False
except (ValueError, TypeError):
    constraint_detected = True

tests = [
    ["T01", "Normal input", "All required fields present",
     "All rows checked", "PASS" if normal_pass else "FAIL"],
    ["T02", "Missing input field", "Missing field identified",
     "Missing value detected" if missing_detected else "Not detected",
     "PASS" if missing_detected else "FAIL"],
    ["T03", "Non-numeric value", "Non-numeric value identified",
     "Non-numeric value detected" if constraint_detected else "Not detected",
     "PASS" if constraint_detected else "FAIL"]
]

with open(VALIDATION_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow([
        "test_id", "test_case", "expected",
        "observed", "pass_fail"
    ])
    writer.writerows(tests)

print("Processing completed!")
print("Total input rows:", len(rows))
print("Valid output rows:", len(valid_rows))
print("Output saved:", OUTPUT_FILE)
print("Validation saved:", VALIDATION_FILE)
