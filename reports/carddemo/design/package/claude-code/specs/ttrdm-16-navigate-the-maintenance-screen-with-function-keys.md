# Navigate the maintenance screen with function keys (TTRDM-C16)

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

## Screens and components

### Transaction type details (S-TRANTYPE-DETAIL)

Look up one transaction type by code to change its description or delete it, or add it when it is not on file. Buttons appear only when their action applies, replacing the state-dependent F4/F5/F12 keys and the two-step validate-then-save.

Prototype: `ui-reference/index.html#/S-TRANTYPE-DETAIL`. Replaces the legacy screens CTRTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Save | button | Validates and saves the description in one step (adds the type if it is new); available only when the description has changed or a new type is being entered | Offered only when there is a change to save, so 'Invalid key pressed' cannot arise. |  | TTRDM-REQ-F-125, TTRDM-REQ-F-126, TTRDM-REQ-F-127 |
| Cancel | button | Discards unsaved changes and shows the stored values ('Update was cancelled'); with no changes it clears the screen for a new code |  |  | TTRDM-REQ-F-129, TTRDM-REQ-F-130 |
| Result | message | Success ('Changes committed to database', 'Delete successful.') or error in a live region at the top of the form; after a result, the next Find starts over | Save: 'Could not lock record for update' - Changes unsuccessful, try again; 'Error updating: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'; 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>'. Delete: 'Please delete associated child records first:SQLCODE' with the detail - remove the type's categories first; 'Delete failed with message:SQLCODE :' with the detail - Changes unsuccessful. |  | TTRDM-REQ-F-128 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Admin menu | link | Returns to the administration menu, keeping the administrator role; nothing unsaved is applied |  |  | TTRDM-REQ-F-124 |

Also in its journeys, with nothing of this capability: Transaction types (S-TRANTYPE-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TTRDM-BR-152 Exit returns to the calling program or the admin menu: session plumbing.
- TTRDM-BR-155 Redisplay screen after invalid key: an unsupported key.
- TTRDM-BR-156 Reset to fresh search after completion: an unsupported key.

## Data models

#### CSMSG02Y

File record of COTRTUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters |  |  |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters |  |  |  |
| ABEND-REASON |  | X(50) | text, 50 characters |  |  |  |
| ABEND-MSG |  | X(72) | text, 72 characters |  |  |  |

#### TRANSACTION_TYPE

Table of COTRTUPC. Source: `app/app-transaction-type-db2/ddl/TRNTYPE.ddl`.

Table `TRANSACTION_TYPE`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TR_TYPE | primary | CHAR(2) NOT NULL | text, 2 characters |  |  |  |
| TR_DESCRIPTION |  | VARCHAR(50) NOT NULL | text, 50 characters |  |  |  |

Host variables: copybook DCLTRTYP, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

#### TRANSACTION_TYPE_CATEGORY

Table of COTRTUPC. Source: `app/app-transaction-type-db2/ddl/TRNTYCAT.ddl`.

Table `TRANSACTION_TYPE_CATEGORY`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRC_TYPE_CODE | primary | CHAR(2) NOT NULL | text, 2 characters |  |  |  |
| TRC_TYPE_CATEGORY | primary | CHAR(4) NOT NULL | text, 4 characters |  |  |  |
| TRC_CAT_DATA |  | VARCHAR(50) NOT NULL | text, 50 characters |  |  |  |
| FOREIGN | foreign: CARDDEMO.TRANSACTION_TYPE(TR_TYPE) | KEY TRC_TYPE_CODE (TRC_TYPE_CODE) REFERENCES CARDDEMO.TRANSACTION_TYPE (TR_TYPE) ON DELETE RESTRICT | a type Reframe does not know |  |  |  |

Host variables: copybook DCLTRCAT: its declaration differs from the table's: FOREIGN: in the table, not in DCLTRCAT.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

- COCOM01Y (working storage of COTRTUPC): see data-contracts.md.
- COTTL01Y (working storage of COTRTUPC): see data-contracts.md.
- CSDAT01Y (working storage of COTRTUPC): see data-contracts.md.
- CSMSG01Y (working storage of COTRTUPC): see data-contracts.md.
- CSSETATY (working storage of COTRTUPC): see data-contracts.md.
- CSSTRPFY (working storage of COTRTUPC): see data-contracts.md.
- CSUSR01Y (working storage of COTRTUPC): see data-contracts.md.
- CSUTLDWY (working storage of COTRTUPC): see data-contracts.md.
- CVCRD01Y (working storage of COTRTUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-152 | Exit returns to the calling program or the admin menu | legacy interaction | WHEN the screen was entered from the admin menu or from the transaction type list (COTRTLIC), THE program SHALL clear the shared caller details on entry, so F3 always returns to the admin menu COADM01C rather than to the list. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:429-460, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:366-374, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:209-212, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:630-652 |
| TTRDM-BR-153 | Function-key eligibility depends on the screen state | business rule | THE transaction type maintenance screen SHALL accept F3 at any time, Enter at any time except while a delete awaits confirmation, and F4 only while a fetched record is shown or a delete awaits confirmation (0001-CHECK-PFKEYS). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:398-401, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:577-608, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:539-542 |
| TTRDM-BR-154 | Function-key eligibility depends on the screen state | business rule | THE transaction type maintenance screen SHALL accept F5 only when validated changes await saving, when the entered code was not found, or while a delete is in progress, and F12 only when changes await saving, a record is shown, the code was not found, a delete awaits confirmation or a new record is being entered. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:398-401, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:577-608, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:539-542 |
| TTRDM-BR-155 | Redisplay screen after invalid key | legacy interaction | WHEN a key is pressed that is not accepted in the current screen state, THE transaction type maintenance screen SHALL show the message 'Invalid key pressed' and redisplay the screen without reading the entered data or taking any action. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:398-401, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:577-608, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:539-542 |
| TTRDM-BR-156 | Reset to fresh search after completion | legacy interaction | WHEN the last screen reported a completed save ('Changes committed to database', state 'C'), a failed save (state 'L' or 'F'), a completed delete (state '7') or a failed delete (state '6'), and the administrator presses any key other than F3, THE Transaction Type Maintenance screen SHALL start over as a first entry and show the empty search screen with 'Enter transaction type to be maintained'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:366-374, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:429-460, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478 |
| TTRDM-BR-157 | Reset to fresh search after completion | business rule | WHEN the administrator presses F12 while a transaction type's details are shown (state 'S'), while being asked to add a type that was not found (state 'X'), or while entering a new type (state 'R'), THE Transaction Type Maintenance screen SHALL abandon it and show the empty search screen with 'Enter transaction type to be maintained'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:366-374, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:429-460, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478 |
| TTRDM-BR-158 | Reset to fresh search after completion | business rule | WHEN an update was backed out with F12 (state 'B') and no transaction type had been fetched before it, THE Transaction Type Maintenance screen SHALL start over and show the empty search screen with 'Enter transaction type to be maintained'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:366-374, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:405-419, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:429-460, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:465-478 |

### Worked examples

- TTRDM-BR-152: entered from = COTRTLIC via F2; key = F3 → Control passes to COADM01C (CA00), not back to COTRTLIC.
- TTRDM-BR-153: screen state = record not found ('X'); key pressed = F4 → F4 is not accepted; 'Invalid key pressed' is shown
- TTRDM-BR-153: screen state = record shown ('S'); key pressed = F4 → F4 is accepted and the user is asked to confirm the delete
- TTRDM-BR-154: screen state = record not found ('X'); key pressed = F5 → F5 is accepted
- TTRDM-BR-154: screen state = input errors ('E'); key pressed = F12 → F12 is not accepted; 'Invalid key pressed' is shown
- TTRDM-BR-155: screen state = record not found ('X'); key pressed = F4 → Screen redisplayed with 'Invalid key pressed'; nothing is deleted or added
- TTRDM-BR-155: screen state = delete awaiting confirmation ('9'); key pressed = Enter → Screen redisplayed with 'Invalid key pressed'; the record is not deleted
- TTRDM-BR-156: Previous message = 'Changes committed to database'; Key pressed = Enter → Search screen is shown with 'Enter transaction type to be maintained'; only the code field is editable.
- TTRDM-BR-156: Previous message = 'Delete successful.'; Key pressed = F12 → Search screen is shown for a new transaction type.
- TTRDM-BR-156: Previous message = 'Changes committed to database'; Key pressed = F3 → The program exits to the calling program or the admin menu instead.
- TTRDM-BR-157: Screen = details of type '01' shown; Key pressed = F12 → Search screen is shown, nothing is saved.
- TTRDM-BR-157: Screen = 'Press F05 to add. F12 to cancel'; Key pressed = F12 → Search screen is shown, no record is added.
- TTRDM-BR-158: State = 'B' (changes backed out); Previously fetched type = none → Search screen is shown with 'Enter transaction type to be maintained'.

## Decision tables

#### Accepted keys by screen state

| Key pressed | Screen state | Key accepted or rejected | Rule |
|---|---|---|---|
| F3 | Any | Accepted | TTRDM-BR-153 |
| Enter | Any except delete awaiting confirmation | Accepted | TTRDM-BR-153 |
| F4 | Record shown or delete awaiting confirmation | Accepted | TTRDM-BR-153 |
| F5 | Changes await saving, code not found, or delete in progress | Accepted | TTRDM-BR-154 |
| F12 | Changes await saving, record shown, code not found, delete awaiting confirmation, or new record being entered | Accepted | TTRDM-BR-154 |
| Any key not accepted above | Any | 'Invalid key pressed', redisplay without action | TTRDM-BR-155 |
| F5 | Delete in progress (state '8') | **Gap:** F5 is accepted while a delete is in progress, but no rule states what it then does. | |

#### Returning to a fresh search

| Screen state | Key pressed | Transaction type fetched before | Next screen | Rule |
|---|---|---|---|---|
| C, L, F, 7 or 6 | Any key other than F3 | - | Start over, empty search screen, 'Enter transaction type to be maintained' | TTRDM-BR-156 |
| S, X or R | F12 | - | Abandon, empty search screen, 'Enter transaction type to be maintained' | TTRDM-BR-157 |
| B (update backed out) | - | No | Start over, empty search screen, 'Enter transaction type to be maintained' | TTRDM-BR-158 |
| N or 9 | F12 | Yes (valid code) | Cancel pending action, read again, show stored details (state 'S') |  |
| B (update backed out) | - | Yes | **Gap:** No rule states what the screen shows after an update is backed out when a transaction type had been fetched. | |


## Design notes

None.

## Open questions

- SME-187: When the operator leaves the transaction type description blank or enters characters that are not allowed, the legacy screen flags the error but shows no message. Should the new system show a message specific to the description, and if so, what should it say? (Business analyst) On TTRDM-BR-158.
- SME-188: The transaction type maintenance screen stops with a termination message when it finds itself in a state it does not expect. Which states count as unexpected, and what should the operator be told when this happens? (Application owner) On TTRDM-BR-158.
- SME-189: The message for pressing an invalid key appears in two slightly different forms ('Invalid key pressed' and 'Invalid Key pressed. '). Which exact wording should the new system use? (Business analyst) On TTRDM-BR-158, TTRDM-BR-155.
- SME-190: When deleting a transaction type fails, the screen shows 'Changes unsuccessful', the same message used when an update fails. Should a failed delete have its own message? (Product owner) On TTRDM-BR-158, TTRDM-BR-155.
- SME-191: Apart from marking the change as committed, nothing else is described for a successful add or update of a transaction type. Is anything more needed when a save succeeds, such as a confirmation message? (Business analyst) On TTRDM-BR-158, TTRDM-BR-155.
- SME-192: Opening the transaction type maintenance screen fresh clears a stored account identifier, even though this screen has nothing to do with accounts. Must the new system keep clearing it? (Application architect) On TTRDM-BR-158, TTRDM-BR-155.
- SME-195: Please confirm where in the legacy transaction type maintenance program the screen resets to a fresh search after an action completes (a reviewer placed it at lines 405-419, not at the originally cited lines 978-1085). (Legacy application developer) On TTRDM-BR-156.
- DEF-196: Is this intended? The exit logic is written to return to the calling program, but the program wipes the caller details on first entry, so a user who came from the transaction type list is sent to the admin menu instead of back to the list. (Subject-matter expert) On TTRDM-BR-152.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).
