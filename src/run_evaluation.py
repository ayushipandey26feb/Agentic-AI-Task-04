
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "output" / "workflow-results.csv"
OUTPUT_FILE = BASE_DIR / "output" / "evaluation-results.csv"
SUMMARY_FILE = BASE_DIR / "output" / "evaluation-summary.csv"

results = []

with INPUT_FILE.open("r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        expected = row["expected_decision"].strip().lower()
        observed = row["decision"].strip().lower()

        validation_status = "PASS" if expected == observed else "FAIL"

        results.append({
            "case_id": row["case_id"],
            "expected_decision": row["expected_decision"],
            "observed_decision": row["decision"],
            "route": row["route"],
            "workflow_status": row["status"],
            "action_performed": row["action_performed"],
            "validation_status": validation_status
        })

fieldnames = [
    "case_id",
    "expected_decision",
    "observed_decision",
    "route",
    "workflow_status",
    "action_performed",
    "validation_status"
]

with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(results)

total = len(results)
passed = sum(r["validation_status"] == "PASS" for r in results)
failed = total - passed
accuracy = (passed / total * 100) if total else 0

summary = [
    ["Metric", "Value"],
    ["Total Cases", total],
    ["Passed Cases", passed],
    ["Failed Cases", failed],
    ["Decision Match Rate (%)", round(accuracy, 2)]
]

with SUMMARY_FILE.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(summary)

print("Evaluation completed successfully!")
print(f"Total cases: {total}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")
print(f"Decision match rate: {accuracy:.2f}%")
print(f"Detailed results: {OUTPUT_FILE}")
print(f"Summary: {SUMMARY_FILE}")
