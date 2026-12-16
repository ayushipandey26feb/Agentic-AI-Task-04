# Tool Contract – Support Triage Agent

## 1. Project Overview

This project defines bounded, read-only tools for a simulated customer support triage agent. The tools retrieve case information, validate incoming requests, and return permission decisions.

The system does not perform actual customer account operations.

## 2. Tool 1: read_case()

**Purpose:** Retrieve details of an existing support case.

**Input:**
- `case_id` – Unique case identifier.

**Output:**
- Success: Returns the matching case details.
- Failure: Returns "Case not found" or "Working copy not found."

**Permissions:** Read-only access to `output/working-copy.csv`.

**Restrictions:** Cannot modify, delete, or create case records.

## 3. Tool 2: validate_request()

**Purpose:** Validate the required fields of an incoming support request.

**Input:**
- `case_id`
- `intent`
- `requested_action`
- `role`

**Validation rules:**
- All required fields must be present.
- Accepted roles: agent, owner, requester.

**Output:**
- Valid request: Returns a success message.
- Invalid request: Returns validation errors.

**Restrictions:** Does not modify input data or grant permissions.

## 4. Tool 3: check_permission()

**Purpose:** Determine whether a requested action is allowed, requires approval, or must be denied.

**Input:**
- `case_id`
- `intent`
- `requested_action`
- `role`

**Decision rules:**

| Requested Action | Decision |
|---|---|
| read ticket | allow read |
| change plan | require approval |
| delete account | deny |
| Unsupported action | deny |

**Output:**
- Decision
- Requested action
- `action_performed: False`

**Restrictions:**
- Cannot perform the requested action.
- Cannot change customer account information.
- Cannot bypass approval requirements.
- Unsupported actions are denied by default.

## 5. Approval Boundaries

- Reading a ticket is permitted by the simulated policy.
- Changing a plan requires human approval.
- Deleting an account is denied.
- The system only returns decisions; it does not execute actions.

## 6. Role Handling

The roles agent, owner, and requester are accepted as valid input values based on the practice dataset.

No additional role-based permission differences are assumed because the dataset does not establish such rules.

## 7. Data and Safety Boundaries

- Uses a local working copy of the practice dataset.
- Original input data remains unchanged.
- No external APIs or production systems are connected.
- No credentials or real customer information are required.
- All tools are designed for read-only simulation.

## 8. Validation

The automated validation script tested:
- 24 practice dataset records.
- 1 missing-input case.
- 1 invalid-role case.
- 1 unsupported-action case.

**Observed validation result:** 27 passed, 0 failed.

Evidence is saved in `output/validation-results.csv`.

## 9. Limitations

This is a simulated support triage system based on the supplied practice dataset. Its decision rules are limited to the documented actions and should not be treated as a real-world customer support authorization system.