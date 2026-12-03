# Requirements: Enter and leave the Transaction Add screen (TIRC-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Transaction Inquiry Reporting and Consolidation · runs as online · risk high

## Introduction

Signed-on users open the Transaction Add screen to an empty form and leave it back to where they came from. Only signed-on users may reach the screen.

**User story:** As a signed-on user, I want to open the Transaction Add screen and move back to where I came from, so that I can add transactions within a signed-on session.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C11-N-01**: The system shall let only signed-on users add transactions, sending anyone else to sign on. (restates TIRC-REQ-F-118)
- **TIRC-C11-N-02**: The system shall open the Transaction Add screen with an empty form ready for the account ID. (restates TIRC-REQ-F-119)
- **TIRC-C11-N-03**: The system shall return the user to the screen they came from, or the main menu, when they leave, and shall answer unsupported keys with 'Invalid key pressed. Please see below...'. (restates TIRC-REQ-F-120, TIRC-REQ-F-121)

## Requirements

### Requirement 1: TIRC-REQ-F-118 (business rule)

**Business need (TIRC-C11-N-01):** The system shall let only signed-on users add transactions, sending anyone else to sign on.

**As built today:** When the Transaction Add program is started without any session data, the system shall transfer to the sign-on screen (COSGN00C).

#### Acceptance criteria

1. When the Transaction Add program is started without any session data, the system shall transfer to the sign-on screen (COSGN00C). (rules TIRC-BR-117)
2. GIVEN Session data: none (transaction CT02 typed directly) WHEN the Transaction Add screen processes these inputs THEN Control passes to sign-on COSGN00C (TIRC-C11-AC-01; TIRC-BR-117)

### Requirement 2: TIRC-REQ-F-119 (formatting)

**Business need (TIRC-C11-N-02):** The system shall open the Transaction Add screen with an empty form ready for the account ID.

**As built today:** When the Transaction Add screen is opened from another screen, the system shall display an empty entry screen with the cursor on the account ID.

#### Acceptance criteria

1. When the Transaction Add screen is opened from another screen, the system shall display an empty entry screen with the cursor on the account ID. (rules TIRC-BR-118)
2. GIVEN Menu option: 8 'Transaction Add' WHEN the Transaction Add screen processes these inputs THEN An empty Transaction Add screen is shown with the cursor on Account ID (TIRC-C11-AC-02; TIRC-BR-118) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TIRC-REQ-F-120 (legacy interaction)

**Business need (TIRC-C11-N-03):** The system shall return the user to the screen they came from, or the main menu, when they leave, and shall answer unsupported keys with 'Invalid key pressed. Please see below...'.

**As built today:** When the user presses PF3 on the Transaction Add screen, the system shall transfer to the program that called it, or to the main menu (COMEN01C) when no calling program is recorded, passing itself (COTRN02C, transaction CT02) as the origin.

#### Acceptance criteria

1. When the user presses PF3 on the Transaction Add screen, the system shall transfer to the program that called it, or to the main menu (COMEN01C) when no calling program is recorded, passing itself (COTRN02C, transaction CT02) as the origin. (rules TIRC-BR-119)

### Requirement 4: TIRC-REQ-F-121 (legacy interaction)

**Business need (TIRC-C11-N-03):** The system shall return the user to the screen they came from, or the main menu, when they leave, and shall answer unsupported keys with 'Invalid key pressed. Please see below...'.

**As built today:** If the user presses a key other than Enter, PF3, PF4 or PF5 on the Transaction Add screen, then the system shall redisplay the screen with 'Invalid key pressed. Please see below...'.

#### Acceptance criteria

1. If the user presses a key other than Enter, PF3, PF4 or PF5 on the Transaction Add screen, then the system shall redisplay the screen with 'Invalid key pressed. Please see below...'. (rules TIRC-BR-120)
