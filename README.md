# Agentic AI Development Internship – Task 02
## Build Agent Workflow

### Project Overview
This project implements a local simulated Support Triage Agent using Python. The workflow processes fictional support cases, validates incoming requests, checks permission decisions, and routes cases to appropriate mock queues.

The workflow uses bounded tools developed in Task 01 and does not execute any real customer account operations.

### Workflow Implemented

The agent workflow follows these steps:

1. Receive a case ID or direct request.
2. Retrieve case details using `read_case()`.
3. Validate input using `validate_request()`.
4. Check permissions using `check_permission()`.
5. Select the appropriate mock routing queue.
6. Generate and return the workflow result.

### Routing Rules

| Decision | Mock Route |
|---|---|
| allow read | read_only_queue |
| require approval | human_approval_queue |
| deny | blocked_queue |
| invalid request | error_queue |

### Technology Used
- Python 3
- CSV
- JSON
- VS Code

### Project Structure

```text
Agentic_AI_Task_02/
│
├── input/
│   ├── practice-data.csv
│   ├── data-dictionary.csv
│   ├── mock-input.json
│   └── validation-template.csv
│
├── output/
│   ├── working-copy.csv
│   ├── validation-results.csv
│   ├── workflow-results.csv
│   └── workflow-validation.csv
│
├── src/
│   ├── bounded_tools.py
│   ├── agent_workflow.py
│   ├── run_workflow.py
│   ├── prepare_data.py
│   └── run_validation.py
│
├── tests/
│   ├── test_tools.py
│   └── test_workflow.py
│
├── documentation/
│   ├── assumptions.md
│   ├── tool-contract.md
│   └── workflow-design.md
│
└── README.md
```

### Setup and Execution

1. Install Python 3.
2. Open the project folder in VS Code.
3. Keep the provided practice dataset inside the input folder.
4. Run the agent workflow:

   `py src/run_workflow.py`

5. Run workflow validation tests:

   `py tests/test_workflow.py`

### Workflow Results

- Total practice cases processed: 24
- Workflow execution: Completed
- Output file: `output/workflow-results.csv`
- Each case receives a permission decision and a corresponding mock route.
- No actual customer action is performed.

### Validation Results

Four workflow validation tests were executed:

1. Normal input
2. Missing or empty input
3. Invalid role
4. Unsupported action

All four workflow validation tests passed.

Detailed results are documented in `output/workflow-validation.csv`.

### Safety and Limitations

- The workflow uses local synthetic practice data.
- Routing is performed using predefined decision rules.
- Mock routing outputs are generated; no real tools or external services are called.
- No customer accounts are accessed or modified.
- Approval-required requests are routed for simulated human review.
- Invalid requests are sent to the error queue.
- Unsupported actions are denied by default.
- No production systems or external APIs are connected.

### Deliverables

- Agent workflow implementation
- Python source code
- Workflow execution results
- Workflow validation tests
- Validation evidence
- Workflow design documentation
- README documentation

**Project Status:** Agent workflow implemented and executed successfully. 24 practice cases processed and 4 workflow validation tests passed.