# Feature specification: Look up a user for update

**Feature:** USPM-C04 · User Security Profile Management · User Security Profile Management

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (USPM-C04)

As an administrator, I want to look up a user's security record by user ID, or have the user I selected on the list loaded for me, so that I can see and change the user's details.

Administrators look up a user by user ID to see the user's names, password and user type before changing them; a user picked on the user list is loaded automatically. The lookup must show the stored values of exactly the user asked for. It must say plainly when the user ID is blank, unknown or cannot be read.

**Acceptance scenarios:**

1. **Given** Transaction CU02 started directly: no session data, **when** the Update User screen processes these inputs, **then** The sign-on screen is shown (USPM-C04-AC-01)
2. **Given** Selected on user list: USER0001 with 'U', **when** the Update User screen processes these inputs, **then** The screen opens with USER0001's details loaded (USPM-C04-AC-02)
3. **Given** Entered from: Admin menu option 3, no selection, **when** the Update User screen processes these inputs, **then** The screen opens empty with the cursor on User ID (USPM-C04-AC-03)
4. **Given** Key: PF4, **when** the Update User screen processes these inputs, **then** All fields are cleared (USPM-C04-AC-04)
5. **Given** Key: PF5; Last name: changed, **when** the Update User screen processes these inputs, **then** The change is saved (USPM-C04-AC-05)
6. **Given** User ID: (blank); Key: Enter, **when** the Update User screen processes these inputs, **then** 'User ID can NOT be empty...' is shown, cursor on User ID (USPM-C04-AC-06)
7. **Given** User ID: USER0001; USRSEC record USER0001: first name JOHN, last name SMITH, type U, **when** the Update User screen processes these inputs, **then** The screen shows JOHN, SMITH, the password and type U, with 'Press PF5 key to save your updates ...' (USPM-C04-AC-07)
8. **Given** User ID: USER0099; USRSEC: no record USER0099, **when** the Update User screen processes these inputs, **then** 'User ID NOT found...' is shown, cursor on User ID, name/password/type blank (USPM-C04-AC-08)
9. **Given** User ID: USER0001; USRSEC file: closed / unavailable, **when** the Update User screen processes these inputs, **then** 'Unable to lookup User...' is shown and no details are loaded (USPM-C04-AC-09)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C04-N-01**: The system shall let only signed-on sessions update users and send anyone else to sign-on. (restates USPM-REQ-F-040)
- **USPM-C04-N-02**: The system shall load the user picked on the user list automatically when the Update User screen opens, and otherwise open it empty, ready for a user ID. (restates USPM-REQ-F-041)
- **USPM-C04-N-03**: The system shall let the administrator look up a user (Enter), save changes (PF5) or clear the screen (PF4) on the Update User screen. (restates USPM-REQ-F-042)
- **USPM-C04-N-04**: The system shall require a user ID to look up, with 'User ID can NOT be empty...' when it is blank. (restates USPM-REQ-F-043)
- **USPM-C04-N-05**: The system shall show the found user's first name, last name, password and user type with 'Press PF5 key to save your updates ...', and never show details left over from an earlier user. (restates USPM-REQ-F-044)
- **USPM-C04-N-06**: The system shall report 'User ID NOT found...' for an unknown user ID and 'Unable to lookup User...' when the user cannot be read, recording the failure for support. (restates USPM-REQ-F-045, USPM-REQ-F-046)

## Requirements

### Functional requirements

- **USPM-REQ-F-040** (business rule): The system shall let only signed-on sessions update users and send anyone else to sign-on. *As built today:* If the Update User program is started without any session data, then the system shall transfer to the sign-on program (COSGN00C). Rules: USPM-BR-043.
- **USPM-REQ-F-041** (business rule): The system shall load the user picked on the user list automatically when the Update User screen opens, and otherwise open it empty, ready for a user ID. *As built today:* When the Update User screen is first opened and a user was selected on the user list, the system shall fill in that user ID and look the user up automatically before showing the screen, and otherwise show an empty screen with the cursor on the user ID. Rules: USPM-BR-044.
- **USPM-REQ-F-042** (business rule): The system shall let the administrator look up a user (Enter), save changes (PF5) or clear the screen (PF4) on the Update User screen. *As built today:* When the administrator presses Enter on the Update User screen, the system shall look up the entered user ID; when PF5 is pressed it shall save the changes; when PF4 is pressed it shall clear the screen. Rules: USPM-BR-045.
- **USPM-REQ-F-043** (business rule): The system shall require a user ID to look up, with 'User ID can NOT be empty...' when it is blank. *As built today:* If the administrator asks to look up a user and the user ID is blank, then the system shall show 'User ID can NOT be empty...' with the cursor on the user ID and not look up any user. Rules: USPM-BR-046.
- **USPM-REQ-F-044** (business rule): The system shall show the found user's first name, last name, password and user type with 'Press PF5 key to save your updates ...', and never show details left over from an earlier user. *As built today:* When an administrator asks to look up a user and the user ID is filled in, the system shall blank the first name, last name, password and user type, read the user from the user security file (USRSEC) and, when found, show the user's first name, last name, password and user type with the message 'Press PF5 key to save your updates ...'. Rules: USPM-BR-047.
- **USPM-REQ-F-045** (business rule): The system shall report 'User ID NOT found...' for an unknown user ID and 'Unable to lookup User...' when the user cannot be read, recording the failure for support. *As built today:* If the user ID entered for lookup does not exist in the user security file, then the system shall show 'User ID NOT found...' with the cursor on the user ID and leave the detail fields blank. Rules: USPM-BR-048.
- **USPM-REQ-F-046** (error handling): The system shall report 'User ID NOT found...' for an unknown user ID and 'Unable to lookup User...' when the user cannot be read, recording the failure for support. *As built today:* If reading the user security file fails for any reason other than not found, then the system shall show 'Unable to lookup User...' with the cursor on the first name and write the response and reason codes to the job log. Rules: USPM-BR-049.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-043 | Preload selected user on first display | business rule | WHEN the Update User program is started without any session data, THE Update User screen SHALL transfer to the sign-on program (COSGN00C). | high | app/cbl/COUSR02C.cbl:90-131, app/cbl/COUSR02C.cbl:203-216, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-044 | Preload selected user on first display | business rule | WHEN the Update User screen is first opened and a user was selected on the user list, THE Update User screen SHALL fill in that user ID and look the user up automatically before showing the screen; otherwise it SHALL show an empty screen with the cursor on the user ID. | high | app/cbl/COUSR02C.cbl:90-131, app/cbl/COUSR02C.cbl:203-216, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-045 | Route operator request by pressed key | business rule | WHEN the administrator presses Enter, THE Update User screen SHALL look up the entered user ID; WHEN PF5 is pressed it SHALL save the changes; WHEN PF4 is pressed it SHALL clear the screen. | high | app/cbl/COUSR02C.cbl:90-131, app/cbl/COUSR02C.cbl:203-216, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-046 | Require user ID for lookup | business rule | WHEN the administrator asks to look up a user and the user ID is blank, THE Update User screen SHALL show 'User ID can NOT be empty...' with the cursor on the user ID and not look up any user. | medium | app/cbl/COUSR02C.cbl:143-155, app/cbl/COUSR02C.cbl:157-164 |
| USPM-BR-047 | Retrieve and display user details | business rule | WHEN an administrator asks to look up a user and the user ID is filled in, THE Update User screen SHALL blank the first name, last name, password and user type, read the user from the user security file (USRSEC) and, when found, show the user's first name, last name, password and user type with the message 'Press PF5 key to save your updates ...'. | high | app/cbl/COUSR02C.cbl:143-172, app/cbl/COUSR02C.cbl:320-353 |
| USPM-BR-048 | Look up user security record | business rule | WHEN the user ID entered for lookup does not exist in the user security file, THE Update User screen SHALL show 'User ID NOT found...' with the cursor on the user ID and leave the detail fields blank. | high | app/cbl/COUSR02C.cbl:143-172, app/cbl/COUSR02C.cbl:320-353 |
| USPM-BR-049 | Look up user security record | error handling | WHEN reading the user security file fails for any reason other than not found, THE Update User screen SHALL show 'Unable to lookup User...' with the cursor on the first name and write the response and reason codes to the job log. | high | app/cbl/COUSR02C.cbl:143-172, app/cbl/COUSR02C.cbl:320-353 |

### Key entities

- CSUSR01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-209: What should the Update User screen do when it is opened directly, without coming from another screen? (Business analyst) On USPM-BR-046, USPM-BR-047, USPM-BR-049, USPM-BR-044, USPM-BR-045.
- SME-210: What should pressing PF12 do on the Update User screen? (Business analyst) On USPM-BR-046, USPM-BR-047, USPM-BR-049, USPM-BR-044, USPM-BR-045.
- SME-211: On the Update User screen, when the operator chooses 'save and return' (PF3), should the screen still return to the previous screen if the save fails (a required field is missing, the user is not found, nothing changed, or the write fails), or should it stay so the operator can fix the problem? Separately, should the Update User function itself make sure only administrators can use it? (Security administrator) On USPM-BR-046, USPM-BR-047, USPM-BR-049, USPM-BR-044, USPM-BR-045.
- SME-212: After a user's record is looked up on the Update User screen, should it be locked until the changes are saved, or should the system instead detect conflicting changes at save time? (Architecture team) On USPM-BR-046, USPM-BR-047, USPM-BR-049, USPM-BR-044, USPM-BR-045.
- SME-213: The Update User screen shows the user's stored password. Should the new system keep displaying passwords this way? (Security team) On USPM-BR-046, USPM-BR-047, USPM-BR-049, USPM-BR-044, USPM-BR-045.
- SME-214: The Update User screen is driven by Enter, PF3, PF4 and PF5. What controls should replace these keys in the new user interface? (UX team) On USPM-BR-046, USPM-BR-047, USPM-BR-049, USPM-BR-044, USPM-BR-045.
- DEF-060: Is this intended? The lookup reads the USRSEC record with UPDATE (a lock for rewrite) even when only displaying it, and on success the screen is sent twice (once with the message before the details are moved, then with the details). (Subject-matter expert) On USPM-BR-047, USPM-BR-048, USPM-BR-049.
- DEF-098: Is this intended? On PF3 the program transfers back to the caller even when the save failed validation or found nothing changed, so the error message is never shown and the administrator may not notice the update was not saved. (Subject-matter expert) On USPM-BR-044, USPM-BR-045.

### Decision table gaps

None.
