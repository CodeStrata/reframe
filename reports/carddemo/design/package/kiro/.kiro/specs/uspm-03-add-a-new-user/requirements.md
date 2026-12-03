# Requirements: Add a new user (USPM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

User Security Profile Management · User Security Profile Management · runs as online · risk high

## Introduction

Administrators add a new user with first name, last name, user ID, password and user type (administrator or regular user), so the person can sign on with the right role. All five fields are required and checked one at a time in screen order. A user ID that already exists must never be overwritten.

**User story:** As an administrator, I want to add a user with name, user ID, password and user type, so that the person can sign on to CardDemo with the right role.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C03-N-01**: The system shall let only signed-on sessions add users and send anyone else to sign-on. (restates USPM-REQ-F-025)
- **USPM-C03-N-02**: The system shall present a blank Add User form, let the administrator clear it (PF4) or leave for the Admin menu without saving (PF3), and answer any other key with 'Invalid key pressed. Please see below...' without saving. (restates USPM-REQ-F-026, USPM-REQ-F-027, USPM-REQ-F-028, USPM-REQ-F-029)
- **USPM-C03-N-03**: The system shall require First Name, Last Name, User ID, Password and User Type, checking them in that order and reporting only the first missing one with its message ('First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), saving nothing. (restates USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033, USPM-REQ-F-034, USPM-REQ-F-035)
- **USPM-C03-N-04**: The system shall store the new user under their user ID with the entered names, password and user type, and confirm with 'User <id> has been added ...' on a cleared form. (restates USPM-REQ-F-036, USPM-REQ-F-037)
- **USPM-C03-N-05**: The system shall refuse to add a user whose user ID already exists, with 'User ID already exist...', and report any other failure to save with 'Unable to Add User...'. (restates USPM-REQ-F-038, USPM-REQ-F-039)

## Requirements

### Requirement 1: USPM-REQ-F-025 (business rule)

**Business need (USPM-C03-N-01):** The system shall let only signed-on sessions add users and send anyone else to sign-on.

**As built today:** If the Add User program is started with no session data, then the system shall transfer control to the sign-on program (COSGN00C).

#### Acceptance criteria

1. If the Add User program is started with no session data, then the system shall transfer control to the sign-on program (COSGN00C). (rules USPM-BR-028)
2. GIVEN Session data: none WHEN the Add User screen processes these inputs THEN User is sent to sign-on COSGN00C (USPM-C03-AC-01; USPM-BR-028)

### Requirement 2: USPM-REQ-F-026 (formatting)

**Business need (USPM-C03-N-02):** The system shall present a blank Add User form, let the administrator clear it (PF4) or leave for the Admin menu without saving (PF3), and answer any other key with 'Invalid key pressed. Please see below...' without saving.

**As built today:** When the Add User screen is entered for the first time from another screen, the system shall show a blank form with the cursor on First Name.

#### Acceptance criteria

1. When the Add User screen is entered for the first time from another screen, the system shall show a blank form with the cursor on First Name. (rules USPM-BR-029)
2. GIVEN Arrival: from Admin menu option 2 WHEN the Add User screen processes these inputs THEN Blank Add User form displayed (USPM-C03-AC-02; USPM-BR-029) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: USPM-REQ-F-027 (legacy interaction)

**Business need (USPM-C03-N-02):** The system shall present a blank Add User form, let the administrator clear it (PF4) or leave for the Admin menu without saving (PF3), and answer any other key with 'Invalid key pressed. Please see below...' without saving.

**As built today:** When the administrator presses PF3 on the Add User screen, the system shall return to the Admin menu (COADM01C) without saving.

#### Acceptance criteria

1. When the administrator presses PF3 on the Add User screen, the system shall return to the Admin menu (COADM01C) without saving. (rules USPM-BR-030)

### Requirement 4: USPM-REQ-F-028 (formatting)

**Business need (USPM-C03-N-02):** The system shall present a blank Add User form, let the administrator clear it (PF4) or leave for the Admin menu without saving (PF3), and answer any other key with 'Invalid key pressed. Please see below...' without saving.

**As built today:** When the administrator presses PF4 on the Add User screen, the system shall clear all entry fields and redisplay the blank form.

#### Acceptance criteria

1. When the administrator presses PF4 on the Add User screen, the system shall clear all entry fields and redisplay the blank form. (rules USPM-BR-031)
2. GIVEN Key: PF4; First Name: JOHN WHEN the Add User screen processes these inputs THEN Form redisplayed with all fields blank (USPM-C03-AC-03; USPM-BR-031) *Legacy interaction: PF4, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: USPM-REQ-F-029 (legacy interaction)

**Business need (USPM-C03-N-02):** The system shall present a blank Add User form, let the administrator clear it (PF4) or leave for the Admin menu without saving (PF3), and answer any other key with 'Invalid key pressed. Please see below...' without saving.

**As built today:** If the administrator presses any key other than Enter, PF3 or PF4 on the Add User screen, then the system shall redisplay with 'Invalid key pressed. Please see below...' and save nothing.

#### Acceptance criteria

1. If the administrator presses any key other than Enter, PF3 or PF4 on the Add User screen, then the system shall redisplay with 'Invalid key pressed. Please see below...' and save nothing. (rules USPM-BR-032)

### Requirement 6: USPM-REQ-F-030 (business rule)

**Business need (USPM-C03-N-03):** The system shall require First Name, Last Name, User ID, Password and User Type, checking them in that order and reporting only the first missing one with its message ('First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), saving nothing.

**As built today:** When the administrator presses Enter on the Add User screen, the system shall check the fields in the order First Name, Last Name, User ID, Password, User Type and stop at the first one that is blank, so that only one missing-field message is shown at a time.

#### Acceptance criteria

1. When the administrator presses Enter on the Add User screen, the system shall check the fields in the order First Name, Last Name, User ID, Password, User Type and stop at the first one that is blank, so that only one missing-field message is shown at a time. (rules USPM-BR-033)
2. GIVEN First Name: (blank); Last Name: (blank) WHEN the Add User screen processes these inputs THEN Only 'First Name can NOT be empty...' is shown, cursor on First Name (USPM-C03-AC-04; USPM-BR-033) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: USPM-REQ-F-031 (business rule)

**Business need (USPM-C03-N-03):** The system shall require First Name, Last Name, User ID, Password and User Type, checking them in that order and reporting only the first missing one with its message ('First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), saving nothing.

**As built today:** If First Name is blank, then the system shall redisplay the Add User screen with 'First Name can NOT be empty...', place the cursor on First Name and not save the user.

#### Acceptance criteria

1. If First Name is blank, then the system shall redisplay the Add User screen with 'First Name can NOT be empty...', place the cursor on First Name and not save the user. (rules USPM-BR-034)
2. GIVEN First Name: (blank); Last Name: SMITH WHEN the Add User screen processes these inputs THEN 'First Name can NOT be empty...' shown; no user saved (USPM-C03-AC-05; USPM-BR-034) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: USPM-REQ-F-032 (business rule)

**Business need (USPM-C03-N-03):** The system shall require First Name, Last Name, User ID, Password and User Type, checking them in that order and reporting only the first missing one with its message ('First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), saving nothing.

**As built today:** If First Name is entered and Last Name is blank, then the system shall redisplay the Add User screen with 'Last Name can NOT be empty...', place the cursor on Last Name and not save the user.

#### Acceptance criteria

1. If First Name is entered and Last Name is blank, then the system shall redisplay the Add User screen with 'Last Name can NOT be empty...', place the cursor on Last Name and not save the user. (rules USPM-BR-035)
2. GIVEN First Name: JOHN; Last Name: (blank) WHEN the Add User screen processes these inputs THEN 'Last Name can NOT be empty...' shown; no user saved (USPM-C03-AC-06; USPM-BR-035) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 9: USPM-REQ-F-033 (business rule)

**Business need (USPM-C03-N-03):** The system shall require First Name, Last Name, User ID, Password and User Type, checking them in that order and reporting only the first missing one with its message ('First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), saving nothing.

**As built today:** If both names are entered and User ID is blank, then the system shall redisplay the Add User screen with 'User ID can NOT be empty...', place the cursor on User ID and not save the user.

#### Acceptance criteria

1. If both names are entered and User ID is blank, then the system shall redisplay the Add User screen with 'User ID can NOT be empty...', place the cursor on User ID and not save the user. (rules USPM-BR-036)
2. GIVEN First Name: JOHN; Last Name: SMITH; User ID: (blank) WHEN the Add User screen processes these inputs THEN 'User ID can NOT be empty...' shown; no user saved (USPM-C03-AC-07; USPM-BR-036) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 10: USPM-REQ-F-034 (business rule)

**Business need (USPM-C03-N-03):** The system shall require First Name, Last Name, User ID, Password and User Type, checking them in that order and reporting only the first missing one with its message ('First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), saving nothing.

**As built today:** If names and User ID are entered and Password is blank, then the system shall redisplay the Add User screen with 'Password can NOT be empty...', place the cursor on Password and not save the user.

#### Acceptance criteria

1. If names and User ID are entered and Password is blank, then the system shall redisplay the Add User screen with 'Password can NOT be empty...', place the cursor on Password and not save the user. (rules USPM-BR-037)
2. GIVEN User ID: NEWUSR01; Password: (blank) WHEN the Add User screen processes these inputs THEN 'Password can NOT be empty...' shown; no user saved (USPM-C03-AC-08; USPM-BR-037) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 11: USPM-REQ-F-035 (business rule)

**Business need (USPM-C03-N-03):** The system shall require First Name, Last Name, User ID, Password and User Type, checking them in that order and reporting only the first missing one with its message ('First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), saving nothing.

**As built today:** If all earlier fields are entered and User Type is blank, then the system shall redisplay the Add User screen with 'User Type can NOT be empty...', place the cursor on User Type and not save the user.

#### Acceptance criteria

1. If all earlier fields are entered and User Type is blank, then the system shall redisplay the Add User screen with 'User Type can NOT be empty...', place the cursor on User Type and not save the user. (rules USPM-BR-038)
2. GIVEN Password: PASS1234; User Type: (blank) WHEN the Add User screen processes these inputs THEN 'User Type can NOT be empty...' shown; no user saved (USPM-C03-AC-09; USPM-BR-038) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 12: USPM-REQ-F-036 (business rule)

**Business need (USPM-C03-N-04):** The system shall store the new user under their user ID with the entered names, password and user type, and confirm with 'User <id> has been added ...' on a cleared form.

**As built today:** When all five fields are filled, the system shall build a user security record from the entered User ID, First Name, Last Name, Password and User Type and write it to the user security file (USRSEC) keyed by User ID.

#### Acceptance criteria

1. When all five fields are filled, the system shall build a user security record from the entered User ID, First Name, Last Name, Password and User Type and write it to the user security file (USRSEC) keyed by User ID. (rules USPM-BR-039)
2. GIVEN User ID: NEWUSR01; First Name: JOHN; Last Name: SMITH; Password: PASS1234; User Type: U WHEN the Add User screen processes these inputs THEN A user record keyed NEWUSR01 is written (USPM-C03-AC-10; USPM-BR-039)

### Requirement 13: USPM-REQ-F-037 (formatting)

**Business need (USPM-C03-N-04):** The system shall store the new user under their user ID with the entered names, password and user type, and confirm with 'User <id> has been added ...' on a cleared form.

**As built today:** When the new user is saved successfully, the system shall clear all entry fields, put the cursor on First Name and show in green 'User <id> has been added ...'.

#### Acceptance criteria

1. When the new user is saved successfully, the system shall clear all entry fields, put the cursor on First Name and show in green 'User <id> has been added ...'. (rules USPM-BR-040)
2. GIVEN The Add User form has First Name, Last Name, User ID 'USER0099', Password and User Type all filled in, and no user USER0099 exists WHEN The administrator presses Enter and the user is saved successfully THEN All entry fields are cleared, the cursor is on First Name and the message 'User USER0099 has been added ...' is shown in green (USPM-C03-AC-13; USPM-BR-040)

### Requirement 14: USPM-REQ-F-038 (business rule)

**Business need (USPM-C03-N-05):** The system shall refuse to add a user whose user ID already exists, with 'User ID already exist...', and report any other failure to save with 'Unable to Add User...'.

**As built today:** If a user with the entered User ID already exists, then the system shall not save the user and redisplay with 'User ID already exist...' and the cursor on User ID.

#### Acceptance criteria

1. If a user with the entered User ID already exists, then the system shall not save the user and redisplay with 'User ID already exist...' and the cursor on User ID. (rules USPM-BR-041)
2. GIVEN User ID: ADMIN001; Existing user: ADMIN001 WHEN the Add User screen processes these inputs THEN 'User ID already exist...' shown; existing user unchanged (USPM-C03-AC-11; USPM-BR-041) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 15: USPM-REQ-F-039 (error handling)

**Business need (USPM-C03-N-05):** The system shall refuse to add a user whose user ID already exists, with 'User ID already exist...', and report any other failure to save with 'Unable to Add User...'.

**As built today:** If writing the new user fails for any reason other than a duplicate User ID, then the system shall redisplay the Add User screen with 'Unable to Add User...' and the cursor on First Name.

#### Acceptance criteria

1. If writing the new user fails for any reason other than a duplicate User ID, then the system shall redisplay the Add User screen with 'Unable to Add User...' and the cursor on First Name. (rules USPM-BR-042)
2. GIVEN User ID: NEWUSR02; Write result: file not available WHEN the Add User screen processes these inputs THEN 'Unable to Add User...' shown; no user saved (USPM-C03-AC-12; USPM-BR-042) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
