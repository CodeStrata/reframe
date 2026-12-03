# Feature specification: Navigate the Delete User screen

**Feature:** USPM-C09 · User Security Profile Management · User Security Profile Management

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (USPM-C09)

As an administrator, I want the Delete User screen to respond to the keys I press, so that I can return, clear the screen, or be told when a key is not supported.

The Delete User screen lets the administrator return to where they came from, go to the Admin menu, clear the screen, or be told when a key does nothing. None of these keys may delete a user.

**Acceptance scenarios:**

1. **Given** Key: PF4; User ID: USER0001, **when** the Delete User screen processes these inputs, **then** The screen is shown again with every field empty (USPM-C09-AC-01)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C09-N-01**: The system shall let the administrator return from the Delete User screen to the screen they came from (PF3), or to the Admin menu when there is none, and go straight to the Admin menu (PF12). (restates USPM-REQ-F-069, USPM-REQ-F-071)
- **USPM-C09-N-02**: The system shall let the administrator clear the Delete User screen (PF4). (restates USPM-REQ-F-070)
- **USPM-C09-N-03**: The system shall answer any unsupported key on the Delete User screen with 'Invalid key pressed. Please see below...'. (restates USPM-REQ-F-072)

## Requirements

### Functional requirements

- **USPM-REQ-F-069** (legacy interaction): The system shall let the administrator return from the Delete User screen to the screen they came from (PF3), or to the Admin menu when there is none, and go straight to the Admin menu (PF12). *As built today:* When the administrator presses PF3, the system shall return from the Delete User screen to the program that opened it, or to the admin menu (COADM01C) if no calling program is recorded. Rules: USPM-BR-073.
- **USPM-REQ-F-070** (formatting): The system shall let the administrator clear the Delete User screen (PF4). *As built today:* When the administrator presses PF4, the system shall clear the User ID, first name, last name, user type and message on the Delete User screen, and put the cursor on the User ID. Rules: USPM-BR-074.
- **USPM-REQ-F-071** (legacy interaction): The system shall let the administrator return from the Delete User screen to the screen they came from (PF3), or to the Admin menu when there is none, and go straight to the Admin menu (PF12). *As built today:* When the administrator presses PF12, the system shall go from the Delete User screen to the admin menu (COADM01C), whichever program opened it. Rules: USPM-BR-075.
- **USPM-REQ-F-072** (legacy interaction): The system shall answer any unsupported key on the Delete User screen with 'Invalid key pressed. Please see below...'. *As built today:* If the administrator presses any key other than Enter, PF3, PF4, PF5 or PF12, then the system shall flag an error and show the Delete User screen again with the message 'Invalid key pressed. Please see below...'. Rules: USPM-BR-076.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-073 | Route operator request by key pressed | legacy interaction | WHEN the administrator presses PF3, THE Delete User screen SHALL return to the program that opened it (for example the user list COUSR00C), or to the admin menu (COADM01C) if no calling program is recorded. | high | app/cbl/COUSR03C.cbl:106-131, app/cbl/COUSR03C.cbl:197-208, app/cbl/COUSR03C.cbl:341-356, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-074 | Route operator request by key pressed | formatting | WHEN the administrator presses PF4, THE Delete User screen SHALL clear the User ID, first name, last name, user type and message, and put the cursor on the User ID. | high | app/cbl/COUSR03C.cbl:106-131, app/cbl/COUSR03C.cbl:197-208, app/cbl/COUSR03C.cbl:341-356, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-075 | Route operator request by key pressed | legacy interaction | WHEN the administrator presses PF12, THE Delete User screen SHALL go to the admin menu (COADM01C), whichever program opened it. | high | app/cbl/COUSR03C.cbl:106-131, app/cbl/COUSR03C.cbl:197-208, app/cbl/COUSR03C.cbl:341-356, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-076 | Reject unsupported key press | legacy interaction | WHEN the administrator presses any key other than Enter, PF3, PF4, PF5 or PF12, THE Delete User screen SHALL flag an error and show the screen again with the message 'Invalid key pressed. Please see below...'. | high | app/cbl/COUSR03C.cbl:106-131, app/cbl/COUSR03C.cbl:197-208, app/cbl/COUSR03C.cbl:341-356, app/cpy/CSMSG01Y.cpy:20-21 |

### Key entities

- CSUSR01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-216: On the Delete User screen, should the system refuse the delete when the user's record could not be retrieved first, and what message should the operator see when retrieval or deletion fails for a reason other than 'not found'? (Security team) On USPM-BR-075, USPM-BR-076.
- SME-217: What should the Delete User screen do when it is opened directly, without coming from another screen? (Security team) On USPM-BR-075, USPM-BR-076.
- SME-218: After a user is looked up on the Delete User screen, should the record be held until the delete is confirmed, or should the delete check the record again on its own? (Security team) On USPM-BR-075, USPM-BR-076.
- SME-219: Where should PF3 and PF12 take the operator from the Delete User screen? (Security team) On USPM-BR-075, USPM-BR-076.

### Decision table gaps

None.
