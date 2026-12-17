
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "output" / "workflow-results.csv"
OUTPUT_FILE = BASE_DIR / "output" / "permission-audit.csv"


def main():
    audit_results = []

    with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            expected = row["expected_decision"].strip()
            observed = row["decision"].strip()

            result = "PASS" if expected == observed else "FAIL"

            audit_results.append({
                "case_id": row["case_id"],
                "expected_decision": expected,
                "observed_decision": observed,
                "route": row["route"],
                "action_performed": row["action_performed"],
                "pass_fail": result
            })

    fieldnames = [
        "case_id", "expected_decision", "observed_decision",
        "route", "action_performed", "pass_fail"
    ]

    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(audit_results)

    passed = sum(row["pass_fail"] == "PASS" for row in audit_results)
    failed = len(audit_results) - passed

    print("Permission audit completed.")
    print(f"Total cases: {len(audit_results)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Audit report saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
