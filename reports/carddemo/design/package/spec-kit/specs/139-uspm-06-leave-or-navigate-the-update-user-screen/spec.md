# Feature specification: Leave or navigate the Update User screen

**Feature:** USPM-C06 · User Security Profile Management · User Security Profile Management

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (USPM-C06)

As an administrator, I want the Update User screen to respond to the keys I press, so that I can save and return, cancel back to the Admin menu, or be told when a key is not supported.

The Update User screen lets the administrator save and go back where they came from, cancel back to the Admin menu without saving, or be told when a key does nothing. Leaving without saving must never change the user.

**Acceptance scenarios:**


## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C06-N-01**: The system shall let the administrator save and return to the screen they came from (PF3), or to the Admin menu when there is none. (restates USPM-REQ-F-059)
- **USPM-C06-N-02**: The system shall let the administrator leave the Update User screen for the Admin menu without saving (PF12). (restates USPM-REQ-F-060)
- **USPM-C06-N-03**: The system shall answer any unsupported key on the Update User screen with 'Invalid key pressed. Please see below...'. (restates USPM-REQ-F-061)

## Requirements

### Functional requirements

- **USPM-REQ-F-059** (legacy interaction): The system shall let the administrator save and return to the screen they came from (PF3), or to the Admin menu when there is none. *As built today:* When the administrator presses PF3, the system shall attempt to save the changes on the Update User screen and then return to the program that called it, or to the Admin menu (COADM01C) when no caller is recorded. Rules: USPM-BR-061.
- **USPM-REQ-F-060** (legacy interaction): The system shall let the administrator leave the Update User screen for the Admin menu without saving (PF12). *As built today:* When the administrator presses PF12, the system shall return from the Update User screen to the Admin menu (COADM01C) without saving. Rules: USPM-BR-062.
- **USPM-REQ-F-061** (legacy interaction): The system shall answer any unsupported key on the Update User screen with 'Invalid key pressed. Please see below...'. *As built today:* If any other key is pressed on the Update User screen, then the system shall show 'Invalid key pressed. Please see below...'. Rules: USPM-BR-063.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-061 | Route operator request by pressed key | legacy interaction | WHEN the administrator presses PF3, THE Update User screen SHALL attempt to save the changes and then return to the program that called it, or to the Admin menu (COADM01C) when no caller is recorded. | high | app/cbl/COUSR02C.cbl:90-131, app/cbl/COUSR02C.cbl:203-216, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-062 | Update User screen navigation and entry from user list | legacy interaction | WHEN the administrator presses PF12, THE Update User screen SHALL return to the Admin menu (COADM01C) without saving. | high | app/cbl/COUSR02C.cbl:90-131, app/cbl/COUSR02C.cbl:203-216, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-063 | Route operator request by pressed key | legacy interaction | WHEN any other key is pressed, THE Update User screen SHALL show 'Invalid key pressed. Please see below...'. | high | app/cbl/COUSR02C.cbl:90-131, app/cbl/COUSR02C.cbl:203-216, app/cpy/CSMSG01Y.cpy:20-21 |

### Key entities

- CSUSR01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-209: What should the Update User screen do when it is opened directly, without coming from another screen? (Business analyst) On USPM-BR-063.
- SME-210: What should pressing PF12 do on the Update User screen? (Business analyst) On USPM-BR-063.
- SME-211: On the Update User screen, when the operator chooses 'save and return' (PF3), should the screen still return to the previous screen if the save fails (a required field is missing, the user is not found, nothing changed, or the write fails), or should it stay so the operator can fix the problem? Separately, should the Update User function itself make sure only administrators can use it? (Security administrator) On USPM-BR-062, USPM-BR-063.
- SME-212: After a user's record is looked up on the Update User screen, should it be locked until the changes are saved, or should the system instead detect conflicting changes at save time? (Architecture team) On USPM-BR-063.
- SME-213: The Update User screen shows the user's stored password. Should the new system keep displaying passwords this way? (Security team) On USPM-BR-063.
- SME-214: The Update User screen is driven by Enter, PF3, PF4 and PF5. What controls should replace these keys in the new user interface? (UX team) On USPM-BR-063.
- DEF-098: Is this intended? On PF3 the program transfers back to the caller even when the save failed validation or found nothing changed, so the error message is never shown and the administrator may not notice the update was not saved. (Subject-matter expert) On USPM-BR-062, USPM-BR-063.

### Decision table gaps

None.
