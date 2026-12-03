# Look up a user before deletion (USPM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

User Security Profile Management · User Security Profile Management · runs as online · risk high

## Introduction

Before deleting, an administrator looks up a user by user ID on the Delete User screen to check the name and user type; a user picked on the user list is looked up automatically. It must show exactly the user asked for and say clearly when the user ID is blank or unknown.

**User story:** As an administrator, I want to look up a user by User ID on the Delete User screen, so that I can check the user's details before deleting them.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C07-N-01**: The system shall look up the user picked on the user list automatically when the Delete User screen opens. (restates USPM-REQ-F-062)
- **USPM-C07-N-02**: The system shall look up the user ID the administrator enters, never showing details left over from an earlier user. (restates USPM-REQ-F-063)
- **USPM-C07-N-03**: The system shall require a user ID for a lookup or delete, with 'User ID can NOT be empty...', and report 'User ID NOT found...' for an unknown user ID. (restates USPM-REQ-F-064, USPM-REQ-F-065)
- **USPM-C07-N-04**: The system shall show the found user's first name, last name and user type with 'Press PF5 key to delete this user ...'. (restates USPM-REQ-F-066)

## Requirements

### Requirement 1: USPM-REQ-F-062 (business rule)

**Business need (USPM-C07-N-01):** The system shall look up the user picked on the user list automatically when the Delete User screen opens.

**As built today:** While caller data is present and the program is not being re-entered, when the user deletion function is opened from a previous screen, the system shall reset the screen, prefill and look up the user ID when a selected user is neither blank nor low-values, and display the user deletion screen.

#### Acceptance criteria

1. While caller data is present and the program is not being re-entered, when the user deletion function is opened from a previous screen, the system shall reset the screen, prefill and look up the user ID when a selected user is neither blank nor low-values, and display the user deletion screen. (rules USPM-BR-064, USPM-BR-065)
2. GIVEN A signed-on administrator selected user USER0001 with 'D' on the user list, and USER0001 exists WHEN The Delete User screen opens for the first time THEN The screen is reset, the User ID is prefilled with USER0001 and looked up in the user security file, and the Delete User screen is displayed with that user's details (USPM-C07-AC-07; USPM-BR-064, USPM-BR-065)
3. GIVEN A signed-on administrator opens the Delete User screen with no selected user (blank) WHEN The Delete User screen opens for the first time THEN The screen is reset and displayed with no user ID filled in and no lookup is made (USPM-C07-AC-08; USPM-BR-064)

### Requirement 2: USPM-REQ-F-063 (business rule)

**Business need (USPM-C07-N-02):** The system shall look up the user ID the administrator enters, never showing details left over from an earlier user.

**As built today:** When the administrator presses Enter on the Delete User screen with a User ID filled in, the system shall clear the first name, last name and user type, then look up that User ID in the user security file (USRSEC).

#### Acceptance criteria

1. When the administrator presses Enter on the Delete User screen with a User ID filled in, the system shall clear the first name, last name and user type, then look up that User ID in the user security file (USRSEC). (rules USPM-BR-065, USPM-BR-066)
2. GIVEN User ID: USER0001; Key: Enter WHEN the Delete User screen processes these inputs THEN The user security file is searched for USER0001 (USPM-C07-AC-01; USPM-BR-065) *Legacy interaction: Enter, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key: Enter; User ID: USER0001 WHEN the Delete User screen processes these inputs THEN The user is looked up and their details are shown (USPM-C07-AC-02; USPM-BR-066) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: USPM-REQ-F-064 (business rule)

**Business need (USPM-C07-N-03):** The system shall require a user ID for a lookup or delete, with 'User ID can NOT be empty...', and report 'User ID NOT found...' for an unknown user ID.

**As built today:** If a lookup or delete is requested and the User ID is blank or low-values, then the system shall flag an error, show 'User ID can NOT be empty...' with the cursor on the User ID field, and stop further processing.

#### Acceptance criteria

1. If a lookup or delete is requested and the User ID is blank or low-values, then the system shall flag an error, show 'User ID can NOT be empty...' with the cursor on the User ID field, and stop further processing. (rules USPM-BR-067)
2. GIVEN User ID: blank; key pressed: Enter WHEN the User Deletion Validation processes these inputs THEN 'User ID can NOT be empty...' is shown with the cursor on User ID; no lookup is done. (USPM-C07-AC-03; USPM-BR-067) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN User ID: blank; key pressed: PF5 WHEN the User Deletion Validation processes these inputs THEN 'User ID can NOT be empty...' is shown and nothing is deleted. (USPM-C07-AC-04; USPM-BR-067) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: USPM-REQ-F-065 (business rule)

**Business need (USPM-C07-N-03):** The system shall require a user ID for a lookup or delete, with 'User ID can NOT be empty...', and report 'User ID NOT found...' for an unknown user ID.

**As built today:** If the User ID being looked up is not in the user security file, then the system shall flag an error and show 'User ID NOT found...' with the cursor on the User ID, leaving the name and type blank.

#### Acceptance criteria

1. If the User ID being looked up is not in the user security file, then the system shall flag an error and show 'User ID NOT found...' with the cursor on the User ID, leaving the name and type blank. (rules USPM-BR-068)
2. GIVEN Key: Enter; User ID: NOUSER01 (not on file) WHEN the Delete User screen processes these inputs THEN The screen shows 'User ID NOT found...' with no name or type (USPM-C07-AC-05; USPM-BR-068) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: USPM-REQ-F-066 (formatting)

**Business need (USPM-C07-N-04):** The system shall show the found user's first name, last name and user type with 'Press PF5 key to delete this user ...'.

**As built today:** When the looked-up user is found, the system shall show the user's first name, last name and user type and the message 'Press PF5 key to delete this user ...' in neutral colour, with the cursor on the User ID.

#### Acceptance criteria

1. When the looked-up user is found, the system shall show the user's first name, last name and user type and the message 'Press PF5 key to delete this user ...' in neutral colour, with the cursor on the User ID. (rules USPM-BR-069)
2. GIVEN User ID: USER0001; Stored first name / last name / type: JOHN / DOE / U WHEN the Delete User screen processes these inputs THEN The screen shows JOHN, DOE, U and 'Press PF5 key to delete this user ...' in neutral colour (USPM-C07-AC-06; USPM-BR-069) *Legacy interaction: PF5, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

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
| USPM-BR-064 | Prepare deletion screen on first entry | legacy interaction | WHILE caller data is present and the program is not being re-entered (`CDEMO-PGM-REENTER` not true), WHEN the user deletion function is opened from a previous screen, THE User Deletion SHALL reset the screen, prefill and look up the user ID when a selected user (`CDEMO-CU03-USR-SELECTED`) is neither blank nor low-values, and display the user deletion screen | medium | app/cbl/COUSR03C.cbl:82,84,87-88,90,93-95,97-105, app/cbl/COUSR03C.cbl:95-105 |
| USPM-BR-065 | Look up and display user details | business rule | WHEN the administrator presses Enter with a User ID filled in, THE Delete User screen SHALL clear the first name, last name and user type, then look up that User ID in the user security file (USRSEC). The same lookup runs automatically when the screen opens with a user already picked from the user list. | high | app/cbl/COUSR03C.cbl:142-169, app/cbl/COUSR03C.cbl:267-286, app/cbl/COUSR03C.cbl:95-105 |
| USPM-BR-066 | Route operator request by key pressed | business rule | WHEN the administrator presses Enter on the Delete User screen, THE Delete User screen SHALL look up the entered User ID. | high | app/cbl/COUSR03C.cbl:106-131, app/cbl/COUSR03C.cbl:197-208, app/cbl/COUSR03C.cbl:341-356, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-067 | Require user ID before lookup or delete | business rule | WHEN a lookup or delete is requested and the user ID (`USRIDINI`) is blank or low-values, THE User Deletion Validation SHALL flag an error (`'Y'`), show 'User ID can NOT be empty...' with the cursor on the user ID field, and stop further processing | medium | app/cbl/COUSR03C.cbl:142,144-152,154,174,176-184,186, app/cbl/COUSR03C.cbl:142-154 |
| USPM-BR-068 | Report user not found on lookup | business rule | WHEN the User ID being looked up is not in the user security file, THE Delete User screen SHALL flag an error and show 'User ID NOT found...' with the cursor on the User ID, leaving the name and type blank. | medium | app/cbl/COUSR03C.cbl:287-292, app/cbl/COUSR03C.cbl:156-169 |
| USPM-BR-069 | Look up and display user details | formatting | WHEN the user is found, THE Delete User screen SHALL show the user's first name, last name and user type and the message 'Press PF5 key to delete this user ...' in neutral colour, with the cursor on the User ID. | high | app/cbl/COUSR03C.cbl:142-169, app/cbl/COUSR03C.cbl:267-286, app/cbl/COUSR03C.cbl:95-105 |

### Worked examples

- USPM-BR-064: came from = Admin Menu option 4 'User Delete (Security)'; selected user = blank → An empty User Delete screen is shown with the cursor on the user ID field.
- USPM-BR-065: User ID = USER0001; Key = Enter → The user security file is searched for USER0001
- USPM-BR-066: Key = Enter; User ID = USER0001 → The user is looked up and their details are shown
- USPM-BR-067: User ID = blank; key pressed = Enter → 'User ID can NOT be empty...' is shown with the cursor on User ID; no lookup is done.
- USPM-BR-067: User ID = blank; key pressed = PF5 → 'User ID can NOT be empty...' is shown and nothing is deleted.
- USPM-BR-068: Key = Enter; User ID = NOUSER01 (not on file) → The screen shows 'User ID NOT found...' with no name or type
- USPM-BR-069: User ID = USER0001; Stored first name / last name / type = JOHN / DOE / U → The screen shows JOHN, DOE, U and 'Press PF5 key to delete this user ...' in neutral colour

## Decision tables

#### User lookup outcome on the Delete User screen

| User ID entered | User ID in user security file | Screen result | Rule |
|---|---|---|---|
| Blank or low-values | - | Flag error, show 'User ID can NOT be empty...', cursor on User ID, stop processing | USPM-BR-067 |
| Filled in | No | Flag error, show 'User ID NOT found...', cursor on User ID, name and type blank | USPM-BR-068 |
| Filled in | Yes | Show first name, last name, user type and 'Press PF5 key to delete this user ...' in neutral colour, cursor on User ID | USPM-BR-069 |


## Design notes

None.

## Open questions

- SME-216: On the Delete User screen, should the system refuse the delete when the user's record could not be retrieved first, and what message should the operator see when retrieval or deletion fails for a reason other than 'not found'? (Security team) On USPM-BR-067, USPM-BR-064, USPM-BR-068, USPM-BR-069, USPM-BR-066.
- SME-217: What should the Delete User screen do when it is opened directly, without coming from another screen? (Security team) On USPM-BR-067, USPM-BR-064, USPM-BR-068, USPM-BR-069, USPM-BR-066.
- SME-218: After a user is looked up on the Delete User screen, should the record be held until the delete is confirmed, or should the delete check the record again on its own? (Security team) On USPM-BR-067, USPM-BR-064, USPM-BR-068, USPM-BR-069, USPM-BR-066.
- SME-219: Where should PF3 and PF12 take the operator from the Delete User screen? (Security team) On USPM-BR-067, USPM-BR-064, USPM-BR-068, USPM-BR-069, USPM-BR-066.
- DEF-083: Is this intended? A successful lookup sends the screen twice: once from the read paragraph, before the name and type are filled in, and again with them. The last screen is the right one, so the first send is wasted work. (Subject-matter expert) On USPM-BR-069.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).
