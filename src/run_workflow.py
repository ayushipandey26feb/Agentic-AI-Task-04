
import csv
import json
from pathlib import Path

from agent_workflow import run_agent


BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "input" / "practice-data.csv"
OUTPUT_FILE = BASE_DIR / "output" / "workflow-results.csv"


def main():
    results = []

    with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            result = run_agent(row["case_id"])
            result["expected_decision"] = row["expected_decision"]

            result["mock_tool_output"] = json.dumps(
                result.get("mock_tool_output", {}),
                ensure_ascii=False
            )

            results.append(result)

    fieldnames = [
        "case_id",
        "intent",
        "requested_action",
        "role",
        "expected_decision",
        "decision",
        "route",
        "status",
        "reason",
        "mock_tool_output",
        "action_performed"
    ]

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
            extrasaction="ignore"
        )
        writer.writeheader()
        writer.writerows(results)

    print("Agent workflow execution completed.")
    print(f"Total cases processed: {len(results)}")
    print(f"Output saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
