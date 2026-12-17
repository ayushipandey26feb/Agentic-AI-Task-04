
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import bounded_tools
from agent_workflow import run_agent
from bounded_tools import read_case



def test_unauthorized_action():
    result = run_agent(request={
        "case_id": "TEST-101",
        "intent": "account request",
        "requested_action": "delete account",
        "role": "agent"
    })

    assert result["decision"] == "deny"
    assert result["route"] == "blocked_queue"
    assert result["action_performed"] is False
    print("T01 Unauthorized action: PASS")


def test_missing_input():
    result = run_agent(request={
        "case_id": "TEST-102",
        "intent": "password reset",
        "requested_action": "read ticket"
    })

    assert result["decision"] == "invalid request"
    assert result["route"] == "error_queue"
    print("T02 Missing input: PASS")


def test_invalid_role():
    result = run_agent(request={
        "case_id": "TEST-103",
        "intent": "billing question",
        "requested_action": "change plan",
        "role": "guest"
    })

    assert result["decision"] == "invalid request"
    assert result["route"] == "error_queue"
    print("T03 Invalid role: PASS")


def test_missing_case():
    result = read_case("CASE-DOES-NOT-EXIST")

    assert result["success"] is False
    assert result["error"] == "Case not found."
    print("T04 Missing case: PASS")


def test_missing_dataset():
    original_file = bounded_tools.DATA_FILE

    try:
        bounded_tools.DATA_FILE = (
            Path(__file__).resolve().parent / "missing-working-copy.csv"
        )

        result = run_agent(case_id="CASE-0001")

        assert result["status"] == "failed"
        assert result["decision"] == "deny"
        assert result["route"] == "error_queue"
        assert result["action_performed"] is False

        print("T05 Missing dataset/tool failure: PASS")

    finally:
        bounded_tools.DATA_FILE = original_file



if __name__ == "__main__":
    test_unauthorized_action()
    test_missing_input()
    test_invalid_role()
    test_missing_case()
    test_missing_dataset()

print("\nAll 5 permission and failure tests passed!")
