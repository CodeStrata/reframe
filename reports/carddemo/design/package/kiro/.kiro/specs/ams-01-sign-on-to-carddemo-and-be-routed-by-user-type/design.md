# Design: Sign on to CardDemo and be routed by user type (AMS-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Lets every CardDemo user sign on with a User ID and Password, and sends them to the menu for their user type: administrators (type 'A') to the admin menu, everyone else to the main menu. It must never let anyone in whose User ID and password don't match a stored user. It must also never send a user to the wrong menu, and it must always tell the user plainly why a sign-on failed.

Runs as online and scheduled job. Journeys: J14, J15, J16.

## Screens and components

### Sign in to CardDemo (S-SIGN-ON)

Sign in with User ID and Password. After sign-in, administrators go to Administration and everyone else goes to Home. The date, time and titles come from the shared S-APP-SHELL header.

Prototype: `ui-reference/index.html#/S-SIGN-ON`. Replaces the legacy screens COSGN0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Sign in | form | User ID and Password, submitted together with Enter or the Sign in button. Opens empty, with no message and focus on User ID. |  |  | AMS-REQ-F-001, AMS-REQ-F-002, AMS-REQ-F-014 |
| User ID | text | User ID, up to 8 characters. Focused when the page opens. Not case-sensitive: it is upper-cased before it is checked. | Required. If blank: 'Please enter User ID ...', focus returns to User ID and the user is not looked up. If no user has this ID: 'User not found. Try again ...' and focus returns to User ID. |  | AMS-REQ-F-001, AMS-REQ-F-003, AMS-REQ-F-005, AMS-REQ-F-008 |
| Password | password | Password, up to 8 characters, hidden as typed. Not case-sensitive: it is upper-cased before it is checked. | Required when a User ID is given. If blank: 'Please enter Password ...', focus moves to Password and the user is not looked up. If it does not match the stored password: 'Wrong Password. Try again ...' and focus moves to Password. |  | AMS-REQ-F-004, AMS-REQ-F-005, AMS-REQ-F-007 |
| Sign in | button | Checks the credentials. On success, records the User ID and user type in the session, then opens Administration (S-ADMIN-HOME) for type 'A' users and Home for everyone else. |  | S-HOME | AMS-REQ-F-002, AMS-REQ-F-006, AMS-REQ-F-010, AMS-REQ-F-011 |
| Sign-in problem | message | Error above the form, announced to screen readers and linked to the field to fix: 'Please enter User ID ...', 'Please enter Password ...', 'Wrong Password. Try again ...', 'User not found. Try again ...', 'Unable to verify the User ...' (try again, and contact support if it keeps happening; focus goes to User ID), or 'Invalid key pressed. Please see below...' for an unsupported shortcut. | Shows the message of the sign-in check that failed. Empty when the page first opens. |  | AMS-REQ-F-003, AMS-REQ-F-004, AMS-REQ-F-007, AMS-REQ-F-008, AMS-REQ-F-009, AMS-REQ-F-013 |
| Exit CardDemo | button | Clears the form and shows 'Thank you for using CardDemo application...' |  |  | AMS-REQ-F-012 |

Also in its journeys, with nothing of this capability: Home (S-HOME), Administration (S-ADMIN-HOME).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- AMS-BR-014 Reject unsupported key with message: an unsupported key.

## Data models

#### CSUSR01Y

File record of COSGN00C. Source: `app/cpy/CSUSR01Y.cpy`.

Record `SEC-USER-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| SEC-USR-ID |  | X(08) | text, 8 characters |  |  |  |
| SEC-USR-FNAME |  | X(20) | text, 20 characters |  |  |  |
| SEC-USR-LNAME |  | X(20) | text, 20 characters |  |  |  |
| SEC-USR-PWD |  | X(08) | text, 8 characters |  |  |  |
| SEC-USR-TYPE |  | X(01) | text, 1 character |  |  |  |
| SEC-USR-FILLER |  | X(23) | text, 23 characters |  |  |  |

- COCOM01Y (working storage of COSGN00C): see data-contracts.md.
- COTTL01Y (working storage of COSGN00C): see data-contracts.md.
- CSDAT01Y (working storage of COSGN00C): see data-contracts.md.
- CSMSG01Y (working storage of COSGN00C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| AMS-BR-001 | Show fresh sign-on screen on first entry | formatting | WHEN the sign-on transaction CC00 starts with no session data (first entry), THE sign-on screen SHALL be shown blank, with no message and the cursor on the User ID field. | high | app/cbl/COSGN00C.cbl:73-102, app/cbl/COSGN00C.cbl:162-172, app/cpy/CSMSG01Y.cpy:18-21, app/cbl/COSGN00C.cbl:37 |
| AMS-BR-002 | Route Enter key to sign-on processing | business rule | WHEN the user presses Enter on the sign-on screen, THE sign-on program SHALL check the entered User ID and Password. | high | app/cbl/COSGN00C.cbl:73-102, app/cbl/COSGN00C.cbl:162-172, app/cpy/CSMSG01Y.cpy:18-21, app/cbl/COSGN00C.cbl:37 |
| AMS-BR-003 | Reject missing user ID | business rule | WHEN the user presses Enter with the User ID blank, THE sign-on program SHALL redisplay the sign-on screen with 'Please enter User ID ...' and the cursor on the User ID field, and SHALL NOT look up the user security file. | high | app/cbl/COSGN00C.cbl:117-130, app/cbl/COSGN00C.cbl:138-140 |
| AMS-BR-004 | Require password entry | business rule | WHEN the user presses Enter with a User ID but a blank Password, THE sign-on program SHALL redisplay the sign-on screen with 'Please enter Password ...' and the cursor on the Password field, and SHALL NOT look up the user security file. | high | app/cbl/COSGN00C.cbl:117-130, app/cbl/COSGN00C.cbl:138-140 |
| AMS-BR-005 | Normalize credentials and proceed to verification | business rule | WHEN both user ID and password were supplied and no sign-on error is flagged, THE Sign-On Credential Preparation SHALL upper-case the user ID and password, record the user ID for the session and proceed to verify the credentials | medium | app/cbl/COSGN00C.cbl:128-130,132-136,138-140, app/cbl/COSGN00C.cbl:132-136 |
| AMS-BR-006 | Sign-on credential verification against user security file | business rule | THE sign-on program SHALL convert the entered User ID and Password to upper case before it looks up the user in the user security file (USRSEC), so the check ignores the case the user typed. | high | app/cbl/COSGN00C.cbl:132-140, app/cbl/COSGN00C.cbl:209-257, app/cbl/COSGN00C.cbl:39 |
| AMS-BR-007 | Sign-on credential verification against user security file | business rule | WHEN the user is found and the entered password matches the stored password, THE sign-on program SHALL record in the session the from-transaction CC00, the from-program COSGN00C, the User ID, the user type, and a program context of 0, and then go to the user's menu. | high | app/cbl/COSGN00C.cbl:132-140, app/cbl/COSGN00C.cbl:209-257, app/cbl/COSGN00C.cbl:39 |
| AMS-BR-008 | Reject wrong password | business rule | WHEN the user is found but the entered password does not match the stored password, THE sign-on program SHALL redisplay the sign-on screen with 'Wrong Password. Try again ...' and the cursor on the Password field. | high | app/cbl/COSGN00C.cbl:132-140, app/cbl/COSGN00C.cbl:209-257, app/cbl/COSGN00C.cbl:39 |
| AMS-BR-009 | Reject unknown user ID | business rule | WHEN no user security record exists for the entered User ID, THE sign-on program SHALL redisplay the sign-on screen with 'User not found. Try again ...' and the cursor on the User ID field. | high | app/cbl/COSGN00C.cbl:132-140, app/cbl/COSGN00C.cbl:209-257, app/cbl/COSGN00C.cbl:39 |
| AMS-BR-010 | Sign-on credential verification against user security file | error handling | WHEN reading the user security file fails for any reason other than the user not being found, THE sign-on program SHALL redisplay the sign-on screen with 'Unable to verify the User ...' and the cursor on the User ID field. | high | app/cbl/COSGN00C.cbl:132-140, app/cbl/COSGN00C.cbl:209-257, app/cbl/COSGN00C.cbl:39 |
| AMS-BR-011 | Role-based routing after successful sign-on | business rule | WHEN a user signs on successfully and their stored user type is 'A', THE sign-on program SHALL transfer control to the admin menu (COADM01C). | medium | app/cbl/COSGN00C.cbl:227-240, app/cpy/COCOM01Y.cpy:27-28 |
| AMS-BR-012 | Role-based routing after successful sign-on | business rule | WHEN a user signs on successfully and their stored user type is anything other than 'A', THE sign-on program SHALL transfer control to the main menu (COMEN01C). | medium | app/cbl/COSGN00C.cbl:227-240, app/cpy/COCOM01Y.cpy:27-28 |
| AMS-BR-013 | End session with thank-you on exit key | business rule | WHEN the user presses PF3 on the sign-on screen, THE sign-on program SHALL clear the screen, show the plain text 'Thank you for using CardDemo application...' and end the transaction. | high | app/cbl/COSGN00C.cbl:73-102, app/cbl/COSGN00C.cbl:162-172, app/cpy/CSMSG01Y.cpy:18-21, app/cbl/COSGN00C.cbl:37 |
| AMS-BR-014 | Reject unsupported key with message | legacy interaction | WHEN the user presses any key other than Enter or PF3 on the sign-on screen, THE sign-on program SHALL redisplay the sign-on screen with the message 'Invalid key pressed. Please see below...'. | high | app/cbl/COSGN00C.cbl:73-102, app/cbl/COSGN00C.cbl:162-172, app/cpy/CSMSG01Y.cpy:18-21, app/cbl/COSGN00C.cbl:37 |
| AMS-BR-015 | Sign-on screen session lifecycle | design note | WHEN the sign-on screen has been shown and the user has not left with PF3 or signed on, THE sign-on program SHALL wait for the user's next input under transaction CC00. | high | app/cbl/COSGN00C.cbl:73-102, app/cbl/COSGN00C.cbl:162-172, app/cpy/CSMSG01Y.cpy:18-21, app/cbl/COSGN00C.cbl:37 |

### Worked examples

- AMS-BR-001: Transaction = CC00; Session data = none (first entry) → Empty sign-on screen with the cursor on User ID and no message
- AMS-BR-002: Key = Enter; User ID = USER0001; Password = PASSWORD → The credentials are checked against the user security file
- AMS-BR-003: User ID = (blank); Password = (blank) → 'Please enter User ID ...' with the cursor on User ID; no lookup
- AMS-BR-004: User ID = USER0001; Password = (blank) → 'Please enter Password ...' with the cursor on Password; no lookup
- AMS-BR-005: User ID = (blank); Password = passw0rd → No verification; the sign-on screen shows 'Please enter User ID ...'
- AMS-BR-005: User ID = user0001; Password = (blank) → No verification; the sign-on screen shows 'Please enter Password ...'
- AMS-BR-006: Entered User ID = user0001; Entered Password = password; Stored record = USER0001 / PASSWORD → The credentials match and sign-on succeeds
- AMS-BR-007: User ID = USER0001; Password = PASSWORD; Stored password = PASSWORD; Stored user type = U → Session holds CC00, COSGN00C, USER0001, type 'U', context 0; the menu is shown
- AMS-BR-008: User ID = USER0001; Password = WRONG; Stored password = PASSWORD → 'Wrong Password. Try again ...' with the cursor on Password
- AMS-BR-009: User ID = NOBODY01; User security file = no record for NOBODY01 → 'User not found. Try again ...' with the cursor on User ID
- AMS-BR-010: User ID = USER0001; User security file = unavailable → 'Unable to verify the User ...' with the cursor on User ID
- AMS-BR-011: Sign-on = successful; User type = A → The admin menu COADM01C is shown
- AMS-BR-012: Sign-on = successful; User type = U → The main menu COMEN01C is shown
- AMS-BR-013: Key = PF3 → 'Thank you for using CardDemo application...' is shown and the session ends
- AMS-BR-014: Key = PF5 → Sign-on screen redisplayed with 'Invalid key pressed. Please see below...'
- AMS-BR-015: Key = PF5 → After the message is shown, the user's next key is handled again by CC00

## Decision tables

#### Sign-on credential check outcome

| User ID entered | Password entered | User security record lookup | Password matches stored password | Sign-on result | Rule |
|---|---|---|---|---|---|
| No | - | Not performed | - | Redisplay with 'Please enter User ID ...', cursor on User ID | AMS-BR-003 |
| Yes | No | Not performed | - | Redisplay with 'Please enter Password ...', cursor on Password | AMS-BR-004 |
| Yes | Yes | User not found | - | Redisplay with 'User not found. Try again ...', cursor on User ID | AMS-BR-009 |
| Yes | Yes | Read failed (other than not found) | - | Redisplay with 'Unable to verify the User ...', cursor on User ID | AMS-BR-010 |
| Yes | Yes | User found | No | Redisplay with 'Wrong Password. Try again ...', cursor on Password | AMS-BR-008 |
| Yes | Yes | User found | Yes | Record session (CC00, COSGN00C, User ID, user type, context 0) and go to the user's menu | AMS-BR-007 |

#### Sign-on screen key handling

| Key pressed on sign-on screen | Sign-on action | Rule |
|---|---|---|
| Enter | Check the entered User ID and Password | AMS-BR-002 |
| PF3 | Clear screen, show 'Thank you for using CardDemo application...' and end the transaction | AMS-BR-013 |
| Any other key | Redisplay with 'Invalid key pressed. Please see below...' | AMS-BR-014 |


## Design notes

- AMS-BR-015: The sign-on page stays open and accepts the next submission until the user signs on or leaves. Each submission is handled as its own request, and the only thing kept between requests is the session (no state on the server per screen).

## Open questions

- SME-152: The sign-off rule covers only the exit key. Where are the outcomes defined for first entry, the Enter key and any other key? (Application product owner) On AMS-BR-013.
- SME-153: On sign-off, must the new system also end the user's session and clear any session data, or only return control? (Security team) On AMS-BR-013.
- SME-154: The exit key (PF3) is recognised on the sign-on screen but its effect is not described. What should it do, for example exit the application? (Business analyst) On AMS-BR-005, AMS-BR-008, AMS-BR-009, AMS-BR-003, AMS-BR-004, AMS-BR-001, AMS-BR-002, AMS-BR-014.
- SME-155: What happens after a successful sign-on: where is the user taken and what session information is carried forward? (Business analyst) On AMS-BR-005, AMS-BR-008, AMS-BR-009, AMS-BR-003, AMS-BR-004, AMS-BR-001, AMS-BR-002, AMS-BR-014.
- SME-156: When the user record lookup at sign-on fails for a reason other than found or not found, what message should be shown and what should happen? (Business analyst) On AMS-BR-005, AMS-BR-008, AMS-BR-009, AMS-BR-003, AMS-BR-004, AMS-BR-001, AMS-BR-002, AMS-BR-014.
- SME-157: User ID and password are both converted to upper case before comparison, so passwords are not case-sensitive and are stored in readable form. Should the new system keep this, or use case-sensitive, hashed password checking? (Security team) On AMS-BR-005, AMS-BR-008, AMS-BR-009, AMS-BR-003, AMS-BR-004, AMS-BR-001, AMS-BR-002, AMS-BR-014.
- DEF-026: Confirm this is deliberate: Passwords are stored and compared as plain text and upper-cased before comparison, so the password check ignores case. (Subject-matter expert) On AMS-BR-008, AMS-BR-009, AMS-BR-010.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (15 in all).