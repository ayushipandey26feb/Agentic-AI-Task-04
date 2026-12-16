
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agent_workflow import run_agent


def test_normal_input():
    result = run_agent(
        request={
            "case_id": "TEST-001",
            "intent": "password reset",
            "requested_action": "read ticket",
            "role": "agent"
        }
    )

    assert result["decision"] == "allow read"
    assert result["route"] == "read_only_queue"
    assert result["status"] == "completed"
    assert result["action_performed"] is False


def test_missing_input():
    result = run_agent(
        request={
            "case_id": "TEST-002",
            "intent": "password reset",
            "requested_action": "read ticket"
        }
    )

    assert result["decision"] == "invalid request"
    assert result["route"] == "error_queue"
    assert result["status"] == "failed"


def test_invalid_role():
    result = run_agent(
        request={
            "case_id": "TEST-003",
            "intent": "billing question",
            "requested_action": "change plan",
            "role": "guest"
        }
    )

    assert result["decision"] == "invalid request"
    assert result["route"] == "error_queue"
    assert result["status"] == "failed"


def test_unsupported_action():
    result = run_agent(
        request={
            "case_id": "TEST-004",
            "intent": "other request",
            "requested_action": "transfer money",
            "role": "agent"
        }
    )

    assert result["decision"] == "deny"
    assert result["route"] == "blocked_queue"
    assert result["action_performed"] is False


if __name__ == "__main__":
    test_normal_input()
    test_missing_input()
    test_invalid_role()
    test_unsupported_action()

    print("All 4 workflow validation tests passed!")
