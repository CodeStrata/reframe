# Implementation plan: Look up a user before deletion (USPM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### User details (S-USER-DETAIL)

Review one user, change their name, password or user type, or delete them, all in one place. This merges the legacy Update User and Delete User screens. The user ID is prefilled when the screen is opened from the Users table, and another user can be fetched by ID. Deleting asks for confirmation in a dialog that shows the user's details.

Prototype: `ui-reference/index.html#/S-USER-DETAIL`. Replaces the legacy screens COUSR2A, COUSR3A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| User ID | text | Prefilled and looked up automatically when opened from the Users table; can be changed to fetch another user | Required for find, save or delete: 'User ID can NOT be empty...'. Unknown ID: 'User ID NOT found...'; the profile fields stay blank and focus stays on User ID |  | USPM-REQ-F-062, USPM-REQ-F-064, USPM-REQ-F-065 |
| Find | button |  |  |  | USPM-REQ-F-063 |
| Delete this user? | dialog | User ID, first name, last name and user type of the user to delete, with Delete and Cancel buttons; focus starts on Cancel. After a delete, returns to Users with 'User <id> has been deleted ...' | User ID must not be empty: 'User ID can NOT be empty...'. If the user no longer exists: 'User ID NOT found...', and nothing is deleted | S-USER-LIST | USPM-REQ-F-066 |

Also in its journeys, with nothing of this capability: Users (S-USER-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- USPM-BR-064 Prepare deletion screen on first entry: session plumbing.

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

#### User lookup outcome on the Delete User screen

| User ID entered | User ID in user security file | Screen result | Rule |
|---|---|---|---|
| Blank or low-values | - | Flag error, show 'User ID can NOT be empty...', cursor on User ID, stop processing | USPM-BR-067 |
| Filled in | No | Flag error, show 'User ID NOT found...', cursor on User ID, name and type blank | USPM-BR-068 |
| Filled in | Yes | Show first name, last name, user type and 'Press PF5 key to delete this user ...' in neutral colour, cursor on User ID | USPM-BR-069 |

