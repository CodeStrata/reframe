# Edit and validate a transaction type description (TTRDM-C08)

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

## Screens and components

### Transaction type details (S-TRANTYPE-DETAIL)

Look up one transaction type by code to change its description or delete it, or add it when it is not on file. Buttons appear only when their action applies, replacing the state-dependent F4/F5/F12 keys and the two-step validate-then-save.

Prototype: `ui-reference/index.html#/S-TRANTYPE-DETAIL`. Replaces the legacy screens CTRTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Transaction type code | text | 1-2 digit code, padded to 2 digits (7 becomes 07); read-only once a type is found | Required: 'Tran Type code must be supplied.'; digits only: 'Tran Type code must be numeric.'; not zero: 'Tran Type code must not be zero.' Shown under the field with the field marked in error; only the first failing check is shown. |  | TTRDM-REQ-F-079, TTRDM-REQ-N-003 |
| Find | button | Looks the code up and shows its description |  |  | TTRDM-REQ-F-077, TTRDM-REQ-F-080 |
| Description | text | Up to 50 letters, digits and spaces; shows the stored value when found, the entered value while editing or adding | Required: 'Transaction Desc must be supplied.'; letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.'; must differ from the stored value ignoring case and surrounding spaces, else 'No change detected with respect to database values.'. Shown under the field; nothing is saved until fixed. |  | TTRDM-REQ-F-070, TTRDM-REQ-F-071, TTRDM-REQ-F-072, TTRDM-REQ-F-073, TTRDM-REQ-F-074, TTRDM-REQ-F-075 |
| Save | button | Validates and saves the description in one step (adds the type if it is new); available only when the description has changed or a new type is being entered | Offered only when there is a change to save, so 'Invalid key pressed' cannot arise. |  | TTRDM-REQ-F-078 |
| Cancel | button | Discards unsaved changes and shows the stored values ('Update was cancelled'); with no changes it clears the screen for a new code |  |  | TTRDM-REQ-F-076 |

Also in its journeys, with nothing of this capability: Transaction types (S-TRANTYPE-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TTRDM-BR-098 Handle resent not-found search key: an exit key.

## Data models

#### CSMSG02Y

File record of COTRTUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters |  |  |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters |  |  |  |
| ABEND-REASON |  | X(50) | text, 50 characters |  |  |  |
| ABEND-MSG |  | X(72) | text, 72 characters |  |  |  |

#### TRANSACTION_TYPE

Table of COTRTUPC. Source: `app/app-transaction-type-db2/ddl/TRNTYPE.ddl`.

Table `TRANSACTION_TYPE`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TR_TYPE | primary | CHAR(2) NOT NULL | text, 2 characters |  |  |  |
| TR_DESCRIPTION |  | VARCHAR(50) NOT NULL | text, 50 characters |  |  |  |

Host variables: copybook DCLTRTYP, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

#### TRANSACTION_TYPE_CATEGORY

Table of COTRTUPC. Source: `app/app-transaction-type-db2/ddl/TRNTYCAT.ddl`.

Table `TRANSACTION_TYPE_CATEGORY`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRC_TYPE_CODE | primary | CHAR(2) NOT NULL | text, 2 characters |  |  |  |
| TRC_TYPE_CATEGORY | primary | CHAR(4) NOT NULL | text, 4 characters |  |  |  |
| TRC_CAT_DATA |  | VARCHAR(50) NOT NULL | text, 50 characters |  |  |  |
| FOREIGN | foreign: CARDDEMO.TRANSACTION_TYPE(TR_TYPE) | KEY TRC_TYPE_CODE (TRC_TYPE_CODE) REFERENCES CARDDEMO.TRANSACTION_TYPE (TR_TYPE) ON DELETE RESTRICT | a type Reframe does not know |  |  |  |

Host variables: copybook DCLTRCAT: its declaration differs from the table's: FOREIGN: in the table, not in DCLTRCAT.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

- COCOM01Y (working storage of COTRTUPC): see data-contracts.md.
- COTTL01Y (working storage of COTRTUPC): see data-contracts.md.
- CSDAT01Y (working storage of COTRTUPC): see data-contracts.md.
- CSMSG01Y (working storage of COTRTUPC): see data-contracts.md.
- CSSETATY (working storage of COTRTUPC): see data-contracts.md.
- CSSTRPFY (working storage of COTRTUPC): see data-contracts.md.
- CSUSR01Y (working storage of COTRTUPC): see data-contracts.md.
- CSUTLDWY (working storage of COTRTUPC): see data-contracts.md.
- CVCRD01Y (working storage of COTRTUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-083 | Require alphanumeric description content | business rule | WHEN the transaction type description is blank, or contains any character other than letters, digits and spaces, THE transaction type maintenance screen SHALL treat the input as in error and not offer the change for saving. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:758-764, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:849-902, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:230-237 |
| TTRDM-BR-084 | Validate description and ready confirmation | business rule | WHEN the user has changed the transaction type code or description compared with the fetched values (ignoring case and surrounding spaces), THE transaction type maintenance screen SHALL validate the description as required letters, digits and spaces of up to 50 characters. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:743-776, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:783-811 |
| TTRDM-BR-085 | Validate changed description for confirmation | business rule | WHEN the entered type code or description differ from the values fetched (ignoring upper/lower case and surrounding spaces) and the changes are not already validated or saved, THE Transaction Type Maintenance screen SHALL mark the changes as having errors ('E') and validate the description, moving to 'N' (ready to confirm) when it passes. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:741-776, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:783-812, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:849-901, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:160-161 |
| TTRDM-BR-086 | Validate description and ready confirmation | business rule | WHEN the changed description passes validation, THE transaction type maintenance screen SHALL mark the changes as validated and awaiting confirmation (state 'N'); otherwise it SHALL keep them as in error (state 'E'). | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:743-776, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:783-811 |
| TTRDM-BR-087 | Enforce required alphanumeric text | business rule | WHEN the changed description is blank or '*', THE transaction type maintenance screen SHALL reject it with 'Transaction Desc must be supplied.' unless another message is already shown. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:849-902, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:678-684, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:758-762 |
| TTRDM-BR-088 | Validate changed description for confirmation | business rule | WHEN a changed description is blank, THE Transaction Type Maintenance screen SHALL reject it with 'Transaction Desc must be supplied.' and leave the state at 'E'. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:741-776, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:783-812, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:849-901, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:160-161 |
| TTRDM-BR-089 | Enforce required alphanumeric text | business rule | WHEN the changed description contains a character other than a letter, digit or space, THE transaction type maintenance screen SHALL reject it with 'Transaction Desc can have numbers or alphabets only.' unless another message is already shown; otherwise the description is valid. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:849-902, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:678-684, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:758-762 |
| TTRDM-BR-090 | Validate changed description for confirmation | business rule | WHEN a changed description contains anything other than letters, digits and spaces, THE Transaction Type Maintenance screen SHALL reject it with 'Transaction Desc can have numbers or alphabets only.' and leave the state at 'E'. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:741-776, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:783-812, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:849-901, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:160-161 |
| TTRDM-BR-091 | Carry error and backed-out states | business rule | WHEN entered changes have errors (state 'E'), THE transaction type maintenance screen SHALL keep them in error for correction. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1035-1047, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:728-731, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:296-301 |
| TTRDM-BR-092 | Carry error and backed-out states | business rule | WHEN an update was cancelled (state 'B') and the user sends the screen again without making a change, THE transaction type maintenance screen SHALL return to the edit-with-errors state ('E'). | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1035-1047, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:728-731, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:296-301 |
| TTRDM-BR-093 | Process entered screen data | design note | WHEN the user presses a key that is allowed in the current state and no specific case applies (not F3, not first entry, not the F4, F5 or F12 cases), THE Transaction Type Maintenance screen SHALL read the entered type code and description, validate them, decide the next state and redisplay the screen. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:423-556, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:625-636, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:577-608 |
| TTRDM-BR-094 | Route request by key and state | design note | WHEN a permitted key is pressed and no specific key-and-state case applies, THE Transaction Type Maintenance screen SHALL first read and validate the screen input and then decide the next step. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:548-555 |
| TTRDM-BR-095 | Keep screen for edit or confirm states | business rule | WHEN entered data has been processed and the state is edit errors found ('E') or changes validated but not yet confirmed ('N'), THE Transaction Type Maintenance screen SHALL keep the state unchanged and present the entered details again. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-1061, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:728-732, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:296-327 |
| TTRDM-BR-096 | Cancel pending delete or update | business rule | WHEN no record is being shown and the entered code was not valid, THE transaction type maintenance screen SHALL stay in the state of asking for a transaction type code without reading the table. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:352-354, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:95-97 |
| TTRDM-BR-097 | Skip storing resent not-found key | design note | WHEN the entered code was not found and the user sends the same code again with any key other than F5, THE transaction type maintenance screen SHALL keep the previously captured entries instead of capturing the screen again, and look the code up again. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:652-661, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:698-707, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-997 |
| TTRDM-BR-098 | Handle resent not-found search key | legacy interaction | WHEN the previous lookup found no record (state 'X') and the user presses Enter with the same type code, THE Transaction Type Maintenance screen SHALL skip the input edits, treat the code as valid and return to 'not fetched' so the table is looked up again. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:698-707, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:654-658, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-997 |
| TTRDM-BR-099 | Carry error and backed-out states | historical artifact | THE transaction type maintenance screen SHALL keep a branch for an invalid-search-key state ('K') that never runs, because that state is replaced by 'not fetched' as soon as it is set. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1035-1047, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:728-731, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:296-301 |
| TTRDM-BR-100 | Keep screen for edit or confirm states | historical artifact | THE next-step decision SHALL also list an invalid-search-key state ('K') that leaves the state unchanged, but that state is never kept because the program replaces it with 'not fetched' immediately after setting it. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-1061, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:728-732, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:296-327 |

### Worked examples

- TTRDM-BR-083: description = Cash Advance 2 → Description accepted
- TTRDM-BR-083: description = Cash-Advance → Input error; change not offered for saving
- TTRDM-BR-083: description = (blank) → Input error; change not offered for saving
- TTRDM-BR-084: stored description = Purchase; entered description = PURCHASE → No change detected; no validation
- TTRDM-BR-084: stored description = Purchase; entered description = Purchase Return → Description validated
- TTRDM-BR-085: stored description = Purchase; entered description = Purchase Return → State becomes 'N' and the screen shows 'Changes validated.Press F5 to save'.
- TTRDM-BR-085: stored description = Purchase; entered description = PURCHASE → No change is detected; the state is not moved to 'N'.
- TTRDM-BR-086: entered description = Purchase Return → State 'N'; prompt 'Changes validated.Press F5 to save'
- TTRDM-BR-089: entered description = Fee Charges 2 → Description valid
- TTRDM-BR-091: screen state = input errors ('E'); key pressed = Enter; entered description = Purchase/Return → State stays 'E'; error message shown
- TTRDM-BR-092: screen state = update cancelled ('B'); key pressed = Enter; description = unchanged → State becomes 'E'; guidance 'Update transaction type details shown.'
- TTRDM-BR-093: key = Enter; screen state = no type fetched yet; type code entered = 01 → The code is validated, the table is looked up and the screen is redisplayed with the result.
- TTRDM-BR-093: key = Enter; screen state = 'S' (details shown); description changed to = Purchase → The change is validated and the screen is redisplayed asking for F5 to save.
- TTRDM-BR-094: key = Enter; screen state = 'S' → The input is read and validated before the next step is decided.
- TTRDM-BR-095: screen state = 'E' (description failed validation); key = Enter → The screen is shown again with the entered values and the state stays 'E'.
- TTRDM-BR-095: screen state = 'N'; key = Enter → The screen is shown again with 'Changes validated.Press F5 to save'; nothing is saved.
- TTRDM-BR-097: screen state = record not found ('X'); transaction type code = 99 (same as before); key pressed = Enter → Screen entries are not recaptured; code 99 is looked up again
- TTRDM-BR-098: screen state = 'X'; type code on screen = 09; key = Enter → Type 09 is looked up again; if still absent the screen shows 'No record found for this key in database' and 'Press F05 to add. F12 to cancel'.
- TTRDM-BR-099: transaction type code = AB → State is set to 'K' then immediately to not fetched; the 'K' branch is never taken

## Decision tables

#### Validation of a changed description on the maintenance screen

| Code or description changed from fetched values | Description content | Message and resulting state | Rule |
|---|---|---|---|
| Yes | Blank or '*' | 'Transaction Desc must be supplied.'; state 'E' | TTRDM-BR-088 |
| Yes | Contains a character other than letter, digit or space | 'Transaction Desc can have numbers or alphabets only.'; state 'E' | TTRDM-BR-090 |
| Yes | Letters, digits and spaces only | Changes validated and awaiting confirmation; state 'N' | TTRDM-BR-086 |
| No (state 'B') | Any | Return to state 'E' | TTRDM-BR-092 |
| Yes | Letters, digits and spaces only, longer than 50 characters | **Gap:** R28 limits the description to 50 characters, but no rule gives the message or state for a longer description. | |
| No (state other than 'B') | Any | **Gap:** No rule states what the maintenance screen does when nothing was changed outside the backed-out state. | |


## Design notes

- TTRDM-BR-093: The maintenance screen is a state machine; for any permitted key without a dedicated handler (not exit, first entry, F4, F5 or F12) the request handler maps the submitted code and description, validates them, computes the next state and renders the screen.
- TTRDM-BR-094: Route requests by (key, current state); the default route always runs input mapping and validation before deciding the next step.
- TTRDM-BR-097: When the state is 'not found' and the same code is resent with any key other than F5, reuse the previously captured entries from session state instead of remapping the screen, and repeat the keyed lookup.

## Open questions

- SME-187: When the operator leaves the transaction type description blank or enters characters that are not allowed, the legacy screen flags the error but shows no message. Should the new system show a message specific to the description, and if so, what should it say? (Business analyst) On TTRDM-BR-083, TTRDM-BR-097, TTRDM-BR-100, TTRDM-BR-094, TTRDM-BR-090, TTRDM-BR-098.
- SME-188: The transaction type maintenance screen stops with a termination message when it finds itself in a state it does not expect. Which states count as unexpected, and what should the operator be told when this happens? (Application owner) On TTRDM-BR-083, TTRDM-BR-097, TTRDM-BR-100, TTRDM-BR-094, TTRDM-BR-090, TTRDM-BR-098.
- SME-189: The message for pressing an invalid key appears in two slightly different forms ('Invalid key pressed' and 'Invalid Key pressed. '). Which exact wording should the new system use? (Business analyst) On TTRDM-BR-093.
- SME-190: When deleting a transaction type fails, the screen shows 'Changes unsuccessful', the same message used when an update fails. Should a failed delete have its own message? (Product owner) On TTRDM-BR-093.
- SME-191: Apart from marking the change as committed, nothing else is described for a successful add or update of a transaction type. Is anything more needed when a save succeeds, such as a confirmation message? (Business analyst) On TTRDM-BR-093.
- SME-192: Opening the transaction type maintenance screen fresh clears a stored account identifier, even though this screen has nothing to do with accounts. Must the new system keep clearing it? (Application architect) On TTRDM-BR-093.
- DEF-153: Is this intended? The invalid-search-key state 'K' is set and immediately overwritten by 'not fetched', so the 'K' branches in decision and message setup never run. (Subject-matter expert) On TTRDM-BR-099.
- DEF-155: Is this intended? An invalid transaction type code sets the 'invalid search keys' state and then immediately overwrites it with 'not fetched', so every branch written for state 'K' (decision, display, message) is dead. (Subject-matter expert) On TTRDM-BR-100.
- DEF-159: Is this intended? The edit paragraphs test for F5 when the not-found key is resent, but F5 in state 'X' is always taken by the earlier 'create new record' arm, so that branch can never run. (Subject-matter expert) On TTRDM-BR-098.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (21 in all).
