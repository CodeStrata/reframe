# Requirements: Navigate the account update screen (ABTP-C22)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk medium

## Introduction

Guides the account maintenance operator through the account update screen: choose an account, edit it, confirm with F5, discard with F12, leave with F3, and start a new search after a save. It serves account maintenance operators. It must never save without an explicit F5 on validated changes, and must always make clear which action applies next.

**User story:** As an account maintenance operator, I want the account update screen to guide me from choosing an account, through editing and confirming, back to a fresh search, so that I always know which keys apply and what happens next.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C22-N-01**: The system shall start account update with a clean screen asking 'Enter or update id of account to update'. (restates ABTP-REQ-F-180)
- **ABTP-C22-N-02**: The system shall show the account and its customer for editing with 'Update account details presented above.' once the operator enters a valid account number. (restates ABTP-REQ-F-181)
- **ABTP-C22-N-03**: The system shall check each submission, decide the next step and show the screen again. (restates ABTP-REQ-F-182)
- **ABTP-C22-N-04**: The system shall let the operator discard their edits with F12 and see the stored values again. (restates ABTP-REQ-F-183)
- **ABTP-C22-N-05**: The system shall save only on F5 while validated changes await confirmation, showing 'Changes validated.Press F5 to save' again for any other key without re-checking. (restates ABTP-REQ-F-184, ABTP-REQ-F-185)
- **ABTP-C22-N-06**: The system shall accept Enter and F3 at any time, F5 only while changes await confirmation and F12 only after details are fetched, and treat any other key as Enter. (restates ABTP-REQ-F-185)
- **ABTP-C22-N-07**: The system shall return the operator to the screen they came from, or to the main menu, when they press F3. (restates ABTP-REQ-F-186)
- **ABTP-C22-N-08**: The system shall start a fresh search with 'Enter or update id of account to update' on the next submission after a save completes or fails. (restates ABTP-REQ-F-187)

## Requirements

### Requirement 1: ABTP-REQ-F-180 (formatting)

**Business need (ABTP-C22-N-01):** The system shall start account update with a clean screen asking 'Enter or update id of account to update'.

**As built today:** When the operator first arrives at account update (from the main menu, or with no data carried over), the system shall clear any earlier state and ask for the account number with 'Enter or update id of account to update'.

#### Acceptance criteria

1. When the operator first arrives at account update (from the main menu, or with no data carried over), the system shall clear any earlier state and ask for the account number with 'Enter or update id of account to update'. (rules ABTP-BR-204)
2. GIVEN arrived from: COMEN01C, first time WHEN the account update screen processes these inputs THEN Empty update screen with 'Enter or update id of account to update' (ABTP-C22-AC-01; ABTP-BR-204) *Legacy interaction: clear, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: ABTP-REQ-F-181 (business rule)

**Business need (ABTP-C22-N-02):** The system shall show the account and its customer for editing with 'Update account details presented above.' once the operator enters a valid account number.

**As built today:** When no account details are shown yet and the operator presses Enter with a valid account number, the system shall read the account and its customer and, if the customer is found, show the details for editing (state 'S') with 'Update account details presented above.'.

#### Acceptance criteria

1. When no account details are shown yet and the operator presses Enter with a valid account number, the system shall read the account and its customer and, if the customer is found, show the details for editing (state 'S') with 'Update account details presented above.'. (rules ABTP-BR-205)
2. GIVEN account number: 00000000001; customer on file: yes WHEN the account update processes these inputs THEN Account and customer details shown with 'Update account details presented above.' (ABTP-C22-AC-02; ABTP-BR-205) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: ABTP-REQ-F-182 (design note)

**Business need (ABTP-C22-N-03):** The system shall check each submission, decide the next step and show the screen again.

**As built today:** When the operator submits the screen and it is not a first arrival, not F3 and not after a completed or failed save, the system shall read the screen, check the entries, decide the next state and show the screen again.

#### Acceptance criteria

1. When the operator submits the screen and it is not a first arrival, not F3 and not after a completed or failed save, the system shall read the screen, check the entries, decide the next state and show the screen again. (rules ABTP-BR-206)
2. GIVEN state: S; key: Enter WHEN the account update processes these inputs THEN Entries read, checked, and the screen is shown again with the resulting message (ABTP-C22-AC-03; ABTP-BR-206) *Legacy interaction: F3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: ABTP-REQ-F-183 (business rule)

**Business need (ABTP-C22-N-04):** The system shall let the operator discard their edits with F12 and see the stored values again.

**As built today:** When account details are shown and the operator presses F12, the system shall discard the entered changes, re-read the account and customer and show the stored values (state 'S').

#### Acceptance criteria

1. When account details are shown and the operator presses F12, the system shall discard the entered changes, re-read the account and customer and show the stored values (state 'S'). (rules ABTP-BR-207, ABTP-BR-208)
2. GIVEN credit limit typed: 9000.00; stored credit limit: 5000.00; key: F12 WHEN the account update processes these inputs THEN Screen shows credit limit 5000.00 again; nothing saved (ABTP-C22-AC-04; ABTP-BR-207) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN state: showing details; key: F12; credit limit typed: 9000.00 WHEN the account update processes these inputs THEN The stored credit limit is shown again; nothing is saved (ABTP-C22-AC-05; ABTP-BR-208) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: ABTP-REQ-F-184 (legacy interaction)

**Business need (ABTP-C22-N-05):** The system shall save only on F5 while validated changes await confirmation, showing 'Changes validated.Press F5 to save' again for any other key without re-checking.

**As built today:** While changes are validated and awaiting confirmation ('N'), when the operator presses a key other than F5, the system shall not save and shall show the details again with 'Changes validated.Press F5 to save', without re-checking the fields.

#### Acceptance criteria

1. While changes are validated and awaiting confirmation ('N'), when the operator presses a key other than F5, the system shall not save and shall show the details again with 'Changes validated.Press F5 to save', without re-checking the fields. (rules ABTP-BR-209)

### Requirement 6: ABTP-REQ-F-185 (business rule)

**Business need (ABTP-C22-N-05, ABTP-C22-N-06):** The system shall save only on F5 while validated changes await confirmation, showing 'Changes validated.Press F5 to save' again for any other key without re-checking. The system shall accept Enter and F3 at any time, F5 only while changes await confirmation and F12 only after details are fetched, and treat any other key as Enter.

**As built today:** The system shall accept Enter and F3 at any time, F5 only while changes await confirmation (state 'N'), and F12 only after account details have been fetched, and shall treat any other key as Enter.

#### Acceptance criteria

1. The system shall accept Enter and F3 at any time, F5 only while changes await confirmation (state 'N'), and F12 only after account details have been fetched, and shall treat any other key as Enter. (rules ABTP-BR-210, ABTP-BR-211)
2. GIVEN state: S; key: F5 WHEN the account update processes these inputs THEN Treated as Enter; nothing saved (ABTP-C22-AC-06; ABTP-BR-210) *Legacy interaction: F5, F12, F3, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN state: showing details ('S'); key: F5 WHEN the account update processes these inputs THEN Processed as Enter; nothing is saved (ABTP-C22-AC-07; ABTP-BR-211) *Legacy interaction: Enter, F3, F5, F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN state: any; key: F7 WHEN the account update processes these inputs THEN Processed as Enter (ABTP-C22-AC-08; ABTP-BR-211) *Legacy interaction: Enter, F3, F5, F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
5. GIVEN state: changes await confirmation ('N'); key: F5 WHEN the account update processes these inputs THEN The save is attempted (ABTP-C22-AC-09; ABTP-BR-211) *Legacy interaction: Enter, F3, F5, F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: ABTP-REQ-F-186 (design note)

**Business need (ABTP-C22-N-07):** The system shall return the operator to the screen they came from, or to the main menu, when they press F3.

**As built today:** When the operator presses F3, the system shall commit and transfer to the calling program and transaction, or to the main menu COMEN01C / CM00 when no caller is recorded.

#### Acceptance criteria

1. When the operator presses F3, the system shall commit and transfer to the calling program and transaction, or to the main menu COMEN01C / CM00 when no caller is recorded. (rules ABTP-BR-212)
2. GIVEN key: F3; calling program: none recorded WHEN the account update processes these inputs THEN Control passes to COMEN01C with transaction CM00 (ABTP-C22-AC-10; ABTP-BR-212) *Legacy interaction: F3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: ABTP-REQ-F-187 (business rule)

**Business need (ABTP-C22-N-08):** The system shall start a fresh search with 'Enter or update id of account to update' on the next submission after a save completes or fails.

**As built today:** When a save has completed ('C') or failed ('L' or 'F') and the operator next submits the screen, the system shall clear the selected account and screen state and ask for a new account number with 'Enter or update id of account to update'.

#### Acceptance criteria

1. When a save has completed ('C') or failed ('L' or 'F') and the operator next submits the screen, the system shall clear the selected account and screen state and ask for a new account number with 'Enter or update id of account to update'. (rules ABTP-BR-213)
2. GIVEN previous state: C; key: Enter WHEN the account update processes these inputs THEN Empty search screen with 'Enter or update id of account to update' (ABTP-C22-AC-11; ABTP-BR-213) *Legacy interaction: clear, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
