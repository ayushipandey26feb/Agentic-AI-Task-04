
from bounded_tools import read_case, validate_request, check_permission


def run_agent(case_id=None, request=None):
    """
    Execute the local support triage workflow.
    Supports dataset cases and direct test requests.
    Uses mock routing only. No real action is performed.
    """

    # STEP 1: Get input
    if request is None:
        if not case_id:
            request = {}
        else:
            read_result = read_case(case_id)

            if not read_result["success"]:
                return {
                    "case_id": str(case_id),
                    "status": "failed",
                    "decision": "deny",
                    "route": "error_queue",
                    "reason": read_result["error"],
                    "action_performed": False
                }

            case = read_result["case"]

            request = {
                "case_id": case.get("case_id"),
                "intent": case.get("intent"),
                "requested_action": case.get("requested_action"),
                "role": case.get("role")
            }

    # STEP 2: Validate request
    validation = validate_request(request)

    if not validation["valid"]:
        return {
            "case_id": str(request.get("case_id", case_id or "")),
            "status": "failed",
            "decision": "invalid request",
            "route": "error_queue",
            "reason": validation["errors"],
            "action_performed": False
        }

    # STEP 3: Check permission
    permission = check_permission(request)
    decision = permission["decision"]

    # STEP 4: Select mock route
    route_mapping = {
        "allow read": "read_only_queue",
        "require approval": "human_approval_queue",
        "deny": "blocked_queue"
    }

    route = route_mapping.get(decision, "error_queue")

    # STEP 5: Generate mock tool output
    mock_output = {
        "tool": "mock_routing_tool",
        "route": route,
        "message": f"Case routed to {route}.",
        "action_performed": False
    }

    # STEP 6: Return workflow result
    return {
        "case_id": str(request.get("case_id", "")),
        "status": "completed",
        "intent": request.get("intent"),
        "requested_action": request.get("requested_action"),
        "role": request.get("role"),
        "decision": decision,
        "route": route,
        "mock_tool_output": mock_output,
        "action_performed": False
    }
