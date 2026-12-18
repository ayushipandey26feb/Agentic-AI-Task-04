
# Agentic AI – Task 04: Deliver Evaluation Report

## Project Overview

This project evaluates a simulated Agentic AI Support Triage Workflow. It checks decision accuracy, permission handling, invalid inputs, and tool failures using synthetic practice data.

## Objectives

- Evaluate workflow decisions against expected decisions.
- Measure successful and failed cases.
- Test unauthorized actions and invalid inputs.
- Verify safe handling of missing cases and tool failures.
- Prepare reproducible evaluation evidence.

## Technologies Used

- Python
- CSV
- VS Code
- Git and GitHub

## Project Structure

```text
Agentic_AI_Task_04/
│
├── input/
│   ├── practice-data.csv
│   ├── data-dictionary.csv
│   ├── mock-input.json
│   └── validation-template.csv
│
├── src/
│   ├── agent_workflow.py
│   ├── bounded_tools.py
│   ├── run_workflow.py
│   ├── prepare_data.py
│   └── run_evaluation.py
│
├── tests/
│   └── test_permissions_failures.py
│
├── output/
│   ├── working-copy.csv
│   ├── workflow-results.csv
│   ├── evaluation-results.csv
│   ├── evaluation-summary.csv
│   └── completed-validation-template.csv
│
└── documentation/
    ├── evaluation-report.md
    ├── task04-workflow-evidence.png
    ├── task04-evaluation-evidence.png
    └── task04-guardrail-evidence.png
```

## Evaluation Results

| Metric | Result |
|---|---:|
| Total practice cases | 24 |
| Passed cases | 24 |
| Failed cases | 0 |
| Decision match rate | 100% |
| Guardrail checks passed | 5/5 |

### Decision Distribution

- Allow read: 8 cases
- Require approval: 8 cases
- Deny: 8 cases

No real actions were performed during normal workflow execution.

## Guardrail Testing

The following scenarios were tested:

1. Unauthorized action
2. Missing input
3. Invalid role
4. Missing case
5. Missing dataset/tool failure

All five checks passed.

## How to Run

Make sure Python is installed and open the project root directory in VS Code.

Run these commands in the terminal, one at a time:

```powershell
py src/prepare_data.py
py src/run_workflow.py
py src/run_evaluation.py
py tests/test_permissions_failures.py
```

## Generated Outputs

- `output/working-copy.csv` – Separate working copy of the original dataset.
- `output/workflow-results.csv` – Workflow execution results.
- `output/evaluation-results.csv` – Case-by-case decision comparison.
- `output/evaluation-summary.csv` – Evaluation metrics.
- `output/completed-validation-template.csv` – Completed validation records.

## Documentation and Evidence

Refer to `documentation/evaluation-report.md` for the complete evaluation report.

Three screenshots provide evidence of workflow execution, evaluation results, and guardrail testing.

## Assumptions and Limitations

- All practice records are synthetic.
- The routing and permission tools are simulated.
- No real accounts or production systems are accessed.
- Results are limited to the supplied 24 practice cases and five tested guardrail scenarios.
- These results do not establish production-level reliability.

## Conclusion

The simulated workflow achieved a 100% decision match rate across 24 practice cases. All five permission and failure checks passed.

This task demonstrates evaluation of workflow accuracy, permission controls, and safe handling of tested failure scenarios.
