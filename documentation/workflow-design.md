
# Agent Workflow Design – Task 02

## 1. Project Overview
This project implements a local simulated Support Triage Agent using Python.
It processes fictional support cases and routes them according to predefined permission decisions.

## 2. Workflow Steps
1. Receive a case ID or direct request.
2. Read case details using read_case().
3. Validate input using validate_request().
4. Check permission using check_permission().
5. Select the appropriate mock routing queue.
6. Return the final workflow result.

## 3. Routing Rules

| Decision | Mock Route |
|---|---|
| allow read | read_only_queue |
| require approval | human_approval_queue |
| deny | blocked_queue |
| invalid request | error_queue |

## 4. Mock Tool Output
The mock_routing_tool returns:
- Tool name
- Selected route
- Routing message
- Action performed status

No actual customer operation is executed.

## 5. Validation
Four workflow validation tests were executed:
- Normal input
- Missing input
- Invalid role
- Unsupported action

## 6. Assumptions
- All practice records are synthetic.
- Routing uses predefined decision rules.
- Human approval is only indicated, not executed.
- User roles are validated but separate role-based permissions are not implemented.

## 7. Limitations
- No external APIs or production systems.
- No real customer accounts.
- Mock routing only.
- No actual approval or account modification.

## 8. Execution
Run the workflow:

py src/run_workflow.py

Run validation tests:

py tests/test_workflow.py
