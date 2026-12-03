# Feature specification: Update a user's security record

**Feature:** USPM-C05 · User Security Profile Management · User Security Profile Management

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (USPM-C05)

As an administrator, I want to change a user's name, password or user type and save it, so that the user's credentials and role stay correct.

Administrators change a user's first name, last name, password or user type and save it, so the user's credentials and role stay correct. All five fields must be filled before saving, and the record is only written when something actually changed. A failed save must leave the stored user unchanged and say why.

**Acceptance scenarios:**

1. **Given** Key: PF5; User ID: USER0001; First Name: (blank); Last Name: (blank), **when** the user update function processes these inputs, **then** Save rejected with 'First Name can NOT be empty...' only (the first blank field); nothing is written (USPM-C05-AC-01)
2. **Given** Key: PF5; User ID: (blank), **when** the user update function processes these inputs, **then** Message 'User ID can NOT be empty...', cursor on User ID (USPM-C05-AC-02)
3. **Given** User ID: USER0001; First Name: (blank), **when** the user update function processes these inputs, **then** Message 'First Name can NOT be empty...', cursor on First Name (USPM-C05-AC-03)
4. **Given** User ID: USER0001; First Name: Jane; Last Name: (blank), **when** the user update function processes these inputs, **then** Message 'Last Name can NOT be empty...', cursor on Last Name (USPM-C05-AC-04)
5. **Given** User ID: USER0001; First Name: Jane; Last Name: Doe; Password: (blank), **when** the user update function processes these inputs, **then** Message 'Password can NOT be empty...', cursor on Password (USPM-C05-AC-05)
6. **Given** User ID: USER0001; Password: PASSWORD; User Type: (blank), **when** the user update function processes these inputs, **then** Message 'User Type can NOT be empty...', cursor on User Type (USPM-C05-AC-06)
7. **Given** User ID: USER0001; First Name: Jane; Last Name: Doe; Password: PASSWORD; User Type: U, **when** the user update function processes these inputs, **then** Validation passes and the update proceeds (USPM-C05-AC-07)
8. **Given** Stored User Type: U; Screen User Type: A; Other fields: unchanged, **when** the user update function processes these inputs, **then** Only User Type is replaced with 'A' and the user is marked modified (USPM-C05-AC-08)
9. **Given** Screen values: same as stored for USER0001; Key: PF5, **when** the user update function processes these inputs, **then** Nothing written; 'Please modify to update ...' shown in red (USPM-C05-AC-09)
10. **Given** Rewrite result: other error, **when** the user update function processes these inputs, **then** 'Unable to Update User...' shown; record unchanged (USPM-C05-AC-10)
11. **Given** Rewrite result: not found, **when** the user update function processes these inputs, **then** 'User ID NOT found...' shown (USPM-C05-AC-11)
12. **Given** User USER0001 is stored with Last Name 'THOMAS' and the Update User screen shows USER0001 with Last Name changed to 'THOMSON' and all fields filled, **when** The administrator presses PF5 and the user record is rewritten successfully, **then** The stored user USER0001 has Last Name 'THOMSON' and the message 'User USER0001 has been updated ...' is shown in green (USPM-C05-AC-12)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C05-N-01**: The system shall require User ID, First Name, Last Name, Password and User Type before saving, checking them in that order and reporting only the first missing one with its message ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), changing nothing. (restates USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049, USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052, USPM-REQ-F-053)
- **USPM-C05-N-02**: The system shall save only the fields that differ from the stored user and, when nothing differs, save nothing and say 'Please modify to update ...'. (restates USPM-REQ-F-054, USPM-REQ-F-055)
- **USPM-C05-N-03**: The system shall confirm a saved change with 'User <id> has been updated ...'. (restates USPM-REQ-F-056)
- **USPM-C05-N-04**: The system shall report 'User ID NOT found...' when the user no longer exists and 'Unable to Update User...' on any other failure to save, leaving the stored user unchanged and recording the failure for support. (restates USPM-REQ-F-057, USPM-REQ-F-058)

## Requirements

### Functional requirements

- **USPM-REQ-F-047** (business rule): The system shall require User ID, First Name, Last Name, Password and User Type before saving, checking them in that order and reporting only the first missing one with its message ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), changing nothing. *As built today:* When the administrator saves on the Update User screen (PF5, or PF3 save-and-exit), the system shall check the fields in the order User ID, First Name, Last Name, Password, User Type and reject the save at the first one that is blank, without reading or rewriting the user record. Rules: USPM-BR-050.
- **USPM-REQ-F-048** (business rule): The system shall require User ID, First Name, Last Name, Password and User Type before saving, checking them in that order and reporting only the first missing one with its message ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), changing nothing. *As built today:* If the User ID is blank on save, then the system shall show 'User ID can NOT be empty...' and place the cursor on User ID. Rules: USPM-BR-051.
- **USPM-REQ-F-049** (business rule): The system shall require User ID, First Name, Last Name, Password and User Type before saving, checking them in that order and reporting only the first missing one with its message ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), changing nothing. *As built today:* If the User ID is entered but First Name is blank on save, then the system shall show 'First Name can NOT be empty...' and place the cursor on First Name. Rules: USPM-BR-052.
- **USPM-REQ-F-050** (business rule): The system shall require User ID, First Name, Last Name, Password and User Type before saving, checking them in that order and reporting only the first missing one with its message ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), changing nothing. *As built today:* If User ID and First Name are entered but Last Name is blank on save, then the system shall show 'Last Name can NOT be empty...' and place the cursor on Last Name. Rules: USPM-BR-053.
- **USPM-REQ-F-051** (business rule): The system shall require User ID, First Name, Last Name, Password and User Type before saving, checking them in that order and reporting only the first missing one with its message ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), changing nothing. *As built today:* If User ID and both names are entered but Password is blank on save, then the system shall show 'Password can NOT be empty...' and place the cursor on Password. Rules: USPM-BR-054.
- **USPM-REQ-F-052** (business rule): The system shall require User ID, First Name, Last Name, Password and User Type before saving, checking them in that order and reporting only the first missing one with its message ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), changing nothing. *As built today:* If all other fields are entered but User Type is blank on save, then the system shall show 'User Type can NOT be empty...' and place the cursor on User Type. Rules: USPM-BR-055.
- **USPM-REQ-F-053** (business rule): The system shall require User ID, First Name, Last Name, Password and User Type before saving, checking them in that order and reporting only the first missing one with its message ('User ID can NOT be empty...', 'First Name can NOT be empty...', 'Last Name can NOT be empty...', 'Password can NOT be empty...', 'User Type can NOT be empty...'), changing nothing. *As built today:* When User ID, First Name, Last Name, Password and User Type are all entered on save, the system shall accept the entries, place the cursor on First Name and go on to look up the user and apply changes. Rules: USPM-BR-056.
- **USPM-REQ-F-054** (business rule): The system shall save only the fields that differ from the stored user and, when nothing differs, save nothing and say 'Please modify to update ...'. *As built today:* When a save passes validation, the system shall read the stored user record for update and replace each of First Name, Last Name, Password and User Type that differs from the screen value, noting that the user was modified. Rules: USPM-BR-057.
- **USPM-REQ-F-055** (business rule): The system shall save only the fields that differ from the stored user and, when nothing differs, save nothing and say 'Please modify to update ...'. *As built today:* When no field differs from the stored record, the system shall not write the record and shall show 'Please modify to update ...' in red. Rules: USPM-BR-058.
- **USPM-REQ-F-056** (business rule): The system shall confirm a saved change with 'User <id> has been updated ...'. *As built today:* When at least one field changed, the system shall rewrite the user security record (USRSEC) and on success show 'User <id> has been updated ...' in green. Rules: USPM-BR-059.
- **USPM-REQ-F-057** (error handling): The system shall report 'User ID NOT found...' when the user no longer exists and 'Unable to Update User...' on any other failure to save, leaving the stored user unchanged and recording the failure for support. *As built today:* If the rewrite reports the user not found, then the system shall show 'User ID NOT found...' with the cursor on User ID. Rules: USPM-BR-060.
- **USPM-REQ-F-058** (error handling): The system shall report 'User ID NOT found...' when the user no longer exists and 'Unable to Update User...' on any other failure to save, leaving the stored user unchanged and recording the failure for support. *As built today:* If the rewrite fails for any reason other than user not found, then the system shall show 'Unable to Update User...' with the cursor on First Name and log the response codes. Rules: USPM-BR-060.

### Business rules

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

### Key entities

- CSUSR01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-209: What should the Update User screen do when it is opened directly, without coming from another screen? (Business analyst) On USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057, USPM-BR-059, USPM-BR-060.
- SME-210: What should pressing PF12 do on the Update User screen? (Business analyst) On USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057, USPM-BR-059, USPM-BR-060.
- SME-211: On the Update User screen, when the operator chooses 'save and return' (PF3), should the screen still return to the previous screen if the save fails (a required field is missing, the user is not found, nothing changed, or the write fails), or should it stay so the operator can fix the problem? Separately, should the Update User function itself make sure only administrators can use it? (Security administrator) On USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057, USPM-BR-059, USPM-BR-060.
- SME-212: After a user's record is looked up on the Update User screen, should it be locked until the changes are saved, or should the system instead detect conflicting changes at save time? (Architecture team) On USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057, USPM-BR-059, USPM-BR-060.
- SME-213: The Update User screen shows the user's stored password. Should the new system keep displaying passwords this way? (Security team) On USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057, USPM-BR-059, USPM-BR-060.
- SME-214: The Update User screen is driven by Enter, PF3, PF4 and PF5. What controls should replace these keys in the new user interface? (UX team) On USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057, USPM-BR-059, USPM-BR-060.
- SME-215: How critical is the rule that a user's record is rewritten only when at least one field has actually changed? Is it central to the system's purpose, or costly if wrong? (Business owner) On USPM-BR-059.
- DEF-061: Is this intended? On PF3 the program runs the save and then always transfers to the previous screen (the admin menu by default), even when validation failed, so the error message is sent and immediately replaced; the user leaves without saving and without seeing why. (Subject-matter expert) On USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056.
- DEF-082: Is this intended? If the lookup before the save fails (user not found or read error), the program sets the error flag but still compares fields and attempts the rewrite without a successful read for update, so the 'User ID NOT found...' or 'Unable to lookup User...' message is likely overwritten by a rewrite failure message. (Subject-matter expert) On USPM-BR-057, USPM-BR-059, USPM-BR-060.

### Decision table gaps

- Update User save: No rule says what is shown when reading the stored user record for update (before comparing fields) fails.
- Update User save: R47 names PF3 as save-and-exit, but no rule says where PF3 takes the administrator after the save, or whether it exits when the save is rejected.
