# Design: Add a new user (USPM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Administrators add a new user with first name, last name, user ID, password and user type (administrator or regular user), so the person can sign on with the right role. All five fields are required and checked one at a time in screen order. A user ID that already exists must never be overwritten.

Runs as online. Journeys: J21.

## Screens and components

### Add user (S-USER-ADD)

Create a new user with a name, user ID, password and user type so they can sign in. Fields are in the legacy order and every missing field is flagged inline. Focus moves to the first problem, checked in the order First name, Last name, User ID, Password, User type.

Prototype: `ui-reference/index.html#/S-USER-ADD`. Replaces the legacy screens COUSR1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| New user | form | Opens blank with focus on First name |  |  | USPM-REQ-F-026, USPM-REQ-F-030 |
| First name | text | Up to 20 characters | Required: 'First Name can NOT be empty...' |  | USPM-REQ-F-031 |
| Last name | text | Up to 20 characters | Required: 'Last Name can NOT be empty...' |  | USPM-REQ-F-032 |
| User ID | text | Up to 8 characters; the sign-in ID | Required: 'User ID can NOT be empty...'. Must be new: 'User ID already exist...' with focus on User ID |  | USPM-REQ-F-033, USPM-REQ-F-038 |
| Password | password | Up to 8 characters, masked, with a show/hide toggle | Required: 'Password can NOT be empty...' |  | USPM-REQ-F-034 |
| User type | select | Admin (A) or Regular (U); no default | Required: 'User Type can NOT be empty...' |  | USPM-REQ-F-035 |
| Add user | button | Saves the user. On success the form clears and focus returns to First name, ready for the next user |  |  | USPM-REQ-F-036, USPM-REQ-F-037 |
| Clear form | button |  |  |  | USPM-REQ-F-028 |
| Cancel | link | Leaves without saving |  | S-USER-LIST | USPM-REQ-F-027 |
| Status | message | Success in green: 'User <id> has been added ...'. Error summary listing each field to fix, with links to the fields. 'Unable to Add User...' if the save fails | Keys other than the listed shortcuts are ignored and nothing is saved, so 'Invalid key pressed. Please see below...' is not needed |  | USPM-REQ-F-029, USPM-REQ-F-039 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Admin home | link |  |  |  | USPM-REQ-F-027 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- USPM-BR-030 Add User screen navigation and access lifecycle: an exit key.
- USPM-BR-032 Add User screen navigation and access lifecycle: an unsupported key.

## Data models

#### CSUSR01Y

File record of COUSR01C. Source: `app/cpy/CSUSR01Y.cpy`.

Record `SEC-USER-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| SEC-USR-ID |  | X(08) | text, 8 characters |  |  |  |
| SEC-USR-FNAME |  | X(20) | text, 20 characters |  |  |  |
| SEC-USR-LNAME |  | X(20) | text, 20 characters |  |  |  |
| SEC-USR-PWD |  | X(08) | text, 8 characters |  |  |  |
| SEC-USR-TYPE |  | X(01) | text, 1 character |  |  |  |
| SEC-USR-FILLER |  | X(23) | text, 23 characters |  |  |  |

- COCOM01Y (working storage of COUSR01C): see data-contracts.md.
- COTTL01Y (working storage of COUSR01C): see data-contracts.md.
- CSDAT01Y (working storage of COUSR01C): see data-contracts.md.
- CSMSG01Y (working storage of COUSR01C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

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

### Worked examples

- USPM-BR-028: Session data = none → User is sent to sign-on COSGN00C
- USPM-BR-029: Arrival = from Admin menu option 2 → Blank Add User form displayed
- USPM-BR-030: Key = PF3 → Admin menu COADM01C shown
- USPM-BR-031: Key = PF4; First Name = JOHN → Form redisplayed with all fields blank
- USPM-BR-032: Key = PF7 → 'Invalid key pressed. Please see below...' shown
- USPM-BR-033: First Name = (blank); Last Name = (blank) → Only 'First Name can NOT be empty...' is shown, cursor on First Name
- USPM-BR-034: First Name = (blank); Last Name = SMITH → 'First Name can NOT be empty...' shown; no user saved
- USPM-BR-035: First Name = JOHN; Last Name = (blank) → 'Last Name can NOT be empty...' shown; no user saved
- USPM-BR-036: First Name = JOHN; Last Name = SMITH; User ID = (blank) → 'User ID can NOT be empty...' shown; no user saved
- USPM-BR-037: User ID = NEWUSR01; Password = (blank) → 'Password can NOT be empty...' shown; no user saved
- USPM-BR-038: Password = PASS1234; User Type = (blank) → 'User Type can NOT be empty...' shown; no user saved
- USPM-BR-039: User ID = NEWUSR01; First Name = JOHN; Last Name = SMITH; Password = PASS1234; User Type = U → A user record keyed NEWUSR01 is written
- USPM-BR-041: User ID = ADMIN001; Existing user = ADMIN001 → 'User ID already exist...' shown; existing user unchanged
- USPM-BR-042: User ID = NEWUSR02; Write result = file not available → 'Unable to Add User...' shown; no user saved

## Decision tables

#### Add User on Enter

| First Name | Last Name | User ID | Password | User Type | Write result | Result | Rule |
|---|---|---|---|---|---|---|---|
| blank | any | any | any | any | - | 'First Name can NOT be empty...'; not saved | USPM-BR-034 |
| entered | blank | any | any | any | - | 'Last Name can NOT be empty...'; not saved | USPM-BR-035 |
| entered | entered | blank | any | any | - | 'User ID can NOT be empty...'; not saved | USPM-BR-036 |
| entered | entered | entered | blank | any | - | 'Password can NOT be empty...'; not saved | USPM-BR-037 |
| entered | entered | entered | entered | blank | - | 'User Type can NOT be empty...'; not saved | USPM-BR-038 |
| entered | entered | entered | entered | entered | success | User written to USRSEC; fields cleared; green 'User <id> has been added ...' | USPM-BR-040 |
| entered | entered | entered | entered | entered | User ID already exists | Not saved; 'User ID already exist...' | USPM-BR-041 |
| entered | entered | entered | entered | entered | other failure | 'Unable to Add User...' | USPM-BR-042 |
| entered | entered | entered | entered | entered (any value) | - | **Gap:** No rule restricts which User Type values are accepted; any non-blank value is saved as the user's role. | |


## Design notes

None.

## Open questions

- SME-205: When adding a new user fails for a reason other than the user ID already existing, what message should the operator see and what should happen next? (Security team) On USPM-BR-034, USPM-BR-035, USPM-BR-036, USPM-BR-037, USPM-BR-038, USPM-BR-039, USPM-BR-040, USPM-BR-041.
- SME-206: Should the new system restrict which user types are allowed and enforce format or length rules for user IDs and passwords, beyond requiring that they are not blank? (Security team) On USPM-BR-034, USPM-BR-035, USPM-BR-036, USPM-BR-037, USPM-BR-038, USPM-BR-039, USPM-BR-040, USPM-BR-041.
- SME-207: The success message on the Add User screen is shown in green, unlike error messages. Should the new system keep this visual difference? (UX team) On USPM-BR-034, USPM-BR-035, USPM-BR-036, USPM-BR-037, USPM-BR-038, USPM-BR-039, USPM-BR-040, USPM-BR-041.
- SME-208: Is access to the Add User function limited to administrators by security controls outside the program, or should the function itself check that the operator is an administrator? (Security administrator) On USPM-BR-032.
- DEF-058: Is this intended? User Type is only checked for being non-blank; any character (not just 'A' admin or 'U' user) is accepted and stored, and no ID or password format is checked. (Subject-matter expert) On USPM-BR-034, USPM-BR-035, USPM-BR-036, USPM-BR-037, USPM-BR-038.
- DEF-059: Confirm this is deliberate: The password is stored exactly as typed (plain text, 8 characters) in the user security file. (Subject-matter expert) On USPM-BR-039, USPM-BR-040, USPM-BR-041, USPM-BR-042.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (13 in all).