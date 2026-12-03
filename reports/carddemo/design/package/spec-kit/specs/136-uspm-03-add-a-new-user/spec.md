# Feature specification: Add a new user

**Feature:** USPM-C03 · User Security Profile Management · User Security Profile Management

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (USPM-C03)

As an administrator, I want to add a user with name, user ID, password and user type, so that the person can sign on to CardDemo with the right role.

Administrators add a new user with first name, last name, user ID, password and user type (administrator or regular user), so the person can sign on with the right role. All five fields are required and checked one at a time in screen order. A user ID that already exists must never be overwritten.

**Acceptance scenarios:**

1. **Given** Session data: none, **when** the Add User screen processes these inputs, **then** User is sent to sign-on COSGN00C (USPM-C03-AC-01)
2. **Given** Arrival: from Admin menu option 2, **when** the Add User screen processes these inputs, **then** Blank Add User form displayed (USPM-C03-AC-02)
3. **Given** Key: PF4; First Name: JOHN, **when** the Add User screen processes these inputs, **then** Form redisplayed with all fields blank (USPM-C03-AC-03)
4. **Given** First Name: (blank); Last Name: (blank), **when** the Add User screen processes these inputs, **then** Only 'First Name can NOT be empty...' is shown, cursor on First Name (USPM-C03-AC-04)
5. **Given** First Name: (blank); Last Name: SMITH, **when** the Add User screen processes these inputs, **then** 'First Name can NOT be empty...' shown; no user saved (USPM-C03-AC-05)
6. **Given** First Name: JOHN; Last Name: (blank), **when** the Add User screen processes these inputs, **then** 'Last Name can NOT be empty...' shown; no user saved (USPM-C03-AC-06)
7. **Given** First Name: JOHN; Last Name: SMITH; User ID: (blank), **when** the Add User screen processes these inputs, **then** 'User ID can NOT be empty...' shown; no user saved (USPM-C03-AC-07)
8. **Given** User ID: NEWUSR01; Password: (blank), **when** the Add User screen processes these inputs, **then** 'Password can NOT be empty...' shown; no user saved (USPM-C03-AC-08)
9. **Given** Password: PASS1234; User Type: (blank), **when** the Add User screen processes these inputs, **then** 'User Type can NOT be empty...' shown; no user saved (USPM-C03-AC-09)
10. **Given** User ID: NEWUSR01; First Name: JOHN; Last Name: SMITH; Password: PASS1234; User Type: U, **when** the Add User screen processes these inputs, **then** A user record keyed NEWUSR01 is written (USPM-C03-AC-10)
11. **Given** User ID: ADMIN001; Existing user: ADMIN001, **when** the Add User screen processes these inputs, **then** 'User ID already exist...' shown; existing user unchanged (USPM-C03-AC-11)
12. **Given** User ID: NEWUSR02; Write result: file not available, **when** the Add User screen processes these inputs, **then** 'Unable to Add User...' shown; no user saved (USPM-C03-AC-12)
13. **Given** The Add User form has First Name, Last Name, User ID 'USER0099', Password and User Type all filled in, and no user USER0099 exists, **when** The administrator presses Enter and the user is saved successfully, **then** All entry fields are cleared, the cursor is on First Name and the message 'User USER0099 has been added ...' is shown in green (USPM-C03-AC-13)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C03-N-01**: The system shall let only signed-on sessions add users and send anyone else to sign-on. (restates USPM-REQ-F-025)
- **USPM-C03-N-02**: The system shall present a blank Add User form, let the administrator clear it (PF4) or leave for the Admin menu without saving (PF3), and answer any other key with 'Invalid key pressed. Please see below...' without saving. (restates USPM-REQ-F-026, USPM-REQ-F-027, USPM-REQ-F-028, USPM-REQ-F-029)
- **USPM-C03-N-03**: The system shall require First Name, Last Name, User ID, Password and User Type, checking them in that order and reporting only the first missing one with its message ('First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), saving nothing. (restates USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033, USPM-REQ-F-034, USPM-REQ-F-035)
- **USPM-C03-N-04**: The system shall store the new user under their user ID with the entered names, password and user type, and confirm with 'User <id> has been added ...' on a cleared form. (restates USPM-REQ-F-036, USPM-REQ-F-037)
- **USPM-C03-N-05**: The system shall refuse to add a user whose user ID already exists, with 'User ID already exist...', and report any other failure to save with 'Unable to Add User...'. (restates USPM-REQ-F-038, USPM-REQ-F-039)

## Requirements

### Functional requirements

- **USPM-REQ-F-025** (business rule): The system shall let only signed-on sessions add users and send anyone else to sign-on. *As built today:* If the Add User program is started with no session data, then the system shall transfer control to the sign-on program (COSGN00C). Rules: USPM-BR-028.
- **USPM-REQ-F-026** (formatting): The system shall present a blank Add User form, let the administrator clear it (PF4) or leave for the Admin menu without saving (PF3), and answer any other key with 'Invalid key pressed. Please see below...' without saving. *As built today:* When the Add User screen is entered for the first time from another screen, the system shall show a blank form with the cursor on First Name. Rules: USPM-BR-029.
- **USPM-REQ-F-027** (legacy interaction): The system shall present a blank Add User form, let the administrator clear it (PF4) or leave for the Admin menu without saving (PF3), and answer any other key with 'Invalid key pressed. Please see below...' without saving. *As built today:* When the administrator presses PF3 on the Add User screen, the system shall return to the Admin menu (COADM01C) without saving. Rules: USPM-BR-030.
- **USPM-REQ-F-028** (formatting): The system shall present a blank Add User form, let the administrator clear it (PF4) or leave for the Admin menu without saving (PF3), and answer any other key with 'Invalid key pressed. Please see below...' without saving. *As built today:* When the administrator presses PF4 on the Add User screen, the system shall clear all entry fields and redisplay the blank form. Rules: USPM-BR-031.
- **USPM-REQ-F-029** (legacy interaction): The system shall present a blank Add User form, let the administrator clear it (PF4) or leave for the Admin menu without saving (PF3), and answer any other key with 'Invalid key pressed. Please see below...' without saving. *As built today:* If the administrator presses any key other than Enter, PF3 or PF4 on the Add User screen, then the system shall redisplay with 'Invalid key pressed. Please see below...' and save nothing. Rules: USPM-BR-032.
- **USPM-REQ-F-030** (business rule): The system shall require First Name, Last Name, User ID, Password and User Type, checking them in that order and reporting only the first missing one with its message ('First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), saving nothing. *As built today:* When the administrator presses Enter on the Add User screen, the system shall check the fields in the order First Name, Last Name, User ID, Password, User Type and stop at the first one that is blank, so that only one missing-field message is shown at a time. Rules: USPM-BR-033.
- **USPM-REQ-F-031** (business rule): The system shall require First Name, Last Name, User ID, Password and User Type, checking them in that order and reporting only the first missing one with its message ('First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), saving nothing. *As built today:* If First Name is blank, then the system shall redisplay the Add User screen with 'First Name can NOT be empty...', place the cursor on First Name and not save the user. Rules: USPM-BR-034.
- **USPM-REQ-F-032** (business rule): The system shall require First Name, Last Name, User ID, Password and User Type, checking them in that order and reporting only the first missing one with its message ('First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), saving nothing. *As built today:* If First Name is entered and Last Name is blank, then the system shall redisplay the Add User screen with 'Last Name can NOT be empty...', place the cursor on Last Name and not save the user. Rules: USPM-BR-035.
- **USPM-REQ-F-033** (business rule): The system shall require First Name, Last Name, User ID, Password and User Type, checking them in that order and reporting only the first missing one with its message ('First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), saving nothing. *As built today:* If both names are entered and User ID is blank, then the system shall redisplay the Add User screen with 'User ID can NOT be empty...', place the cursor on User ID and not save the user. Rules: USPM-BR-036.
- **USPM-REQ-F-034** (business rule): The system shall require First Name, Last Name, User ID, Password and User Type, checking them in that order and reporting only the first missing one with its message ('First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), saving nothing. *As built today:* If names and User ID are entered and Password is blank, then the system shall redisplay the Add User screen with 'Password can NOT be empty...', place the cursor on Password and not save the user. Rules: USPM-BR-037.
- **USPM-REQ-F-035** (business rule): The system shall require First Name, Last Name, User ID, Password and User Type, checking them in that order and reporting only the first missing one with its message ('First Name can NOT be empty...', 'Last Name can NOT be empty...', 'User ID can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), saving nothing. *As built today:* If all earlier fields are entered and User Type is blank, then the system shall redisplay the Add User screen with 'User Type can NOT be empty...', place the cursor on User Type and not save the user. Rules: USPM-BR-038.
- **USPM-REQ-F-036** (business rule): The system shall store the new user under their user ID with the entered names, password and user type, and confirm with 'User <id> has been added ...' on a cleared form. *As built today:* When all five fields are filled, the system shall build a user security record from the entered User ID, First Name, Last Name, Password and User Type and write it to the user security file (USRSEC) keyed by User ID. Rules: USPM-BR-039.
- **USPM-REQ-F-037** (formatting): The system shall store the new user under their user ID with the entered names, password and user type, and confirm with 'User <id> has been added ...' on a cleared form. *As built today:* When the new user is saved successfully, the system shall clear all entry fields, put the cursor on First Name and show in green 'User <id> has been added ...'. Rules: USPM-BR-040.
- **USPM-REQ-F-038** (business rule): The system shall refuse to add a user whose user ID already exists, with 'User ID already exist...', and report any other failure to save with 'Unable to Add User...'. *As built today:* If a user with the entered User ID already exists, then the system shall not save the user and redisplay with 'User ID already exist...' and the cursor on User ID. Rules: USPM-BR-041.
- **USPM-REQ-F-039** (error handling): The system shall refuse to add a user whose user ID already exists, with 'User ID already exist...', and report any other failure to save with 'Unable to Add User...'. *As built today:* If writing the new user fails for any reason other than a duplicate User ID, then the system shall redisplay the Add User screen with 'Unable to Add User...' and the cursor on First Name. Rules: USPM-BR-042.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-028 | Add User screen navigation and access lifecycle | business rule | WHEN the Add User program is started with no session data, THE Add User screen SHALL transfer control to the sign-on program (COSGN00C). | medium | app/cbl/COUSR01C.cbl:78-110, app/cbl/COUSR01C.cbl:165-178, app/cbl/COUSR01C.cbl:279-295, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-029 | Add User screen navigation and access lifecycle | formatting | WHEN the Add User screen is entered for the first time from another screen, THE Add User screen SHALL show a blank form with the cursor on First Name. | medium | app/cbl/COUSR01C.cbl:78-110, app/cbl/COUSR01C.cbl:165-178, app/cbl/COUSR01C.cbl:279-295, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-030 | Add User screen navigation and access lifecycle | legacy interaction | WHEN the administrator presses PF3, THE Add User screen SHALL return to the Admin menu (COADM01C) without saving. | medium | app/cbl/COUSR01C.cbl:78-110, app/cbl/COUSR01C.cbl:165-178, app/cbl/COUSR01C.cbl:279-295, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-031 | Add User screen navigation and access lifecycle | formatting | WHEN the administrator presses PF4, THE Add User screen SHALL clear all entry fields and redisplay the blank form. | medium | app/cbl/COUSR01C.cbl:78-110, app/cbl/COUSR01C.cbl:165-178, app/cbl/COUSR01C.cbl:279-295, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-032 | Add User screen navigation and access lifecycle | legacy interaction | WHEN the administrator presses any key other than Enter, PF3 or PF4, THE Add User screen SHALL redisplay with 'Invalid key pressed. Please see below...' and save nothing. | medium | app/cbl/COUSR01C.cbl:78-110, app/cbl/COUSR01C.cbl:165-178, app/cbl/COUSR01C.cbl:279-295, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-033 | Require first name | business rule | WHEN an administrator presses Enter on the Add User screen, THE Add User screen SHALL check the fields in the order First Name, Last Name, User ID, Password, User Type and stop at the first one that is blank, so only one missing-field message is shown at a time. | high | app/cbl/COUSR01C.cbl:115-151, app/cbl/COUSR01C.cbl:153-160 |
| USPM-BR-034 | Require first name | business rule | WHEN First Name is blank, THE Add User screen SHALL redisplay with 'First Name can NOT be empty...', place the cursor on First Name and not save the user. | high | app/cbl/COUSR01C.cbl:115-151, app/cbl/COUSR01C.cbl:153-160 |
| USPM-BR-035 | Require last name | business rule | WHEN First Name is entered and Last Name is blank, THE Add User screen SHALL redisplay with 'Last Name can NOT be empty...', place the cursor on Last Name and not save the user. | high | app/cbl/COUSR01C.cbl:115-151, app/cbl/COUSR01C.cbl:153-160 |
| USPM-BR-036 | Require user ID | business rule | WHEN both names are entered and User ID is blank, THE Add User screen SHALL redisplay with 'User ID can NOT be empty...', place the cursor on User ID and not save the user. | high | app/cbl/COUSR01C.cbl:115-151, app/cbl/COUSR01C.cbl:153-160 |
| USPM-BR-037 | Require password | business rule | WHEN names and User ID are entered and Password is blank, THE Add User screen SHALL redisplay with 'Password can NOT be empty...', place the cursor on Password and not save the user. | high | app/cbl/COUSR01C.cbl:115-151, app/cbl/COUSR01C.cbl:153-160 |
| USPM-BR-038 | Require user type | business rule | WHEN all earlier fields are entered and User Type is blank, THE Add User screen SHALL redisplay with 'User Type can NOT be empty...', place the cursor on User Type and not save the user. | high | app/cbl/COUSR01C.cbl:115-151, app/cbl/COUSR01C.cbl:153-160 |
| USPM-BR-039 | Assemble new user record when valid | business rule | WHEN all five fields are filled, THE Add User screen SHALL build a user security record from the entered User ID, First Name, Last Name, Password and User Type and write it to the user security file (USRSEC) keyed by User ID. | high | app/cbl/COUSR01C.cbl:153-160, app/cbl/COUSR01C.cbl:238-274, app/cbl/COUSR01C.cbl:287-295, app/cpy/CSUSR01Y.cpy:17-23 |
| USPM-BR-040 | Store new user and confirm | formatting | WHEN the new user is saved successfully, THE Add User screen SHALL clear all entry fields, put the cursor on First Name and show in green 'User <id> has been added ...'. | high | app/cbl/COUSR01C.cbl:153-160, app/cbl/COUSR01C.cbl:238-274, app/cbl/COUSR01C.cbl:287-295, app/cpy/CSUSR01Y.cpy:17-23 |
| USPM-BR-041 | Reject duplicate user ID | business rule | WHEN a user with the entered User ID already exists, THE Add User screen SHALL not save the user and redisplay with 'User ID already exist...' and the cursor on User ID. | high | app/cbl/COUSR01C.cbl:153-160, app/cbl/COUSR01C.cbl:238-274, app/cbl/COUSR01C.cbl:287-295, app/cpy/CSUSR01Y.cpy:17-23 |
| USPM-BR-042 | Create user with unique User ID | error handling | WHEN writing the new user fails for any other reason, THE Add User screen SHALL redisplay with 'Unable to Add User...' and the cursor on First Name. | high | app/cbl/COUSR01C.cbl:153-160, app/cbl/COUSR01C.cbl:238-274, app/cbl/COUSR01C.cbl:287-295, app/cpy/CSUSR01Y.cpy:17-23 |

### Key entities

- CSUSR01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-205: When adding a new user fails for a reason other than the user ID already existing, what message should the operator see and what should happen next? (Security team) On USPM-BR-034, USPM-BR-035, USPM-BR-036, USPM-BR-037, USPM-BR-038, USPM-BR-039, USPM-BR-040, USPM-BR-041.
- SME-206: Should the new system restrict which user types are allowed and enforce format or length rules for user IDs and passwords, beyond requiring that they are not blank? (Security team) On USPM-BR-034, USPM-BR-035, USPM-BR-036, USPM-BR-037, USPM-BR-038, USPM-BR-039, USPM-BR-040, USPM-BR-041.
- SME-207: The success message on the Add User screen is shown in green, unlike error messages. Should the new system keep this visual difference? (UX team) On USPM-BR-034, USPM-BR-035, USPM-BR-036, USPM-BR-037, USPM-BR-038, USPM-BR-039, USPM-BR-040, USPM-BR-041.
- SME-208: Is access to the Add User function limited to administrators by security controls outside the program, or should the function itself check that the operator is an administrator? (Security administrator) On USPM-BR-032.
- DEF-058: Is this intended? User Type is only checked for being non-blank; any character (not just 'A' admin or 'U' user) is accepted and stored, and no ID or password format is checked. (Subject-matter expert) On USPM-BR-034, USPM-BR-035, USPM-BR-036, USPM-BR-037, USPM-BR-038.
- DEF-059: Confirm this is deliberate: The password is stored exactly as typed (plain text, 8 characters) in the user security file. (Subject-matter expert) On USPM-BR-039, USPM-BR-040, USPM-BR-041, USPM-BR-042.

### Decision table gaps

- Add User on Enter: No rule restricts which User Type values are accepted; any non-blank value is saved as the user's role.
