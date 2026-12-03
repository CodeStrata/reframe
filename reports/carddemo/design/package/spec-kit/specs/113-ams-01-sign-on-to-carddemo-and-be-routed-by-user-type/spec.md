# Feature specification: Sign on to CardDemo and be routed by user type

**Feature:** AMS-C01 · Application Menu and Signon · Technical

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (AMS-C01)

As a CardDemo user, I want to sign on with my User ID and Password and be taken to the menu for my user type, so that only verified users reach the application functions meant for them.

Lets every CardDemo user sign on with a User ID and Password, and sends them to the menu for their user type: administrators (type 'A') to the admin menu, everyone else to the main menu. It must never let anyone in whose User ID and password don't match a stored user. It must also never send a user to the wrong menu, and it must always tell the user plainly why a sign-on failed.

**Acceptance scenarios:**

1. **Given** Transaction: CC00; Session data: none (first entry), **when** the sign-on screen processes these inputs, **then** Empty sign-on screen with the cursor on User ID and no message (AMS-C01-AC-01)
2. **Given** Key: Enter; User ID: USER0001; Password: PASSWORD, **when** the sign-on program processes these inputs, **then** The credentials are checked against the user security file (AMS-C01-AC-02)
3. **Given** User ID: (blank); Password: (blank), **when** the sign-on program processes these inputs, **then** 'Please enter User ID ...' with the cursor on User ID; no lookup (AMS-C01-AC-03)
4. **Given** User ID: USER0001; Password: (blank), **when** the sign-on program processes these inputs, **then** 'Please enter Password ...' with the cursor on Password; no lookup (AMS-C01-AC-04)
5. **Given** User ID: (blank); Password: passw0rd, **when** the Sign-On Credential Preparation processes these inputs, **then** No verification; the sign-on screen shows 'Please enter User ID ...' (AMS-C01-AC-05)
6. **Given** User ID: user0001; Password: (blank), **when** the Sign-On Credential Preparation processes these inputs, **then** No verification; the sign-on screen shows 'Please enter Password ...' (AMS-C01-AC-06)
7. **Given** Entered User ID: user0001; Entered Password: password; Stored record: USER0001 / PASSWORD, **when** the sign-on program processes these inputs, **then** The credentials match and sign-on succeeds (AMS-C01-AC-07)
8. **Given** User ID: USER0001; Password: PASSWORD; Stored password: PASSWORD; Stored user type: U, **when** the sign-on program processes these inputs, **then** Session holds CC00, COSGN00C, USER0001, type 'U', context 0; the menu is shown (AMS-C01-AC-08)
9. **Given** User ID: USER0001; Password: WRONG; Stored password: PASSWORD, **when** the sign-on program processes these inputs, **then** 'Wrong Password. Try again ...' with the cursor on Password (AMS-C01-AC-09)
10. **Given** User ID: NOBODY01; User security file: no record for NOBODY01, **when** the sign-on program processes these inputs, **then** 'User not found. Try again ...' with the cursor on User ID (AMS-C01-AC-10)
11. **Given** User ID: USER0001; User security file: unavailable, **when** the sign-on program processes these inputs, **then** 'Unable to verify the User ...' with the cursor on User ID (AMS-C01-AC-11)
12. **Given** Sign-on: successful; User type: A, **when** the sign-on program processes these inputs, **then** The admin menu COADM01C is shown (AMS-C01-AC-12)
13. **Given** Sign-on: successful; User type: U, **when** the sign-on program processes these inputs, **then** The main menu COMEN01C is shown (AMS-C01-AC-13)
14. **Given** Key: PF3, **when** the sign-on program processes these inputs, **then** 'Thank you for using CardDemo application...' is shown and the session ends (AMS-C01-AC-14)
15. **Given** Key: PF5, **when** the sign-on program processes these inputs, **then** After the message is shown, the user's next key is handled again by CC00 (AMS-C01-AC-15)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **AMS-C01-N-01**: The system shall open a blank sign-on screen with no message, ready for the User ID, and keep waiting for the user's input until they sign on or leave. (restates AMS-REQ-F-001, AMS-REQ-F-014)
- **AMS-C01-N-02**: The system shall let a user in only when the User ID and Password they submit match a stored user, ignoring upper or lower case in both, and shall remember who signed on and their user type for the rest of the session. (restates AMS-REQ-F-002, AMS-REQ-F-005, AMS-REQ-F-006)
- **AMS-C01-N-03**: The system shall ask for whatever is missing before checking anything, with 'Please enter User ID ...' when the User ID is blank and 'Please enter Password ...' when the Password is blank, and shall put the cursor on that field. (restates AMS-REQ-F-003, AMS-REQ-F-004)
- **AMS-C01-N-04**: The system shall refuse a failed sign-on and say why: 'Wrong Password. Try again ...' for a wrong password, 'User not found. Try again ...' for an unknown User ID, and 'Unable to verify the User ...' when the user cannot be checked. (restates AMS-REQ-F-007, AMS-REQ-F-008, AMS-REQ-F-009)
- **AMS-C01-N-05**: The system shall take a signed-on administrator (user type 'A') to the admin menu and every other user to the main menu. (restates AMS-REQ-F-006, AMS-REQ-F-010, AMS-REQ-F-011)
- **AMS-C01-N-06**: The system shall let the user leave from the sign-on screen, ending the session with 'Thank you for using CardDemo application...'. (restates AMS-REQ-F-012)
- **AMS-C01-N-07**: The system shall reject any action on the sign-on screen other than signing on or leaving, with the message 'Invalid key pressed. Please see below...'. (restates AMS-REQ-F-013)

## Requirements

### Functional requirements

- **AMS-REQ-F-001** (formatting): The system shall open a blank sign-on screen with no message, ready for the User ID, and keep waiting for the user's input until they sign on or leave. *As built today:* When the sign-on transaction CC00 starts with no session data (first entry), the system shall show the sign-on screen blank, with no message and the cursor on the User ID field. Rules: AMS-BR-001.
- **AMS-REQ-F-002** (business rule): The system shall let a user in only when the User ID and Password they submit match a stored user, ignoring upper or lower case in both, and shall remember who signed on and their user type for the rest of the session. *As built today:* When the user presses Enter on the sign-on screen, the system shall check the entered User ID and Password. Rules: AMS-BR-002.
- **AMS-REQ-F-003** (business rule): The system shall ask for whatever is missing before checking anything, with 'Please enter User ID ...' when the User ID is blank and 'Please enter Password ...' when the Password is blank, and shall put the cursor on that field. *As built today:* When the user presses Enter with the User ID blank, the system shall redisplay the sign-on screen with 'Please enter User ID ...' and the cursor on the User ID field, without looking up the user security file. Rules: AMS-BR-003.
- **AMS-REQ-F-004** (business rule): The system shall ask for whatever is missing before checking anything, with 'Please enter User ID ...' when the User ID is blank and 'Please enter Password ...' when the Password is blank, and shall put the cursor on that field. *As built today:* When the user presses Enter with a User ID but a blank Password, the system shall redisplay the sign-on screen with 'Please enter Password ...' and the cursor on the Password field, without looking up the user security file. Rules: AMS-BR-004.
- **AMS-REQ-F-005** (business rule): The system shall let a user in only when the User ID and Password they submit match a stored user, ignoring upper or lower case in both, and shall remember who signed on and their user type for the rest of the session. *As built today:* When both User ID and Password were supplied and no sign-on error is flagged, the system shall convert the User ID and Password to upper case, record the User ID for the session and verify the credentials against the user security file (USRSEC), so the check ignores the case the user typed. Rules: AMS-BR-005, AMS-BR-006.
- **AMS-REQ-F-006** (business rule): The system shall let a user in only when the User ID and Password they submit match a stored user, ignoring upper or lower case in both, and shall remember who signed on and their user type for the rest of the session. The system shall take a signed-on administrator (user type 'A') to the admin menu and every other user to the main menu. *As built today:* When the user is found and the entered password matches the stored password, the system shall record in the session the from-transaction CC00, the from-program COSGN00C, the User ID, the user type and a program context of 0, and then go to the user's menu. Rules: AMS-BR-007.
- **AMS-REQ-F-007** (business rule): The system shall refuse a failed sign-on and say why: 'Wrong Password. Try again ...' for a wrong password, 'User not found. Try again ...' for an unknown User ID, and 'Unable to verify the User ...' when the user cannot be checked. *As built today:* If the user is found but the entered password does not match the stored password, then the system shall redisplay the sign-on screen with 'Wrong Password. Try again ...' and the cursor on the Password field. Rules: AMS-BR-008.
- **AMS-REQ-F-008** (business rule): The system shall refuse a failed sign-on and say why: 'Wrong Password. Try again ...' for a wrong password, 'User not found. Try again ...' for an unknown User ID, and 'Unable to verify the User ...' when the user cannot be checked. *As built today:* If no user security record exists for the entered User ID, then the system shall redisplay the sign-on screen with 'User not found. Try again ...' and the cursor on the User ID field. Rules: AMS-BR-009.
- **AMS-REQ-F-009** (error handling): The system shall refuse a failed sign-on and say why: 'Wrong Password. Try again ...' for a wrong password, 'User not found. Try again ...' for an unknown User ID, and 'Unable to verify the User ...' when the user cannot be checked. *As built today:* If reading the user security file fails for any reason other than the user not being found, then the system shall redisplay the sign-on screen with 'Unable to verify the User ...' and the cursor on the User ID field. Rules: AMS-BR-010.
- **AMS-REQ-F-010** (business rule): The system shall take a signed-on administrator (user type 'A') to the admin menu and every other user to the main menu. *As built today:* When a user signs on successfully and their stored user type is 'A', the system shall transfer control to the admin menu (COADM01C). Rules: AMS-BR-011.
- **AMS-REQ-F-011** (business rule): The system shall take a signed-on administrator (user type 'A') to the admin menu and every other user to the main menu. *As built today:* When a user signs on successfully and their stored user type is anything other than 'A', the system shall transfer control to the main menu (COMEN01C). Rules: AMS-BR-012.
- **AMS-REQ-F-012** (business rule): The system shall let the user leave from the sign-on screen, ending the session with 'Thank you for using CardDemo application...'. *As built today:* When the user presses PF3 on the sign-on screen, the system shall clear the screen, show the plain text 'Thank you for using CardDemo application...' and end the transaction. Rules: AMS-BR-013.
- **AMS-REQ-F-013** (legacy interaction): The system shall reject any action on the sign-on screen other than signing on or leaving, with the message 'Invalid key pressed. Please see below...'. *As built today:* If the user presses any key other than Enter or PF3 on the sign-on screen, then the system shall redisplay the sign-on screen with the message 'Invalid key pressed. Please see below...'. Rules: AMS-BR-014.
- **AMS-REQ-F-014** (design note): The system shall open a blank sign-on screen with no message, ready for the User ID, and keep waiting for the user's input until they sign on or leave. *As built today:* While the sign-on screen has been shown and the user has not left with PF3 or signed on, the system shall wait for the user's next input under transaction CC00. Rules: AMS-BR-015.

### Business rules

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

### Key entities

- CSUSR01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-152: The sign-off rule covers only the exit key. Where are the outcomes defined for first entry, the Enter key and any other key? (Application product owner) On AMS-BR-013.
- SME-153: On sign-off, must the new system also end the user's session and clear any session data, or only return control? (Security team) On AMS-BR-013.
- SME-154: The exit key (PF3) is recognised on the sign-on screen but its effect is not described. What should it do, for example exit the application? (Business analyst) On AMS-BR-005, AMS-BR-008, AMS-BR-009, AMS-BR-003, AMS-BR-004, AMS-BR-001, AMS-BR-002, AMS-BR-014.
- SME-155: What happens after a successful sign-on: where is the user taken and what session information is carried forward? (Business analyst) On AMS-BR-005, AMS-BR-008, AMS-BR-009, AMS-BR-003, AMS-BR-004, AMS-BR-001, AMS-BR-002, AMS-BR-014.
- SME-156: When the user record lookup at sign-on fails for a reason other than found or not found, what message should be shown and what should happen? (Business analyst) On AMS-BR-005, AMS-BR-008, AMS-BR-009, AMS-BR-003, AMS-BR-004, AMS-BR-001, AMS-BR-002, AMS-BR-014.
- SME-157: User ID and password are both converted to upper case before comparison, so passwords are not case-sensitive and are stored in readable form. Should the new system keep this, or use case-sensitive, hashed password checking? (Security team) On AMS-BR-005, AMS-BR-008, AMS-BR-009, AMS-BR-003, AMS-BR-004, AMS-BR-001, AMS-BR-002, AMS-BR-014.
- DEF-026: Confirm this is deliberate: Passwords are stored and compared as plain text and upper-cased before comparison, so the password check ignores case. (Subject-matter expert) On AMS-BR-008, AMS-BR-009, AMS-BR-010.

### Decision table gaps

None.
