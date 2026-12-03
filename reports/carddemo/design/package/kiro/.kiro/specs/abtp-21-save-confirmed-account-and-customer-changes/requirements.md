# Requirements: Save confirmed account and customer changes (ABTP-C21)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk medium

## Introduction

Saves validated account and customer changes together, only when the operator confirms with F5, and only if nobody else changed either record in the meantime. It serves account maintenance operators and keeps the account and customer master data consistent. It must never save one record without the other or overwrite another user's change.

**User story:** As an account maintenance operator, I want validated changes saved to the account and customer records together only when I confirm with F5, so that both records stay consistent and other users' changes are not overwritten.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C21-N-01**: The system shall save the account and its customer together as one unit of work when the operator confirms with F5, so either both are updated or neither is. (restates ABTP-REQ-F-172, ABTP-REQ-F-176, ABTP-REQ-F-177)
- **ABTP-C21-N-02**: The system shall not save, and shall show 'Record changed by some one else. Please review' and the current details, when the account or customer changed since it was shown. (restates ABTP-REQ-F-175)
- **ABTP-C21-N-03**: The system shall tell the operator 'Changes unsuccessful. Please try again' with the reason ('Could not lock account record for update' or 'Update of record failed') when the account cannot be locked or the save fails. (restates ABTP-REQ-F-173, ABTP-REQ-F-176, ABTP-REQ-F-177, ABTP-REQ-F-178)
- **ABTP-C21-N-04**: The system shall show 'Could not lock customer record for update', and save nothing, when the customer cannot be locked, marking the update as done rather than failed. (restates ABTP-REQ-F-174)
- **ABTP-C21-N-05**: The system shall confirm a successful save with 'Changes committed to database'. (restates ABTP-REQ-F-179)

## Requirements

### Requirement 1: ABTP-REQ-F-172 (business rule)

**Business need (ABTP-C21-N-01):** The system shall save the account and its customer together as one unit of work when the operator confirms with F5, so either both are updated or neither is.

**As built today:** When the operator presses F5 while validated changes await confirmation, the system shall lock the account record and then the customer record, and rewrite the account and then the customer as one unit of work.

#### Acceptance criteria

1. When the operator presses F5 while validated changes await confirmation, the system shall lock the account record and then the customer record, and rewrite the account and then the customer as one unit of work. (rules ABTP-BR-195)
2. GIVEN account: 00000012345; customer: 000000100; key: F5 WHEN the account update processes these inputs THEN Both records are rewritten and the update is reported as done (state 'C') (ABTP-C21-AC-01; ABTP-BR-195) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: ABTP-REQ-F-173 (error handling)

**Business need (ABTP-C21-N-03):** The system shall tell the operator 'Changes unsuccessful. Please try again' with the reason ('Could not lock account record for update' or 'Update of record failed') when the account cannot be locked or the save fails.

**As built today:** If the account record cannot be locked for update, then the system shall show 'Could not lock account record for update', write nothing and mark the update failed (state 'L').

#### Acceptance criteria

1. If the account record cannot be locked for update, then the system shall show 'Could not lock account record for update', write nothing and mark the update failed (state 'L'). (rules ABTP-BR-196)
2. GIVEN account lock: fails WHEN the account update processes these inputs THEN Message 'Could not lock account record for update'; nothing is written (ABTP-C21-AC-02; ABTP-BR-196)

### Requirement 3: ABTP-REQ-F-174 (error handling)

**Business need (ABTP-C21-N-04):** The system shall show 'Could not lock customer record for update', and save nothing, when the customer cannot be locked, marking the update as done rather than failed.

**As built today:** If the customer record cannot be locked for update, then the system shall show 'Could not lock customer record for update' and write nothing, but mark the update as done (state 'C') instead of failed.

#### Acceptance criteria

1. If the customer record cannot be locked for update, then the system shall show 'Could not lock customer record for update' and write nothing, but mark the update as done (state 'C') instead of failed. (rules ABTP-BR-197)
2. GIVEN account lock: succeeds; customer lock: fails WHEN the account update processes these inputs THEN Message 'Could not lock customer record for update'; nothing is written; the screen is treated as a completed update (ABTP-C21-AC-03; ABTP-BR-197)

### Requirement 4: ABTP-REQ-F-175 (error handling)

**Business need (ABTP-C21-N-02):** The system shall not save, and shall show 'Record changed by some one else. Please review' and the current details, when the account or customer changed since it was shown.

**As built today:** If the locked account or customer record differs from the values first fetched, then the system shall not save, show 'Record changed by some one else. Please review' and return to show-details ('S').

#### Acceptance criteria

1. If the locked account or customer record differs from the values first fetched, then the system shall not save, show 'Record changed by some one else. Please review' and return to show-details ('S'). (rules ABTP-BR-198, ABTP-BR-199)
2. GIVEN credit limit on file at save: changed by another user since fetch WHEN the account update processes these inputs THEN Message 'Record changed by some one else. Please review'; no rewrite (ABTP-C21-AC-04; ABTP-BR-198)

### Requirement 5: ABTP-REQ-F-176 (error handling)

**Business need (ABTP-C21-N-01, ABTP-C21-N-03):** The system shall save the account and its customer together as one unit of work when the operator confirms with F5, so either both are updated or neither is. The system shall tell the operator 'Changes unsuccessful. Please try again' with the reason ('Could not lock account record for update' or 'Update of record failed') when the account cannot be locked or the save fails.

**As built today:** If the account rewrite fails, then the system shall show 'Update of record failed', skip the customer rewrite and mark the update failed (state 'F').

#### Acceptance criteria

1. If the account rewrite fails, then the system shall show 'Update of record failed', skip the customer rewrite and mark the update failed (state 'F'). (rules ABTP-BR-200)
2. GIVEN account rewrite: fails WHEN the account update processes these inputs THEN Message 'Update of record failed'; the customer is not rewritten (ABTP-C21-AC-05; ABTP-BR-200)

### Requirement 6: ABTP-REQ-F-177 (error handling)

**Business need (ABTP-C21-N-01, ABTP-C21-N-03):** The system shall save the account and its customer together as one unit of work when the operator confirms with F5, so either both are updated or neither is. The system shall tell the operator 'Changes unsuccessful. Please try again' with the reason ('Could not lock account record for update' or 'Update of record failed') when the account cannot be locked or the save fails.

**As built today:** If the customer rewrite fails after the account was rewritten, then the system shall show 'Update of record failed', roll back the account rewrite and mark the update failed (state 'F').

#### Acceptance criteria

1. If the customer rewrite fails after the account was rewritten, then the system shall show 'Update of record failed', roll back the account rewrite and mark the update failed (state 'F'). (rules ABTP-BR-201)
2. GIVEN account rewrite: succeeds; customer rewrite: fails WHEN the account update processes these inputs THEN Message 'Update of record failed'; the account change is rolled back (ABTP-C21-AC-06; ABTP-BR-201)

### Requirement 7: ABTP-REQ-F-178 (error handling)

**Business need (ABTP-C21-N-03):** The system shall tell the operator 'Changes unsuccessful. Please try again' with the reason ('Could not lock account record for update' or 'Update of record failed') when the account cannot be locked or the save fails.

**As built today:** If the account record cannot be locked (state 'L') or the update fails (state 'F') after the operator presses F5, then the system shall show 'Changes unsuccessful. Please try again' with the reason, such as 'Could not lock account record for update' or 'Update of record failed'.

#### Acceptance criteria

1. If the account record cannot be locked (state 'L') or the update fails (state 'F') after the operator presses F5, then the system shall show 'Changes unsuccessful. Please try again' with the reason, such as 'Could not lock account record for update' or 'Update of record failed'. (rules ABTP-BR-202)
2. GIVEN state: N; key: F5; account record: held by another user WHEN the account update processes these inputs THEN 'Changes unsuccessful. Please try again'; error 'Could not lock account record for update' (ABTP-C21-AC-07; ABTP-BR-202) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: ABTP-REQ-F-179 (business rule)

**Business need (ABTP-C21-N-05):** The system shall confirm a successful save with 'Changes committed to database'.

**As built today:** When the operator presses F5 to confirm and the save hits none of the lock, changed-record or rewrite failures, the system shall mark the change done (state 'C') and show 'Changes committed to database'.

#### Acceptance criteria

1. When the operator presses F5 to confirm and the save hits none of the lock, changed-record or rewrite failures, the system shall mark the change done (state 'C') and show 'Changes committed to database'. (rules ABTP-BR-203)
2. GIVEN state: N; key: F5; save: succeeds WHEN the account update processes these inputs THEN 'Changes committed to database' (ABTP-C21-AC-08; ABTP-BR-203) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
