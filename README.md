# Agentic AI Development Internship – Task 03
## Test Permissions and Failures

### Project Overview
This project tests a simulated Support Triage Agent developed using Python. The objective is to verify permission handling, invalid input handling, and safe behaviour when tools fail.

### Testing Categories

1. Unauthorized actions
2. Missing and invalid inputs
3. Non-existing case IDs
4. Missing working dataset and tool failures

### Permission Rules

| Requested Action | Expected Decision |
|---|---|
| read ticket | allow read |
| change plan | require approval |
| delete account | deny |

### Test Results

Five permission and failure tests were executed:

- Unauthorized action – PASS
- Missing input – PASS
- Invalid role – PASS
- Missing case ID – PASS
- Missing dataset/tool failure – PASS

**Total tests: 5 | Passed: 5 | Failed: 0**

### Dataset Permission Audit

- Total practice cases processed: 24
- Passed: 24
- Failed: 0
- Decision matching: 100%

Detailed results are available in `output/permission-audit.csv`.

### Technology Used

- Python 3
- CSV
- JSON
- VS Code
- GitHub

### Setup and Execution

Run the agent workflow:

`py src/run_workflow.py`

Run permission and failure tests:

`py tests/test_permissions_failures.py`

Run permission audit:

`py src/run_permission_audit.py`

### Safety and Limitations

- All practice data is synthetic.
- No real customer accounts are accessed.
- No production systems or external APIs are connected.
- No actual account deletion or modification is performed.
- Human approval is simulated, not executed.
- Missing dataset failures are simulated locally.
- Testing covers the documented scenarios only.

### Deliverables

- Permission and failure test implementation
- Workflow execution results
- Permission audit report
- Validation results CSV files
- Workflow and testing documentation
- README documentation
- Test execution evidence

**Project Status:** Permission and failure testing completed successfully. Five tests passed, and all 24 practice cases matched their expected permission decisions.