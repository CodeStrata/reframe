# Requirements: Look up a user for update (USPM-C04)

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
