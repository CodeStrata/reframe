# Requirements: Navigate the Delete User screen (USPM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

User Security Profile Management · User Security Profile Management · runs as online · risk high

## Introduction

The Delete User screen lets the administrator return to where they came from, go to the Admin menu, clear the screen, or be told when a key does nothing. None of these keys may delete a user.

**User story:** As an administrator, I want the Delete User screen to respond to the keys I press, so that I can return, clear the screen, or be told when a key is not supported.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C09-N-01**: The system shall let the administrator return from the Delete User screen to the screen they came from (PF3), or to the Admin menu when there is none, and go straight to the Admin menu (PF12). (restates USPM-REQ-F-069, USPM-REQ-F-071)
- **USPM-C09-N-02**: The system shall let the administrator clear the Delete User screen (PF4). (restates USPM-REQ-F-070)
- **USPM-C09-N-03**: The system shall answer any unsupported key on the Delete User screen with 'Invalid key pressed. Please see below...'. (restates USPM-REQ-F-072)

## Requirements

### Requirement 1: USPM-REQ-F-069 (legacy interaction)

**Business need (USPM-C09-N-01):** The system shall let the administrator return from the Delete User screen to the screen they came from (PF3), or to the Admin menu when there is none, and go straight to the Admin menu (PF12).

**As built today:** When the administrator presses PF3, the system shall return from the Delete User screen to the program that opened it, or to the admin menu (COADM01C) if no calling program is recorded.

#### Acceptance criteria

1. When the administrator presses PF3, the system shall return from the Delete User screen to the program that opened it, or to the admin menu (COADM01C) if no calling program is recorded. (rules USPM-BR-073)

### Requirement 2: USPM-REQ-F-070 (formatting)

**Business need (USPM-C09-N-02):** The system shall let the administrator clear the Delete User screen (PF4).

**As built today:** When the administrator presses PF4, the system shall clear the User ID, first name, last name, user type and message on the Delete User screen, and put the cursor on the User ID.

#### Acceptance criteria

1. When the administrator presses PF4, the system shall clear the User ID, first name, last name, user type and message on the Delete User screen, and put the cursor on the User ID. (rules USPM-BR-074)
2. GIVEN Key: PF4; User ID: USER0001 WHEN the Delete User screen processes these inputs THEN The screen is shown again with every field empty (USPM-C09-AC-01; USPM-BR-074) *Legacy interaction: PF4, clear, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: USPM-REQ-F-071 (legacy interaction)

**Business need (USPM-C09-N-01):** The system shall let the administrator return from the Delete User screen to the screen they came from (PF3), or to the Admin menu when there is none, and go straight to the Admin menu (PF12).

**As built today:** When the administrator presses PF12, the system shall go from the Delete User screen to the admin menu (COADM01C), whichever program opened it.

#### Acceptance criteria

1. When the administrator presses PF12, the system shall go from the Delete User screen to the admin menu (COADM01C), whichever program opened it. (rules USPM-BR-075)

### Requirement 4: USPM-REQ-F-072 (legacy interaction)

**Business need (USPM-C09-N-03):** The system shall answer any unsupported key on the Delete User screen with 'Invalid key pressed. Please see below...'.

**As built today:** If the administrator presses any key other than Enter, PF3, PF4, PF5 or PF12, then the system shall flag an error and show the Delete User screen again with the message 'Invalid key pressed. Please see below...'.

#### Acceptance criteria

1. If the administrator presses any key other than Enter, PF3, PF4, PF5 or PF12, then the system shall flag an error and show the Delete User screen again with the message 'Invalid key pressed. Please see below...'. (rules USPM-BR-076)
