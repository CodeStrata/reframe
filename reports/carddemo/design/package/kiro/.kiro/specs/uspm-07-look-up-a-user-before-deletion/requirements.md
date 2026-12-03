# Requirements: Look up a user before deletion (USPM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

User Security Profile Management · User Security Profile Management · runs as online · risk high

## Introduction

Before deleting, an administrator looks up a user by user ID on the Delete User screen to check the name and user type; a user picked on the user list is looked up automatically. It must show exactly the user asked for and say clearly when the user ID is blank or unknown.

**User story:** As an administrator, I want to look up a user by User ID on the Delete User screen, so that I can check the user's details before deleting them.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C07-N-01**: The system shall look up the user picked on the user list automatically when the Delete User screen opens. (restates USPM-REQ-F-062)
- **USPM-C07-N-02**: The system shall look up the user ID the administrator enters, never showing details left over from an earlier user. (restates USPM-REQ-F-063)
- **USPM-C07-N-03**: The system shall require a user ID for a lookup or delete, with 'User ID can NOT be empty...', and report 'User ID NOT found...' for an unknown user ID. (restates USPM-REQ-F-064, USPM-REQ-F-065)
- **USPM-C07-N-04**: The system shall show the found user's first name, last name and user type with 'Press PF5 key to delete this user ...'. (restates USPM-REQ-F-066)

## Requirements

### Requirement 1: USPM-REQ-F-062 (business rule)

**Business need (USPM-C07-N-01):** The system shall look up the user picked on the user list automatically when the Delete User screen opens.

**As built today:** While caller data is present and the program is not being re-entered, when the user deletion function is opened from a previous screen, the system shall reset the screen, prefill and look up the user ID when a selected user is neither blank nor low-values, and display the user deletion screen.

#### Acceptance criteria

1. While caller data is present and the program is not being re-entered, when the user deletion function is opened from a previous screen, the system shall reset the screen, prefill and look up the user ID when a selected user is neither blank nor low-values, and display the user deletion screen. (rules USPM-BR-064, USPM-BR-065)
2. GIVEN A signed-on administrator selected user USER0001 with 'D' on the user list, and USER0001 exists WHEN The Delete User screen opens for the first time THEN The screen is reset, the User ID is prefilled with USER0001 and looked up in the user security file, and the Delete User screen is displayed with that user's details (USPM-C07-AC-07; USPM-BR-064, USPM-BR-065)
3. GIVEN A signed-on administrator opens the Delete User screen with no selected user (blank) WHEN The Delete User screen opens for the first time THEN The screen is reset and displayed with no user ID filled in and no lookup is made (USPM-C07-AC-08; USPM-BR-064)

### Requirement 2: USPM-REQ-F-063 (business rule)

**Business need (USPM-C07-N-02):** The system shall look up the user ID the administrator enters, never showing details left over from an earlier user.

**As built today:** When the administrator presses Enter on the Delete User screen with a User ID filled in, the system shall clear the first name, last name and user type, then look up that User ID in the user security file (USRSEC).

#### Acceptance criteria

1. When the administrator presses Enter on the Delete User screen with a User ID filled in, the system shall clear the first name, last name and user type, then look up that User ID in the user security file (USRSEC). (rules USPM-BR-065, USPM-BR-066)
2. GIVEN User ID: USER0001; Key: Enter WHEN the Delete User screen processes these inputs THEN The user security file is searched for USER0001 (USPM-C07-AC-01; USPM-BR-065) *Legacy interaction: Enter, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key: Enter; User ID: USER0001 WHEN the Delete User screen processes these inputs THEN The user is looked up and their details are shown (USPM-C07-AC-02; USPM-BR-066) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: USPM-REQ-F-064 (business rule)

**Business need (USPM-C07-N-03):** The system shall require a user ID for a lookup or delete, with 'User ID can NOT be empty...', and report 'User ID NOT found...' for an unknown user ID.

**As built today:** If a lookup or delete is requested and the User ID is blank or low-values, then the system shall flag an error, show 'User ID can NOT be empty...' with the cursor on the User ID field, and stop further processing.

#### Acceptance criteria

1. If a lookup or delete is requested and the User ID is blank or low-values, then the system shall flag an error, show 'User ID can NOT be empty...' with the cursor on the User ID field, and stop further processing. (rules USPM-BR-067)
2. GIVEN User ID: blank; key pressed: Enter WHEN the User Deletion Validation processes these inputs THEN 'User ID can NOT be empty...' is shown with the cursor on User ID; no lookup is done. (USPM-C07-AC-03; USPM-BR-067) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN User ID: blank; key pressed: PF5 WHEN the User Deletion Validation processes these inputs THEN 'User ID can NOT be empty...' is shown and nothing is deleted. (USPM-C07-AC-04; USPM-BR-067) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: USPM-REQ-F-065 (business rule)

**Business need (USPM-C07-N-03):** The system shall require a user ID for a lookup or delete, with 'User ID can NOT be empty...', and report 'User ID NOT found...' for an unknown user ID.

**As built today:** If the User ID being looked up is not in the user security file, then the system shall flag an error and show 'User ID NOT found...' with the cursor on the User ID, leaving the name and type blank.

#### Acceptance criteria

1. If the User ID being looked up is not in the user security file, then the system shall flag an error and show 'User ID NOT found...' with the cursor on the User ID, leaving the name and type blank. (rules USPM-BR-068)
2. GIVEN Key: Enter; User ID: NOUSER01 (not on file) WHEN the Delete User screen processes these inputs THEN The screen shows 'User ID NOT found...' with no name or type (USPM-C07-AC-05; USPM-BR-068) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: USPM-REQ-F-066 (formatting)

**Business need (USPM-C07-N-04):** The system shall show the found user's first name, last name and user type with 'Press PF5 key to delete this user ...'.

**As built today:** When the looked-up user is found, the system shall show the user's first name, last name and user type and the message 'Press PF5 key to delete this user ...' in neutral colour, with the cursor on the User ID.

#### Acceptance criteria

1. When the looked-up user is found, the system shall show the user's first name, last name and user type and the message 'Press PF5 key to delete this user ...' in neutral colour, with the cursor on the User ID. (rules USPM-BR-069)
2. GIVEN User ID: USER0001; Stored first name / last name / type: JOHN / DOE / U WHEN the Delete User screen processes these inputs THEN The screen shows JOHN, DOE, U and 'Press PF5 key to delete this user ...' in neutral colour (USPM-C07-AC-06; USPM-BR-069) *Legacy interaction: PF5, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
