# Requirements: Navigate the maintenance screen with function keys (TTRDM-C16)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Type Reference Maintenance · Transaction Type Reference Data Maintenance · runs as online · risk low

## Introduction

Controls how the administrator moves around the transaction type maintenance screen. Each action (exit, delete, save, cancel) is offered only where it makes sense, and finished or abandoned work returns to a fresh search. Exit always returns to the admin menu, and an action that is not allowed must never change anything.

**User story:** As an administrator, I want function keys to work only where they make sense and to return me to a fresh search or the admin menu, so that I always know what the screen will do next.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C16-N-01**: The system shall always return the administrator to the admin menu on exit, whether they came from the admin menu or from the transaction type list. (restates TTRDM-REQ-F-124)
- **TTRDM-C16-N-02**: The system shall offer each action only in the situations where it applies: exit (F3) always; continue (Enter) except while a delete awaits confirmation; delete (F4) only on a shown record or a pending delete; save or add (F5) only for validated changes, a code that was not found, or a delete in progress; cancel (F12) only for pending changes, a shown record, a code not found, a pending delete or a new record being entered. (restates TTRDM-REQ-F-125, TTRDM-REQ-F-126)
- **TTRDM-C16-N-03**: The system shall answer any action not allowed at that point with 'Invalid key pressed' and take no action on the entered data. (restates TTRDM-REQ-F-127)
- **TTRDM-C16-N-04**: The system shall return the administrator to an empty search with 'Enter transaction type to be maintained' once a save or delete has finished, successfully or not, when they abandon a shown, missing or new type, or when a backed-out update had no fetched type to return to. (restates TTRDM-REQ-F-128, TTRDM-REQ-F-129, TTRDM-REQ-F-130)

## Requirements

### Requirement 1: TTRDM-REQ-F-124 (legacy interaction)

**Business need (TTRDM-C16-N-01):** The system shall always return the administrator to the admin menu on exit, whether they came from the admin menu or from the transaction type list.

**As built today:** When the screen is entered from the admin menu or from the transaction type list (COTRTLIC), the system shall clear the shared caller details so that F3 returns to the admin menu COADM01C rather than to the list.

#### Acceptance criteria

1. When the screen is entered from the admin menu or from the transaction type list (COTRTLIC), the system shall clear the shared caller details so that F3 returns to the admin menu COADM01C rather than to the list. (rules TTRDM-BR-152)

### Requirement 2: TTRDM-REQ-F-125 (business rule)

**Business need (TTRDM-C16-N-02):** The system shall offer each action only in the situations where it applies: exit (F3) always; continue (Enter) except while a delete awaits confirmation; delete (F4) only on a shown record or a pending delete; save or add (F5) only for validated changes, a code that was not found, or a delete in progress; cancel (F12) only for pending changes, a shown record, a code not found, a pending delete or a new record being entered.

**As built today:** The system shall accept F3 at any time, Enter at any time except while a delete awaits confirmation, and F4 only while a fetched record is shown or a delete awaits confirmation.

#### Acceptance criteria

1. The system shall accept F3 at any time, Enter at any time except while a delete awaits confirmation, and F4 only while a fetched record is shown or a delete awaits confirmation. (rules TTRDM-BR-153)
2. GIVEN screen state: record not found ('X'); key pressed: F4 WHEN the transaction type maintenance screen processes these inputs THEN F4 is not accepted; 'Invalid key pressed' is shown (TTRDM-C16-AC-01; TTRDM-BR-153) *Legacy interaction: F3, Enter, F4. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN screen state: record shown ('S'); key pressed: F4 WHEN the transaction type maintenance screen processes these inputs THEN F4 is accepted and the user is asked to confirm the delete (TTRDM-C16-AC-02; TTRDM-BR-153) *Legacy interaction: F3, Enter, F4. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TTRDM-REQ-F-126 (business rule)

**Business need (TTRDM-C16-N-02):** The system shall offer each action only in the situations where it applies: exit (F3) always; continue (Enter) except while a delete awaits confirmation; delete (F4) only on a shown record or a pending delete; save or add (F5) only for validated changes, a code that was not found, or a delete in progress; cancel (F12) only for pending changes, a shown record, a code not found, a pending delete or a new record being entered.

**As built today:** The system shall accept F5 only when validated changes await saving, when the entered code was not found, or while a delete is in progress, and F12 only when changes await saving, a record is shown, the code was not found, a delete awaits confirmation or a new record is being entered.

#### Acceptance criteria

1. The system shall accept F5 only when validated changes await saving, when the entered code was not found, or while a delete is in progress, and F12 only when changes await saving, a record is shown, the code was not found, a delete awaits confirmation or a new record is being entered. (rules TTRDM-BR-154)
2. GIVEN screen state: record not found ('X'); key pressed: F5 WHEN the transaction type maintenance screen processes these inputs THEN F5 is accepted (TTRDM-C16-AC-03; TTRDM-BR-154) *Legacy interaction: F5, F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN screen state: input errors ('E'); key pressed: F12 WHEN the transaction type maintenance screen processes these inputs THEN F12 is not accepted; 'Invalid key pressed' is shown (TTRDM-C16-AC-04; TTRDM-BR-154) *Legacy interaction: F5, F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: TTRDM-REQ-F-127 (legacy interaction)

**Business need (TTRDM-C16-N-03):** The system shall answer any action not allowed at that point with 'Invalid key pressed' and take no action on the entered data.

**As built today:** If a key is pressed that is not accepted in the current screen state, then the system shall show the message 'Invalid key pressed' and redisplay the screen without reading the entered data or taking any action.

#### Acceptance criteria

1. If a key is pressed that is not accepted in the current screen state, then the system shall show the message 'Invalid key pressed' and redisplay the screen without reading the entered data or taking any action. (rules TTRDM-BR-155)

### Requirement 5: TTRDM-REQ-F-128 (legacy interaction)

**Business need (TTRDM-C16-N-04):** The system shall return the administrator to an empty search with 'Enter transaction type to be maintained' once a save or delete has finished, successfully or not, when they abandon a shown, missing or new type, or when a backed-out update had no fetched type to return to.

**As built today:** While the last screen reported a completed save (state 'C'), a failed save (state 'L' or 'F'), a completed delete (state '7') or a failed delete (state '6'), when the administrator presses any key other than F3, the system shall start over as a first entry and show the empty search screen with 'Enter transaction type to be maintained'.

#### Acceptance criteria

1. While the last screen reported a completed save (state 'C'), a failed save (state 'L' or 'F'), a completed delete (state '7') or a failed delete (state '6'), when the administrator presses any key other than F3, the system shall start over as a first entry and show the empty search screen with 'Enter transaction type to be maintained'. (rules TTRDM-BR-156)

### Requirement 6: TTRDM-REQ-F-129 (business rule)

**Business need (TTRDM-C16-N-04):** The system shall return the administrator to an empty search with 'Enter transaction type to be maintained' once a save or delete has finished, successfully or not, when they abandon a shown, missing or new type, or when a backed-out update had no fetched type to return to.

**As built today:** While a transaction type's details are shown (state 'S'), the administrator is asked to add a type that was not found (state 'X'), or a new type is being entered (state 'R'), when the administrator presses F12, the system shall abandon it and show the empty search screen with 'Enter transaction type to be maintained'.

#### Acceptance criteria

1. While a transaction type's details are shown (state 'S'), the administrator is asked to add a type that was not found (state 'X'), or a new type is being entered (state 'R'), when the administrator presses F12, the system shall abandon it and show the empty search screen with 'Enter transaction type to be maintained'. (rules TTRDM-BR-157)
2. GIVEN Screen: details of type '01' shown; Key pressed: F12 WHEN the Transaction Type Maintenance screen processes these inputs THEN Search screen is shown, nothing is saved. (TTRDM-C16-AC-05; TTRDM-BR-157) *Legacy interaction: F12, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Screen: 'Press F05 to add. F12 to cancel'; Key pressed: F12 WHEN the Transaction Type Maintenance screen processes these inputs THEN Search screen is shown, no record is added. (TTRDM-C16-AC-06; TTRDM-BR-157) *Legacy interaction: F12, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: TTRDM-REQ-F-130 (business rule)

**Business need (TTRDM-C16-N-04):** The system shall return the administrator to an empty search with 'Enter transaction type to be maintained' once a save or delete has finished, successfully or not, when they abandon a shown, missing or new type, or when a backed-out update had no fetched type to return to.

**As built today:** When an update was backed out with F12 (state 'B') and no transaction type had been fetched before it, the system shall start over and show the empty search screen with 'Enter transaction type to be maintained'.

#### Acceptance criteria

1. When an update was backed out with F12 (state 'B') and no transaction type had been fetched before it, the system shall start over and show the empty search screen with 'Enter transaction type to be maintained'. (rules TTRDM-BR-158)
2. GIVEN State: 'B' (changes backed out); Previously fetched type: none WHEN the Transaction Type Maintenance screen processes these inputs THEN Search screen is shown with 'Enter transaction type to be maintained'. (TTRDM-C16-AC-07; TTRDM-BR-158) *Legacy interaction: F12, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
