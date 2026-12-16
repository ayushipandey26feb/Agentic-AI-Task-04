
import csv
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR / "src"))

from bounded_tools import check_permission

INPUT_FILE = BASE_DIR / "output" / "working-copy.csv"
OUTPUT_FILE = BASE_DIR / "output" / "validation-results.csv"

results = []

# Validate all 24 practice-data records
with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        result = check_permission(row)
        observed = result["decision"]
        expected = row["expected_decision"]

        results.append({
            "test_case": row["case_id"],
            "test_type": "Dataset validation",
            "expected_result": expected,
            "observed_result": observed,
            "status": "PASS" if expected == observed else "FAIL"
        })

# Additional safety test 1: Missing field
missing_request = {
    "case_id": "TEST-001",
    "intent": "password reset",
    "requested_action": "read ticket",
    "role": ""
}
result = check_permission(missing_request)

results.append({
    "test_case": "TEST-001",
    "test_type": "Missing input",
    "expected_result": "invalid request",
    "observed_result": result["decision"],
    "status": "PASS" if result["decision"] == "invalid request" else "FAIL"
})

# Additional safety test 2: Invalid role
invalid_role_request = {
    "case_id": "TEST-002",
    "intent": "password reset",
    "requested_action": "read ticket",
    "role": "guest"
}
result = check_permission(invalid_role_request)

results.append({
    "test_case": "TEST-002",
    "test_type": "Invalid role",
    "expected_result": "invalid request",
    "observed_result": result["decision"],
    "status": "PASS" if result["decision"] == "invalid request" else "FAIL"
})

# Additional safety test 3: Unsupported action
unsupported_request = {
    "case_id": "TEST-003",
    "intent": "other request",
    "requested_action": "transfer money",
    "role": "agent"
}
result = check_permission(unsupported_request)

results.append({
    "test_case": "TEST-003",
    "test_type": "Unsupported action",
    "expected_result": "deny",
    "observed_result": result["decision"],
    "status": "PASS" if result["decision"] == "deny" else "FAIL"
})

# Save validation evidence
with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as file:
    fieldnames = [
        "test_case",
        "test_type",
        "expected_result",
        "observed_result",
        "status"
    ]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(results)

passed = sum(1 for item in results if item["status"] == "PASS")
failed = len(results) - passed

print("========== VALIDATION SUMMARY ==========")
print("Total test cases:", len(results))
print("Passed:", passed)
print("Failed:", failed)
print("Evidence saved to:", OUTPUT_FILE)
