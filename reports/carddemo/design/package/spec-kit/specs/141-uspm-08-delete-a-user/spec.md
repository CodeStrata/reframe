# Feature specification: Delete a user

**Feature:** USPM-C08 · User Security Profile Management · User Security Profile Management

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (USPM-C08)

As an administrator, I want to delete a user's security record, so that the user can no longer sign on to the application.

Administrators delete a user's security record so that person can no longer sign on. Only the user whose ID is on the screen may be removed, and the deletion must be confirmed with 'User <id> has been deleted ...'. Deleting an unknown user ID must be reported, not silently accepted.

**Acceptance scenarios:**

1. **Given** Key: PF5; User ID: USER0001, **when** the Delete User screen processes these inputs, **then** User USER0001 is deleted from the user security file (USPM-C08-AC-01)
2. **Given** Key: PF5; User ID: NOUSER01 (not on file), **when** the Delete User screen processes these inputs, **then** 'User ID NOT found...' is sent, then replaced by 'Unable to Update User...' (USPM-C08-AC-02)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C08-N-01**: The system shall delete the user whose user ID is on the Delete User screen, so they can no longer sign on, and confirm with 'User <id> has been deleted ...' on a cleared screen. (restates USPM-REQ-F-067)
- **USPM-C08-N-02**: The system shall report 'User ID NOT found...' and 'Unable to Update User...' when asked to delete a user ID that does not exist. (restates USPM-REQ-F-068)

## Requirements

### Functional requirements

- **USPM-REQ-F-067** (business rule): The system shall delete the user whose user ID is on the Delete User screen, so they can no longer sign on, and confirm with 'User <id> has been deleted ...' on a cleared screen. *As built today:* When the administrator presses PF5 on the Delete User screen with a non-empty User ID, the system shall retrieve the user record for update, delete it from the user security store (USRSEC), clear the screen fields, and show 'User <id> has been deleted ...' in green. Rules: USPM-BR-070, USPM-BR-071.
- **USPM-REQ-F-068** (error handling): The system shall report 'User ID NOT found...' and 'Unable to Update User...' when asked to delete a user ID that does not exist. *As built today:* If the administrator presses PF5 for a User ID that is not in the user security file, then the system shall show 'User ID NOT found...', still attempt the delete, and end with 'Unable to Update User...' and the cursor on the first name. Rules: USPM-BR-072.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-070 | Delete confirmed user account | business rule | WHEN the operator presses PF5 with a non-empty user ID, THE User Deletion SHALL retrieve the user record for update, delete it from the user security store (`USRSEC`), clear the screen fields, and show 'User <id> has been deleted ...' in green | medium | app/cbl/COUSR03C.cbl:188-192,305,307-311,313-322, app/cbl/COUSR03C.cbl:174-192 |
| USPM-BR-071 | Route operator request by key pressed | business rule | WHEN the administrator presses PF5, THE Delete User screen SHALL delete the user whose ID is entered. | high | app/cbl/COUSR03C.cbl:106-131, app/cbl/COUSR03C.cbl:197-208, app/cbl/COUSR03C.cbl:341-356, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-072 | Report user not found on delete | error handling | WHEN the administrator presses PF5 for a User ID that is not in the user security file, THE Delete User screen SHALL show 'User ID NOT found...', but still attempt the delete; the screen then ends with 'Unable to Update User...' and the cursor on the first name. | medium | app/cbl/COUSR03C.cbl:174-192, app/cbl/COUSR03C.cbl:287-292, app/cbl/COUSR03C.cbl:305-336 |

### Key entities

- CSUSR01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-216: On the Delete User screen, should the system refuse the delete when the user's record could not be retrieved first, and what message should the operator see when retrieval or deletion fails for a reason other than 'not found'? (Security team) On USPM-BR-070, USPM-BR-072, USPM-BR-071.
- SME-217: What should the Delete User screen do when it is opened directly, without coming from another screen? (Security team) On USPM-BR-070, USPM-BR-072, USPM-BR-071.
- SME-218: After a user is looked up on the Delete User screen, should the record be held until the delete is confirmed, or should the delete check the record again on its own? (Security team) On USPM-BR-070, USPM-BR-072, USPM-BR-071.
- SME-219: Where should PF3 and PF12 take the operator from the Delete User screen? (Security team) On USPM-BR-070, USPM-BR-072, USPM-BR-071.
- DEF-169: Is this intended? PF5 performs the delete even when the read has just reported the user as not found. The administrator first gets 'User ID NOT found...' and then 'Unable to Update User...', which is misleading. The delete's not-found branch is effectively dead code. (Subject-matter expert) On USPM-BR-072.

### Decision table gaps

None.
