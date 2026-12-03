# Feature specification: Delete a transaction type

**Feature:** TTRDM-C15 · Transaction Type Reference Data Maintenance · Transaction Type Reference Maintenance

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TTRDM-C15)

As an administrator, I want to delete a transaction type after confirming it, so that obsolete transaction types are removed from the reference data.

Lets an administrator delete an obsolete transaction type after a second, explicit confirmation. It must never delete a type that transaction categories still refer to, and must always say plainly whether the delete happened.

**Acceptance scenarios:**

1. **Given** Transaction type shown: 01; Key pressed: F4, **when** the Transaction Type Maintenance screen processes these inputs, **then** Nothing is deleted yet; the screen shows 'Delete this record ? Press F4 to confirm'. (TTRDM-C15-AC-01)
2. **Given** Transaction type shown: 01; Screen state: awaiting delete confirmation; Key pressed: F4, **when** the Transaction Type Maintenance processes these inputs, **then** Type '01' is deleted from the transaction type table and the screen is redisplayed with the result. (TTRDM-C15-AC-02)
3. **Given** Transaction type: 05; Category records for type 05: none; Confirmation: F4 pressed twice, **when** the Transaction Type Maintenance processes these inputs, **then** Type '05' is removed and committed; the screen shows 'Delete successful.' (TTRDM-C15-AC-03)
4. **Given** Transaction type '01' is shown awaiting delete confirmation (state '9'), and transaction category records still refer to type '01', **when** The administrator presses F4 to confirm, and the database refuses the delete with SQLCODE -532, **then** Type '01' is still stored, and the error shown is 'Please delete associated child records first:SQLCODE :' followed by the code and the database message, cut to 75 characters (TTRDM-C15-AC-04)
5. **Given** Transaction type '01' is shown awaiting delete confirmation (state '9'), **when** The administrator presses F4 to confirm, and the delete fails with a database code other than -532, **then** The state is delete failed ('6'), 'Changes unsuccessful' is shown, the error 'Delete failed with message:SQLCODE :' is shown followed by the code and database message, and the type code is highlighted in red (TTRDM-C15-AC-05)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C15-N-01**: The system shall ask the administrator to confirm before deleting a transaction type, showing 'Delete this record ? Press F4 to confirm' while the shown details cannot be edited. (restates TTRDM-REQ-F-119)
- **TTRDM-C15-N-02**: The system shall delete the displayed transaction type once the administrator confirms, and report 'Delete successful.' with the deleted type still shown. (restates TTRDM-REQ-F-120, TTRDM-REQ-F-121)
- **TTRDM-C15-N-03**: The system shall refuse to delete a transaction type that transaction categories still refer to, telling the administrator to delete the associated child records first. (restates TTRDM-REQ-F-122)
- **TTRDM-C15-N-04**: The system shall tell the administrator when a delete fails for any other reason, showing 'Changes unsuccessful' with the database error and highlighting the type code. (restates TTRDM-REQ-F-123)

## Requirements

### Functional requirements

- **TTRDM-REQ-F-119** (business rule): The system shall ask the administrator to confirm before deleting a transaction type, showing 'Delete this record ? Press F4 to confirm' while the shown details cannot be edited. *As built today:* While a transaction type's details are shown (state 'S'), when the administrator presses F4, the system shall switch to awaiting delete confirmation (state '9'), keep all fields protected and show the message 'Delete this record ? Press F4 to confirm'. Rules: TTRDM-BR-147.
- **TTRDM-REQ-F-120** (business rule): The system shall delete the displayed transaction type once the administrator confirms, and report 'Delete successful.' with the deleted type still shown. *As built today:* While the delete confirmation is awaited (state '9'), when the administrator presses F4 again, the system shall mark the delete as started (state '8'), delete the displayed type code from the transaction type table (CARDDEMO.TRANSACTION_TYPE), and redisplay the screen with the outcome. Rules: TTRDM-BR-148.
- **TTRDM-REQ-F-121** (business rule): The system shall delete the displayed transaction type once the administrator confirms, and report 'Delete successful.' with the deleted type still shown. *As built today:* When the delete of the transaction type succeeds, the system shall commit the change, set the state to delete done ('7') and show 'Delete successful.' with the deleted type still displayed. Rules: TTRDM-BR-149.
- **TTRDM-REQ-F-122** (error handling): The system shall refuse to delete a transaction type that transaction categories still refer to, telling the administrator to delete the associated child records first. *As built today:* If the delete is refused because transaction type category records still refer to the type (SQLCODE -532), then the system shall not delete it and shall show the error 'Please delete associated child records first:SQLCODE :' followed by the code and the database message, cut to 75 characters. Rules: TTRDM-BR-150.
- **TTRDM-REQ-F-123** (error handling): The system shall tell the administrator when a delete fails for any other reason, showing 'Changes unsuccessful' with the database error and highlighting the type code. *As built today:* If the delete fails for any other database reason, then the system shall set the state to delete failed ('6'), show 'Changes unsuccessful', show the error 'Delete failed with message:SQLCODE :' followed by the code and database message, and highlight the type code in red. Rules: TTRDM-BR-151.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-147 | Request delete confirmation | business rule | WHEN the administrator presses F4 while a transaction type's details are shown (state 'S'), THE Transaction Type Maintenance screen SHALL switch to awaiting delete confirmation (state '9'), keep all fields protected and show the message 'Delete this record ? Press F4 to confirm'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1624-1663, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1264 |
| TTRDM-BR-148 | Execute confirmed transaction type deletion | business rule | WHEN the administrator presses F4 again while the delete confirmation is awaited (state '9'), THE Transaction Type Maintenance SHALL mark the delete as started (state '8') and delete the displayed type code from the transaction type table (CARDDEMO.TRANSACTION_TYPE), then redisplay the screen with the outcome. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1624-1663, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1264 |
| TTRDM-BR-149 | Confirm successful deletion | business rule | WHEN the delete of the transaction type succeeds, THE Transaction Type Maintenance SHALL commit the change, set the state to delete done ('7') and show 'Delete successful.' with the deleted type still displayed. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1624-1663, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1264 |
| TTRDM-BR-150 | Delete transaction type with outcome | error handling | WHEN the delete is refused because transaction type category records still refer to the type (SQLCODE -532), THE Transaction Type Maintenance SHALL not delete it and SHALL show the error 'Please delete associated child records first:SQLCODE :' followed by the code and the database message, cut to 75 characters. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1624-1663, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1264 |
| TTRDM-BR-151 | Inform operator of failed delete | error handling | WHEN the delete fails for any other database reason, THE Transaction Type Maintenance SHALL set the state to delete failed ('6'), show 'Changes unsuccessful', show the error 'Delete failed with message:SQLCODE :' followed by the code and database message, and highlight the type code in red. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:482-498, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1624-1663, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1229-1234, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1264 |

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

- SME-194: How critical is the rule that deleting a transaction type takes two confirmed steps and is blocked when related records exist? Is it central to the system's purpose, or costly if wrong? (Product owner) On TTRDM-BR-151.
- DEF-072: Is this intended? On the child-record refusal (SQLCODE -532) the program leaves the state at delete started ('8'), which has no message case, so the info line falls back to 'Enter transaction type to be maintained' while all fields stay protected, and the type is not highlighted as failed. The message also repeats the database text (SQLERRM appended twice) and is cut at 75 characters. (Subject-matter expert) On TTRDM-BR-147, TTRDM-BR-148, TTRDM-BR-149, TTRDM-BR-151.

### Decision table gaps

- Outcome of a confirmed delete: No rule states the resulting state or the general message for this case.
