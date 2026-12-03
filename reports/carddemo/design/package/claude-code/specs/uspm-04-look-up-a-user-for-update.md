# Look up a user for update (USPM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

User Security Profile Management · User Security Profile Management · runs as online · risk high

## Introduction

Administrators look up a user by user ID to see the user's names, password and user type before changing them; a user picked on the user list is loaded automatically. The lookup must show the stored values of exactly the user asked for. It must say plainly when the user ID is blank, unknown or cannot be read.

**User story:** As an administrator, I want to look up a user's security record by user ID, or have the user I selected on the list loaded for me, so that I can see and change the user's details.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C04-N-01**: The system shall let only signed-on sessions update users and send anyone else to sign-on. (restates USPM-REQ-F-040)
- **USPM-C04-N-02**: The system shall load the user picked on the user list automatically when the Update User screen opens, and otherwise open it empty, ready for a user ID. (restates USPM-REQ-F-041)
- **USPM-C04-N-03**: The system shall let the administrator look up a user (Enter), save changes (PF5) or clear the screen (PF4) on the Update User screen. (restates USPM-REQ-F-042)
- **USPM-C04-N-04**: The system shall require a user ID to look up, with 'User ID can NOT be empty...' when it is blank. (restates USPM-REQ-F-043)
- **USPM-C04-N-05**: The system shall show the found user's first name, last name, password and user type with 'Press PF5 key to save your updates ...', and never show details left over from an earlier user. (restates USPM-REQ-F-044)
- **USPM-C04-N-06**: The system shall report 'User ID NOT found...' for an unknown user ID and 'Unable to lookup User...' when the user cannot be read, recording the failure for support. (restates USPM-REQ-F-045, USPM-REQ-F-046)

## Requirements

### Requirement 1: USPM-REQ-F-040 (business rule)

**Business need (USPM-C04-N-01):** The system shall let only signed-on sessions update users and send anyone else to sign-on.

**As built today:** If the Update User program is started without any session data, then the system shall transfer to the sign-on program (COSGN00C).

#### Acceptance criteria

1. If the Update User program is started without any session data, then the system shall transfer to the sign-on program (COSGN00C). (rules USPM-BR-043)
2. GIVEN Transaction CU02 started directly: no session data WHEN the Update User screen processes these inputs THEN The sign-on screen is shown (USPM-C04-AC-01; USPM-BR-043)

### Requirement 2: USPM-REQ-F-041 (business rule)

**Business need (USPM-C04-N-02):** The system shall load the user picked on the user list automatically when the Update User screen opens, and otherwise open it empty, ready for a user ID.

**As built today:** When the Update User screen is first opened and a user was selected on the user list, the system shall fill in that user ID and look the user up automatically before showing the screen, and otherwise show an empty screen with the cursor on the user ID.

#### Acceptance criteria

1. When the Update User screen is first opened and a user was selected on the user list, the system shall fill in that user ID and look the user up automatically before showing the screen, and otherwise show an empty screen with the cursor on the user ID. (rules USPM-BR-044)
2. GIVEN Selected on user list: USER0001 with 'U' WHEN the Update User screen processes these inputs THEN The screen opens with USER0001's details loaded (USPM-C04-AC-02; USPM-BR-044) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Entered from: Admin menu option 3, no selection WHEN the Update User screen processes these inputs THEN The screen opens empty with the cursor on User ID (USPM-C04-AC-03; USPM-BR-044) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: USPM-REQ-F-042 (business rule)

**Business need (USPM-C04-N-03):** The system shall let the administrator look up a user (Enter), save changes (PF5) or clear the screen (PF4) on the Update User screen.

**As built today:** When the administrator presses Enter on the Update User screen, the system shall look up the entered user ID; when PF5 is pressed it shall save the changes; when PF4 is pressed it shall clear the screen.

#### Acceptance criteria

1. When the administrator presses Enter on the Update User screen, the system shall look up the entered user ID; when PF5 is pressed it shall save the changes; when PF4 is pressed it shall clear the screen. (rules USPM-BR-045)
2. GIVEN Key: PF4 WHEN the Update User screen processes these inputs THEN All fields are cleared (USPM-C04-AC-04; USPM-BR-045) *Legacy interaction: Enter, PF5, PF4, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key: PF5; Last name: changed WHEN the Update User screen processes these inputs THEN The change is saved (USPM-C04-AC-05; USPM-BR-045) *Legacy interaction: Enter, PF5, PF4, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: USPM-REQ-F-043 (business rule)

**Business need (USPM-C04-N-04):** The system shall require a user ID to look up, with 'User ID can NOT be empty...' when it is blank.

**As built today:** If the administrator asks to look up a user and the user ID is blank, then the system shall show 'User ID can NOT be empty...' with the cursor on the user ID and not look up any user.

#### Acceptance criteria

1. If the administrator asks to look up a user and the user ID is blank, then the system shall show 'User ID can NOT be empty...' with the cursor on the user ID and not look up any user. (rules USPM-BR-046)
2. GIVEN User ID: (blank); Key: Enter WHEN the Update User screen processes these inputs THEN 'User ID can NOT be empty...' is shown, cursor on User ID (USPM-C04-AC-06; USPM-BR-046) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: USPM-REQ-F-044 (business rule)

**Business need (USPM-C04-N-05):** The system shall show the found user's first name, last name, password and user type with 'Press PF5 key to save your updates ...', and never show details left over from an earlier user.

**As built today:** When an administrator asks to look up a user and the user ID is filled in, the system shall blank the first name, last name, password and user type, read the user from the user security file (USRSEC) and, when found, show the user's first name, last name, password and user type with the message 'Press PF5 key to save your updates ...'.

#### Acceptance criteria

1. When an administrator asks to look up a user and the user ID is filled in, the system shall blank the first name, last name, password and user type, read the user from the user security file (USRSEC) and, when found, show the user's first name, last name, password and user type with the message 'Press PF5 key to save your updates ...'. (rules USPM-BR-047)
2. GIVEN User ID: USER0001; USRSEC record USER0001: first name JOHN, last name SMITH, type U WHEN the Update User screen processes these inputs THEN The screen shows JOHN, SMITH, the password and type U, with 'Press PF5 key to save your updates ...' (USPM-C04-AC-07; USPM-BR-047) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: USPM-REQ-F-045 (business rule)

**Business need (USPM-C04-N-06):** The system shall report 'User ID NOT found...' for an unknown user ID and 'Unable to lookup User...' when the user cannot be read, recording the failure for support.

**As built today:** If the user ID entered for lookup does not exist in the user security file, then the system shall show 'User ID NOT found...' with the cursor on the user ID and leave the detail fields blank.

#### Acceptance criteria

1. If the user ID entered for lookup does not exist in the user security file, then the system shall show 'User ID NOT found...' with the cursor on the user ID and leave the detail fields blank. (rules USPM-BR-048)
2. GIVEN User ID: USER0099; USRSEC: no record USER0099 WHEN the Update User screen processes these inputs THEN 'User ID NOT found...' is shown, cursor on User ID, name/password/type blank (USPM-C04-AC-08; USPM-BR-048) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: USPM-REQ-F-046 (error handling)

**Business need (USPM-C04-N-06):** The system shall report 'User ID NOT found...' for an unknown user ID and 'Unable to lookup User...' when the user cannot be read, recording the failure for support.

**As built today:** If reading the user security file fails for any reason other than not found, then the system shall show 'Unable to lookup User...' with the cursor on the first name and write the response and reason codes to the job log.

#### Acceptance criteria

1. If reading the user security file fails for any reason other than not found, then the system shall show 'Unable to lookup User...' with the cursor on the first name and write the response and reason codes to the job log. (rules USPM-BR-049)
2. GIVEN User ID: USER0001; USRSEC file: closed / unavailable WHEN the Update User screen processes these inputs THEN 'Unable to lookup User...' is shown and no details are loaded (USPM-C04-AC-09; USPM-BR-049) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### User details (S-USER-DETAIL)

Review one user, change their name, password or user type, or delete them, all in one place. This merges the legacy Update User and Delete User screens. The user ID is prefilled when the screen is opened from the Users table, and another user can be fetched by ID. Deleting asks for confirmation in a dialog that shows the user's details.

Prototype: `ui-reference/index.html#/S-USER-DETAIL`. Replaces the legacy screens COUSR2A, COUSR3A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| User ID | text | Prefilled and looked up automatically when opened from the Users table; can be changed to fetch another user | Required for find, save or delete: 'User ID can NOT be empty...'. Unknown ID: 'User ID NOT found...'; the profile fields stay blank and focus stays on User ID |  | USPM-REQ-F-041, USPM-REQ-F-043, USPM-REQ-F-045 |
| Find | button |  |  |  | USPM-REQ-F-042, USPM-REQ-F-044 |
| Clear | button | Clears User ID, the profile fields and the message; focus goes to User ID |  |  | USPM-REQ-F-042 |
| Status | message | Success in green: 'User <id> has been updated ...'. Error summary with links to the fields. 'Unable to lookup User...' or 'Unable to Update User...' when the user store fails (response codes logged). 'User ID NOT found...' if the user vanished before the save | Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed |  | USPM-REQ-F-046 |

Also in its journeys, with nothing of this capability: Users (S-USER-LIST).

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
| USPM-BR-043 | Preload selected user on first display | business rule | WHEN the Update User program is started without any session data, THE Update User screen SHALL transfer to the sign-on program (COSGN00C). | high | app/cbl/COUSR02C.cbl:90-131, app/cbl/COUSR02C.cbl:203-216, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-044 | Preload selected user on first display | business rule | WHEN the Update User screen is first opened and a user was selected on the user list, THE Update User screen SHALL fill in that user ID and look the user up automatically before showing the screen; otherwise it SHALL show an empty screen with the cursor on the user ID. | high | app/cbl/COUSR02C.cbl:90-131, app/cbl/COUSR02C.cbl:203-216, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-045 | Route operator request by pressed key | business rule | WHEN the administrator presses Enter, THE Update User screen SHALL look up the entered user ID; WHEN PF5 is pressed it SHALL save the changes; WHEN PF4 is pressed it SHALL clear the screen. | high | app/cbl/COUSR02C.cbl:90-131, app/cbl/COUSR02C.cbl:203-216, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-046 | Require user ID for lookup | business rule | WHEN the administrator asks to look up a user and the user ID is blank, THE Update User screen SHALL show 'User ID can NOT be empty...' with the cursor on the user ID and not look up any user. | medium | app/cbl/COUSR02C.cbl:143-155, app/cbl/COUSR02C.cbl:157-164 |
| USPM-BR-047 | Retrieve and display user details | business rule | WHEN an administrator asks to look up a user and the user ID is filled in, THE Update User screen SHALL blank the first name, last name, password and user type, read the user from the user security file (USRSEC) and, when found, show the user's first name, last name, password and user type with the message 'Press PF5 key to save your updates ...'. | high | app/cbl/COUSR02C.cbl:143-172, app/cbl/COUSR02C.cbl:320-353 |
| USPM-BR-048 | Look up user security record | business rule | WHEN the user ID entered for lookup does not exist in the user security file, THE Update User screen SHALL show 'User ID NOT found...' with the cursor on the user ID and leave the detail fields blank. | high | app/cbl/COUSR02C.cbl:143-172, app/cbl/COUSR02C.cbl:320-353 |
| USPM-BR-049 | Look up user security record | error handling | WHEN reading the user security file fails for any reason other than not found, THE Update User screen SHALL show 'Unable to lookup User...' with the cursor on the first name and write the response and reason codes to the job log. | high | app/cbl/COUSR02C.cbl:143-172, app/cbl/COUSR02C.cbl:320-353 |

### Worked examples

- USPM-BR-043: Transaction CU02 started directly = no session data → The sign-on screen is shown
- USPM-BR-044: Selected on user list = USER0001 with 'U' → The screen opens with USER0001's details loaded
- USPM-BR-044: Entered from = Admin menu option 3, no selection → The screen opens empty with the cursor on User ID
- USPM-BR-045: Key = PF4 → All fields are cleared
- USPM-BR-045: Key = PF5; Last name = changed → The change is saved
- USPM-BR-046: User ID = (blank); Key = Enter → 'User ID can NOT be empty...' is shown, cursor on User ID
- USPM-BR-047: User ID = USER0001; USRSEC record USER0001 = first name JOHN, last name SMITH, type U → The screen shows JOHN, SMITH, the password and type U, with 'Press PF5 key to save your updates ...'
- USPM-BR-048: User ID = USER0099; USRSEC = no record USER0099 → 'User ID NOT found...' is shown, cursor on User ID, name/password/type blank
- USPM-BR-049: User ID = USER0001; USRSEC file = closed / unavailable → 'Unable to lookup User...' is shown and no details are loaded

## Decision tables

#### Update User lookup

| User ID entered | Read result | Result | Rule |
|---|---|---|---|
| no | - | 'User ID can NOT be empty...'; no lookup | USPM-BR-046 |
| yes | found | Show first name, last name, password and user type; 'Press PF5 key to save your updates ...' | USPM-BR-047 |
| yes | not found | 'User ID NOT found...'; detail fields blank | USPM-BR-048 |
| yes | other failure | 'Unable to lookup User...'; response and reason codes logged | USPM-BR-049 |


## Design notes

None.

## Open questions

- SME-209: What should the Update User screen do when it is opened directly, without coming from another screen? (Business analyst) On USPM-BR-046, USPM-BR-047, USPM-BR-049, USPM-BR-044, USPM-BR-045.
- SME-210: What should pressing PF12 do on the Update User screen? (Business analyst) On USPM-BR-046, USPM-BR-047, USPM-BR-049, USPM-BR-044, USPM-BR-045.
- SME-211: On the Update User screen, when the operator chooses 'save and return' (PF3), should the screen still return to the previous screen if the save fails (a required field is missing, the user is not found, nothing changed, or the write fails), or should it stay so the operator can fix the problem? Separately, should the Update User function itself make sure only administrators can use it? (Security administrator) On USPM-BR-046, USPM-BR-047, USPM-BR-049, USPM-BR-044, USPM-BR-045.
- SME-212: After a user's record is looked up on the Update User screen, should it be locked until the changes are saved, or should the system instead detect conflicting changes at save time? (Architecture team) On USPM-BR-046, USPM-BR-047, USPM-BR-049, USPM-BR-044, USPM-BR-045.
- SME-213: The Update User screen shows the user's stored password. Should the new system keep displaying passwords this way? (Security team) On USPM-BR-046, USPM-BR-047, USPM-BR-049, USPM-BR-044, USPM-BR-045.
- SME-214: The Update User screen is driven by Enter, PF3, PF4 and PF5. What controls should replace these keys in the new user interface? (UX team) On USPM-BR-046, USPM-BR-047, USPM-BR-049, USPM-BR-044, USPM-BR-045.
- DEF-060: Is this intended? The lookup reads the USRSEC record with UPDATE (a lock for rewrite) even when only displaying it, and on success the screen is sent twice (once with the message before the details are moved, then with the details). (Subject-matter expert) On USPM-BR-047, USPM-BR-048, USPM-BR-049.
- DEF-098: Is this intended? On PF3 the program transfers back to the caller even when the save failed validation or found nothing changed, so the error message is never shown and the administrator may not notice the update was not saved. (Subject-matter expert) On USPM-BR-044, USPM-BR-045.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).
