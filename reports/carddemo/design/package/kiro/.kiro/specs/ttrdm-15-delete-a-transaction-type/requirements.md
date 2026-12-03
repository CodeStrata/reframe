# Requirements: Delete a transaction type (TTRDM-C15)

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
