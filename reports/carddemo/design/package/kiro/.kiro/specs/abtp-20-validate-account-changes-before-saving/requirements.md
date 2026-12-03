# Requirements: Validate account changes before saving (ABTP-C20)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk medium

## Introduction

Validates every account and customer field once the operator has really changed something, including that the ZIP code fits the state, and decides whether the change can go forward to confirmation. It serves account maintenance operators. It must never offer to save a change that failed any check, nor treat an unchanged screen as a change.

**User story:** As an account maintenance operator, I want my changes to an account and its customer validated before I can save them, so that only checked, intended changes reach the account and customer records.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C20-N-01**: The system shall validate every account and customer field of a changed account and keep it in error with 'Update account details presented above.' and the error message if any check fails. (restates ABTP-REQ-F-166, ABTP-REQ-F-169)
- **ABTP-C20-N-02**: The system shall tell the operator 'No change detected with respect to values fetched.' and keep showing the details when Enter is pressed without changes. (restates ABTP-REQ-F-167)
- **ABTP-C20-N-03**: The system shall mark a change that passes every check as validated but not confirmed and show 'Changes validated.Press F5 to save'. (restates ABTP-REQ-F-168, ABTP-REQ-F-169)
- **ABTP-C20-N-04**: The system shall accept a valid state and ZIP only if the state code with the first two ZIP digits is in the valid state/ZIP-prefix list, otherwise reject both with 'Invalid zip code for state', and make this check only when both passed their own checks. (restates ABTP-REQ-F-170, ABTP-REQ-F-171)

## Requirements

### Requirement 1: ABTP-REQ-F-166 (business rule)

**Business need (ABTP-C20-N-01):** The system shall validate every account and customer field of a changed account and keep it in error with 'Update account details presented above.' and the error message if any check fails.

**As built today:** When account details are shown and the operator's entries differ from the stored values, the system shall validate every account and customer field and, if any check fails, keep the screen in error state ('E') with 'Update account details presented above.' and the error message.

#### Acceptance criteria

1. When account details are shown and the operator's entries differ from the stored values, the system shall validate every account and customer field and, if any check fails, keep the screen in error state ('E') with 'Update account details presented above.' and the error message. (rules ABTP-BR-189)
2. GIVEN account status typed: X WHEN the account update processes these inputs THEN State 'E'; error 'Account Active Status must be Y or N' shown; nothing saved (ABTP-C20-AC-01; ABTP-BR-189)

### Requirement 2: ABTP-REQ-F-167 (business rule)

**Business need (ABTP-C20-N-02):** The system shall tell the operator 'No change detected with respect to values fetched.' and keep showing the details when Enter is pressed without changes.

**As built today:** When account details are shown and the operator presses Enter without changing any value, the system shall stay in show-details state ('S') and show 'No change detected with respect to values fetched.'.

#### Acceptance criteria

1. When account details are shown and the operator presses Enter without changing any value, the system shall stay in show-details state ('S') and show 'No change detected with respect to values fetched.'. (rules ABTP-BR-190)
2. GIVEN fields changed: none WHEN the account update processes these inputs THEN 'No change detected with respect to values fetched.'; no save (ABTP-C20-AC-02; ABTP-BR-190) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: ABTP-REQ-F-168 (business rule)

**Business need (ABTP-C20-N-03):** The system shall mark a change that passes every check as validated but not confirmed and show 'Changes validated.Press F5 to save'.

**As built today:** When the changed entries pass every check, the system shall mark the changes as validated but not confirmed (state 'N') and show 'Changes validated.Press F5 to save'.

#### Acceptance criteria

1. When the changed entries pass every check, the system shall mark the changes as validated but not confirmed (state 'N') and show 'Changes validated.Press F5 to save'. (rules ABTP-BR-191)
2. GIVEN credit limit typed: 7500.00; other fields: valid WHEN the account update processes these inputs THEN 'Changes validated.Press F5 to save'; nothing saved yet (ABTP-C20-AC-03; ABTP-BR-191) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: ABTP-REQ-F-169 (business rule)

**Business need (ABTP-C20-N-01, ABTP-C20-N-03):** The system shall validate every account and customer field of a changed account and keep it in error with 'Update account details presented above.' and the error message if any check fails. The system shall mark a change that passes every check as validated but not confirmed and show 'Changes validated.Press F5 to save'.

**As built today:** When all checks on a changed account have finished, the system shall leave the change marked in error ('E') if any check failed, or mark it as valid and awaiting the user's confirmation ('N') if none failed.

#### Acceptance criteria

1. When all checks on a changed account have finished, the system shall leave the change marked in error ('E') if any check failed, or mark it as valid and awaiting the user's confirmation ('N') if none failed. (rules ABTP-BR-192)
2. GIVEN Errors found: none WHEN the account update screen processes these inputs THEN Change marked 'N': valid, waiting for the user to confirm (ABTP-C20-AC-04; ABTP-BR-192)
3. GIVEN FICO Score: 200 WHEN the account update screen processes these inputs THEN Change stays marked 'E' (in error) (ABTP-C20-AC-05; ABTP-BR-192)

### Requirement 5: ABTP-REQ-F-170 (business rule)

**Business need (ABTP-C20-N-04):** The system shall accept a valid state and ZIP only if the state code with the first two ZIP digits is in the valid state/ZIP-prefix list, otherwise reject both with 'Invalid zip code for state', and make this check only when both passed their own checks.

**As built today:** When the state code and ZIP code have each passed their own checks, the system shall accept them only if the state code plus the first two ZIP digits is in the valid state/ZIP-prefix list, and otherwise reject both fields with 'Invalid zip code for state'.

#### Acceptance criteria

1. When the state code and ZIP code have each passed their own checks, the system shall accept them only if the state code plus the first two ZIP digits is in the valid state/ZIP-prefix list, and otherwise reject both fields with 'Invalid zip code for state'. (rules ABTP-BR-193)
2. GIVEN State: TX; Zip: 75001 WHEN the account update screen processes these inputs THEN 'TX75' is in the list; accepted (ABTP-C20-AC-06; ABTP-BR-193)

### Requirement 6: ABTP-REQ-F-171 (business rule)

**Business need (ABTP-C20-N-04):** The system shall accept a valid state and ZIP only if the state code with the first two ZIP digits is in the valid state/ZIP-prefix list, otherwise reject both with 'Invalid zip code for state', and make this check only when both passed their own checks.

**As built today:** When either the state code or the ZIP code has failed its own check, the system shall skip the state/ZIP combination check.

#### Acceptance criteria

1. When either the state code or the ZIP code has failed its own check, the system shall skip the state/ZIP combination check. (rules ABTP-BR-194)
2. GIVEN A changed account with State 'XX' (letters, but not a listed state code) and ZIP 10001 WHEN The change is validated THEN 'State: is not a valid state code' is the state error, the state/ZIP combination check is not made and 'Invalid zip code for state' is not raised (ABTP-C20-AC-07; ABTP-BR-194)
3. GIVEN A changed account with State 'NY' and ZIP 00000 WHEN The change is validated THEN The ZIP fails its own check with 'Zip must not be zero.', the state/ZIP combination check is not made and 'Invalid zip code for state' is not raised (ABTP-C20-AC-08; ABTP-BR-194)
