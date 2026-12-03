# Design: Look up a user for update (USPM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Administrators look up a user by user ID to see the user's names, password and user type before changing them; a user picked on the user list is loaded automatically. The lookup must show the stored values of exactly the user asked for. It must say plainly when the user ID is blank, unknown or cannot be read.

Runs as online. Journeys: J22.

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