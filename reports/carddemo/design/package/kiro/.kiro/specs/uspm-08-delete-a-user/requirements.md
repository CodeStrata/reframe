# Requirements: Delete a user (USPM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

User Security Profile Management · User Security Profile Management · runs as online · risk high

## Introduction

Administrators delete a user's security record so that person can no longer sign on. Only the user whose ID is on the screen may be removed, and the deletion must be confirmed with 'User <id> has been deleted ...'. Deleting an unknown user ID must be reported, not silently accepted.

**User story:** As an administrator, I want to delete a user's security record, so that the user can no longer sign on to the application.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C08-N-01**: The system shall delete the user whose user ID is on the Delete User screen, so they can no longer sign on, and confirm with 'User <id> has been deleted ...' on a cleared screen. (restates USPM-REQ-F-067)
- **USPM-C08-N-02**: The system shall report 'User ID NOT found...' and 'Unable to Update User...' when asked to delete a user ID that does not exist. (restates USPM-REQ-F-068)

## Requirements

### Requirement 1: USPM-REQ-F-067 (business rule)

**Business need (USPM-C08-N-01):** The system shall delete the user whose user ID is on the Delete User screen, so they can no longer sign on, and confirm with 'User <id> has been deleted ...' on a cleared screen.

**As built today:** When the administrator presses PF5 on the Delete User screen with a non-empty User ID, the system shall retrieve the user record for update, delete it from the user security store (USRSEC), clear the screen fields, and show 'User <id> has been deleted ...' in green.

#### Acceptance criteria

1. When the administrator presses PF5 on the Delete User screen with a non-empty User ID, the system shall retrieve the user record for update, delete it from the user security store (USRSEC), clear the screen fields, and show 'User <id> has been deleted ...' in green. (rules USPM-BR-070, USPM-BR-071)
2. GIVEN Key: PF5; User ID: USER0001 WHEN the Delete User screen processes these inputs THEN User USER0001 is deleted from the user security file (USPM-C08-AC-01; USPM-BR-071) *Legacy interaction: PF5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: USPM-REQ-F-068 (error handling)

**Business need (USPM-C08-N-02):** The system shall report 'User ID NOT found...' and 'Unable to Update User...' when asked to delete a user ID that does not exist.

**As built today:** If the administrator presses PF5 for a User ID that is not in the user security file, then the system shall show 'User ID NOT found...', still attempt the delete, and end with 'Unable to Update User...' and the cursor on the first name.

#### Acceptance criteria

1. If the administrator presses PF5 for a User ID that is not in the user security file, then the system shall show 'User ID NOT found...', still attempt the delete, and end with 'Unable to Update User...' and the cursor on the first name. (rules USPM-BR-072)
2. GIVEN Key: PF5; User ID: NOUSER01 (not on file) WHEN the Delete User screen processes these inputs THEN 'User ID NOT found...' is sent, then replaced by 'Unable to Update User...' (USPM-C08-AC-02; USPM-BR-072) *Legacy interaction: PF5, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
