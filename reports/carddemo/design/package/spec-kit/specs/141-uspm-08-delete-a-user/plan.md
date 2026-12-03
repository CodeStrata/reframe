# Implementation plan: Delete a user (USPM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Users (S-USER-LIST)

Find a user by browsing a paged table that can start from a chosen user ID, and edit or delete a user straight from the row. This replaces typed U/D selection codes and the F7/F8 paging keys.

Prototype: `ui-reference/index.html#/S-USER-LIST`. Replaces the legacy screens COUSR0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Status | message | Paging notices, read failures, and the success message carried back after a delete ('User <id> has been deleted ...'). Announced to screen readers | A failed read stops the page and shows 'Unable to lookup User...'. Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed |  |  |

### User details (S-USER-DETAIL)

Review one user, change their name, password or user type, or delete them, all in one place. This merges the legacy Update User and Delete User screens. The user ID is prefilled when the screen is opened from the Users table, and another user can be fetched by ID. Deleting asks for confirmation in a dialog that shows the user's details.

Prototype: `ui-reference/index.html#/S-USER-DETAIL`. Replaces the legacy screens COUSR2A, COUSR3A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Delete user | button | Opens the delete confirmation; styled as a destructive action, kept apart from Save |  |  | USPM-REQ-F-067 |
| Delete this user? | dialog | User ID, first name, last name and user type of the user to delete, with Delete and Cancel buttons; focus starts on Cancel. After a delete, returns to Users with 'User <id> has been deleted ...' | User ID must not be empty: 'User ID can NOT be empty...'. If the user no longer exists: 'User ID NOT found...', and nothing is deleted | S-USER-LIST | USPM-REQ-F-067, USPM-REQ-F-068 |


## Data model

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

## Design notes

None.

## Decision tables

#### PF5 delete outcome

| User ID entered | User ID in user security file | Delete result | Rule |
|---|---|---|---|
| Blank or low-values | - | Flag error, show 'User ID can NOT be empty...', cursor on User ID, stop processing |  |
| Filled in | No | Show 'User ID NOT found...', still attempt delete, end with 'Unable to Update User...' and cursor on first name | USPM-BR-072 |
| Filled in | Yes | Delete the record from USRSEC, clear screen fields, show 'User <id> has been deleted ...' in green | USPM-BR-070 |

