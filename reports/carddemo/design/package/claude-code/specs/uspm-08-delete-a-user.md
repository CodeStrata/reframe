# Delete a user (USPM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

User Security Profile Management · User Security Profile Management · runs as online · risk high

## Introduction

Administrators delete a user's security record so that person can no longer sign on. Only the user whose ID is on the screen may be removed, and the deletion must be confirmed with 'User <id> has been deleted ...'. Deleting an unknown user ID must be reported, not silently accepted.

**User story:** As an administrator, I want to delete a user's security record, so that the user can no longer sign on to the application.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C08-N-01**: The system shall delete the user whose user ID is on the Delete User screen, so they can no longer sign on, and confirm with 'User <id> has been deleted ...' on a cleared screen. (restates USPM-REQ-F-067)
- **USPM-C08-N-02**: The system shall report 'User ID NOT found...' and 'Unable to Update User...' when asked to delete a user ID that does not exist. (restates USPM-REQ-F-068)

## Requirements

### Requirement 1: USPM-REQ-F-067 (business rule)

**Business need (USPM-C08-N-01):** The system shall delete the user whose user ID is on the Delete User screen, so they can no longer sign on, and confirm with 'User <id> has been deleted ...' on a cleared screen.

**As built today:** When the administrator presses PF5 on the Delete User screen with a non-empty User ID, the system shall retrieve the user record for update, delete it from the user security store (USRSEC), clear the screen fields, and show 'User <id> has been deleted ...' in green.

#### Acceptance criteria

1. When the administrator presses PF5 on the Delete User screen with a non-empty User ID, the system shall retrieve the user record for update, delete it from the user security store (USRSEC), clear the screen fields, and show 'User <id> has been deleted ...' in green. (rules USPM-BR-070, USPM-BR-071)
2. GIVEN Key: PF5; User ID: USER0001 WHEN the Delete User screen processes these inputs THEN User USER0001 is deleted from the user security file (USPM-C08-AC-01; USPM-BR-071) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: USPM-REQ-F-068 (error handling)

**Business need (USPM-C08-N-02):** The system shall report 'User ID NOT found...' and 'Unable to Update User...' when asked to delete a user ID that does not exist.

**As built today:** If the administrator presses PF5 for a User ID that is not in the user security file, then the system shall show 'User ID NOT found...', still attempt the delete, and end with 'Unable to Update User...' and the cursor on the first name.

#### Acceptance criteria

1. If the administrator presses PF5 for a User ID that is not in the user security file, then the system shall show 'User ID NOT found...', still attempt the delete, and end with 'Unable to Update User...' and the cursor on the first name. (rules USPM-BR-072)
2. GIVEN Key: PF5; User ID: NOUSER01 (not on file) WHEN the Delete User screen processes these inputs THEN 'User ID NOT found...' is sent, then replaced by 'Unable to Update User...' (USPM-C08-AC-02; USPM-BR-072) *Legacy interaction: PF5, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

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
| USPM-BR-070 | Delete confirmed user account | business rule | WHEN the operator presses PF5 with a non-empty user ID, THE User Deletion SHALL retrieve the user record for update, delete it from the user security store (`USRSEC`), clear the screen fields, and show 'User <id> has been deleted ...' in green | medium | app/cbl/COUSR03C.cbl:188-192,305,307-311,313-322, app/cbl/COUSR03C.cbl:174-192 |
| USPM-BR-071 | Route operator request by key pressed | business rule | WHEN the administrator presses PF5, THE Delete User screen SHALL delete the user whose ID is entered. | high | app/cbl/COUSR03C.cbl:106-131, app/cbl/COUSR03C.cbl:197-208, app/cbl/COUSR03C.cbl:341-356, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-072 | Report user not found on delete | error handling | WHEN the administrator presses PF5 for a User ID that is not in the user security file, THE Delete User screen SHALL show 'User ID NOT found...', but still attempt the delete; the screen then ends with 'Unable to Update User...' and the cursor on the first name. | medium | app/cbl/COUSR03C.cbl:174-192, app/cbl/COUSR03C.cbl:287-292, app/cbl/COUSR03C.cbl:305-336 |

### Worked examples

- USPM-BR-071: Key = PF5; User ID = USER0001 → User USER0001 is deleted from the user security file
- USPM-BR-072: Key = PF5; User ID = NOUSER01 (not on file) → 'User ID NOT found...' is sent, then replaced by 'Unable to Update User...'

## Decision tables

#### PF5 delete outcome

| User ID entered | User ID in user security file | Delete result | Rule |
|---|---|---|---|
| Blank or low-values | - | Flag error, show 'User ID can NOT be empty...', cursor on User ID, stop processing |  |
| Filled in | No | Show 'User ID NOT found...', still attempt delete, end with 'Unable to Update User...' and cursor on first name | USPM-BR-072 |
| Filled in | Yes | Delete the record from USRSEC, clear screen fields, show 'User <id> has been deleted ...' in green | USPM-BR-070 |


## Design notes

None.

## Open questions

- SME-216: On the Delete User screen, should the system refuse the delete when the user's record could not be retrieved first, and what message should the operator see when retrieval or deletion fails for a reason other than 'not found'? (Security team) On USPM-BR-070, USPM-BR-072, USPM-BR-071.
- SME-217: What should the Delete User screen do when it is opened directly, without coming from another screen? (Security team) On USPM-BR-070, USPM-BR-072, USPM-BR-071.
- SME-218: After a user is looked up on the Delete User screen, should the record be held until the delete is confirmed, or should the delete check the record again on its own? (Security team) On USPM-BR-070, USPM-BR-072, USPM-BR-071.
- SME-219: Where should PF3 and PF12 take the operator from the Delete User screen? (Security team) On USPM-BR-070, USPM-BR-072, USPM-BR-071.
- DEF-169: Is this intended? PF5 performs the delete even when the read has just reported the user as not found. The administrator first gets 'User ID NOT found...' and then 'Unable to Update User...', which is misleading. The delete's not-found branch is effectively dead code. (Subject-matter expert) On USPM-BR-072.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (2 in all).
