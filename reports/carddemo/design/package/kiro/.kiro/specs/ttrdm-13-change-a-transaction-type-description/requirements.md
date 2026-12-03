# Requirements: Change a transaction type description (TTRDM-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Type Reference Maintenance · Transaction Type Reference Data Maintenance · runs as online · risk medium

## Introduction

Lets an administrator change the description of an existing transaction type. The change is checked first and saved only after the administrator confirms it. Nothing is saved without that confirmation, and an update that fails must never be reported as saved.

**User story:** As an administrator, I want to change the description of a transaction type and confirm it before it is saved, so that the reference data stays current without accidental changes.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C13-N-01**: The system shall tell the administrator 'No change detected with respect to values fetched.' when the submitted code and description match the stored ones, ignoring upper/lower case and leading or trailing spaces, and shall offer no save. (restates TTRDM-REQ-F-107)
- **TTRDM-C13-N-02**: The system shall accept a changed transaction type description only when one is supplied, with surrounding spaces removed, and is no longer than 50 characters. A blank description or '*' counts as not supplied. (restates TTRDM-REQ-F-108, TTRDM-REQ-F-109)
- **TTRDM-C13-N-03**: The system shall hold a validated change until the administrator explicitly confirms it, prompting 'Changes validated.Press F5 to save' and keeping it on hold, without checking it again, until the administrator confirms or cancels. (restates TTRDM-REQ-F-110, TTRDM-REQ-F-111)
- **TTRDM-C13-N-04**: The system shall save the new description of the transaction type when the administrator confirms the change, and report 'Changes committed to database'. (restates TTRDM-REQ-F-112)
- **TTRDM-C13-N-05**: The system shall leave the stored transaction type unchanged when a confirmed update cannot be saved, and tell the administrator why: 'Could not lock record for update' when another user holds the record, otherwise the database error, with 'Changes unsuccessful'. (restates TTRDM-REQ-F-113, TTRDM-REQ-F-114)
- **TTRDM-C13-N-06**: The system shall let the administrator cancel a pending save or delete and return to the transaction type's stored details. (restates TTRDM-REQ-F-115)

## Requirements

### Requirement 1: TTRDM-REQ-F-107 (business rule)

**Business need (TTRDM-C13-N-01):** The system shall tell the administrator 'No change detected with respect to values fetched.' when the submitted code and description match the stored ones, ignoring upper/lower case and leading or trailing spaces, and shall offer no save.

**As built today:** While a transaction type's details are shown (state 'S'), when the administrator submits a code and description equal to the stored ones, ignoring upper/lower case and leading or trailing spaces, the system shall show 'No change detected with respect to values fetched.', skip the description checks, and stay on the shown details without offering a save.

#### Acceptance criteria

1. While a transaction type's details are shown (state 'S'), when the administrator submits a code and description equal to the stored ones, ignoring upper/lower case and leading or trailing spaces, the system shall show 'No change detected with respect to values fetched.', skip the description checks, and stay on the shown details without offering a save. (rules TTRDM-BR-133)
2. GIVEN Stored description: Purchase; Submitted description: PURCHASE WHEN the Transaction Type Maintenance screen processes these inputs THEN Message 'No change detected with respect to values fetched.'; details stay shown and no save is offered. (TTRDM-C13-AC-01; TTRDM-BR-133)
3. GIVEN Stored description: Purchase; Submitted description: " Purchase " WHEN the Transaction Type Maintenance screen processes these inputs THEN Message 'No change detected with respect to values fetched.' (TTRDM-C13-AC-02; TTRDM-BR-133)

### Requirement 2: TTRDM-REQ-F-108 (design note)

**Business need (TTRDM-C13-N-02):** The system shall accept a changed transaction type description only when one is supplied, with surrounding spaces removed, and is no longer than 50 characters. A blank description or '*' counts as not supplied.

**As built today:** When the administrator enters a description of '*' or leaves it blank, the system shall treat the description as not supplied, and shall take any other entry with leading and trailing spaces removed.

#### Acceptance criteria

1. When the administrator enters a description of '*' or leaves it blank, the system shall treat the description as not supplied, and shall take any other entry with leading and trailing spaces removed. (rules TTRDM-BR-134)
2. GIVEN Description entered: '*' WHEN the transaction type maintenance screen processes these inputs THEN The description is treated as not supplied. (TTRDM-C13-AC-03; TTRDM-BR-134)

### Requirement 3: TTRDM-REQ-F-109 (business rule)

**Business need (TTRDM-C13-N-02):** The system shall accept a changed transaction type description only when one is supplied, with surrounding spaces removed, and is no longer than 50 characters. A blank description or '*' counts as not supplied.

**As built today:** When the submitted code or description differs from the stored one other than in case or surrounding spaces and no other message is already pending, the system shall treat it as a change and check that the description is supplied and up to 50 characters.

#### Acceptance criteria

1. When the submitted code or description differs from the stored one other than in case or surrounding spaces and no other message is already pending, the system shall treat it as a change and check that the description is supplied and up to 50 characters. (rules TTRDM-BR-135)
2. GIVEN Stored description: Purchase; Submitted description: Purchase - POS WHEN the Transaction Type Maintenance screen processes these inputs THEN Change accepted after checks; message 'Changes validated.Press F5 to save'. (TTRDM-C13-AC-04; TTRDM-BR-135) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: TTRDM-REQ-F-110 (business rule)

**Business need (TTRDM-C13-N-03):** The system shall hold a validated change until the administrator explicitly confirms it, prompting 'Changes validated.Press F5 to save' and keeping it on hold, without checking it again, until the administrator confirms or cancels.

**As built today:** While transaction type details are shown, when the entered values pass validation, differ from the fetched values and no invalid-key message is pending, the system shall move to awaiting confirmation (state 'N') and show 'Changes validated.Press F5 to save'.

#### Acceptance criteria

1. While transaction type details are shown, when the entered values pass validation, differ from the fetched values and no invalid-key message is pending, the system shall move to awaiting confirmation (state 'N') and show 'Changes validated.Press F5 to save'. (rules TTRDM-BR-135, TTRDM-BR-136)
2. GIVEN Stored description: Purchase; Submitted description: Purchase - POS WHEN the Transaction Type Maintenance screen processes these inputs THEN Change accepted after checks; message 'Changes validated.Press F5 to save'. (TTRDM-C13-AC-04; TTRDM-BR-135) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Fetched description for type '42': Fee; Entered description: Fee Reversal WHEN the Transaction Type Maintenance screen processes these inputs THEN State becomes 'N' and the screen shows 'Changes validated.Press F5 to save'. (TTRDM-C13-AC-05; TTRDM-BR-136) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Fetched description: Fee; Entered description: Fee WHEN the Transaction Type Maintenance screen processes these inputs THEN No confirmation prompt; the change is not readied for saving. (TTRDM-C13-AC-06; TTRDM-BR-136) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: TTRDM-REQ-F-111 (business rule)

**Business need (TTRDM-C13-N-03):** The system shall hold a validated change until the administrator explicitly confirms it, prompting 'Changes validated.Press F5 to save' and keeping it on hold, without checking it again, until the administrator confirms or cancels.

**As built today:** While validated changes are waiting for confirmation (state 'N'), when the screen is submitted again with Enter instead of F5 or F12, the system shall skip the description checks (clearing their error flags), keep the changes waiting for F5 and show 'Changes validated.Press F5 to save' again.

#### Acceptance criteria

1. While validated changes are waiting for confirmation (state 'N'), when the screen is submitted again with Enter instead of F5 or F12, the system shall skip the description checks (clearing their error flags), keep the changes waiting for F5 and show 'Changes validated.Press F5 to save' again. (rules TTRDM-BR-137, TTRDM-BR-138)
2. GIVEN Screen message: 'Changes validated.Press F5 to save'; Key pressed: Enter WHEN the Transaction Type Maintenance screen processes these inputs THEN No re-validation; the same confirmation prompt is shown. (TTRDM-C13-AC-07; TTRDM-BR-137) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Screen message: 'Changes validated.Press F5 to save'; Key pressed: Enter WHEN the Transaction Type Maintenance screen processes these inputs THEN Nothing is saved; the same confirmation prompt is shown again with fields protected. (TTRDM-C13-AC-08; TTRDM-BR-138) *Legacy interaction: F5, Enter, F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: TTRDM-REQ-F-112 (business rule)

**Business need (TTRDM-C13-N-04):** The system shall save the new description of the transaction type when the administrator confirms the change, and report 'Changes committed to database'.

**As built today:** While changes await confirmation (state 'N'), when the administrator presses F5, the system shall update the description of that type code in the transaction type table and, if the update succeeds, commit it, set state 'C' and show 'Changes committed to database'.

#### Acceptance criteria

1. While changes await confirmation (state 'N'), when the administrator presses F5, the system shall update the description of that type code in the transaction type table and, if the update succeeds, commit it, set state 'C' and show 'Changes committed to database'. (rules TTRDM-BR-139)
2. GIVEN Transaction type '01' is stored with description 'Purchase', and the administrator's change to 'Purchase - POS' has been validated and awaits confirmation (state 'N') WHEN The administrator presses F5 THEN The stored description of type '01' is 'Purchase - POS', the change is committed, the state is 'C' and the message 'Changes committed to database' is shown (TTRDM-C13-AC-11; TTRDM-BR-139)

### Requirement 7: TTRDM-REQ-F-113 (error handling)

**Business need (TTRDM-C13-N-05):** The system shall leave the stored transaction type unchanged when a confirmed update cannot be saved, and tell the administrator why: 'Could not lock record for update' when another user holds the record, otherwise the database error, with 'Changes unsuccessful'.

**As built today:** If the confirmed update cannot lock the row (database code -911), then the system shall not commit, set state 'L', show the error 'Could not lock record for update' and the message 'Changes unsuccessful'.

#### Acceptance criteria

1. If the confirmed update cannot lock the row (database code -911), then the system shall not commit, set state 'L', show the error 'Could not lock record for update' and the message 'Changes unsuccessful'. (rules TTRDM-BR-140)
2. GIVEN Key pressed: F5; Update result code: -911 WHEN the Transaction Type Maintenance processes these inputs THEN Error line 'Could not lock record for update'; message 'Changes unsuccessful'; nothing saved. (TTRDM-C13-AC-09; TTRDM-BR-140)

### Requirement 8: TTRDM-REQ-F-114 (error handling)

**Business need (TTRDM-C13-N-05):** The system shall leave the stored transaction type unchanged when a confirmed update cannot be saved, and tell the administrator why: 'Could not lock record for update' when another user holds the record, otherwise the database error, with 'Changes unsuccessful'.

**As built today:** If the confirmed update fails with any other negative database code, then the system shall not commit and shall show the error 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>', yet set state 'C' and show 'Changes committed to database' instead of 'Changes unsuccessful' (known defect).

#### Acceptance criteria

1. If the confirmed update fails with any other negative database code, then the system shall not commit and shall show the error 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>', yet set state 'C' and show 'Changes committed to database' instead of 'Changes unsuccessful' (known defect). (rules TTRDM-BR-141)
2. GIVEN A validated change to transaction type '01' awaits confirmation (state 'N'), and the database rejects the update with a negative code other than -911 WHEN The administrator presses F5 THEN Nothing is committed, the stored description of type '01' is unchanged, and the error 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>' is shown with that code and text. The outcome is reported as 'Changes unsuccessful', not 'Changes committed to database', so the legacy defect is not carried over (TTRDM-C13-AC-12; TTRDM-BR-141)

### Requirement 9: TTRDM-REQ-F-115 (business rule)

**Business need (TTRDM-C13-N-06):** The system shall let the administrator cancel a pending save or delete and return to the transaction type's stored details.

**As built today:** When the administrator presses F12 while a save or delete confirmation is pending and the code is valid, the system shall cancel the pending action, read the type again and show its stored details (state 'S').

#### Acceptance criteria

1. When the administrator presses F12 while a save or delete confirmation is pending and the code is valid, the system shall cancel the pending action, read the type again and show its stored details (state 'S'). (rules TTRDM-BR-142)
2. GIVEN Screen state: 'Changes validated.Press F5 to save' shown for type 01; Key pressed: F12 WHEN the transaction type maintenance processes these inputs THEN The edits are discarded and type 01 is shown again as stored. (TTRDM-C13-AC-10; TTRDM-BR-142) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
