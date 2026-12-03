# Cancel a pending maintenance action with F12 (TTRDM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Type Reference Maintenance · Transaction Type Reference Data Maintenance · runs as online · risk medium

## Introduction

Lets an administrator back out of the maintenance screen with F12: leave a shown type, cancel a pending delete, or discard validated edits before saving. It must never change the stored transaction type when cancelling, and must act at once without checking what is on the screen.

**User story:** As an administrator, I want to cancel a pending delete or update with F12, so that nothing is changed when I decide not to proceed.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C09-N-01**: The system shall act on a cancel (F12) immediately, without validating what is on the screen or relying on any separate record-found marker. (restates TTRDM-REQ-F-081, TTRDM-REQ-N-004)
- **TTRDM-C09-N-02**: The system shall return the administrator to an empty search screen with 'Enter transaction type to be maintained' when they cancel out of a shown transaction type. (restates TTRDM-REQ-F-082)
- **TTRDM-C09-N-03**: The system shall cancel a pending delete on F12, keeping the transaction type, showing 'Delete was cancelled' and asking for a new code. (restates TTRDM-REQ-F-083)
- **TTRDM-C09-N-04**: The system shall discard validated but unsaved edits on F12, showing 'Update was cancelled' and the stored values again. (restates TTRDM-REQ-F-084)

## Requirements

### Requirement 1: TTRDM-REQ-F-081 (design note)

**Business need (TTRDM-C09-N-01):** The system shall act on a cancel (F12) immediately, without validating what is on the screen or relying on any separate record-found marker.

**As built today:** When F12 is pressed while changes await confirmation ('N'), a delete awaits confirmation ('9') or details are shown ('S'), the system shall go straight to deciding the cancel outcome without reading or validating the screen input.

#### Acceptance criteria

1. When F12 is pressed while changes await confirmation ('N'), a delete awaits confirmation ('9') or details are shown ('S'), the system shall go straight to deciding the cancel outcome without reading or validating the screen input. (rules TTRDM-BR-101)
2. GIVEN key: F12; screen state: 'N'; description typed: New text WHEN the Transaction Type Maintenance screen processes these inputs THEN The typed text is not read; the cancel outcome is decided and the screen redisplayed. (TTRDM-C09-AC-01; TTRDM-BR-101) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: TTRDM-REQ-F-082 (business rule)

**Business need (TTRDM-C09-N-02):** The system shall return the administrator to an empty search screen with 'Enter transaction type to be maintained' when they cancel out of a shown transaction type.

**As built today:** When F12 is pressed while a transaction type is shown ('S'), the system shall drop the record and return to an empty search screen with 'Enter transaction type to be maintained'.

#### Acceptance criteria

1. When F12 is pressed while a transaction type is shown ('S'), the system shall drop the record and return to an empty search screen with 'Enter transaction type to be maintained'. (rules TTRDM-BR-102)
2. GIVEN screen state: 'S'; key: F12 WHEN the Transaction Type Maintenance screen processes these inputs THEN Empty type code field and 'Enter transaction type to be maintained'. (TTRDM-C09-AC-02; TTRDM-BR-102) *Legacy interaction: F12, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TTRDM-REQ-F-083 (business rule)

**Business need (TTRDM-C09-N-03):** The system shall cancel a pending delete on F12, keeping the transaction type, showing 'Delete was cancelled' and asking for a new code.

**As built today:** When F12 is pressed while a delete awaits confirmation ('9'), the system shall cancel the delete, keep the record, show 'Delete was cancelled' and return to an empty screen asking for a transaction type code.

#### Acceptance criteria

1. When F12 is pressed while a delete awaits confirmation ('9'), the system shall cancel the delete, keep the record, show 'Delete was cancelled' and return to an empty screen asking for a transaction type code. (rules TTRDM-BR-103, TTRDM-BR-104)
2. GIVEN screen state: '9'; key: F12 WHEN the Transaction Type Maintenance screen processes these inputs THEN Nothing is deleted; message 'Delete was cancelled'; empty search screen. (TTRDM-C09-AC-03; TTRDM-BR-104) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: TTRDM-REQ-F-084 (business rule)

**Business need (TTRDM-C09-N-04):** The system shall discard validated but unsaved edits on F12, showing 'Update was cancelled' and the stored values again.

**As built today:** When F12 is pressed while validated changes await saving ('N'), the system shall discard the edits, show 'Update was cancelled', set state 'B' and redisplay the record as stored.

#### Acceptance criteria

1. When F12 is pressed while validated changes await saving ('N'), the system shall discard the edits, show 'Update was cancelled', set state 'B' and redisplay the record as stored. (rules TTRDM-BR-105, TTRDM-BR-106)
2. GIVEN Type '01' is stored with description 'Purchase' and the edited description 'Purchase Return' has been validated and awaits saving (state 'N') WHEN The administrator presses F12 THEN 'Update was cancelled' is shown, the state becomes 'B', the screen shows 'Purchase', and the stored type is unchanged (TTRDM-C09-AC-05; TTRDM-BR-105, TTRDM-BR-106)

### Requirement 5: TTRDM-REQ-N-004 (historical artifact)

**Business need (TTRDM-C09-N-01):** The system shall act on a cancel (F12) immediately, without validating what is on the screen or relying on any separate record-found marker.

**As built today:** The system shall not rely on the 'type found in table' flag set by F12 cancel handling, since nothing afterwards uses it.

#### Acceptance criteria

1. The system shall not rely on the 'type found in table' flag set by F12 cancel handling, since nothing afterwards uses it. (rules TTRDM-BR-107)
2. GIVEN key: F12; screen state: 'S' WHEN the F12 cancel handling processes these inputs THEN The flag is set but the outcome is the same as without it. (TTRDM-C09-AC-04; TTRDM-BR-107) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### Transaction type details (S-TRANTYPE-DETAIL)

Look up one transaction type by code to change its description or delete it, or add it when it is not on file. Buttons appear only when their action applies, replacing the state-dependent F4/F5/F12 keys and the two-step validate-then-save.

Prototype: `ui-reference/index.html#/S-TRANTYPE-DETAIL`. Replaces the legacy screens CTRTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Cancel | button | Discards unsaved changes and shows the stored values ('Update was cancelled'); with no changes it clears the screen for a new code |  |  | TTRDM-REQ-F-081, TTRDM-REQ-F-082, TTRDM-REQ-F-084, TTRDM-REQ-N-004 |
| Keep | button | Closes the dialog without deleting ('Delete was cancelled') |  |  | TTRDM-REQ-F-083 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TTRDM-BR-103 Cancel pending delete or update: an exit key.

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
| TTRDM-BR-101 | Route request by key and state | design note | WHEN F12 is pressed while changes await confirmation ('N'), a delete awaits confirmation ('9') or details are shown ('S'), THE Transaction Type Maintenance screen SHALL go straight to deciding the cancel outcome without reading or validating the screen input. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:548-555 |
| TTRDM-BR-102 | Handle cancel from active maintenance | business rule | WHEN F12 is pressed while a transaction type is shown ('S'), THE Transaction Type Maintenance screen SHALL drop the record and return to an empty search screen with 'Enter transaction type to be maintained'. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:352-354, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:94-97 |
| TTRDM-BR-103 | Cancel pending delete or update | legacy interaction | WHEN the user presses F12 while a delete awaits confirmation, THE transaction type maintenance screen SHALL show 'Delete was cancelled', keep the record, and return to asking for a transaction type code. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:352-354, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:95-97 |
| TTRDM-BR-104 | Handle cancel from active maintenance | business rule | WHEN F12 is pressed while a delete awaits confirmation ('9'), THE Transaction Type Maintenance screen SHALL cancel the delete, show 'Delete was cancelled' and return to an empty search screen. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:352-354, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:94-97 |
| TTRDM-BR-105 | Cancel pending delete or update | business rule | WHEN the user presses F12 while validated changes await saving, THE transaction type maintenance screen SHALL show 'Update was cancelled', discard the edits and redisplay the record as stored (changes backed out, state 'B'). | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:352-354, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:95-97 |
| TTRDM-BR-106 | Handle cancel from active maintenance | business rule | WHEN F12 is pressed while validated changes await F5 ('N'), THE Transaction Type Maintenance screen SHALL discard them, show 'Update was cancelled', set state 'B' and redisplay the stored values. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:352-354, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:94-97 |
| TTRDM-BR-107 | Handle cancel from active maintenance | historical artifact | THE F12 cancel handling SHALL set a 'type found in table' flag (FOUND-TRANTYPE-IN-TABLE) that nothing afterwards uses. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:352-354, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:94-97 |

### Worked examples

- TTRDM-BR-101: key = F12; screen state = 'N'; description typed = New text → The typed text is not read; the cancel outcome is decided and the screen redisplayed.
- TTRDM-BR-102: screen state = 'S'; key = F12 → Empty type code field and 'Enter transaction type to be maintained'.
- TTRDM-BR-103: screen state = delete awaiting confirmation ('9'); key pressed = F12 → 'Delete was cancelled' shown; record not deleted; prompt 'Enter transaction type to be maintained'
- TTRDM-BR-104: screen state = '9'; key = F12 → Nothing is deleted; message 'Delete was cancelled'; empty search screen.
- TTRDM-BR-107: key = F12; screen state = 'S' → The flag is set but the outcome is the same as without it.

## Decision tables

#### F12 on the transaction type maintenance screen

| Key | Current state | Cancel outcome | Rule |
|---|---|---|---|
| F12 | 'S' (details shown) | Drop the record; empty search screen with 'Enter transaction type to be maintained' | TTRDM-BR-102 |
| F12 | '9' (delete awaits confirmation) | Delete cancelled, record kept; 'Delete was cancelled'; empty search screen | TTRDM-BR-104 |
| F12 | 'N' (validated changes await saving) | Edits discarded; 'Update was cancelled'; state 'B'; stored values redisplayed | TTRDM-BR-106 |
| F12 | 'E', 'B', 'X', 'R' or any other state | **Gap:** No rule states what F12 does in states other than 'S', '9' and 'N'. | |


## Design notes

- TTRDM-BR-101: Give F12 in states 'N', '9' and 'S' its own route that skips input mapping and validation and goes straight to the cancel outcome.

## Open questions

- SME-187: When the operator leaves the transaction type description blank or enters characters that are not allowed, the legacy screen flags the error but shows no message. Should the new system show a message specific to the description, and if so, what should it say? (Business analyst) On TTRDM-BR-101.
- SME-188: The transaction type maintenance screen stops with a termination message when it finds itself in a state it does not expect. Which states count as unexpected, and what should the operator be told when this happens? (Application owner) On TTRDM-BR-101.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (5 in all).
