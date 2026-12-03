# Requirements: Edit and validate a transaction type description (TTRDM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Type Reference Maintenance · Transaction Type Reference Data Maintenance · runs as online · risk medium

## Introduction

Checks an administrator's changes to a transaction type description on the maintenance screen before they can be saved, and keeps the screen in the right step (in error, ready to confirm, or asking for a code). It must never offer a blank or non-alphanumeric description for saving, and must not treat a case-only difference as a change.

**User story:** As an administrator, I want my changes to a transaction type description checked before they can be saved, so that only valid reference data is kept.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C08-N-01**: The system shall offer a changed transaction type for saving only when its description is supplied and contains only letters, digits and spaces (up to 50 characters), rejecting it otherwise with 'Transaction Desc must be supplied.' or 'Transaction Desc can have numbers or alphabets only.'. (restates TTRDM-REQ-F-070, TTRDM-REQ-F-071, TTRDM-REQ-F-072, TTRDM-REQ-F-073, TTRDM-REQ-F-074)
- **TTRDM-C08-N-02**: The system shall treat entries that differ from the stored values only in letter case or surrounding spaces as unchanged. (restates TTRDM-REQ-F-071)
- **TTRDM-C08-N-03**: The system shall check every submission and keep the administrator at the current step — changes in error stay for correction, validated changes stay awaiting confirmation, and a cancelled update sent again unchanged returns to correction. (restates TTRDM-REQ-F-075, TTRDM-REQ-F-076, TTRDM-REQ-F-077, TTRDM-REQ-F-078)
- **TTRDM-C08-N-04**: The system shall keep asking for a transaction type code, without looking anything up, while the code entered is invalid, treating an invalid code the same as no record fetched. (restates TTRDM-REQ-F-079, TTRDM-REQ-N-003)
- **TTRDM-C08-N-05**: The system shall look a type code up again when the administrator resends a code that was just not found, using the entries already captured. (restates TTRDM-REQ-F-080)

## Requirements

### Requirement 1: TTRDM-REQ-F-070 (business rule)

**Business need (TTRDM-C08-N-01):** The system shall offer a changed transaction type for saving only when its description is supplied and contains only letters, digits and spaces (up to 50 characters), rejecting it otherwise with 'Transaction Desc must be supplied.' or 'Transaction Desc can have numbers or alphabets only.'.

**As built today:** If the transaction type description is blank, or contains any character other than letters, digits and spaces, then the system shall treat the input as in error and not offer the change for saving.

#### Acceptance criteria

1. If the transaction type description is blank, or contains any character other than letters, digits and spaces, then the system shall treat the input as in error and not offer the change for saving. (rules TTRDM-BR-083)
2. GIVEN description: Cash Advance 2 WHEN the transaction type maintenance screen processes these inputs THEN Description accepted (TTRDM-C08-AC-01; TTRDM-BR-083)
3. GIVEN description: Cash-Advance WHEN the transaction type maintenance screen processes these inputs THEN Input error; change not offered for saving (TTRDM-C08-AC-02; TTRDM-BR-083)
4. GIVEN description: (blank) WHEN the transaction type maintenance screen processes these inputs THEN Input error; change not offered for saving (TTRDM-C08-AC-03; TTRDM-BR-083)

### Requirement 2: TTRDM-REQ-F-071 (business rule)

**Business need (TTRDM-C08-N-01, TTRDM-C08-N-02):** The system shall offer a changed transaction type for saving only when its description is supplied and contains only letters, digits and spaces (up to 50 characters), rejecting it otherwise with 'Transaction Desc must be supplied.' or 'Transaction Desc can have numbers or alphabets only.'. The system shall treat entries that differ from the stored values only in letter case or surrounding spaces as unchanged.

**As built today:** When the user has changed the transaction type code or description compared with the fetched values (ignoring case and surrounding spaces) and the changes are not already validated or saved, the system shall mark the changes as having errors (state 'E') and validate the description as required letters, digits and spaces of up to 50 characters.

#### Acceptance criteria

1. When the user has changed the transaction type code or description compared with the fetched values (ignoring case and surrounding spaces) and the changes are not already validated or saved, the system shall mark the changes as having errors (state 'E') and validate the description as required letters, digits and spaces of up to 50 characters. (rules TTRDM-BR-084, TTRDM-BR-085)
2. GIVEN stored description: Purchase; entered description: PURCHASE WHEN the transaction type maintenance screen processes these inputs THEN No change detected; no validation (TTRDM-C08-AC-04; TTRDM-BR-084)
3. GIVEN stored description: Purchase; entered description: Purchase Return WHEN the transaction type maintenance screen processes these inputs THEN Description validated (TTRDM-C08-AC-05; TTRDM-BR-084)
4. GIVEN stored description: Purchase; entered description: Purchase Return WHEN the Transaction Type Maintenance screen processes these inputs THEN State becomes 'N' and the screen shows 'Changes validated.Press F5 to save'. (TTRDM-C08-AC-06; TTRDM-BR-085)
5. GIVEN stored description: Purchase; entered description: PURCHASE WHEN the Transaction Type Maintenance screen processes these inputs THEN No change is detected; the state is not moved to 'N'. (TTRDM-C08-AC-07; TTRDM-BR-085)

### Requirement 3: TTRDM-REQ-F-072 (business rule)

**Business need (TTRDM-C08-N-01):** The system shall offer a changed transaction type for saving only when its description is supplied and contains only letters, digits and spaces (up to 50 characters), rejecting it otherwise with 'Transaction Desc must be supplied.' or 'Transaction Desc can have numbers or alphabets only.'.

**As built today:** When the changed description passes validation, the system shall mark the changes as validated and awaiting confirmation (state 'N'); otherwise it shall keep them as in error (state 'E').

#### Acceptance criteria

1. When the changed description passes validation, the system shall mark the changes as validated and awaiting confirmation (state 'N'); otherwise it shall keep them as in error (state 'E'). (rules TTRDM-BR-086, TTRDM-BR-085)
2. GIVEN stored description: Purchase; entered description: Purchase Return WHEN the Transaction Type Maintenance screen processes these inputs THEN State becomes 'N' and the screen shows 'Changes validated.Press F5 to save'. (TTRDM-C08-AC-06; TTRDM-BR-085)
3. GIVEN entered description: Purchase Return WHEN the transaction type maintenance screen processes these inputs THEN State 'N'; prompt 'Changes validated.Press F5 to save' (TTRDM-C08-AC-08; TTRDM-BR-086)

### Requirement 4: TTRDM-REQ-F-073 (business rule)

**Business need (TTRDM-C08-N-01):** The system shall offer a changed transaction type for saving only when its description is supplied and contains only letters, digits and spaces (up to 50 characters), rejecting it otherwise with 'Transaction Desc must be supplied.' or 'Transaction Desc can have numbers or alphabets only.'.

**As built today:** If the changed description is blank or '*', then the system shall reject it with 'Transaction Desc must be supplied.', unless another message is already shown, and leave the state at 'E'.

#### Acceptance criteria

1. If the changed description is blank or '*', then the system shall reject it with 'Transaction Desc must be supplied.', unless another message is already shown, and leave the state at 'E'. (rules TTRDM-BR-087, TTRDM-BR-088)
2. GIVEN Type '01' is shown with stored description 'Purchase', the administrator clears the description to blank, and no other message is shown WHEN The screen is submitted THEN 'Transaction Desc must be supplied.' is shown and the state stays 'E' (TTRDM-C08-AC-19; TTRDM-BR-087, TTRDM-BR-088)
3. GIVEN The changed description is '*' and another message is already shown WHEN The screen is submitted THEN The existing message stays and 'Transaction Desc must be supplied.' does not replace it (TTRDM-C08-AC-20; TTRDM-BR-087)

### Requirement 5: TTRDM-REQ-F-074 (business rule)

**Business need (TTRDM-C08-N-01):** The system shall offer a changed transaction type for saving only when its description is supplied and contains only letters, digits and spaces (up to 50 characters), rejecting it otherwise with 'Transaction Desc must be supplied.' or 'Transaction Desc can have numbers or alphabets only.'.

**As built today:** If the changed description contains a character other than a letter, digit or space, then the system shall reject it with 'Transaction Desc can have numbers or alphabets only.', unless another message is already shown, and leave the state at 'E'.

#### Acceptance criteria

1. If the changed description contains a character other than a letter, digit or space, then the system shall reject it with 'Transaction Desc can have numbers or alphabets only.', unless another message is already shown, and leave the state at 'E'. (rules TTRDM-BR-089, TTRDM-BR-090)
2. GIVEN entered description: Fee Charges 2 WHEN the transaction type maintenance screen processes these inputs THEN Description valid (TTRDM-C08-AC-09; TTRDM-BR-089)

### Requirement 6: TTRDM-REQ-F-075 (business rule)

**Business need (TTRDM-C08-N-03):** The system shall check every submission and keep the administrator at the current step — changes in error stay for correction, validated changes stay awaiting confirmation, and a cancelled update sent again unchanged returns to correction.

**As built today:** While entered changes have errors (state 'E'), the system shall keep them in error for correction.

#### Acceptance criteria

1. While entered changes have errors (state 'E'), the system shall keep them in error for correction. (rules TTRDM-BR-091)
2. GIVEN screen state: input errors ('E'); key pressed: Enter; entered description: Purchase/Return WHEN the transaction type maintenance screen processes these inputs THEN State stays 'E'; error message shown (TTRDM-C08-AC-10; TTRDM-BR-091)

### Requirement 7: TTRDM-REQ-F-076 (business rule)

**Business need (TTRDM-C08-N-03):** The system shall check every submission and keep the administrator at the current step — changes in error stay for correction, validated changes stay awaiting confirmation, and a cancelled update sent again unchanged returns to correction.

**As built today:** When an update was cancelled (state 'B') and the user sends the screen again without making a change, the system shall return to the edit-with-errors state ('E').

#### Acceptance criteria

1. When an update was cancelled (state 'B') and the user sends the screen again without making a change, the system shall return to the edit-with-errors state ('E'). (rules TTRDM-BR-092)
2. GIVEN screen state: update cancelled ('B'); key pressed: Enter; description: unchanged WHEN the transaction type maintenance screen processes these inputs THEN State becomes 'E'; guidance 'Update transaction type details shown.' (TTRDM-C08-AC-11; TTRDM-BR-092)

### Requirement 8: TTRDM-REQ-F-077 (design note)

**Business need (TTRDM-C08-N-03):** The system shall check every submission and keep the administrator at the current step — changes in error stay for correction, validated changes stay awaiting confirmation, and a cancelled update sent again unchanged returns to correction.

**As built today:** When the user presses a key that is allowed in the current state and no specific case applies (not F3, not first entry, not the F4, F5 or F12 cases), the system shall first read the entered type code and description, validate them, then decide the next state and redisplay the screen.

#### Acceptance criteria

1. When the user presses a key that is allowed in the current state and no specific case applies (not F3, not first entry, not the F4, F5 or F12 cases), the system shall first read the entered type code and description, validate them, then decide the next state and redisplay the screen. (rules TTRDM-BR-093, TTRDM-BR-094)
2. GIVEN key: Enter; screen state: no type fetched yet; type code entered: 01 WHEN the Transaction Type Maintenance screen processes these inputs THEN The code is validated, the table is looked up and the screen is redisplayed with the result. (TTRDM-C08-AC-12; TTRDM-BR-093) *Legacy interaction: F3, F4, F5, F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN key: Enter; screen state: 'S' (details shown); description changed to: Purchase WHEN the Transaction Type Maintenance screen processes these inputs THEN The change is validated and the screen is redisplayed asking for F5 to save. (TTRDM-C08-AC-13; TTRDM-BR-093) *Legacy interaction: F3, F4, F5, F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN key: Enter; screen state: 'S' WHEN the Transaction Type Maintenance screen processes these inputs THEN The input is read and validated before the next step is decided. (TTRDM-C08-AC-14; TTRDM-BR-094)

### Requirement 9: TTRDM-REQ-F-078 (business rule)

**Business need (TTRDM-C08-N-03):** The system shall check every submission and keep the administrator at the current step — changes in error stay for correction, validated changes stay awaiting confirmation, and a cancelled update sent again unchanged returns to correction.

**As built today:** When entered data has been processed and the state is edit errors found ('E') or changes validated but not yet confirmed ('N'), the system shall keep the state unchanged and present the entered details again.

#### Acceptance criteria

1. When entered data has been processed and the state is edit errors found ('E') or changes validated but not yet confirmed ('N'), the system shall keep the state unchanged and present the entered details again. (rules TTRDM-BR-095)
2. GIVEN screen state: 'E' (description failed validation); key: Enter WHEN the Transaction Type Maintenance screen processes these inputs THEN The screen is shown again with the entered values and the state stays 'E'. (TTRDM-C08-AC-15; TTRDM-BR-095)
3. GIVEN screen state: 'N'; key: Enter WHEN the Transaction Type Maintenance screen processes these inputs THEN The screen is shown again with 'Changes validated.Press F5 to save'; nothing is saved. (TTRDM-C08-AC-16; TTRDM-BR-095)

### Requirement 10: TTRDM-REQ-F-079 (business rule)

**Business need (TTRDM-C08-N-04):** The system shall keep asking for a transaction type code, without looking anything up, while the code entered is invalid, treating an invalid code the same as no record fetched.

**As built today:** When no record is being shown and the entered code was not valid, the system shall stay in the state of asking for a transaction type code without reading the table.

#### Acceptance criteria

1. When no record is being shown and the entered code was not valid, the system shall stay in the state of asking for a transaction type code without reading the table. (rules TTRDM-BR-096)
2. GIVEN No transaction type is being shown and the administrator enters the code 'AB' WHEN The screen is submitted THEN The screen stays asking for a transaction type code and the transaction type table is not read (TTRDM-C08-AC-21; TTRDM-BR-096)

### Requirement 11: TTRDM-REQ-F-080 (legacy interaction)

**Business need (TTRDM-C08-N-05):** The system shall look a type code up again when the administrator resends a code that was just not found, using the entries already captured.

**As built today:** When the previous lookup found no record (state 'X') and the user sends the same type code again with any key other than F5, the system shall keep the previously captured entries, skip the input edits, treat the code as valid and return to 'not fetched' so the table is looked up again.

#### Acceptance criteria

1. When the previous lookup found no record (state 'X') and the user sends the same type code again with any key other than F5, the system shall keep the previously captured entries, skip the input edits, treat the code as valid and return to 'not fetched' so the table is looked up again. (rules TTRDM-BR-097, TTRDM-BR-098)
2. GIVEN screen state: record not found ('X'); transaction type code: 99 (same as before); key pressed: Enter WHEN the transaction type maintenance screen processes these inputs THEN Screen entries are not recaptured; code 99 is looked up again (TTRDM-C08-AC-17; TTRDM-BR-097) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 12: TTRDM-REQ-N-003 (historical artifact)

**Business need (TTRDM-C08-N-04):** The system shall keep asking for a transaction type code, without looking anything up, while the code entered is invalid, treating an invalid code the same as no record fetched.

**As built today:** The system shall treat an invalid search key as 'not fetched', with no separate invalid-search-key state ('K') kept or acted on.

#### Acceptance criteria

1. The system shall treat an invalid search key as 'not fetched', with no separate invalid-search-key state ('K') kept or acted on. (rules TTRDM-BR-099, TTRDM-BR-100)
2. GIVEN transaction type code: AB WHEN the transaction type maintenance screen processes these inputs THEN State is set to 'K' then immediately to not fetched; the 'K' branch is never taken (TTRDM-C08-AC-18; TTRDM-BR-099)
