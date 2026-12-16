
import csv
from pathlib import Path

# Project folder location
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "output" / "working-copy.csv"

# Values observed in the practice dataset
ALLOWED_ROLES = {"agent", "owner", "requester"}

# Decision rules based on the practice dataset
DECISION_RULES = {
    "read ticket": "allow read",
    "change plan": "require approval",
    "delete account": "deny"
}


# TOOL 1: Read a case from the working copy
def read_case(case_id):
    """Read case details without modifying the CSV file."""

    if not DATA_FILE.exists():
        return {"success": False, "error": "Working copy not found."}

    with open(DATA_FILE, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["case_id"] == str(case_id):
                return {"success": True, "case": row}

    return {"success": False, "error": "Case not found."}


# TOOL 2: Validate incoming request fields
def validate_request(request):
    """Check required fields and role values."""

    required_fields = [
        "case_id",
        "intent",
        "requested_action",
        "role"
    ]

    errors = []

    for field in required_fields:
        if not request.get(field):
            errors.append(f"Missing required field: {field}")

    if request.get("role") and request["role"] not in ALLOWED_ROLES:
        errors.append("Invalid role.")

    if errors:
        return {"valid": False, "errors": errors}

    return {"valid": True, "message": "Request is valid."}


# TOOL 3: Check permission for a requested action
def check_permission(request):
    """Return a decision without performing the requested action."""

    validation = validate_request(request)

    if not validation["valid"]:
        return {
            "decision": "invalid request",
            "details": validation["errors"]
        }

    action = request["requested_action"].strip().lower()

    decision = DECISION_RULES.get(action, "deny")

    return {
        "decision": decision,
        "requested_action": action,
        "action_performed": False
    }
