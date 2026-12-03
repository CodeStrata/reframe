# Requirements: Sign on to CardDemo and be routed by user type (AMS-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Technical · Application Menu and Signon · runs as online and scheduled job · risk high

## Introduction

Lets every CardDemo user sign on with a User ID and Password, and sends them to the menu for their user type: administrators (type 'A') to the admin menu, everyone else to the main menu. It must never let anyone in whose User ID and password don't match a stored user. It must also never send a user to the wrong menu, and it must always tell the user plainly why a sign-on failed.

**User story:** As a CardDemo user, I want to sign on with my User ID and Password and be taken to the menu for my user type, so that only verified users reach the application functions meant for them.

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

### Requirement 1: AMS-REQ-F-001 (formatting)

**Business need (AMS-C01-N-01):** The system shall open a blank sign-on screen with no message, ready for the User ID, and keep waiting for the user's input until they sign on or leave.

**As built today:** When the sign-on transaction CC00 starts with no session data (first entry), the system shall show the sign-on screen blank, with no message and the cursor on the User ID field.

#### Acceptance criteria

1. When the sign-on transaction CC00 starts with no session data (first entry), the system shall show the sign-on screen blank, with no message and the cursor on the User ID field. (rules AMS-BR-001)
2. GIVEN Transaction: CC00; Session data: none (first entry) WHEN the sign-on screen processes these inputs THEN Empty sign-on screen with the cursor on User ID and no message (AMS-C01-AC-01; AMS-BR-001) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: AMS-REQ-F-002 (business rule)

**Business need (AMS-C01-N-02):** The system shall let a user in only when the User ID and Password they submit match a stored user, ignoring upper or lower case in both, and shall remember who signed on and their user type for the rest of the session.

**As built today:** When the user presses Enter on the sign-on screen, the system shall check the entered User ID and Password.

#### Acceptance criteria

1. When the user presses Enter on the sign-on screen, the system shall check the entered User ID and Password. (rules AMS-BR-002)
2. GIVEN Key: Enter; User ID: USER0001; Password: PASSWORD WHEN the sign-on program processes these inputs THEN The credentials are checked against the user security file (AMS-C01-AC-02; AMS-BR-002) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: AMS-REQ-F-003 (business rule)

**Business need (AMS-C01-N-03):** The system shall ask for whatever is missing before checking anything, with 'Please enter User ID ...' when the User ID is blank and 'Please enter Password ...' when the Password is blank, and shall put the cursor on that field.

**As built today:** When the user presses Enter with the User ID blank, the system shall redisplay the sign-on screen with 'Please enter User ID ...' and the cursor on the User ID field, without looking up the user security file.

#### Acceptance criteria

1. When the user presses Enter with the User ID blank, the system shall redisplay the sign-on screen with 'Please enter User ID ...' and the cursor on the User ID field, without looking up the user security file. (rules AMS-BR-003)
2. GIVEN User ID: (blank); Password: (blank) WHEN the sign-on program processes these inputs THEN 'Please enter User ID ...' with the cursor on User ID; no lookup (AMS-C01-AC-03; AMS-BR-003) *Legacy interaction: Enter, enter, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: AMS-REQ-F-004 (business rule)

**Business need (AMS-C01-N-03):** The system shall ask for whatever is missing before checking anything, with 'Please enter User ID ...' when the User ID is blank and 'Please enter Password ...' when the Password is blank, and shall put the cursor on that field.

**As built today:** When the user presses Enter with a User ID but a blank Password, the system shall redisplay the sign-on screen with 'Please enter Password ...' and the cursor on the Password field, without looking up the user security file.

#### Acceptance criteria

1. When the user presses Enter with a User ID but a blank Password, the system shall redisplay the sign-on screen with 'Please enter Password ...' and the cursor on the Password field, without looking up the user security file. (rules AMS-BR-004)
2. GIVEN User ID: USER0001; Password: (blank) WHEN the sign-on program processes these inputs THEN 'Please enter Password ...' with the cursor on Password; no lookup (AMS-C01-AC-04; AMS-BR-004) *Legacy interaction: Enter, enter, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: AMS-REQ-F-005 (business rule)

**Business need (AMS-C01-N-02):** The system shall let a user in only when the User ID and Password they submit match a stored user, ignoring upper or lower case in both, and shall remember who signed on and their user type for the rest of the session.

**As built today:** When both User ID and Password were supplied and no sign-on error is flagged, the system shall convert the User ID and Password to upper case, record the User ID for the session and verify the credentials against the user security file (USRSEC), so the check ignores the case the user typed.

#### Acceptance criteria

1. When both User ID and Password were supplied and no sign-on error is flagged, the system shall convert the User ID and Password to upper case, record the User ID for the session and verify the credentials against the user security file (USRSEC), so the check ignores the case the user typed. (rules AMS-BR-005, AMS-BR-006)
2. GIVEN User ID: (blank); Password: passw0rd WHEN the Sign-On Credential Preparation processes these inputs THEN No verification; the sign-on screen shows 'Please enter User ID ...' (AMS-C01-AC-05; AMS-BR-005)
3. GIVEN User ID: user0001; Password: (blank) WHEN the Sign-On Credential Preparation processes these inputs THEN No verification; the sign-on screen shows 'Please enter Password ...' (AMS-C01-AC-06; AMS-BR-005)
4. GIVEN Entered User ID: user0001; Entered Password: password; Stored record: USER0001 / PASSWORD WHEN the sign-on program processes these inputs THEN The credentials match and sign-on succeeds (AMS-C01-AC-07; AMS-BR-006)

### Requirement 6: AMS-REQ-F-006 (business rule)

**Business need (AMS-C01-N-02, AMS-C01-N-05):** The system shall let a user in only when the User ID and Password they submit match a stored user, ignoring upper or lower case in both, and shall remember who signed on and their user type for the rest of the session. The system shall take a signed-on administrator (user type 'A') to the admin menu and every other user to the main menu.

**As built today:** When the user is found and the entered password matches the stored password, the system shall record in the session the from-transaction CC00, the from-program COSGN00C, the User ID, the user type and a program context of 0, and then go to the user's menu.

#### Acceptance criteria

1. When the user is found and the entered password matches the stored password, the system shall record in the session the from-transaction CC00, the from-program COSGN00C, the User ID, the user type and a program context of 0, and then go to the user's menu. (rules AMS-BR-007)
2. GIVEN User ID: USER0001; Password: PASSWORD; Stored password: PASSWORD; Stored user type: U WHEN the sign-on program processes these inputs THEN Session holds CC00, COSGN00C, USER0001, type 'U', context 0; the menu is shown (AMS-C01-AC-08; AMS-BR-007)

### Requirement 7: AMS-REQ-F-007 (business rule)

**Business need (AMS-C01-N-04):** The system shall refuse a failed sign-on and say why: 'Wrong Password. Try again ...' for a wrong password, 'User not found. Try again ...' for an unknown User ID, and 'Unable to verify the User ...' when the user cannot be checked.

**As built today:** If the user is found but the entered password does not match the stored password, then the system shall redisplay the sign-on screen with 'Wrong Password. Try again ...' and the cursor on the Password field.

#### Acceptance criteria

1. If the user is found but the entered password does not match the stored password, then the system shall redisplay the sign-on screen with 'Wrong Password. Try again ...' and the cursor on the Password field. (rules AMS-BR-008)
2. GIVEN User ID: USER0001; Password: WRONG; Stored password: PASSWORD WHEN the sign-on program processes these inputs THEN 'Wrong Password. Try again ...' with the cursor on Password (AMS-C01-AC-09; AMS-BR-008) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: AMS-REQ-F-008 (business rule)

**Business need (AMS-C01-N-04):** The system shall refuse a failed sign-on and say why: 'Wrong Password. Try again ...' for a wrong password, 'User not found. Try again ...' for an unknown User ID, and 'Unable to verify the User ...' when the user cannot be checked.

**As built today:** If no user security record exists for the entered User ID, then the system shall redisplay the sign-on screen with 'User not found. Try again ...' and the cursor on the User ID field.

#### Acceptance criteria

1. If no user security record exists for the entered User ID, then the system shall redisplay the sign-on screen with 'User not found. Try again ...' and the cursor on the User ID field. (rules AMS-BR-009)
2. GIVEN User ID: NOBODY01; User security file: no record for NOBODY01 WHEN the sign-on program processes these inputs THEN 'User not found. Try again ...' with the cursor on User ID (AMS-C01-AC-10; AMS-BR-009) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 9: AMS-REQ-F-009 (error handling)

**Business need (AMS-C01-N-04):** The system shall refuse a failed sign-on and say why: 'Wrong Password. Try again ...' for a wrong password, 'User not found. Try again ...' for an unknown User ID, and 'Unable to verify the User ...' when the user cannot be checked.

**As built today:** If reading the user security file fails for any reason other than the user not being found, then the system shall redisplay the sign-on screen with 'Unable to verify the User ...' and the cursor on the User ID field.

#### Acceptance criteria

1. If reading the user security file fails for any reason other than the user not being found, then the system shall redisplay the sign-on screen with 'Unable to verify the User ...' and the cursor on the User ID field. (rules AMS-BR-010)
2. GIVEN User ID: USER0001; User security file: unavailable WHEN the sign-on program processes these inputs THEN 'Unable to verify the User ...' with the cursor on User ID (AMS-C01-AC-11; AMS-BR-010) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 10: AMS-REQ-F-010 (business rule)

**Business need (AMS-C01-N-05):** The system shall take a signed-on administrator (user type 'A') to the admin menu and every other user to the main menu.

**As built today:** When a user signs on successfully and their stored user type is 'A', the system shall transfer control to the admin menu (COADM01C).

#### Acceptance criteria

1. When a user signs on successfully and their stored user type is 'A', the system shall transfer control to the admin menu (COADM01C). (rules AMS-BR-011)
2. GIVEN Sign-on: successful; User type: A WHEN the sign-on program processes these inputs THEN The admin menu COADM01C is shown (AMS-C01-AC-12; AMS-BR-011)

### Requirement 11: AMS-REQ-F-011 (business rule)

**Business need (AMS-C01-N-05):** The system shall take a signed-on administrator (user type 'A') to the admin menu and every other user to the main menu.

**As built today:** When a user signs on successfully and their stored user type is anything other than 'A', the system shall transfer control to the main menu (COMEN01C).

#### Acceptance criteria

1. When a user signs on successfully and their stored user type is anything other than 'A', the system shall transfer control to the main menu (COMEN01C). (rules AMS-BR-012)
2. GIVEN Sign-on: successful; User type: U WHEN the sign-on program processes these inputs THEN The main menu COMEN01C is shown (AMS-C01-AC-13; AMS-BR-012)

### Requirement 12: AMS-REQ-F-012 (business rule)

**Business need (AMS-C01-N-06):** The system shall let the user leave from the sign-on screen, ending the session with 'Thank you for using CardDemo application...'.

**As built today:** When the user presses PF3 on the sign-on screen, the system shall clear the screen, show the plain text 'Thank you for using CardDemo application...' and end the transaction.

#### Acceptance criteria

1. When the user presses PF3 on the sign-on screen, the system shall clear the screen, show the plain text 'Thank you for using CardDemo application...' and end the transaction. (rules AMS-BR-013)
2. GIVEN Key: PF3 WHEN the sign-on program processes these inputs THEN 'Thank you for using CardDemo application...' is shown and the session ends (AMS-C01-AC-14; AMS-BR-013) *Legacy interaction: PF3, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 13: AMS-REQ-F-013 (legacy interaction)

**Business need (AMS-C01-N-07):** The system shall reject any action on the sign-on screen other than signing on or leaving, with the message 'Invalid key pressed. Please see below...'.

**As built today:** If the user presses any key other than Enter or PF3 on the sign-on screen, then the system shall redisplay the sign-on screen with the message 'Invalid key pressed. Please see below...'.

#### Acceptance criteria

1. If the user presses any key other than Enter or PF3 on the sign-on screen, then the system shall redisplay the sign-on screen with the message 'Invalid key pressed. Please see below...'. (rules AMS-BR-014)

### Requirement 14: AMS-REQ-F-014 (design note)

**Business need (AMS-C01-N-01):** The system shall open a blank sign-on screen with no message, ready for the User ID, and keep waiting for the user's input until they sign on or leave.

**As built today:** While the sign-on screen has been shown and the user has not left with PF3 or signed on, the system shall wait for the user's next input under transaction CC00.

#### Acceptance criteria

1. While the sign-on screen has been shown and the user has not left with PF3 or signed on, the system shall wait for the user's next input under transaction CC00. (rules AMS-BR-015)
2. GIVEN Key: PF5 WHEN the sign-on program processes these inputs THEN After the message is shown, the user's next key is handled again by CC00 (AMS-C01-AC-15; AMS-BR-015) *Legacy interaction: PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
