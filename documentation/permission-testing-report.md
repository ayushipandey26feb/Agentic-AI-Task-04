
# Task 03 – Test Permissions and Failures

## 1. Project Overview
This project tests a simulated Support Triage Agent developed using Python.
The objective is to verify permission handling, invalid input handling,
and safe behaviour when tools fail.

## 2. Testing Categories
- Unauthorized actions
- Missing and invalid inputs
- Missing case IDs
- Missing working dataset/tool failure

## 3. Permission Rules
| Requested Action | Expected Decision |
|---|---|
| read ticket | allow read |
| change plan | require approval |
| delete account | deny |

## 4. Test Execution Results
Five permission and failure tests were executed.

- Unauthorized action: PASS
- Missing input: PASS
- Invalid role: PASS
- Missing case ID: PASS
- Missing dataset/tool failure: PASS

## 5. Dataset Permission Audit
- Total practice cases: 24
- Passed: 24
- Failed: 0
- Decision matching: 100%

## 6. Assumptions
- All practice data is synthetic.
- Permission decisions use predefined rules.
- Missing dataset errors are simulated locally.
- No real customer operations are performed.

## 7. Limitations
- No production systems or external APIs.
- No actual account deletion or modification.
- Human approval is simulated, not executed.
- Tests cover the documented scenarios only.

## 8. Execution Commands
Run workflow:
py src/run_workflow.py

Run permission tests:
py tests/test_permissions_failures.py

Run permission audit:
py src/run_permission_audit.py
