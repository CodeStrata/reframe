# Delete a transaction type (TTRDM-C15)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Type Reference Maintenance · Transaction Type Reference Data Maintenance · runs as online · risk medium

## Introduction

Lets an administrator delete an obsolete transaction type after a second, explicit confirmation. It must never delete a type that transaction categories still refer to, and must always say plainly whether the delete happened.

**User story:** As an administrator, I want to delete a transaction type after confirming it, so that obsolete transaction types are removed from the reference data.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C15-N-01**: The system shall ask the administrator to confirm before deleting a transaction type, showing 'Delete this record ? Press F4 to confirm' while the shown details cannot be edited. (restates TTRDM-REQ-F-119)
- **TTRDM-C15-N-02**: The system shall delete the displayed transaction type once the administrator confirms, and report 'Delete successful.' with the deleted type still shown. (restates TTRDM-REQ-F-120, TTRDM-REQ-F-121)
- **TTRDM-C15-N-03**: The system shall refuse to delete a transaction type that transaction categories still refer to, telling the administrator to delete the associated child records first. (restates TTRDM-REQ-F-122)
- **TTRDM-C15-N-04**: The system shall tell the administrator when a delete fails for any other reason, showing 'Changes unsuccessful' with the database error and highlighting the type code. (restates TTRDM-REQ-F-123)

## Requirements

### Requirement 1: TTRDM-REQ-F-119 (business rule)

**Business need (TTRDM-C15-N-01):** The system shall ask the administrator to confirm before deleting a transaction type, showing 'Delete this record ? Press F4 to confirm' while the shown details cannot be edited.

**As built today:** While a transaction type's details are shown (state 'S'), when the administrator presses F4, the system shall switch to awaiting delete confirmation (state '9'), keep all fields protected and show the message 'Delete this record ? Press F4 to confirm'.

#### Acceptance criteria

1. While a transaction type's details are shown (state 'S'), when the administrator presses F4, the system shall switch to awaiting delete confirmation (state '9'), keep all fields protected and show the message 'Delete this record ? Press F4 to confirm'. (rules TTRDM-BR-147)
2. GIVEN Transaction type shown: 01; Key pressed: F4 WHEN the Transaction Type Maintenance screen processes these inputs THEN Nothing is deleted yet; the screen shows 'Delete this record ? Press F4 to confirm'. (TTRDM-C15-AC-01; TTRDM-BR-147) *Legacy interaction: F4. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: TTRDM-REQ-F-120 (business rule)

**Business need (TTRDM-C15-N-02):** The system shall delete the displayed transaction type once the administrator confirms, and report 'Delete successful.' with the deleted type still shown.

**As built today:** While the delete confirmation is awaited (state '9'), when the administrator presses F4 again, the system shall mark the delete as started (state '8'), delete the displayed type code from the transaction type table (CARDDEMO.TRANSACTION_TYPE), and redisplay the screen with the outcome.

#### Acceptance criteria

1. While the delete confirmation is awaited (state '9'), when the administrator presses F4 again, the system shall mark the delete as started (state '8'), delete the displayed type code from the transaction type table (CARDDEMO.TRANSACTION_TYPE), and redisplay the screen with the outcome. (rules TTRDM-BR-148)
2. GIVEN Transaction type shown: 01; Screen state: awaiting delete confirmation; Key pressed: F4 WHEN the Transaction Type Maintenance processes these inputs THEN Type '01' is deleted from the transaction type table and the screen is redisplayed with the result. (TTRDM-C15-AC-02; TTRDM-BR-148) *Legacy interaction: F4. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TTRDM-REQ-F-121 (business rule)

**Business need (TTRDM-C15-N-02):** The system shall delete the displayed transaction type once the administrator confirms, and report 'Delete successful.' with the deleted type still shown.

**As built today:** When the delete of the transaction type succeeds, the system shall commit the change, set the state to delete done ('7') and show 'Delete successful.' with the deleted type still displayed.

#### Acceptance criteria

1. When the delete of the transaction type succeeds, the system shall commit the change, set the state to delete done ('7') and show 'Delete successful.' with the deleted type still displayed. (rules TTRDM-BR-149)
2. GIVEN Transaction type: 05; Category records for type 05: none; Confirmation: F4 pressed twice WHEN the Transaction Type Maintenance processes these inputs THEN Type '05' is removed and committed; the screen shows 'Delete successful.' (TTRDM-C15-AC-03; TTRDM-BR-149)

### Requirement 4: TTRDM-REQ-F-122 (error handling)

**Business need (TTRDM-C15-N-03):** The system shall refuse to delete a transaction type that transaction categories still refer to, telling the administrator to delete the associated child records first.

**As built today:** If the delete is refused because transaction type category records still refer to the type (SQLCODE -532), then the system shall not delete it and shall show the error 'Please delete associated child records first:SQLCODE :' followed by the code and the database message, cut to 75 characters.

#### Acceptance criteria

1. If the delete is refused because transaction type category records still refer to the type (SQLCODE -532), then the system shall not delete it and shall show the error 'Please delete associated child records first:SQLCODE :' followed by the code and the database message, cut to 75 characters. (rules TTRDM-BR-150)
2. GIVEN Transaction type '01' is shown awaiting delete confirmation (state '9'), and transaction category records still refer to type '01' WHEN The administrator presses F4 to confirm, and the database refuses the delete with SQLCODE -532 THEN Type '01' is still stored, and the error shown is 'Please delete associated child records first:SQLCODE :' followed by the code and the database message, cut to 75 characters (TTRDM-C15-AC-04; TTRDM-BR-150)

### Requirement 5: TTRDM-REQ-F-123 (error handling)

**Business need (TTRDM-C15-N-04):** The system shall tell the administrator when a delete fails for any other reason, showing 'Changes unsuccessful' with the database error and highlighting the type code.

**As built today:** If the delete fails for any other database reason, then the system shall set the state to delete failed ('6'), show 'Changes unsuccessful', show the error 'Delete failed with message:SQLCODE :' followed by the code and database message, and highlight the type code in red.

#### Acceptance criteria

1. If the delete fails for any other database reason, then the system shall set the state to delete failed ('6'), show 'Changes unsuccessful', show the error 'Delete failed with message:SQLCODE :' followed by the code and database message, and highlight the type code in red. (rules TTRDM-BR-151)
2. GIVEN Transaction type '01' is shown awaiting delete confirmation (state '9') WHEN The administrator presses F4 to confirm, and the delete fails with a database code other than -532 THEN The state is delete failed ('6'), 'Changes unsuccessful' is shown, the error 'Delete failed with message:SQLCODE :' is shown followed by the code and database message, and the type code is highlighted in red (TTRDM-C15-AC-05; TTRDM-BR-151)

## Screens and components

### Transaction type details (S-TRANTYPE-DETAIL)

Look up one transaction type by code to change its description or delete it, or add it when it is not on file. Buttons appear only when their action applies, replacing the state-dependent F4/F5/F12 keys and the two-step validate-then-save.

Prototype: `ui-reference/index.html#/S-TRANTYPE-DETAIL`. Replaces the legacy screens CTRTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Delete | button | Shown only for a type found on file; opens the delete confirmation |  |  | TTRDM-REQ-F-119 |
| Delete transaction type? | dialog | Code and description to delete and a warning that it cannot be undone; focus starts on Keep |  |  | TTRDM-REQ-F-120 |
| Delete | button | Deletes and commits; shows 'Delete successful.' with the deleted type still shown |  |  | TTRDM-REQ-F-121 |
| Result | message | Success ('Changes committed to database', 'Delete successful.') or error in a live region at the top of the form; after a result, the next Find starts over | Save: 'Could not lock record for update' - Changes unsuccessful, try again; 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'; 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'. Delete: 'Please delete associated child records first:SQLCODE' with the detail - remove the type's categories first; 'Delete failed with message:SQLCODE :' with the detail - Changes unsuccessful. |  | TTRDM-REQ-F-122, TTRDM-REQ-F-123 |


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
| TTRDM-BR-147 | Request delete confirmation | business rule | WHEN the administrator presses F4 while a transaction type's details are shown (state 'S'), THE Transaction Type Maintenance screen SHALL switch to awaiting delete confirmation (state '9'), keep all fields protected and show the message 'Delete this record ? Press F4 to confirm'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1624-1663, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1264 |
| TTRDM-BR-148 | Execute confirmed transaction type deletion | business rule | WHEN the administrator presses F4 again while the delete confirmation is awaited (state '9'), THE Transaction Type Maintenance SHALL mark the delete as started (state '8') and delete the displayed type code from the transaction type table (CARDDEMO.TRANSACTION_TYPE), then redisplay the screen with the outcome. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1624-1663, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1264 |
| TTRDM-BR-149 | Confirm successful deletion | business rule | WHEN the delete of the transaction type succeeds, THE Transaction Type Maintenance SHALL commit the change, set the state to delete done ('7') and show 'Delete successful.' with the deleted type still displayed. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1624-1663, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1264 |
| TTRDM-BR-150 | Delete transaction type with outcome | error handling | WHEN the delete is refused because transaction type category records still refer to the type (SQLCODE -532), THE Transaction Type Maintenance SHALL not delete it and SHALL show the error 'Please delete associated child records first:SQLCODE :' followed by the code and the database message, cut to 75 characters. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1624-1663, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1264 |
| TTRDM-BR-151 | Inform operator of failed delete | error handling | WHEN the delete fails for any other database reason, THE Transaction Type Maintenance SHALL set the state to delete failed ('6'), show 'Changes unsuccessful', show the error 'Delete failed with message:SQLCODE :' followed by the code and database message, and highlight the type code in red. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1624-1663, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1264 |

### Worked examples

- TTRDM-BR-147: Transaction type shown = 01; Key pressed = F4 → Nothing is deleted yet; the screen shows 'Delete this record ? Press F4 to confirm'.
- TTRDM-BR-148: Transaction type shown = 01; Screen state = awaiting delete confirmation; Key pressed = F4 → Type '01' is deleted from the transaction type table and the screen is redisplayed with the result.
- TTRDM-BR-149: Transaction type = 05; Category records for type 05 = none; Confirmation = F4 pressed twice → Type '05' is removed and committed; the screen shows 'Delete successful.'

## Decision tables

#### Outcome of a confirmed delete

| Delete result | State and message | Rule |
|---|---|---|
| Succeeds | Commit, state '7', 'Delete successful.' | TTRDM-BR-149 |
| Refused, child category records exist (-532) | Not deleted, error 'Please delete associated child records first:SQLCODE :...' cut to 75 characters | TTRDM-BR-150 |
| Other database failure | State '6', 'Changes unsuccessful', error 'Delete failed with message:SQLCODE :...', code in red | TTRDM-BR-151 |
| Refused, child category records exist (-532) | **Gap:** No rule states the resulting state or the general message for this case. | |


## Design notes

None.

## Open questions

- SME-194: How critical is the rule that deleting a transaction type takes two confirmed steps and is blocked when related records exist? Is it central to the system's purpose, or costly if wrong? (Product owner) On TTRDM-BR-151.
- DEF-072: Is this intended? On the child-record refusal (SQLCODE -532) the program leaves the state at delete started ('8'), which has no message case, so the info line falls back to 'Enter transaction type to be maintained' while all fields stay protected, and the type is not highlighted as failed. The message also repeats the database text (SQLERRM appended twice) and is cut at 75 characters. (Subject-matter expert) On TTRDM-BR-147, TTRDM-BR-148, TTRDM-BR-149, TTRDM-BR-151.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (5 in all).
