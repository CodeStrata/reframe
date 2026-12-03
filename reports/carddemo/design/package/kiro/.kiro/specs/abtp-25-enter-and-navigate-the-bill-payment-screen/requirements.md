# Requirements: Enter and navigate the bill payment screen (ABTP-C25)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk high

## Introduction

Lets a signed-in card holder open the bill payment screen. They can start with an empty screen or with an account they already picked elsewhere, which the screen fills in and looks up straight away. They can then go back, clear the screen or carry on. It must never be reachable without a valid session, and an unsupported key must not do anything.

**User story:** As a card holder using the online system, I want to open the bill payment screen, start from an account already chosen and move back or clear the screen, so that I can pay a bill without re-entering what I have already selected.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C25-N-01**: The system shall open bill payment ready for an account ID to be entered or, when an account was already chosen on the previous screen, shall fill in that account, show its balance and ask for confirmation without the user re-entering it. (restates ABTP-REQ-F-209, ABTP-REQ-F-210)
- **ABTP-C25-N-02**: The system shall let the user go back from bill payment to the screen they came from (or to the main menu when there is none) and clear the bill payment screen, and shall answer any other unsupported key with 'Invalid key pressed. Please see below...'. (restates ABTP-REQ-F-211, ABTP-REQ-F-212, ABTP-REQ-F-213)
- **ABTP-C25-N-03**: The system shall allow bill payment only within a signed-in session and send anyone without one to the sign-on screen. (restates ABTP-REQ-N-002)

## Requirements

### Requirement 1: ABTP-REQ-F-209 (formatting)

**Business need (ABTP-C25-N-01):** The system shall open bill payment ready for an account ID to be entered or, when an account was already chosen on the previous screen, shall fill in that account, show its balance and ask for confirmation without the user re-entering it.

**As built today:** When the bill payment function is first entered from another screen, the system shall clear the screen, place the cursor on the account ID and display the bill payment screen.

#### Acceptance criteria

1. When the bill payment function is first entered from another screen, the system shall clear the screen, place the cursor on the account ID and display the bill payment screen. (rules ABTP-BR-241)
2. GIVEN Arrived from: Main menu option 10 'Bill Payment' WHEN the Bill Payment function processes these inputs THEN An empty bill payment screen is shown with the cursor on Account ID (ABTP-C25-AC-01; ABTP-BR-241) *Legacy interaction: clear, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: ABTP-REQ-F-210 (legacy interaction)

**Business need (ABTP-C25-N-01):** The system shall open bill payment ready for an account ID to be entered or, when an account was already chosen on the previous screen, shall fill in that account, show its balance and ask for confirmation without the user re-entering it.

**As built today:** When the bill payment function is first entered with an account ID already chosen by the caller, the system shall fill in that account ID and process it as if Enter were pressed, showing its balance and asking for confirmation.

#### Acceptance criteria

1. When the bill payment function is first entered with an account ID already chosen by the caller, the system shall fill in that account ID and process it as if Enter were pressed, showing its balance and asking for confirmation. (rules ABTP-BR-242)

### Requirement 3: ABTP-REQ-F-211 (design note)

**Business need (ABTP-C25-N-02):** The system shall let the user go back from bill payment to the screen they came from (or to the main menu when there is none) and clear the bill payment screen, and shall answer any other unsupported key with 'Invalid key pressed. Please see below...'.

**As built today:** When the user presses PF3 on the bill payment screen, the system shall return to the program that called it, or to the main menu when no caller is recorded.

#### Acceptance criteria

1. When the user presses PF3 on the bill payment screen, the system shall return to the program that called it, or to the main menu when no caller is recorded. (rules ABTP-BR-243)
2. GIVEN Key: PF3; Calling program: COMEN01C WHEN the Bill Payment function processes these inputs THEN Control returns to the main menu (ABTP-C25-AC-02; ABTP-BR-243) *Legacy interaction: PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key: PF3; Calling program: (none) WHEN the Bill Payment function processes these inputs THEN Control goes to COMEN01C (ABTP-C25-AC-03; ABTP-BR-243) *Legacy interaction: PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: ABTP-REQ-F-212 (legacy interaction)

**Business need (ABTP-C25-N-02):** The system shall let the user go back from bill payment to the screen they came from (or to the main menu when there is none) and clear the bill payment screen, and shall answer any other unsupported key with 'Invalid key pressed. Please see below...'.

**As built today:** When the user presses PF4 on the bill payment screen, the system shall clear the screen.

#### Acceptance criteria

1. When the user presses PF4 on the bill payment screen, the system shall clear the screen. (rules ABTP-BR-244)

### Requirement 5: ABTP-REQ-F-213 (legacy interaction)

**Business need (ABTP-C25-N-02):** The system shall let the user go back from bill payment to the screen they came from (or to the main menu when there is none) and clear the bill payment screen, and shall answer any other unsupported key with 'Invalid key pressed. Please see below...'.

**As built today:** If any key other than Enter, PF3 or PF4 is pressed on the bill payment screen, then the system shall show 'Invalid key pressed. Please see below...'.

#### Acceptance criteria

1. If any key other than Enter, PF3 or PF4 is pressed on the bill payment screen, then the system shall show 'Invalid key pressed. Please see below...'. (rules ABTP-BR-244)

### Requirement 6: ABTP-REQ-N-002 (business rule)

**Business need (ABTP-C25-N-03):** The system shall allow bill payment only within a signed-in session and send anyone without one to the sign-on screen.

**As built today:** If the bill payment function is started without session data, then the system shall send the user to the sign-on screen.

#### Acceptance criteria

1. If the bill payment function is started without session data, then the system shall send the user to the sign-on screen. (rules ABTP-BR-245)
2. GIVEN Session data: none WHEN the Bill Payment function processes these inputs THEN The user is sent to sign-on COSGN00C (ABTP-C25-AC-04; ABTP-BR-245)
