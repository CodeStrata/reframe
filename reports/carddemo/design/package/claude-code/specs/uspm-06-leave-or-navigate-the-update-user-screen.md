# Leave or navigate the Update User screen (USPM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

User Security Profile Management · User Security Profile Management · runs as online · risk high

## Introduction

The Update User screen lets the administrator save and go back where they came from, cancel back to the Admin menu without saving, or be told when a key does nothing. Leaving without saving must never change the user.

**User story:** As an administrator, I want the Update User screen to respond to the keys I press, so that I can save and return, cancel back to the Admin menu, or be told when a key is not supported.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C06-N-01**: The system shall let the administrator save and return to the screen they came from (PF3), or to the Admin menu when there is none. (restates USPM-REQ-F-059)
- **USPM-C06-N-02**: The system shall let the administrator leave the Update User screen for the Admin menu without saving (PF12). (restates USPM-REQ-F-060)
- **USPM-C06-N-03**: The system shall answer any unsupported key on the Update User screen with 'Invalid key pressed. Please see below...'. (restates USPM-REQ-F-061)

## Requirements

### Requirement 1: USPM-REQ-F-059 (legacy interaction)

**Business need (USPM-C06-N-01):** The system shall let the administrator save and return to the screen they came from (PF3), or to the Admin menu when there is none.

**As built today:** When the administrator presses PF3, the system shall attempt to save the changes on the Update User screen and then return to the program that called it, or to the Admin menu (COADM01C) when no caller is recorded.

#### Acceptance criteria

1. When the administrator presses PF3, the system shall attempt to save the changes on the Update User screen and then return to the program that called it, or to the Admin menu (COADM01C) when no caller is recorded. (rules USPM-BR-061)

### Requirement 2: USPM-REQ-F-060 (legacy interaction)

**Business need (USPM-C06-N-02):** The system shall let the administrator leave the Update User screen for the Admin menu without saving (PF12).

**As built today:** When the administrator presses PF12, the system shall return from the Update User screen to the Admin menu (COADM01C) without saving.

#### Acceptance criteria

1. When the administrator presses PF12, the system shall return from the Update User screen to the Admin menu (COADM01C) without saving. (rules USPM-BR-062)

### Requirement 3: USPM-REQ-F-061 (legacy interaction)

**Business need (USPM-C06-N-03):** The system shall answer any unsupported key on the Update User screen with 'Invalid key pressed. Please see below...'.

**As built today:** If any other key is pressed on the Update User screen, then the system shall show 'Invalid key pressed. Please see below...'.

#### Acceptance criteria

1. If any other key is pressed on the Update User screen, then the system shall show 'Invalid key pressed. Please see below...'. (rules USPM-BR-063)

## Screens and components

### User details (S-USER-DETAIL)

Review one user, change their name, password or user type, or delete them, all in one place. This merges the legacy Update User and Delete User screens. The user ID is prefilled when the screen is opened from the Users table, and another user can be fetched by ID. Deleting asks for confirmation in a dialog that shows the user's details.

Prototype: `ui-reference/index.html#/S-USER-DETAIL`. Replaces the legacy screens COUSR2A, COUSR3A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Save and return | button | Saves as Save does, then returns to the screen that opened this one |  | S-USER-LIST | USPM-REQ-F-059 |
| Cancel | link | Leaves without saving |  | S-USER-LIST | USPM-REQ-F-060 |
| Status | message | Success in green: 'User <id> has been updated ...'. Error summary with links to the fields. 'Unable to lookup User...' or 'Unable to Update User...' when the user store fails (response codes logged). 'User ID NOT found...' if the user vanished before the save | Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed |  | USPM-REQ-F-061 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Admin home | link |  |  |  | USPM-REQ-F-060 |

Also in its journeys, with nothing of this capability: Users (S-USER-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- USPM-BR-061 Route operator request by pressed key: an exit key, session plumbing.
- USPM-BR-062 Update User screen navigation and entry from user list: an exit key.
- USPM-BR-063 Route operator request by pressed key: an unsupported key.

## Data models

#### CSUSR01Y

File record of COUSR02C. Source: `app/cpy/CSUSR01Y.cpy`.

Record `SEC-USER-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| SEC-USR-ID |  | X(08) | text, 8 characters |  |  |  |
| SEC-USR-FNAME |  | X(20) | text, 20 characters |  |  |  |
| SEC-USR-LNAME |  | X(20) | text, 20 characters |  |  |  |
| SEC-USR-PWD |  | X(08) | text, 8 characters |  |  |  |
| SEC-USR-TYPE |  | X(01) | text, 1 character |  |  |  |
| SEC-USR-FILLER |  | X(23) | text, 23 characters |  |  |  |

- COCOM01Y (working storage of COUSR02C): see data-contracts.md.
- COTTL01Y (working storage of COUSR02C): see data-contracts.md.
- CSDAT01Y (working storage of COUSR02C): see data-contracts.md.
- CSMSG01Y (working storage of COUSR02C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-061 | Route operator request by pressed key | legacy interaction | WHEN the administrator presses PF3, THE Update User screen SHALL attempt to save the changes and then return to the program that called it, or to the Admin menu (COADM01C) when no caller is recorded. | high | app/cbl/COUSR02C.cbl:90-131, app/cbl/COUSR02C.cbl:203-216, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-062 | Update User screen navigation and entry from user list | legacy interaction | WHEN the administrator presses PF12, THE Update User screen SHALL return to the Admin menu (COADM01C) without saving. | high | app/cbl/COUSR02C.cbl:90-131, app/cbl/COUSR02C.cbl:203-216, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-063 | Route operator request by pressed key | legacy interaction | WHEN any other key is pressed, THE Update User screen SHALL show 'Invalid key pressed. Please see below...'. | high | app/cbl/COUSR02C.cbl:90-131, app/cbl/COUSR02C.cbl:203-216, app/cpy/CSMSG01Y.cpy:20-21 |

### Worked examples

- USPM-BR-061: Entered from = user list COUSR00C; Key = PF3 → Changes are saved if valid and the user list is shown
- USPM-BR-061: Caller recorded = none; Key = PF3 → Admin menu COADM01C is shown
- USPM-BR-062: Key = PF12; First name = changed → Admin menu shown; change not saved
- USPM-BR-063: Key = PF8 → 'Invalid key pressed. Please see below...' is shown

## Decision tables

#### Update User screen key handling

| Key pressed | Update User screen action | Rule |
|---|---|---|
| PF3 | Attempt to save changes, then return to the calling program, or to the Admin menu (COADM01C) when no caller is recorded | USPM-BR-061 |
| PF12 | Return to the Admin menu (COADM01C) without saving | USPM-BR-062 |
| Any other key | Show 'Invalid key pressed. Please see below...' | USPM-BR-063 |


## Design notes

None.

## Open questions

- SME-209: What should the Update User screen do when it is opened directly, without coming from another screen? (Business analyst) On USPM-BR-063.
- SME-210: What should pressing PF12 do on the Update User screen? (Business analyst) On USPM-BR-063.
- SME-211: On the Update User screen, when the operator chooses 'save and return' (PF3), should the screen still return to the previous screen if the save fails (a required field is missing, the user is not found, nothing changed, or the write fails), or should it stay so the operator can fix the problem? Separately, should the Update User function itself make sure only administrators can use it? (Security administrator) On USPM-BR-062, USPM-BR-063.
- SME-212: After a user's record is looked up on the Update User screen, should it be locked until the changes are saved, or should the system instead detect conflicting changes at save time? (Architecture team) On USPM-BR-063.
- SME-213: The Update User screen shows the user's stored password. Should the new system keep displaying passwords this way? (Security team) On USPM-BR-063.
- SME-214: The Update User screen is driven by Enter, PF3, PF4 and PF5. What controls should replace these keys in the new user interface? (UX team) On USPM-BR-063.
- DEF-098: Is this intended? On PF3 the program transfers back to the caller even when the save failed validation or found nothing changed, so the error message is never shown and the administrator may not notice the update was not saved. (Subject-matter expert) On USPM-BR-062, USPM-BR-063.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (0 in all).
