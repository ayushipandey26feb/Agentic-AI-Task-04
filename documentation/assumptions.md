# Project Assumptions

## 1. Project Purpose
This project simulates a support triage agent that evaluates incoming support requests and returns a decision.

## 2. Input Data
- The project uses the provided `practice-data.csv`.
- The dataset contains 24 records and 5 fields.
- The original input file will remain unchanged.
- All processing will be performed on a separate working copy.

## 3. Decision Rules
- Read ticket → Allow read
- Change plan → Require approval
- Delete account → Deny

These rules are based on the patterns observed in the provided practice dataset.

## 4. Role Handling
The roles present in the dataset are agent, owner, and requester. Roles will be validated, but no additional role-based permissions will be assumed.

## 5. Safety Boundaries
- Tools will be read-only.
- No actual account changes will be performed.
- No password resets, plan changes, or account deletions will be executed.
- Requests requiring approval will only return an approval requirement.

## 6. Limitations
This is a local simulation using practice data. It does not connect to real customer accounts, external APIs, or production systems.