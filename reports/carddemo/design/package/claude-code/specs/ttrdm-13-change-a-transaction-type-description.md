# Change a transaction type description (TTRDM-C13)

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

## Screens and components

### Transaction type details (S-TRANTYPE-DETAIL)

Look up one transaction type by code to change its description or delete it, or add it when it is not on file. Buttons appear only when their action applies, replacing the state-dependent F4/F5/F12 keys and the two-step validate-then-save.

Prototype: `ui-reference/index.html#/S-TRANTYPE-DETAIL`. Replaces the legacy screens CTRTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Description | text | Up to 50 letters, digits and spaces; shows the stored value when found, the entered value while editing or adding | Required: 'Transaction Desc must be supplied.'; letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.'; must differ from the stored value ignoring case and surrounding spaces, else 'No change detected with respect to database values.'. Shown under the field; nothing is saved until fixed. |  | TTRDM-REQ-F-107, TTRDM-REQ-F-108, TTRDM-REQ-F-109 |
| Save | button | Validates and saves the description in one step (adds the type if it is new); available only when the description has changed or a new type is being entered | Offered only when there is a change to save, so 'Invalid key pressed' cannot arise. |  | TTRDM-REQ-F-110, TTRDM-REQ-F-111, TTRDM-REQ-F-112 |
| Cancel | button | Discards unsaved changes and shows the stored values ('Update was cancelled'); with no changes it clears the screen for a new code |  |  | TTRDM-REQ-F-115 |
| Result | message | Success ('Changes committed to database', 'Delete successful.') or error in a live region at the top of the form; after a result, the next Find starts over | Save: 'Could not lock record for update' - Changes unsuccessful, try again; 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'; 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'. Delete: 'Please delete associated child records first:SQLCODE' with the detail - remove the type's categories first; 'Delete failed with message:SQLCODE :' with the detail - Changes unsuccessful. |  | TTRDM-REQ-F-113, TTRDM-REQ-F-114 |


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
| TTRDM-BR-133 | Detect changes against fetched values | business rule | WHEN a transaction type's details are shown (state 'S') and the administrator submits a code and description equal to the stored ones, ignoring upper/lower case and leading or trailing spaces, THE Transaction Type Maintenance screen SHALL show 'No change detected with respect to values fetched.', skip the description checks, and stay on the shown details without offering a save. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:741-777, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:783-811, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:179-180, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1023-1030 |
| TTRDM-BR-134 | Treat asterisk or blank as missing | design note | WHEN the administrator enters a description of '*' or leaves it blank, THE transaction type maintenance screen SHALL treat the description as not supplied; any other entry SHALL be taken with leading and trailing spaces removed. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:667-684, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:712-737, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:820-842, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:907-976 |
| TTRDM-BR-135 | Detect changes against fetched values | business rule | WHEN the submitted code or description differs from the stored one other than in case or surrounding spaces, and no other message is already pending, THE Transaction Type Maintenance screen SHALL treat it as a change, check the description (required, up to 50 characters), and if it passes ask for confirmation with 'Changes validated.Press F5 to save' (state 'N'). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:741-777, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:783-811, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:179-180, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1023-1030 |
| TTRDM-BR-136 | Ready validated changes for confirmation | business rule | WHEN transaction type details are shown and the entered values pass validation, differ from the fetched values and no invalid-key message is pending, THE Transaction Type Maintenance screen SHALL move to awaiting confirmation (state 'N') and show 'Changes validated.Press F5 to save'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1023-1030, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1237-1244, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:514-520, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1531-1589 |
| TTRDM-BR-137 | Skip edits when nothing changed | business rule | WHEN validated changes are already waiting for confirmation (state 'N') and the screen is submitted again, THE Transaction Type Maintenance screen SHALL skip the description checks (clearing their error flags) and leave the changes waiting for F5. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:741-777, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:783-811, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:179-180, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1023-1030 |
| TTRDM-BR-138 | Hold confirmation or show saved details | business rule | WHEN validated changes are waiting for confirmation (state 'N', message 'Changes validated.Press F5 to save') and the administrator presses Enter instead of F5 or F12, THE Transaction Type Maintenance screen SHALL keep the changes waiting for confirmation without re-validating them and show 'Changes validated.Press F5 to save' again. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:366-374, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:429-460, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478 |
| TTRDM-BR-139 | Save validated changes on confirmation | business rule | WHEN the administrator presses F5 while changes await confirmation (state 'N'), THE Transaction Type Maintenance SHALL update the description of that type code in the transaction type table and, if the update succeeds, commit it, set state 'C' and show 'Changes committed to database'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1023-1030, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1237-1244, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:514-520, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1531-1589 |
| TTRDM-BR-140 | Inform operator of update lock failure | error handling | WHEN the confirmed update cannot lock the row (database code -911), THE Transaction Type Maintenance SHALL not commit, set state 'L', show the error 'Could not lock record for update' and the message 'Changes unsuccessful'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1023-1030, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1237-1244, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:514-520, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1531-1589 |
| TTRDM-BR-141 | Inform operator of failed update save | error handling | WHEN the confirmed update fails with any other negative database code, THE Transaction Type Maintenance SHALL not commit and SHALL show the error 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>', yet set state 'C' and show 'Changes committed to database' instead of 'Changes unsuccessful' (see defect). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1023-1030, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1237-1244, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:514-520, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1531-1589 |
| TTRDM-BR-142 | Look up requested transaction type | business rule | WHEN the administrator presses F12 while a save or delete confirmation is pending and the code is valid, THE transaction type maintenance SHALL cancel the pending action, read the type again and show its stored details (state 'S'). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1447-1530, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-997, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533 |

### Worked examples

- TTRDM-BR-133: Stored description = Purchase; Submitted description = PURCHASE → Message 'No change detected with respect to values fetched.'; details stay shown and no save is offered.
- TTRDM-BR-133: Stored description = Purchase; Submitted description = Purchase → Message 'No change detected with respect to values fetched.'
- TTRDM-BR-134: Description entered = '*' → The description is treated as not supplied.
- TTRDM-BR-135: Stored description = Purchase; Submitted description = Purchase - POS → Change accepted after checks; message 'Changes validated.Press F5 to save'.
- TTRDM-BR-136: Fetched description for type '42' = Fee; Entered description = Fee Reversal → State becomes 'N' and the screen shows 'Changes validated.Press F5 to save'.
- TTRDM-BR-136: Fetched description = Fee; Entered description = Fee → No confirmation prompt; the change is not readied for saving.
- TTRDM-BR-137: Screen message = 'Changes validated.Press F5 to save'; Key pressed = Enter → No re-validation; the same confirmation prompt is shown.
- TTRDM-BR-138: Screen message = 'Changes validated.Press F5 to save'; Key pressed = Enter → Nothing is saved; the same confirmation prompt is shown again with fields protected.
- TTRDM-BR-140: Key pressed = F5; Update result code = -911 → Error line 'Could not lock record for update'; message 'Changes unsuccessful'; nothing saved.
- TTRDM-BR-142: Screen state = 'Changes validated.Press F5 to save' shown for type 01; Key pressed = F12 → The edits are discarded and type 01 is shown again as stored.

## Decision tables

#### Submitting edits on a shown transaction type

| Screen state | Values differ from fetched (ignoring case and surrounding spaces) | Description passes checks | Screen response | Rule |
|---|---|---|---|---|
| S (details shown) | No | - | Show 'No change detected with respect to values fetched.', skip description checks, stay on details | TTRDM-BR-133 |
| S (details shown) | Yes | Yes | Move to state 'N', show 'Changes validated.Press F5 to save' | TTRDM-BR-136 |
| N (awaiting confirmation) | - | - | Skip description checks, keep changes waiting for F5, show 'Changes validated.Press F5 to save' | TTRDM-BR-138 |
| S (details shown) | Yes | No | **Gap:** No rule states the message, highlighting or state when a changed description is missing or longer than 50 characters. | |

#### Outcome of a confirmed save (F5 in state 'N')

| Update result | Insert result | Committed, state and message | Rule |
|---|---|---|---|
| Succeeds | - | Commit, state 'C', 'Changes committed to database' | TTRDM-BR-139 |
| No row for the type code | Succeeds | Insert new row, commit, state 'C', 'Changes committed to database' |  |
| No row for the type code | Fails | Error 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:...' showing code 100, yet state 'C' and 'Changes committed to database' (defect) |  |
| Lock failure (-911) | - | No commit, state 'L', 'Could not lock record for update', 'Changes unsuccessful' | TTRDM-BR-140 |
| Other negative code | - | No commit, error 'Error updating: TRANSACTION_TYPE Table. SQLCODE:...', yet state 'C' and 'Changes committed to database' (defect) | TTRDM-BR-141 |
| Positive database code other than not found | - | **Gap:** No rule states what happens when the update returns a warning code other than no row found. | |
| Update fails (any negative code) | - | **Gap:** State 'F' is listed as a failed save in R30, but no rule says when state 'F' is set; R22 sets 'C' instead — confirm the intended result. | |


## Design notes

- TTRDM-BR-134: Normalise the description field before validating it: trim leading and trailing spaces, and treat an empty result or a lone '*' (the legacy placeholder for an empty field) as 'not supplied'. Apply the same normalisation when comparing against the stored values.

## Open questions

- SME-187: When the operator leaves the transaction type description blank or enters characters that are not allowed, the legacy screen flags the error but shows no message. Should the new system show a message specific to the description, and if so, what should it say? (Business analyst) On TTRDM-BR-135, TTRDM-BR-137, TTRDM-BR-134.
- SME-188: The transaction type maintenance screen stops with a termination message when it finds itself in a state it does not expect. Which states count as unexpected, and what should the operator be told when this happens? (Application owner) On TTRDM-BR-135, TTRDM-BR-137, TTRDM-BR-134.
- SME-193: How critical is the rule that a transaction type is saved (added or updated) only after the operator explicitly confirms with F5? Is it central to the system's purpose, or costly if wrong? (Product owner) On TTRDM-BR-141.
- DEF-037: Confirm this is deliberate: A description change that only alters upper/lower case (e.g. 'Purchase' to 'PURCHASE') is reported as no change and can never be saved. (Subject-matter expert) On TTRDM-BR-133, TTRDM-BR-135, TTRDM-BR-137.
- DEF-038: Is this intended? For an invalid code, the invalid-search-keys state ('K') is set and then immediately overwritten by not-fetched in the same field, so the 'K' branches later in the program never run from this path. Separately, the numeric check uses TEST-NUMVAL, so signed or decimal entries such as '-5' or '1.5' pass the check and are truncated into an unsigned two-digit code ('05', '01'). (Subject-matter expert) On TTRDM-BR-134.
- DEF-070: Is this intended? Before the re-read on F12 from a pending save or delete, the program sets the found flag to true (line 528), and the read never clears it. If the record has since been deleted or the read fails, the screen still goes to the show-details state. Also, a database error on a normal search leaves the screen in the not-found state, so it offers 'Press F05 to add' even though the record may exist. (Subject-matter expert) On TTRDM-BR-142.
- DEF-071: Is this intended? When the update fails with a database error other than -911, or the insert of a new type fails, the code writes the SQL error text over the return message, which clears the 'Update of record failed' condition. The outcome check then falls through to 'changes done' (state 'C'), so the screen shows 'Changes committed to database' next to the error text, and the 'Changes unsuccessful' branch for state 'F' can never run. The insert error message also shows the update's SQLCODE (100) instead of the insert's, because the code is captured only before the insert. The 'record changed by someone else' outcome (state 'S') is never set on this path. (Subject-matter expert) On TTRDM-BR-136, TTRDM-BR-139, TTRDM-BR-140, TTRDM-BR-141.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (12 in all).
