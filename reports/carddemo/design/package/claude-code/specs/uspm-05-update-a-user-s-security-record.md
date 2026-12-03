# Update a user's security record (USPM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

User Security Profile Management · User Security Profile Management · runs as online · risk high

## Introduction

Administrators change a user's first name, last name, password or user type and save it, so the user's credentials and role stay correct. All five fields must be filled before saving, and the record is only written when something actually changed. A failed save must leave the stored user unchanged and say why.

**User story:** As an administrator, I want to change a user's name, password or user type and save it, so that the user's credentials and role stay correct.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C05-N-01**: The system shall require User ID, First Name, Last Name, Password and User Type before saving, checking them in that order and reporting only the first missing one with its message ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), changing nothing. (restates USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049, USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052, USPM-REQ-F-053)
- **USPM-C05-N-02**: The system shall save only the fields that differ from the stored user and, when nothing differs, save nothing and say 'Please modify to update ...'. (restates USPM-REQ-F-054, USPM-REQ-F-055)
- **USPM-C05-N-03**: The system shall confirm a saved change with 'User <id> has been updated ...'. (restates USPM-REQ-F-056)
- **USPM-C05-N-04**: The system shall report 'User ID NOT found...' when the user no longer exists and 'Unable to Update User...' on any other failure to save, leaving the stored user unchanged and recording the failure for support. (restates USPM-REQ-F-057, USPM-REQ-F-058)

## Requirements

### Requirement 1: USPM-REQ-F-047 (business rule)

**Business need (USPM-C05-N-01):** The system shall require User ID, First Name, Last Name, Password and User Type before saving, checking them in that order and reporting only the first missing one with its message ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), changing nothing.

**As built today:** When the administrator saves on the Update User screen (PF5, or PF3 save-and-exit), the system shall check the fields in the order User ID, First Name, Last Name, Password, User Type and reject the save at the first one that is blank, without reading or rewriting the user record.

#### Acceptance criteria

1. When the administrator saves on the Update User screen (PF5, or PF3 save-and-exit), the system shall check the fields in the order User ID, First Name, Last Name, Password, User Type and reject the save at the first one that is blank, without reading or rewriting the user record. (rules USPM-BR-050)
2. GIVEN Key: PF5; User ID: USER0001; First Name: (blank); Last Name: (blank) WHEN the user update function processes these inputs THEN Save rejected with 'First Name can NOT be empty...' only (the first blank field); nothing is written (USPM-C05-AC-01; USPM-BR-050) *Legacy interaction: PF5, PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: USPM-REQ-F-048 (business rule)

**Business need (USPM-C05-N-01):** The system shall require User ID, First Name, Last Name, Password and User Type before saving, checking them in that order and reporting only the first missing one with its message ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), changing nothing.

**As built today:** If the User ID is blank on save, then the system shall show 'User ID can NOT be empty...' and place the cursor on User ID.

#### Acceptance criteria

1. If the User ID is blank on save, then the system shall show 'User ID can NOT be empty...' and place the cursor on User ID. (rules USPM-BR-051)
2. GIVEN Key: PF5; User ID: (blank) WHEN the user update function processes these inputs THEN Message 'User ID can NOT be empty...', cursor on User ID (USPM-C05-AC-02; USPM-BR-051) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: USPM-REQ-F-049 (business rule)

**Business need (USPM-C05-N-01):** The system shall require User ID, First Name, Last Name, Password and User Type before saving, checking them in that order and reporting only the first missing one with its message ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), changing nothing.

**As built today:** If the User ID is entered but First Name is blank on save, then the system shall show 'First Name can NOT be empty...' and place the cursor on First Name.

#### Acceptance criteria

1. If the User ID is entered but First Name is blank on save, then the system shall show 'First Name can NOT be empty...' and place the cursor on First Name. (rules USPM-BR-052)
2. GIVEN User ID: USER0001; First Name: (blank) WHEN the user update function processes these inputs THEN Message 'First Name can NOT be empty...', cursor on First Name (USPM-C05-AC-03; USPM-BR-052) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: USPM-REQ-F-050 (business rule)

**Business need (USPM-C05-N-01):** The system shall require User ID, First Name, Last Name, Password and User Type before saving, checking them in that order and reporting only the first missing one with its message ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), changing nothing.

**As built today:** If User ID and First Name are entered but Last Name is blank on save, then the system shall show 'Last Name can NOT be empty...' and place the cursor on Last Name.

#### Acceptance criteria

1. If User ID and First Name are entered but Last Name is blank on save, then the system shall show 'Last Name can NOT be empty...' and place the cursor on Last Name. (rules USPM-BR-053)
2. GIVEN User ID: USER0001; First Name: Jane; Last Name: (blank) WHEN the user update function processes these inputs THEN Message 'Last Name can NOT be empty...', cursor on Last Name (USPM-C05-AC-04; USPM-BR-053) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: USPM-REQ-F-051 (business rule)

**Business need (USPM-C05-N-01):** The system shall require User ID, First Name, Last Name, Password and User Type before saving, checking them in that order and reporting only the first missing one with its message ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), changing nothing.

**As built today:** If User ID and both names are entered but Password is blank on save, then the system shall show 'Password can NOT be empty...' and place the cursor on Password.

#### Acceptance criteria

1. If User ID and both names are entered but Password is blank on save, then the system shall show 'Password can NOT be empty...' and place the cursor on Password. (rules USPM-BR-054)
2. GIVEN User ID: USER0001; First Name: Jane; Last Name: Doe; Password: (blank) WHEN the user update function processes these inputs THEN Message 'Password can NOT be empty...', cursor on Password (USPM-C05-AC-05; USPM-BR-054) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: USPM-REQ-F-052 (business rule)

**Business need (USPM-C05-N-01):** The system shall require User ID, First Name, Last Name, Password and User Type before saving, checking them in that order and reporting only the first missing one with its message ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), changing nothing.

**As built today:** If all other fields are entered but User Type is blank on save, then the system shall show 'User Type can NOT be empty...' and place the cursor on User Type.

#### Acceptance criteria

1. If all other fields are entered but User Type is blank on save, then the system shall show 'User Type can NOT be empty...' and place the cursor on User Type. (rules USPM-BR-055)
2. GIVEN User ID: USER0001; Password: PASSWORD; User Type: (blank) WHEN the user update function processes these inputs THEN Message 'User Type can NOT be empty...', cursor on User Type (USPM-C05-AC-06; USPM-BR-055) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: USPM-REQ-F-053 (business rule)

**Business need (USPM-C05-N-01):** The system shall require User ID, First Name, Last Name, Password and User Type before saving, checking them in that order and reporting only the first missing one with its message ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), changing nothing.

**As built today:** When User ID, First Name, Last Name, Password and User Type are all entered on save, the system shall accept the entries, place the cursor on First Name and go on to look up the user and apply changes.

#### Acceptance criteria

1. When User ID, First Name, Last Name, Password and User Type are all entered on save, the system shall accept the entries, place the cursor on First Name and go on to look up the user and apply changes. (rules USPM-BR-056)
2. GIVEN User ID: USER0001; First Name: Jane; Last Name: Doe; Password: PASSWORD; User Type: U WHEN the user update function processes these inputs THEN Validation passes and the update proceeds (USPM-C05-AC-07; USPM-BR-056) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: USPM-REQ-F-054 (business rule)

**Business need (USPM-C05-N-02):** The system shall save only the fields that differ from the stored user and, when nothing differs, save nothing and say 'Please modify to update ...'.

**As built today:** When a save passes validation, the system shall read the stored user record for update and replace each of First Name, Last Name, Password and User Type that differs from the screen value, noting that the user was modified.

#### Acceptance criteria

1. When a save passes validation, the system shall read the stored user record for update and replace each of First Name, Last Name, Password and User Type that differs from the screen value, noting that the user was modified. (rules USPM-BR-057)
2. GIVEN Stored User Type: U; Screen User Type: A; Other fields: unchanged WHEN the user update function processes these inputs THEN Only User Type is replaced with 'A' and the user is marked modified (USPM-C05-AC-08; USPM-BR-057)

### Requirement 9: USPM-REQ-F-055 (business rule)

**Business need (USPM-C05-N-02):** The system shall save only the fields that differ from the stored user and, when nothing differs, save nothing and say 'Please modify to update ...'.

**As built today:** When no field differs from the stored record, the system shall not write the record and shall show 'Please modify to update ...' in red.

#### Acceptance criteria

1. When no field differs from the stored record, the system shall not write the record and shall show 'Please modify to update ...' in red. (rules USPM-BR-058)
2. GIVEN Screen values: same as stored for USER0001; Key: PF5 WHEN the user update function processes these inputs THEN Nothing written; 'Please modify to update ...' shown in red (USPM-C05-AC-09; USPM-BR-058)

### Requirement 10: USPM-REQ-F-056 (business rule)

**Business need (USPM-C05-N-03):** The system shall confirm a saved change with 'User <id> has been updated ...'.

**As built today:** When at least one field changed, the system shall rewrite the user security record (USRSEC) and on success show 'User <id> has been updated ...' in green.

#### Acceptance criteria

1. When at least one field changed, the system shall rewrite the user security record (USRSEC) and on success show 'User <id> has been updated ...' in green. (rules USPM-BR-059)
2. GIVEN User USER0001 is stored with Last Name 'THOMAS' and the Update User screen shows USER0001 with Last Name changed to 'THOMSON' and all fields filled WHEN The administrator presses PF5 and the user record is rewritten successfully THEN The stored user USER0001 has Last Name 'THOMSON' and the message 'User USER0001 has been updated ...' is shown in green (USPM-C05-AC-12; USPM-BR-059)

### Requirement 11: USPM-REQ-F-057 (error handling)

**Business need (USPM-C05-N-04):** The system shall report 'User ID NOT found...' when the user no longer exists and 'Unable to Update User...' on any other failure to save, leaving the stored user unchanged and recording the failure for support.

**As built today:** If the rewrite reports the user not found, then the system shall show 'User ID NOT found...' with the cursor on User ID.

#### Acceptance criteria

1. If the rewrite reports the user not found, then the system shall show 'User ID NOT found...' with the cursor on User ID. (rules USPM-BR-060)
2. GIVEN Rewrite result: not found WHEN the user update function processes these inputs THEN 'User ID NOT found...' shown (USPM-C05-AC-11; USPM-BR-060) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 12: USPM-REQ-F-058 (error handling)

**Business need (USPM-C05-N-04):** The system shall report 'User ID NOT found...' when the user no longer exists and 'Unable to Update User...' on any other failure to save, leaving the stored user unchanged and recording the failure for support.

**As built today:** If the rewrite fails for any reason other than user not found, then the system shall show 'Unable to Update User...' with the cursor on First Name and log the response codes.

#### Acceptance criteria

1. If the rewrite fails for any reason other than user not found, then the system shall show 'Unable to Update User...' with the cursor on First Name and log the response codes. (rules USPM-BR-060)
2. GIVEN Rewrite result: other error WHEN the user update function processes these inputs THEN 'Unable to Update User...' shown; record unchanged (USPM-C05-AC-10; USPM-BR-060) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### User details (S-USER-DETAIL)

Review one user, change their name, password or user type, or delete them, all in one place. This merges the legacy Update User and Delete User screens. The user ID is prefilled when the screen is opened from the Users table, and another user can be fetched by ID. Deleting asks for confirmation in a dialog that shows the user's details.

Prototype: `ui-reference/index.html#/S-USER-DETAIL`. Replaces the legacy screens COUSR2A, COUSR3A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| User ID | text | Prefilled and looked up automatically when opened from the Users table; can be changed to fetch another user | Required for find, save or delete: 'User ID can NOT be empty...'. Unknown ID: 'User ID NOT found...'; the profile fields stay blank and focus stays on User ID |  | USPM-REQ-F-048 |
| First name | text | Up to 20 characters | Required: 'First Name can NOT be empty...' |  | USPM-REQ-F-049 |
| Last name | text | Up to 20 characters | Required: 'Last Name can NOT be empty...' |  | USPM-REQ-F-050 |
| Password | password | Current password held masked and never revealed; type a new one to replace it (up to 8 characters) | Required: 'Password can NOT be empty...' |  | USPM-REQ-F-051 |
| User type | select | Admin (A) or Regular (U) | Required: 'User Type can NOT be empty...' |  | USPM-REQ-F-052 |
| Save | button | Checks User ID, First name, Last name, Password and User type, then writes only the fields that changed | If nothing changed: 'Please modify to update ...' |  | USPM-REQ-F-047, USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056 |
| Status | message | Success in green: 'User <id> has been updated ...'. Error summary with links to the fields. 'Unable to lookup User...' or 'Unable to Update User...' when the user store fails (response codes logged). 'User ID NOT found...' if the user vanished before the save | Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed |  | USPM-REQ-F-057, USPM-REQ-F-058 |

Also in its journeys, with nothing of this capability: Users (S-USER-LIST).

## Data models

#### CSUSR01Y

File record of COUSR02C. Source: `app/cpy/CSUSR01Y.cpy`.

Record `SEC-USER-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| SEC-USR-ID |  | X(08) | text, 8 characters |  |  |  |
| SEC-USR-FNAME |  | X(20) | text, 20 characters |  |  |  |
| SEC-USR-LNAME |  | X(20) | text, 20 characters |  |  |  |
| SEC-USR-PWD |  | X(08) | text, 8 characters |  |  |  |
| SEC-USR-TYPE |  | X(01) | text, 1 character |  |  |  |
| SEC-USR-FILLER |  | X(23) | text, 23 characters |  |  |  |

- COCOM01Y (working storage of COUSR02C): see data-contracts.md.
- COTTL01Y (working storage of COUSR02C): see data-contracts.md.
- CSDAT01Y (working storage of COUSR02C): see data-contracts.md.
- CSMSG01Y (working storage of COUSR02C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-050 | Reject save when user ID empty | business rule | WHEN the administrator saves on the Update User screen (PF5, or PF3 save-and-exit), THE user update function SHALL check the fields in the order User ID, First Name, Last Name, Password, User Type and reject the save at the first one that is blank, without reading or rewriting the user record. | high | app/cbl/COUSR02C.cbl:177-213, app/cbl/COUSR02C.cbl:108-123 |
| USPM-BR-051 | Reject save when user ID empty | business rule | WHEN the User ID is blank on save, THE user update function SHALL show 'User ID can NOT be empty...' and place the cursor on User ID. | high | app/cbl/COUSR02C.cbl:177-213, app/cbl/COUSR02C.cbl:108-123 |
| USPM-BR-052 | Reject save when first name empty | business rule | WHEN the User ID is entered but First Name is blank on save, THE user update function SHALL show 'First Name can NOT be empty...' and place the cursor on First Name. | high | app/cbl/COUSR02C.cbl:177-213, app/cbl/COUSR02C.cbl:108-123 |
| USPM-BR-053 | Reject save when last name empty | business rule | WHEN User ID and First Name are entered but Last Name is blank on save, THE user update function SHALL show 'Last Name can NOT be empty...' and place the cursor on Last Name. | high | app/cbl/COUSR02C.cbl:177-213, app/cbl/COUSR02C.cbl:108-123 |
| USPM-BR-054 | Reject save when password empty | business rule | WHEN User ID and both names are entered but Password is blank on save, THE user update function SHALL show 'Password can NOT be empty...' and place the cursor on Password. | high | app/cbl/COUSR02C.cbl:177-213, app/cbl/COUSR02C.cbl:108-123 |
| USPM-BR-055 | Reject save when user type empty | business rule | WHEN all other fields are entered but User Type is blank on save, THE user update function SHALL show 'User Type can NOT be empty...' and place the cursor on User Type. | high | app/cbl/COUSR02C.cbl:177-213, app/cbl/COUSR02C.cbl:108-123 |
| USPM-BR-056 | Accept fully populated profile for update | business rule | WHEN User ID, First Name, Last Name, Password and User Type are all entered on save, THE user update function SHALL accept the entries, place the cursor on First Name and go on to look up the user and apply changes. | high | app/cbl/COUSR02C.cbl:177-213, app/cbl/COUSR02C.cbl:108-123 |
| USPM-BR-057 | Detect changed user attributes | business rule | WHEN a save passes validation, THE user update function SHALL read the stored user record for update and replace each of First Name, Last Name, Password and User Type that differs from the screen value, noting that the user was modified. | high | app/cbl/COUSR02C.cbl:215-245, app/cbl/COUSR02C.cbl:320-353, app/cbl/COUSR02C.cbl:358-390 |
| USPM-BR-058 | Save only when user was modified | business rule | WHEN no field differs from the stored record, THE user update function SHALL not write the record and SHALL show 'Please modify to update ...' in red. | high | app/cbl/COUSR02C.cbl:215-245, app/cbl/COUSR02C.cbl:320-353, app/cbl/COUSR02C.cbl:358-390 |
| USPM-BR-059 | Save updated user security record | business rule | WHEN at least one field changed, THE user update function SHALL rewrite the user security record (USRSEC) and on success show 'User <id> has been updated ...' in green. | high | app/cbl/COUSR02C.cbl:215-245, app/cbl/COUSR02C.cbl:320-353, app/cbl/COUSR02C.cbl:358-390 |
| USPM-BR-060 | Save updated user security record | error handling | WHEN the rewrite reports the user not found, THE user update function SHALL show 'User ID NOT found...' with the cursor on User ID; on any other rewrite failure it SHALL show 'Unable to Update User...' with the cursor on First Name and log the response codes. | high | app/cbl/COUSR02C.cbl:215-245, app/cbl/COUSR02C.cbl:320-353, app/cbl/COUSR02C.cbl:358-390 |

### Worked examples

- USPM-BR-050: Key = PF5; User ID = USER0001; First Name = (blank); Last Name = (blank) → Save rejected with 'First Name can NOT be empty...' only (the first blank field); nothing is written
- USPM-BR-051: Key = PF5; User ID = (blank) → Message 'User ID can NOT be empty...', cursor on User ID
- USPM-BR-052: User ID = USER0001; First Name = (blank) → Message 'First Name can NOT be empty...', cursor on First Name
- USPM-BR-053: User ID = USER0001; First Name = Jane; Last Name = (blank) → Message 'Last Name can NOT be empty...', cursor on Last Name
- USPM-BR-054: User ID = USER0001; First Name = Jane; Last Name = Doe; Password = (blank) → Message 'Password can NOT be empty...', cursor on Password
- USPM-BR-055: User ID = USER0001; Password = PASSWORD; User Type = (blank) → Message 'User Type can NOT be empty...', cursor on User Type
- USPM-BR-056: User ID = USER0001; First Name = Jane; Last Name = Doe; Password = PASSWORD; User Type = U → Validation passes and the update proceeds
- USPM-BR-057: Stored User Type = U; Screen User Type = A; Other fields = unchanged → Only User Type is replaced with 'A' and the user is marked modified
- USPM-BR-058: Screen values = same as stored for USER0001; Key = PF5 → Nothing written; 'Please modify to update ...' shown in red
- USPM-BR-060: Rewrite result = other error → 'Unable to Update User...' shown; record unchanged
- USPM-BR-060: Rewrite result = not found → 'User ID NOT found...' shown

## Decision tables

#### Update User save

| User ID | First Name | Last Name | Password | User Type | Any field changed | Rewrite result | Result | Rule |
|---|---|---|---|---|---|---|---|---|
| blank | any | any | any | any | - | - | 'User ID can NOT be empty...'; not saved | USPM-BR-051 |
| entered | blank | any | any | any | - | - | 'First Name can NOT be empty...'; not saved | USPM-BR-052 |
| entered | entered | blank | any | any | - | - | 'Last Name can NOT be empty...'; not saved | USPM-BR-053 |
| entered | entered | entered | blank | any | - | - | 'Password can NOT be empty...'; not saved | USPM-BR-054 |
| entered | entered | entered | entered | blank | - | - | 'User Type can NOT be empty...'; not saved | USPM-BR-055 |
| entered | entered | entered | entered | entered | no | - | Not written; 'Please modify to update ...' in red | USPM-BR-058 |
| entered | entered | entered | entered | entered | yes | success | USRSEC rewritten; 'User <id> has been updated ...' in green | USPM-BR-059 |
| entered | entered | entered | entered | entered | yes | not found | 'User ID NOT found...' | USPM-BR-060 |
| entered | entered | entered | entered | entered | yes | other failure | 'Unable to Update User...'; response codes logged | USPM-BR-060 |
| entered | entered | entered | entered | entered | - | read for update fails | **Gap:** No rule says what is shown when reading the stored user record for update (before comparing fields) fails. | |
| entered | entered | entered | entered | entered | any | any (PF3 save-and-exit) | **Gap:** R47 names PF3 as save-and-exit, but no rule says where PF3 takes the administrator after the save, or whether it exits when the save is rejected. | |


## Design notes

None.

## Open questions

- SME-209: What should the Update User screen do when it is opened directly, without coming from another screen? (Business analyst) On USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057, USPM-BR-059, USPM-BR-060.
- SME-210: What should pressing PF12 do on the Update User screen? (Business analyst) On USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057, USPM-BR-059, USPM-BR-060.
- SME-211: On the Update User screen, when the operator chooses 'save and return' (PF3), should the screen still return to the previous screen if the save fails (a required field is missing, the user is not found, nothing changed, or the write fails), or should it stay so the operator can fix the problem? Separately, should the Update User function itself make sure only administrators can use it? (Security administrator) On USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057, USPM-BR-059, USPM-BR-060.
- SME-212: After a user's record is looked up on the Update User screen, should it be locked until the changes are saved, or should the system instead detect conflicting changes at save time? (Architecture team) On USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057, USPM-BR-059, USPM-BR-060.
- SME-213: The Update User screen shows the user's stored password. Should the new system keep displaying passwords this way? (Security team) On USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057, USPM-BR-059, USPM-BR-060.
- SME-214: The Update User screen is driven by Enter, PF3, PF4 and PF5. What controls should replace these keys in the new user interface? (UX team) On USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057, USPM-BR-059, USPM-BR-060.
- SME-215: How critical is the rule that a user's record is rewritten only when at least one field has actually changed? Is it central to the system's purpose, or costly if wrong? (Business owner) On USPM-BR-059.
- DEF-061: Is this intended? On PF3 the program runs the save and then always transfers to the previous screen (the admin menu by default), even when validation failed, so the error message is sent and immediately replaced; the user leaves without saving and without seeing why. (Subject-matter expert) On USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056.
- DEF-082: Is this intended? If the lookup before the save fails (user not found or read error), the program sets the error flag but still compares fields and attempts the rewrite without a successful read for update, so the 'User ID NOT found...' or 'Unable to lookup User...' message is likely overwritten by a rewrite failure message. (Subject-matter expert) On USPM-BR-057, USPM-BR-059, USPM-BR-060.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (12 in all).
