# Requirements: Update a user's security record (USPM-C05)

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
