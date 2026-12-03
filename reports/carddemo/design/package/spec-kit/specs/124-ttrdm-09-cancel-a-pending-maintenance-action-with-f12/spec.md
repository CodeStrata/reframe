# Feature specification: Cancel a pending maintenance action with F12

**Feature:** TTRDM-C09 · Transaction Type Reference Data Maintenance · Transaction Type Reference Maintenance

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TTRDM-C09)

As an administrator, I want to cancel a pending delete or update with F12, so that nothing is changed when I decide not to proceed.

Lets an administrator back out of the maintenance screen with F12: leave a shown type, cancel a pending delete, or discard validated edits before saving. It must never change the stored transaction type when cancelling, and must act at once without checking what is on the screen.

**Acceptance scenarios:**

1. **Given** key: F12; screen state: 'N'; description typed: New text, **when** the Transaction Type Maintenance screen processes these inputs, **then** The typed text is not read; the cancel outcome is decided and the screen redisplayed. (TTRDM-C09-AC-01)
2. **Given** screen state: 'S'; key: F12, **when** the Transaction Type Maintenance screen processes these inputs, **then** Empty type code field and 'Enter transaction type to be maintained'. (TTRDM-C09-AC-02)
3. **Given** screen state: '9'; key: F12, **when** the Transaction Type Maintenance screen processes these inputs, **then** Nothing is deleted; message 'Delete was cancelled'; empty search screen. (TTRDM-C09-AC-03)
4. **Given** key: F12; screen state: 'S', **when** the F12 cancel handling processes these inputs, **then** The flag is set but the outcome is the same as without it. (TTRDM-C09-AC-04)
5. **Given** Type '01' is stored with description 'Purchase' and the edited description 'Purchase Return' has been validated and awaits saving (state 'N'), **when** The administrator presses F12, **then** 'Update was cancelled' is shown, the state becomes 'B', the screen shows 'Purchase', and the stored type is unchanged (TTRDM-C09-AC-05)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C09-N-01**: The system shall act on a cancel (F12) immediately, without validating what is on the screen or relying on any separate record-found marker. (restates TTRDM-REQ-F-081, TTRDM-REQ-N-004)
- **TTRDM-C09-N-02**: The system shall return the administrator to an empty search screen with 'Enter transaction type to be maintained' when they cancel out of a shown transaction type. (restates TTRDM-REQ-F-082)
- **TTRDM-C09-N-03**: The system shall cancel a pending delete on F12, keeping the transaction type, showing 'Delete was cancelled' and asking for a new code. (restates TTRDM-REQ-F-083)
- **TTRDM-C09-N-04**: The system shall discard validated but unsaved edits on F12, showing 'Update was cancelled' and the stored values again. (restates TTRDM-REQ-F-084)

## Requirements

### Functional requirements

- **TTRDM-REQ-F-081** (design note): The system shall act on a cancel (F12) immediately, without validating what is on the screen or relying on any separate record-found marker. *As built today:* When F12 is pressed while changes await confirmation ('N'), a delete awaits confirmation ('9') or details are shown ('S'), the system shall go straight to deciding the cancel outcome without reading or validating the screen input. Rules: TTRDM-BR-101.
- **TTRDM-REQ-F-082** (business rule): The system shall return the administrator to an empty search screen with 'Enter transaction type to be maintained' when they cancel out of a shown transaction type. *As built today:* When F12 is pressed while a transaction type is shown ('S'), the system shall drop the record and return to an empty search screen with 'Enter transaction type to be maintained'. Rules: TTRDM-BR-102.
- **TTRDM-REQ-F-083** (business rule): The system shall cancel a pending delete on F12, keeping the transaction type, showing 'Delete was cancelled' and asking for a new code. *As built today:* When F12 is pressed while a delete awaits confirmation ('9'), the system shall cancel the delete, keep the record, show 'Delete was cancelled' and return to an empty screen asking for a transaction type code. Rules: TTRDM-BR-103, TTRDM-BR-104.
- **TTRDM-REQ-F-084** (business rule): The system shall discard validated but unsaved edits on F12, showing 'Update was cancelled' and the stored values again. *As built today:* When F12 is pressed while validated changes await saving ('N'), the system shall discard the edits, show 'Update was cancelled', set state 'B' and redisplay the record as stored. Rules: TTRDM-BR-105, TTRDM-BR-106.
- **TTRDM-REQ-N-004** (historical artifact): The system shall act on a cancel (F12) immediately, without validating what is on the screen or relying on any separate record-found marker. *As built today:* The system shall not rely on the 'type found in table' flag set by F12 cancel handling, since nothing afterwards uses it. Rules: TTRDM-BR-107.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-101 | Route request by key and state | design note | WHEN F12 is pressed while changes await confirmation ('N'), a delete awaits confirmation ('9') or details are shown ('S'), THE Transaction Type Maintenance screen SHALL go straight to deciding the cancel outcome without reading or validating the screen input. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:548-555 |
| TTRDM-BR-102 | Handle cancel from active maintenance | business rule | WHEN F12 is pressed while a transaction type is shown ('S'), THE Transaction Type Maintenance screen SHALL drop the record and return to an empty search screen with 'Enter transaction type to be maintained'. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:352-354, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:94-97 |
| TTRDM-BR-103 | Cancel pending delete or update | legacy interaction | WHEN the user presses F12 while a delete awaits confirmation, THE transaction type maintenance screen SHALL show 'Delete was cancelled', keep the record, and return to asking for a transaction type code. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:352-354, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:95-97 |
| TTRDM-BR-104 | Handle cancel from active maintenance | business rule | WHEN F12 is pressed while a delete awaits confirmation ('9'), THE Transaction Type Maintenance screen SHALL cancel the delete, show 'Delete was cancelled' and return to an empty search screen. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:352-354, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:94-97 |
| TTRDM-BR-105 | Cancel pending delete or update | business rule | WHEN the user presses F12 while validated changes await saving, THE transaction type maintenance screen SHALL show 'Update was cancelled', discard the edits and redisplay the record as stored (changes backed out, state 'B'). | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:352-354, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:95-97 |
| TTRDM-BR-106 | Handle cancel from active maintenance | business rule | WHEN F12 is pressed while validated changes await F5 ('N'), THE Transaction Type Maintenance screen SHALL discard them, show 'Update was cancelled', set state 'B' and redisplay the stored values. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:352-354, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:94-97 |
| TTRDM-BR-107 | Handle cancel from active maintenance | historical artifact | THE F12 cancel handling SHALL set a 'type found in table' flag (FOUND-TRANTYPE-IN-TABLE) that nothing afterwards uses. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:984-1010, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:352-354, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:94-97 |

### Key entities

- CSMSG02Y (file record)
- TRANSACTION_TYPE (table)
- TRANSACTION_TYPE_CATEGORY (table)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSETATY (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CSUTLDWY (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-187: When the operator leaves the transaction type description blank or enters characters that are not allowed, the legacy screen flags the error but shows no message. Should the new system show a message specific to the description, and if so, what should it say? (Business analyst) On TTRDM-BR-101.
- SME-188: The transaction type maintenance screen stops with a termination message when it finds itself in a state it does not expect. Which states count as unexpected, and what should the operator be told when this happens? (Application owner) On TTRDM-BR-101.

### Decision table gaps

- F12 on the transaction type maintenance screen: No rule states what F12 does in states other than 'S', '9' and 'N'.
