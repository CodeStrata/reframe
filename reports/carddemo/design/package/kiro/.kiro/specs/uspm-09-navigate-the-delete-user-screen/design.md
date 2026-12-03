# Design: Navigate the Delete User screen (USPM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

The Delete User screen lets the administrator return to where they came from, go to the Admin menu, clear the screen, or be told when a key does nothing. None of these keys may delete a user.

Runs as online. Journeys: J23.

## Screens and components

### User details (S-USER-DETAIL)

Review one user, change their name, password or user type, or delete them, all in one place. This merges the legacy Update User and Delete User screens. The user ID is prefilled when the screen is opened from the Users table, and another user can be fetched by ID. Deleting asks for confirmation in a dialog that shows the user's details.

Prototype: `ui-reference/index.html#/S-USER-DETAIL`. Replaces the legacy screens COUSR2A, COUSR3A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Clear | button | Clears User ID, the profile fields and the message; focus goes to User ID |  |  | USPM-REQ-F-070 |
| Back to users | link |  |  | S-USER-LIST | USPM-REQ-F-069 |
| Status | message | Success in green: 'User <id> has been updated ...'. Error summary with links to the fields. 'Unable to lookup User...' or 'Unable to Update User...' when the user store fails (response codes logged). 'User ID NOT found...' if the user vanished before the save | Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed |  | USPM-REQ-F-072 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Admin home | link |  |  |  | USPM-REQ-F-071 |

Also in its journeys, with nothing of this capability: Users (S-USER-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- USPM-BR-073 Route operator request by key pressed: an exit key, session plumbing.
- USPM-BR-075 Route operator request by key pressed: an exit key.
- USPM-BR-076 Reject unsupported key press: an unsupported key.

## Data models

#### CSUSR01Y

File record of COUSR03C. Source: `app/cpy/CSUSR01Y.cpy`.

Record `SEC-USER-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| SEC-USR-ID |  | X(08) | text, 8 characters |  |  |  |
| SEC-USR-FNAME |  | X(20) | text, 20 characters |  |  |  |
| SEC-USR-LNAME |  | X(20) | text, 20 characters |  |  |  |
| SEC-USR-PWD |  | X(08) | text, 8 characters |  |  |  |
| SEC-USR-TYPE |  | X(01) | text, 1 character |  |  |  |
| SEC-USR-FILLER |  | X(23) | text, 23 characters |  |  |  |

- COCOM01Y (working storage of COUSR03C): see data-contracts.md.
- COTTL01Y (working storage of COUSR03C): see data-contracts.md.
- CSDAT01Y (working storage of COUSR03C): see data-contracts.md.
- CSMSG01Y (working storage of COUSR03C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-073 | Route operator request by key pressed | legacy interaction | WHEN the administrator presses PF3, THE Delete User screen SHALL return to the program that opened it (for example the user list COUSR00C), or to the admin menu (COADM01C) if no calling program is recorded. | high | app/cbl/COUSR03C.cbl:106-131, app/cbl/COUSR03C.cbl:197-208, app/cbl/COUSR03C.cbl:341-356, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-074 | Route operator request by key pressed | formatting | WHEN the administrator presses PF4, THE Delete User screen SHALL clear the User ID, first name, last name, user type and message, and put the cursor on the User ID. | high | app/cbl/COUSR03C.cbl:106-131, app/cbl/COUSR03C.cbl:197-208, app/cbl/COUSR03C.cbl:341-356, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-075 | Route operator request by key pressed | legacy interaction | WHEN the administrator presses PF12, THE Delete User screen SHALL go to the admin menu (COADM01C), whichever program opened it. | high | app/cbl/COUSR03C.cbl:106-131, app/cbl/COUSR03C.cbl:197-208, app/cbl/COUSR03C.cbl:341-356, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-076 | Reject unsupported key press | legacy interaction | WHEN the administrator presses any key other than Enter, PF3, PF4, PF5 or PF12, THE Delete User screen SHALL flag an error and show the screen again with the message 'Invalid key pressed. Please see below...'. | high | app/cbl/COUSR03C.cbl:106-131, app/cbl/COUSR03C.cbl:197-208, app/cbl/COUSR03C.cbl:341-356, app/cpy/CSMSG01Y.cpy:20-21 |

### Worked examples

- USPM-BR-073: Key = PF3; Opened from = COUSR00C → Control returns to the user list COUSR00C
- USPM-BR-073: Key = PF3; Opened from = (blank) → Control goes to the admin menu COADM01C
- USPM-BR-074: Key = PF4; User ID = USER0001 → The screen is shown again with every field empty
- USPM-BR-075: Key = PF12; Opened from = COUSR00C → Control goes to the admin menu COADM01C
- USPM-BR-076: Key = PF7 → The screen shows 'Invalid key pressed. Please see below...'

## Decision tables

#### Delete User screen key handling

| Key pressed | Delete User screen action | Rule |
|---|---|---|
| Enter | Look up the entered User ID |  |
| PF3 | Return to the program that opened it, or the admin menu (COADM01C) if none recorded | USPM-BR-073 |
| PF4 | Clear User ID, first name, last name, user type and message; cursor on User ID | USPM-BR-074 |
| PF5 | Delete the user whose ID is entered |  |
| PF12 | Go to the admin menu (COADM01C) | USPM-BR-075 |
| Any other key | Flag error and show 'Invalid key pressed. Please see below...' | USPM-BR-076 |


## Design notes

None.

## Open questions

- SME-216: On the Delete User screen, should the system refuse the delete when the user's record could not be retrieved first, and what message should the operator see when retrieval or deletion fails for a reason other than 'not found'? (Security team) On USPM-BR-075, USPM-BR-076.
- SME-217: What should the Delete User screen do when it is opened directly, without coming from another screen? (Security team) On USPM-BR-075, USPM-BR-076.
- SME-218: After a user is looked up on the Delete User screen, should the record be held until the delete is confirmed, or should the delete check the record again on its own? (Security team) On USPM-BR-075, USPM-BR-076.
- SME-219: Where should PF3 and PF12 take the operator from the Delete User screen? (Security team) On USPM-BR-075, USPM-BR-076.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (1 in all).