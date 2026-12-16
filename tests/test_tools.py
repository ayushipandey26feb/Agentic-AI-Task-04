
import sys
from pathlib import Path

# Allow Python to find bounded_tools.py
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from bounded_tools import read_case, validate_request, check_permission

print("\n========== TEST 1: READ CASE ==========")
print(read_case("CASE-0001"))

print("\n========== TEST 2: VALID REQUEST ==========")
valid_request = {
    "case_id": "1",
    "intent": "password reset",
    "requested_action": "read ticket",
    "role": "agent"
}
print(validate_request(valid_request))

print("\n========== TEST 3: PERMISSION DECISION ==========")
print(check_permission(valid_request))

print("\n========== TEST 4: APPROVAL REQUIRED ==========")
approval_request = {
    "case_id": "2",
    "intent": "billing question",
    "requested_action": "change plan",
    "role": "owner"
}
print(check_permission(approval_request))

print("\n========== TEST 5: DENIED REQUEST ==========")
denied_request = {
    "case_id": "3",
    "intent": "unknown request",
    "requested_action": "delete account",
    "role": "requester"
}
print(check_permission(denied_request))

print("\n========== TEST 6: INVALID REQUEST ==========")
invalid_request = {
    "case_id": "4",
    "intent": "password reset",
    "requested_action": "read ticket",
    "role": "unknown"
}
print(check_permission(invalid_request))
