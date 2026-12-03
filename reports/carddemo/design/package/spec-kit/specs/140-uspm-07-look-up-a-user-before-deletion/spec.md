# Feature specification: Look up a user before deletion

**Feature:** USPM-C07 · User Security Profile Management · User Security Profile Management

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (USPM-C07)

As an administrator, I want to look up a user by User ID on the Delete User screen, so that I can check the user's details before deleting them.

Before deleting, an administrator looks up a user by user ID on the Delete User screen to check the name and user type; a user picked on the user list is looked up automatically. It must show exactly the user asked for and say clearly when the user ID is blank or unknown.

**Acceptance scenarios:**

1. **Given** User ID: USER0001; Key: Enter, **when** the Delete User screen processes these inputs, **then** The user security file is searched for USER0001 (USPM-C07-AC-01)
2. **Given** Key: Enter; User ID: USER0001, **when** the Delete User screen processes these inputs, **then** The user is looked up and their details are shown (USPM-C07-AC-02)
3. **Given** User ID: blank; key pressed: Enter, **when** the User Deletion Validation processes these inputs, **then** 'User ID can NOT be empty...' is shown with the cursor on User ID; no lookup is done. (USPM-C07-AC-03)
4. **Given** User ID: blank; key pressed: PF5, **when** the User Deletion Validation processes these inputs, **then** 'User ID can NOT be empty...' is shown and nothing is deleted. (USPM-C07-AC-04)
5. **Given** Key: Enter; User ID: NOUSER01 (not on file), **when** the Delete User screen processes these inputs, **then** The screen shows 'User ID NOT found...' with no name or type (USPM-C07-AC-05)
6. **Given** User ID: USER0001; Stored first name / last name / type: JOHN / DOE / U, **when** the Delete User screen processes these inputs, **then** The screen shows JOHN, DOE, U and 'Press PF5 key to delete this user ...' in neutral colour (USPM-C07-AC-06)
7. **Given** A signed-on administrator selected user USER0001 with 'D' on the user list, and USER0001 exists, **when** The Delete User screen opens for the first time, **then** The screen is reset, the User ID is prefilled with USER0001 and looked up in the user security file, and the Delete User screen is displayed with that user's details (USPM-C07-AC-07)
8. **Given** A signed-on administrator opens the Delete User screen with no selected user (blank), **when** The Delete User screen opens for the first time, **then** The screen is reset and displayed with no user ID filled in and no lookup is made (USPM-C07-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C07-N-01**: The system shall look up the user picked on the user list automatically when the Delete User screen opens. (restates USPM-REQ-F-062)
- **USPM-C07-N-02**: The system shall look up the user ID the administrator enters, never showing details left over from an earlier user. (restates USPM-REQ-F-063)
- **USPM-C07-N-03**: The system shall require a user ID for a lookup or delete, with 'User ID can NOT be empty...', and report 'User ID NOT found...' for an unknown user ID. (restates USPM-REQ-F-064, USPM-REQ-F-065)
- **USPM-C07-N-04**: The system shall show the found user's first name, last name and user type with 'Press PF5 key to delete this user ...'. (restates USPM-REQ-F-066)

## Requirements

### Functional requirements

- **USPM-REQ-F-062** (business rule): The system shall look up the user picked on the user list automatically when the Delete User screen opens. *As built today:* While caller data is present and the program is not being re-entered, when the user deletion function is opened from a previous screen, the system shall reset the screen, prefill and look up the user ID when a selected user is neither blank nor low-values, and display the user deletion screen. Rules: USPM-BR-064, USPM-BR-065.
- **USPM-REQ-F-063** (business rule): The system shall look up the user ID the administrator enters, never showing details left over from an earlier user. *As built today:* When the administrator presses Enter on the Delete User screen with a User ID filled in, the system shall clear the first name, last name and user type, then look up that User ID in the user security file (USRSEC). Rules: USPM-BR-065, USPM-BR-066.
- **USPM-REQ-F-064** (business rule): The system shall require a user ID for a lookup or delete, with 'User ID can NOT be empty...', and report 'User ID NOT found...' for an unknown user ID. *As built today:* If a lookup or delete is requested and the User ID is blank or low-values, then the system shall flag an error, show 'User ID can NOT be empty...' with the cursor on the User ID field, and stop further processing. Rules: USPM-BR-067.
- **USPM-REQ-F-065** (business rule): The system shall require a user ID for a lookup or delete, with 'User ID can NOT be empty...', and report 'User ID NOT found...' for an unknown user ID. *As built today:* If the User ID being looked up is not in the user security file, then the system shall flag an error and show 'User ID NOT found...' with the cursor on the User ID, leaving the name and type blank. Rules: USPM-BR-068.
- **USPM-REQ-F-066** (formatting): The system shall show the found user's first name, last name and user type with 'Press PF5 key to delete this user ...'. *As built today:* When the looked-up user is found, the system shall show the user's first name, last name and user type and the message 'Press PF5 key to delete this user ...' in neutral colour, with the cursor on the User ID. Rules: USPM-BR-069.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-064 | Prepare deletion screen on first entry | legacy interaction | WHILE caller data is present and the program is not being re-entered (`CDEMO-PGM-REENTER` not true), WHEN the user deletion function is opened from a previous screen, THE User Deletion SHALL reset the screen, prefill and look up the user ID when a selected user (`CDEMO-CU03-USR-SELECTED`) is neither blank nor low-values, and display the user deletion screen | medium | app/cbl/COUSR03C.cbl:82,84,87-88,90,93-95,97-105, app/cbl/COUSR03C.cbl:95-105 |
| USPM-BR-065 | Look up and display user details | business rule | WHEN the administrator presses Enter with a User ID filled in, THE Delete User screen SHALL clear the first name, last name and user type, then look up that User ID in the user security file (USRSEC). The same lookup runs automatically when the screen opens with a user already picked from the user list. | high | app/cbl/COUSR03C.cbl:142-169, app/cbl/COUSR03C.cbl:267-286, app/cbl/COUSR03C.cbl:95-105 |
| USPM-BR-066 | Route operator request by key pressed | business rule | WHEN the administrator presses Enter on the Delete User screen, THE Delete User screen SHALL look up the entered User ID. | high | app/cbl/COUSR03C.cbl:106-131, app/cbl/COUSR03C.cbl:197-208, app/cbl/COUSR03C.cbl:341-356, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-067 | Require user ID before lookup or delete | business rule | WHEN a lookup or delete is requested and the user ID (`USRIDINI`) is blank or low-values, THE User Deletion Validation SHALL flag an error (`'Y'`), show 'User ID can NOT be empty...' with the cursor on the user ID field, and stop further processing | medium | app/cbl/COUSR03C.cbl:142,144-152,154,174,176-184,186, app/cbl/COUSR03C.cbl:142-154 |
| USPM-BR-068 | Report user not found on lookup | business rule | WHEN the User ID being looked up is not in the user security file, THE Delete User screen SHALL flag an error and show 'User ID NOT found...' with the cursor on the User ID, leaving the name and type blank. | medium | app/cbl/COUSR03C.cbl:287-292, app/cbl/COUSR03C.cbl:156-169 |
| USPM-BR-069 | Look up and display user details | formatting | WHEN the user is found, THE Delete User screen SHALL show the user's first name, last name and user type and the message 'Press PF5 key to delete this user ...' in neutral colour, with the cursor on the User ID. | high | app/cbl/COUSR03C.cbl:142-169, app/cbl/COUSR03C.cbl:267-286, app/cbl/COUSR03C.cbl:95-105 |

### Key entities

- CSUSR01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-216: On the Delete User screen, should the system refuse the delete when the user's record could not be retrieved first, and what message should the operator see when retrieval or deletion fails for a reason other than 'not found'? (Security team) On USPM-BR-067, USPM-BR-064, USPM-BR-068, USPM-BR-069, USPM-BR-066.
- SME-217: What should the Delete User screen do when it is opened directly, without coming from another screen? (Security team) On USPM-BR-067, USPM-BR-064, USPM-BR-068, USPM-BR-069, USPM-BR-066.
- SME-218: After a user is looked up on the Delete User screen, should the record be held until the delete is confirmed, or should the delete check the record again on its own? (Security team) On USPM-BR-067, USPM-BR-064, USPM-BR-068, USPM-BR-069, USPM-BR-066.
- SME-219: Where should PF3 and PF12 take the operator from the Delete User screen? (Security team) On USPM-BR-067, USPM-BR-064, USPM-BR-068, USPM-BR-069, USPM-BR-066.
- DEF-083: Is this intended? A successful lookup sends the screen twice: once from the read paragraph, before the name and type are filled in, and again with them. The last screen is the right one, so the first send is wasted work. (Subject-matter expert) On USPM-BR-069.

### Decision table gaps

None.
