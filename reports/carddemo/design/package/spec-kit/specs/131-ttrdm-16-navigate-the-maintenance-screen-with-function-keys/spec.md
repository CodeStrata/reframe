# Feature specification: Navigate the maintenance screen with function keys

**Feature:** TTRDM-C16 · Transaction Type Reference Data Maintenance · Transaction Type Reference Maintenance

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TTRDM-C16)

As an administrator, I want function keys to work only where they make sense and to return me to a fresh search or the admin menu, so that I always know what the screen will do next.

Controls how the administrator moves around the transaction type maintenance screen. Each action (exit, delete, save, cancel) is offered only where it makes sense, and finished or abandoned work returns to a fresh search. Exit always returns to the admin menu, and an action that is not allowed must never change anything.

**Acceptance scenarios:**

1. **Given** screen state: record not found ('X'); key pressed: F4, **when** the transaction type maintenance screen processes these inputs, **then** F4 is not accepted; 'Invalid key pressed' is shown (TTRDM-C16-AC-01)
2. **Given** screen state: record shown ('S'); key pressed: F4, **when** the transaction type maintenance screen processes these inputs, **then** F4 is accepted and the user is asked to confirm the delete (TTRDM-C16-AC-02)
3. **Given** screen state: record not found ('X'); key pressed: F5, **when** the transaction type maintenance screen processes these inputs, **then** F5 is accepted (TTRDM-C16-AC-03)
4. **Given** screen state: input errors ('E'); key pressed: F12, **when** the transaction type maintenance screen processes these inputs, **then** F12 is not accepted; 'Invalid key pressed' is shown (TTRDM-C16-AC-04)
5. **Given** Screen: details of type '01' shown; Key pressed: F12, **when** the Transaction Type Maintenance screen processes these inputs, **then** Search screen is shown, nothing is saved. (TTRDM-C16-AC-05)
6. **Given** Screen: 'Press F05 to add. F12 to cancel'; Key pressed: F12, **when** the Transaction Type Maintenance screen processes these inputs, **then** Search screen is shown, no record is added. (TTRDM-C16-AC-06)
7. **Given** State: 'B' (changes backed out); Previously fetched type: none, **when** the Transaction Type Maintenance screen processes these inputs, **then** Search screen is shown with 'Enter transaction type to be maintained'. (TTRDM-C16-AC-07)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C16-N-01**: The system shall always return the administrator to the admin menu on exit, whether they came from the admin menu or from the transaction type list. (restates TTRDM-REQ-F-124)
- **TTRDM-C16-N-02**: The system shall offer each action only in the situations where it applies: exit (F3) always; continue (Enter) except while a delete awaits confirmation; delete (F4) only on a shown record or a pending delete; save or add (F5) only for validated changes, a code that was not found, or a delete in progress; cancel (F12) only for pending changes, a shown record, a code not found, a pending delete or a new record being entered. (restates TTRDM-REQ-F-125, TTRDM-REQ-F-126)
- **TTRDM-C16-N-03**: The system shall answer any action not allowed at that point with 'Invalid key pressed' and take no action on the entered data. (restates TTRDM-REQ-F-127)
- **TTRDM-C16-N-04**: The system shall return the administrator to an empty search with 'Enter transaction type to be maintained' once a save or delete has finished, successfully or not, when they abandon a shown, missing or new type, or when a backed-out update had no fetched type to return to. (restates TTRDM-REQ-F-128, TTRDM-REQ-F-129, TTRDM-REQ-F-130)

## Requirements

### Functional requirements

- **TTRDM-REQ-F-124** (legacy interaction): The system shall always return the administrator to the admin menu on exit, whether they came from the admin menu or from the transaction type list. *As built today:* When the screen is entered from the admin menu or from the transaction type list (COTRTLIC), the system shall clear the shared caller details so that F3 returns to the admin menu COADM01C rather than to the list. Rules: TTRDM-BR-152.
- **TTRDM-REQ-F-125** (business rule): The system shall offer each action only in the situations where it applies: exit (F3) always; continue (Enter) except while a delete awaits confirmation; delete (F4) only on a shown record or a pending delete; save or add (F5) only for validated changes, a code that was not found, or a delete in progress; cancel (F12) only for pending changes, a shown record, a code not found, a pending delete or a new record being entered. *As built today:* The system shall accept F3 at any time, Enter at any time except while a delete awaits confirmation, and F4 only while a fetched record is shown or a delete awaits confirmation. Rules: TTRDM-BR-153.
- **TTRDM-REQ-F-126** (business rule): The system shall offer each action only in the situations where it applies: exit (F3) always; continue (Enter) except while a delete awaits confirmation; delete (F4) only on a shown record or a pending delete; save or add (F5) only for validated changes, a code that was not found, or a delete in progress; cancel (F12) only for pending changes, a shown record, a code not found, a pending delete or a new record being entered. *As built today:* The system shall accept F5 only when validated changes await saving, when the entered code was not found, or while a delete is in progress, and F12 only when changes await saving, a record is shown, the code was not found, a delete awaits confirmation or a new record is being entered. Rules: TTRDM-BR-154.
- **TTRDM-REQ-F-127** (legacy interaction): The system shall answer any action not allowed at that point with 'Invalid key pressed' and take no action on the entered data. *As built today:* If a key is pressed that is not accepted in the current screen state, then the system shall show the message 'Invalid key pressed' and redisplay the screen without reading the entered data or taking any action. Rules: TTRDM-BR-155.
- **TTRDM-REQ-F-128** (legacy interaction): The system shall return the administrator to an empty search with 'Enter transaction type to be maintained' once a save or delete has finished, successfully or not, when they abandon a shown, missing or new type, or when a backed-out update had no fetched type to return to. *As built today:* While the last screen reported a completed save (state 'C'), a failed save (state 'L' or 'F'), a completed delete (state '7') or a failed delete (state '6'), when the administrator presses any key other than F3, the system shall start over as a first entry and show the empty search screen with 'Enter transaction type to be maintained'. Rules: TTRDM-BR-156.
- **TTRDM-REQ-F-129** (business rule): The system shall return the administrator to an empty search with 'Enter transaction type to be maintained' once a save or delete has finished, successfully or not, when they abandon a shown, missing or new type, or when a backed-out update had no fetched type to return to. *As built today:* While a transaction type's details are shown (state 'S'), the administrator is asked to add a type that was not found (state 'X'), or a new type is being entered (state 'R'), when the administrator presses F12, the system shall abandon it and show the empty search screen with 'Enter transaction type to be maintained'. Rules: TTRDM-BR-157.
- **TTRDM-REQ-F-130** (business rule): The system shall return the administrator to an empty search with 'Enter transaction type to be maintained' once a save or delete has finished, successfully or not, when they abandon a shown, missing or new type, or when a backed-out update had no fetched type to return to. *As built today:* When an update was backed out with F12 (state 'B') and no transaction type had been fetched before it, the system shall start over and show the empty search screen with 'Enter transaction type to be maintained'. Rules: TTRDM-BR-158.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-152 | Exit returns to the calling program or the admin menu | legacy interaction | WHEN the screen was entered from the admin menu or from the transaction type list (COTRTLIC), THE program SHALL clear the shared caller details on entry, so F3 always returns to the admin menu COADM01C rather than to the list. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:429-460, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:366-374, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:209-212, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:630-652 |
| TTRDM-BR-153 | Function-key eligibility depends on the screen state | business rule | THE transaction type maintenance screen SHALL accept F3 at any time, Enter at any time except while a delete awaits confirmation, and F4 only while a fetched record is shown or a delete awaits confirmation (0001-CHECK-PFKEYS). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:398-401, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:577-608, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:539-542 |
| TTRDM-BR-154 | Function-key eligibility depends on the screen state | business rule | THE transaction type maintenance screen SHALL accept F5 only when validated changes await saving, when the entered code was not found, or while a delete is in progress, and F12 only when changes await saving, a record is shown, the code was not found, a delete awaits confirmation or a new record is being entered. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:398-401, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:577-608, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:539-542 |
| TTRDM-BR-155 | Redisplay screen after invalid key | legacy interaction | WHEN a key is pressed that is not accepted in the current screen state, THE transaction type maintenance screen SHALL show the message 'Invalid key pressed' and redisplay the screen without reading the entered data or taking any action. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:398-401, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:577-608, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:539-542 |
| TTRDM-BR-156 | Reset to fresh search after completion | legacy interaction | WHEN the last screen reported a completed save ('Changes committed to database', state 'C'), a failed save (state 'L' or 'F'), a completed delete (state '7') or a failed delete (state '6'), and the administrator presses any key other than F3, THE Transaction Type Maintenance screen SHALL start over as a first entry and show the empty search screen with 'Enter transaction type to be maintained'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:366-374, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:429-460, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478 |
| TTRDM-BR-157 | Reset to fresh search after completion | business rule | WHEN the administrator presses F12 while a transaction type's details are shown (state 'S'), while being asked to add a type that was not found (state 'X'), or while entering a new type (state 'R'), THE Transaction Type Maintenance screen SHALL abandon it and show the empty search screen with 'Enter transaction type to be maintained'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:366-374, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:429-460, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478 |
| TTRDM-BR-158 | Reset to fresh search after completion | business rule | WHEN an update was backed out with F12 (state 'B') and no transaction type had been fetched before it, THE Transaction Type Maintenance screen SHALL start over and show the empty search screen with 'Enter transaction type to be maintained'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:366-374, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:429-460, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478 |

### Key entities

- CSMSG02Y (file record)
- TRANSACTION_TYPE (table)
- TRANSACTION_TYPE_CATEGORY (table)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSETATY (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CSUTLDWY (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-187: When the operator leaves the transaction type description blank or enters characters that are not allowed, the legacy screen flags the error but shows no message. Should the new system show a message specific to the description, and if so, what should it say? (Business analyst) On TTRDM-BR-158.
- SME-188: The transaction type maintenance screen stops with a termination message when it finds itself in a state it does not expect. Which states count as unexpected, and what should the operator be told when this happens? (Application owner) On TTRDM-BR-158.
- SME-189: The message for pressing an invalid key appears in two slightly different forms ('Invalid key pressed' and 'Invalid Key pressed. '). Which exact wording should the new system use? (Business analyst) On TTRDM-BR-158, TTRDM-BR-155.
- SME-190: When deleting a transaction type fails, the screen shows 'Changes unsuccessful', the same message used when an update fails. Should a failed delete have its own message? (Product owner) On TTRDM-BR-158, TTRDM-BR-155.
- SME-191: Apart from marking the change as committed, nothing else is described for a successful add or update of a transaction type. Is anything more needed when a save succeeds, such as a confirmation message? (Business analyst) On TTRDM-BR-158, TTRDM-BR-155.
- SME-192: Opening the transaction type maintenance screen fresh clears a stored account identifier, even though this screen has nothing to do with accounts. Must the new system keep clearing it? (Application architect) On TTRDM-BR-158, TTRDM-BR-155.
- SME-195: Please confirm where in the legacy transaction type maintenance program the screen resets to a fresh search after an action completes (a reviewer placed it at lines 405-419, not at the originally cited lines 978-1085). (Legacy application developer) On TTRDM-BR-156.
- DEF-196: Is this intended? The exit logic is written to return to the calling program, but the program wipes the caller details on first entry, so a user who came from the transaction type list is sent to the admin menu instead of back to the list. (Subject-matter expert) On TTRDM-BR-152.

### Decision table gaps

- Accepted keys by screen state: F5 is accepted while a delete is in progress, but no rule states what it then does.
- Returning to a fresh search: No rule states what the screen shows after an update is backed out when a transaction type had been fetched.
