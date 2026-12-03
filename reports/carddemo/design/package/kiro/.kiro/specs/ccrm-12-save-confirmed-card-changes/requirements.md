# Requirements: Save confirmed card changes (CCRM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Credit Card Record Management · Credit Card Record Management · runs as online · risk medium

## Introduction

Card operations users confirm validated card changes with F5 and are told whether they were saved. The save must never happen without F5. It must never overwrite a card someone else changed since it was shown. Every failure, whether the record could not be locked or the update failed, must be reported.

**User story:** As a card operations user, I want to confirm validated changes with F5 and be told whether they were saved, so that the card record is updated safely without overwriting someone else's changes.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C12-N-01**: When the user confirms with F5 and the save succeeds, the system shall record the changes and show 'Changes committed to database'. (restates CCRM-REQ-F-114)
- **CCRM-C12-N-02**: While changes await confirmation, the system shall not save on any action other than F5 and shall keep waiting for confirmation. (restates CCRM-REQ-F-115)
- **CCRM-C12-N-03**: If the card cannot be locked, or the update fails, the system shall show 'Could not lock record for update' or 'Update of record failed' respectively, with 'Changes unsuccessful. Please try again'. (restates CCRM-REQ-F-116, CCRM-REQ-F-117)
- **CCRM-C12-N-04**: If someone else changed the card since it was shown, the system shall not save, shall show the card details again and shall say 'Record changed by some one else. Please review'. (restates CCRM-REQ-N-004)

## Requirements

### Requirement 1: CCRM-REQ-F-114 (business rule)

**Business need (CCRM-C12-N-01):** When the user confirms with F5 and the save succeeds, the system shall record the changes and show 'Changes committed to database'.

**As built today:** While changes are awaiting confirmation (state 'N'), when the user presses F5, the system shall rewrite the card record and, if the rewrite succeeds, set the state to committed ('C') and show 'Changes committed to database'.

#### Acceptance criteria

1. While changes are awaiting confirmation (state 'N'), when the user presses F5, the system shall rewrite the card record and, if the rewrite succeeds, set the state to committed ('C') and show 'Changes committed to database'. (rules CCRM-BR-135)
2. GIVEN State: 'N'; Key pressed: F5; Rewrite result: success WHEN the Card Update screen processes these inputs THEN Card is updated; state 'C'; message 'Changes committed to database'. (CCRM-C12-AC-01; CCRM-BR-135) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: CCRM-REQ-F-115 (legacy interaction)

**Business need (CCRM-C12-N-02):** While changes await confirmation, the system shall not save on any action other than F5 and shall keep waiting for confirmation.

**As built today:** While changes are awaiting confirmation (state 'N'), when the user presses Enter or any key other than F5, the system shall not save and keep waiting for confirmation.

#### Acceptance criteria

1. While changes are awaiting confirmation (state 'N'), when the user presses Enter or any key other than F5, the system shall not save and keep waiting for confirmation. (rules CCRM-BR-136)

### Requirement 3: CCRM-REQ-F-116 (error handling)

**Business need (CCRM-C12-N-03):** If the card cannot be locked, or the update fails, the system shall show 'Could not lock record for update' or 'Update of record failed' respectively, with 'Changes unsuccessful. Please try again'.

**As built today:** If the user confirms with F5 but the card record cannot be locked, then the system shall set the state to 'L' and show 'Could not lock record for update' with the information message 'Changes unsuccessful. Please try again'.

#### Acceptance criteria

1. If the user confirms with F5 but the card record cannot be locked, then the system shall set the state to 'L' and show 'Could not lock record for update' with the information message 'Changes unsuccessful. Please try again'. (rules CCRM-BR-137)
2. GIVEN State: 'N'; Key pressed: F5; Record lock: refused WHEN the Card Update screen processes these inputs THEN State 'L'; messages 'Could not lock record for update' and 'Changes unsuccessful. Please try again'. (CCRM-C12-AC-02; CCRM-BR-137) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: CCRM-REQ-F-117 (error handling)

**Business need (CCRM-C12-N-03):** If the card cannot be locked, or the update fails, the system shall show 'Could not lock record for update' or 'Update of record failed' respectively, with 'Changes unsuccessful. Please try again'.

**As built today:** If the user confirms with F5 and the record is locked but the rewrite fails, then the system shall set the state to 'F' and show 'Update of record failed' with the information message 'Changes unsuccessful. Please try again'.

#### Acceptance criteria

1. If the user confirms with F5 and the record is locked but the rewrite fails, then the system shall set the state to 'F' and show 'Update of record failed' with the information message 'Changes unsuccessful. Please try again'. (rules CCRM-BR-138)
2. GIVEN State: 'N'; Key pressed: F5; Rewrite result: error WHEN the record is locked but the rewrite fails, THE Card Update screen processes these inputs THEN State 'F'; messages 'Update of record failed' and 'Changes unsuccessful. Please try again'. (CCRM-C12-AC-03; CCRM-BR-138) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: CCRM-REQ-N-004 (legacy interaction)

**Business need (CCRM-C12-N-04):** If someone else changed the card since it was shown, the system shall not save, shall show the card details again and shall say 'Record changed by some one else. Please review'.

**As built today:** If the user confirms with F5 but the stored card was changed by someone else since it was shown, then the system shall not save, return to showing the card details (state 'S') and show 'Record changed by some one else. Please review'.

#### Acceptance criteria

1. If the user confirms with F5 but the stored card was changed by someone else since it was shown, then the system shall not save, return to showing the card details (state 'S') and show 'Record changed by some one else. Please review'. (rules CCRM-BR-139)
