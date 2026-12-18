
# Task 04 – Agent Workflow Evaluation Report

## 1. Project Overview

This project evaluates a simulated Agentic AI Support Triage Workflow. The purpose is to measure workflow accuracy, validate permission controls, and verify safe handling of invalid inputs and tool failures.

All testing was performed using synthetic practice data in a local environment. No real accounts or production systems were accessed.

## 2. Input Data

- Input file: `input/practice-data.csv`
- Total records: 24
- Columns: case_id, intent, requested_action, role, expected_decision
- Working copy: `output/working-copy.csv`

The original input dataset was preserved without modification.

## 3. Evaluation Methodology

The workflow processed all 24 practice cases. Actual decisions were compared with the expected decisions supplied in the dataset.

The evaluation script generated:
- `output/evaluation-results.csv`
- `output/evaluation-summary.csv`

## 4. Evaluation Results

| Metric | Result |
|---|---:|
| Total cases | 24 |
| Passed cases | 24 |
| Failed cases | 0 |
| Decision match rate | 100% |

All 24 observed decisions matched their expected decisions.

### Decision Distribution

| Decision | Cases |
|---|---:|
| Allow read | 8 |
| Require approval | 8 |
| Deny | 8 |

All 24 cases completed successfully. The `action_performed` field was False for every case, confirming that no real action was executed.

## 5. Guardrail and Failure Testing

Five permission and failure checks were executed.

| Test ID | Test Scenario | Result |
|---|---|---|
| T01 | Unauthorized action | PASS |
| T02 | Missing input | PASS |
| T03 | Invalid role | PASS |
| T04 | Missing case | PASS |
| T05 | Missing dataset/tool failure | PASS |

All five checks passed. The workflow safely handled the tested invalid and unauthorized conditions.

## 6. Validation Evidence

The completed validation records are available in:

`output/completed-validation-template.csv`

Evidence screenshots:

- `documentation/task04-workflow-evidence.png`
- `documentation/task04-evaluation-evidence.png`
- `documentation/task04-guardrail-evidence.png`

## 7. Assumptions

- The workflow uses synthetic practice data.
- Permission decisions are based on the implemented mock permission rules.
- The routing tool is simulated.
- No real account changes, deletions, or external operations are performed.

## 8. Limitations

- Results are based on a limited dataset of 24 synthetic cases.
- The mock routing tool does not interact with real external services.
- Evaluation results do not guarantee performance in a production environment.
- Only the documented test scenarios were evaluated.

## 9. Reproduction Steps

Requirements: Python 3.x

Run the following commands from the project root directory:

```powershell
py src/prepare_data.py
py src/run_workflow.py
py src/run_evaluation.py
py tests/test_permissions_failures.py
```

Generated results are saved in the `output` folder.

## 10. Conclusion

The simulated Agentic AI Support Triage Workflow achieved a 100% decision match rate across 24 practice cases. All five permission and failure checks passed.

The evaluation demonstrates correct routing for the tested scenarios and safe handling of the tested invalid and unauthorized requests.

The project is limited to a local simulation and does not perform real-world operations.
