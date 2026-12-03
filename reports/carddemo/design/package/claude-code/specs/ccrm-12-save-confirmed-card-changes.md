# Save confirmed card changes (CCRM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Credit Card Record Management · Credit Card Record Management · runs as online · risk medium

## Introduction

Card operations users confirm validated card changes with F5 and are told whether they were saved. The save must never happen without F5. It must never overwrite a card someone else changed since it was shown. Every failure, whether the record could not be locked or the update failed, must be reported.

**User story:** As a card operations user, I want to confirm validated changes with F5 and be told whether they were saved, so that the card record is updated safely without overwriting someone else's changes.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C12-N-01**: When the user confirms with F5 and the save succeeds, the system shall record the changes and show 'Changes committed to database'. (restates CCRM-REQ-F-114)
- **CCRM-C12-N-02**: While changes await confirmation, the system shall not save on any action other than F5 and shall keep waiting for confirmation. (restates CCRM-REQ-F-115)
- **CCRM-C12-N-03**: If the card cannot be locked, or the update fails, the system shall show 'Could not lock record for update' or 'Update of record failed' respectively, with 'Changes unsuccessful. Please try again'. (restates CCRM-REQ-F-116, CCRM-REQ-F-117)
- **CCRM-C12-N-04**: If someone else changed the card since it was shown, the system shall not save, shall show the card details again and shall say 'Record changed by some one else. Please review'. (restates CCRM-REQ-N-004)

## Requirements

### Requirement 1: CCRM-REQ-F-114 (business rule)

**Business need (CCRM-C12-N-01):** When the user confirms with F5 and the save succeeds, the system shall record the changes and show 'Changes committed to database'.

**As built today:** While changes are awaiting confirmation (state 'N'), when the user presses F5, the system shall rewrite the card record and, if the rewrite succeeds, set the state to committed ('C') and show 'Changes committed to database'.

#### Acceptance criteria

1. While changes are awaiting confirmation (state 'N'), when the user presses F5, the system shall rewrite the card record and, if the rewrite succeeds, set the state to committed ('C') and show 'Changes committed to database'. (rules CCRM-BR-135)
2. GIVEN State: 'N'; Key pressed: F5; Rewrite result: success WHEN the Card Update screen processes these inputs THEN Card is updated; state 'C'; message 'Changes committed to database'. (CCRM-C12-AC-01; CCRM-BR-135) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: CCRM-REQ-F-115 (legacy interaction)

**Business need (CCRM-C12-N-02):** While changes await confirmation, the system shall not save on any action other than F5 and shall keep waiting for confirmation.

**As built today:** While changes are awaiting confirmation (state 'N'), when the user presses Enter or any key other than F5, the system shall not save and keep waiting for confirmation.

#### Acceptance criteria

1. While changes are awaiting confirmation (state 'N'), when the user presses Enter or any key other than F5, the system shall not save and keep waiting for confirmation. (rules CCRM-BR-136)

### Requirement 3: CCRM-REQ-F-116 (error handling)

**Business need (CCRM-C12-N-03):** If the card cannot be locked, or the update fails, the system shall show 'Could not lock record for update' or 'Update of record failed' respectively, with 'Changes unsuccessful. Please try again'.

**As built today:** If the user confirms with F5 but the card record cannot be locked, then the system shall set the state to 'L' and show 'Could not lock record for update' with the information message 'Changes unsuccessful. Please try again'.

#### Acceptance criteria

1. If the user confirms with F5 but the card record cannot be locked, then the system shall set the state to 'L' and show 'Could not lock record for update' with the information message 'Changes unsuccessful. Please try again'. (rules CCRM-BR-137)
2. GIVEN State: 'N'; Key pressed: F5; Record lock: refused WHEN the Card Update screen processes these inputs THEN State 'L'; messages 'Could not lock record for update' and 'Changes unsuccessful. Please try again'. (CCRM-C12-AC-02; CCRM-BR-137) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: CCRM-REQ-F-117 (error handling)

**Business need (CCRM-C12-N-03):** If the card cannot be locked, or the update fails, the system shall show 'Could not lock record for update' or 'Update of record failed' respectively, with 'Changes unsuccessful. Please try again'.

**As built today:** If the user confirms with F5 and the record is locked but the rewrite fails, then the system shall set the state to 'F' and show 'Update of record failed' with the information message 'Changes unsuccessful. Please try again'.

#### Acceptance criteria

1. If the user confirms with F5 and the record is locked but the rewrite fails, then the system shall set the state to 'F' and show 'Update of record failed' with the information message 'Changes unsuccessful. Please try again'. (rules CCRM-BR-138)
2. GIVEN State: 'N'; Key pressed: F5; Rewrite result: error WHEN the record is locked but the rewrite fails, THE Card Update screen processes these inputs THEN State 'F'; messages 'Update of record failed' and 'Changes unsuccessful. Please try again'. (CCRM-C12-AC-03; CCRM-BR-138) *Legacy interaction: F5. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: CCRM-REQ-N-004 (legacy interaction)

**Business need (CCRM-C12-N-04):** If someone else changed the card since it was shown, the system shall not save, shall show the card details again and shall say 'Record changed by some one else. Please review'.

**As built today:** If the user confirms with F5 but the stored card was changed by someone else since it was shown, then the system shall not save, return to showing the card details (state 'S') and show 'Record changed by some one else. Please review'.

#### Acceptance criteria

1. If the user confirms with F5 but the stored card was changed by someone else since it was shown, then the system shall not save, return to showing the card details (state 'S') and show 'Record changed by some one else. Please review'. (rules CCRM-BR-139)

## Screens and components

### Update card (S-CARD-UPDATE)

Change a card's name on card, status or expiry month/year and save it safely: find the card (or arrive with it from the list or details), edit, review the checked changes, then save; a change by someone else since loading is caught. Tab order: account number, card number, Find card, name, status, expiry month, expiry year, Review changes, Save changes, Discard changes.

Prototype: `ui-reference/index.html#/S-CARD-UPDATE`. Replaces the legacy screens CCRDUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Save changes | button | Primary action, enabled only after Review changes passes and nothing has been edited since; any other action saves nothing and keeps the changes waiting. Locks and re-reads the card: if anyone else changed it since it was loaded, nothing is saved and the fresh values show with 'Record changed by some one else. Please review'. Success: 'Changes committed to database'. Lock failure: 'Could not lock record for update'; rewrite failure: 'Update of record failed'; both with 'Changes unsuccessful. Please try again'. |  |  | CCRM-REQ-F-114, CCRM-REQ-F-115, CCRM-REQ-F-116, CCRM-REQ-F-117, CCRM-REQ-N-004 |

Also in its journeys, with nothing of this capability: Credit cards (S-CARD-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-136 Save confirmed changes and map outcome: an unsupported key.
- CCRM-BR-139 Save confirmed changes and map outcome: an exit key.

## Data models

#### CSMSG02Y

File record of COCRDUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters |  |  |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters |  |  |  |
| ABEND-REASON |  | X(50) | text, 50 characters |  |  |  |
| ABEND-MSG |  | X(72) | text, 72 characters |  |  |  |

#### CVACT02Y

File record of COCRDUPC. Source: `app/cpy/CVACT02Y.cpy`.

Record `CARD-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| CARD-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| CARD-CVV-CD |  | 9(03) | unsigned integer, 3 digits (zoned decimal) |  |  |  |
| CARD-EMBOSSED-NAME |  | X(50) | text, 50 characters |  |  |  |
| CARD-EXPIRAION-DATE |  | X(10) | text, 10 characters |  |  |  |
| CARD-ACTIVE-STATUS |  | X(01) | text, 1 character |  |  |  |
| FILLER |  | X(59) | text, 59 characters |  |  |  |

- COCOM01Y (working storage of COCRDUPC): see data-contracts.md.
- COTTL01Y (working storage of COCRDUPC): see data-contracts.md.
- CSDAT01Y (working storage of COCRDUPC): see data-contracts.md.
- CSMSG01Y (working storage of COCRDUPC): see data-contracts.md.
- CSSTRPFY (working storage of COCRDUPC): see data-contracts.md.
- CSUSR01Y (working storage of COCRDUPC): see data-contracts.md.
- CVCRD01Y (working storage of COCRDUPC): see data-contracts.md.
- CVCUS01Y (working storage of COCRDUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-135 | Save confirmed changes and map outcome | business rule | WHEN changes are awaiting confirmation (state 'N') and the user presses F5, THE Card Update screen SHALL rewrite the card record and, if the rewrite succeeds, set the state to committed ('C') and show 'Changes committed to database'. | high | app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:413-419, app/cbl/COCRDUPC.cbl:434-475, app/cbl/COCRDUPC.cbl:517-528 |
| CCRM-BR-136 | Save confirmed changes and map outcome | legacy interaction | WHEN changes are awaiting confirmation (state 'N') and the user presses Enter or any key other than F5, THE Card Update screen SHALL not save and keep waiting for confirmation. | high | app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:413-419, app/cbl/COCRDUPC.cbl:434-475, app/cbl/COCRDUPC.cbl:517-528 |
| CCRM-BR-137 | Save confirmed changes and map outcome | error handling | WHEN the user confirms with F5 but the card record cannot be locked, THE Card Update screen SHALL set the state to 'L' and show 'Could not lock record for update' with the information message 'Changes unsuccessful. Please try again'. | high | app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:413-419, app/cbl/COCRDUPC.cbl:434-475, app/cbl/COCRDUPC.cbl:517-528 |
| CCRM-BR-138 | Save confirmed changes and map outcome | error handling | WHEN the user confirms with F5, the record is locked but the rewrite fails, THE Card Update screen SHALL set the state to 'F' and show 'Update of record failed' with the information message 'Changes unsuccessful. Please try again'. | high | app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:413-419, app/cbl/COCRDUPC.cbl:434-475, app/cbl/COCRDUPC.cbl:517-528 |
| CCRM-BR-139 | Save confirmed changes and map outcome | legacy interaction | WHEN the user confirms with F5 but the stored card was changed by someone else since it was shown, THE Card Update screen SHALL not save, return to showing the card details (state 'S') and show 'Record changed by some one else. Please review'. | high | app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:413-419, app/cbl/COCRDUPC.cbl:434-475, app/cbl/COCRDUPC.cbl:517-528 |

### Worked examples

- CCRM-BR-135: State = 'N'; Key pressed = F5; Rewrite result = success → Card is updated; state 'C'; message 'Changes committed to database'.
- CCRM-BR-136: State = 'N'; Key pressed = Enter → Nothing is saved; the screen still shows 'Changes validated.Press F5 to save'.
- CCRM-BR-137: State = 'N'; Key pressed = F5; Record lock = refused → State 'L'; messages 'Could not lock record for update' and 'Changes unsuccessful. Please try again'.
- CCRM-BR-138: State = 'N'; Key pressed = F5; Rewrite result = error → State 'F'; messages 'Update of record failed' and 'Changes unsuccessful. Please try again'.
- CCRM-BR-139: State = 'N'; Key pressed = F5; Stored record = changed by another user → Nothing saved; state 'S'; message 'Record changed by some one else. Please review'.

## Decision tables

#### Outcome of confirming changes (state 'N')

| Key pressed | Record locked | Stored card changed by someone else since shown | Rewrite succeeds | Save outcome | Rule |
|---|---|---|---|---|---|
| Enter or other key | - | - | - | Do not save; keep waiting for confirmation | CCRM-BR-136 |
| F5 | No | - | - | State 'L'; show 'Could not lock record for update' and 'Changes unsuccessful. Please try again' | CCRM-BR-137 |
| F5 | - | Yes | - | Do not save; state 'S'; show 'Record changed by some one else. Please review' | CCRM-BR-139 |
| F5 | Yes | No | Yes | State 'C'; show 'Changes committed to database' | CCRM-BR-135 |
| F5 | Yes | No | No | State 'F'; show 'Update of record failed' and 'Changes unsuccessful. Please try again' | CCRM-BR-138 |
| F5 | No | Yes | - | **Gap:** Both R19 (could not lock) and R21 (changed by someone else) apply; the rules do not say which outcome takes precedence. | |


## Design notes

None.

## Open questions

- SME-109: On the card update screen, should the operator be allowed to change the card's expiry day? (Card operations business owner) On CCRM-BR-135, CCRM-BR-139.
- SME-110: When the card update process reaches a state it does not recognise, what should the operator see, what diagnostic details should be recorded, and how should the system recover? (Application architecture) On CCRM-BR-135, CCRM-BR-139.
- SME-111: When a card update finds that someone else changed the card in the meantime, should the screen show the newly stored values or the operator's own entries? Which message should take priority? (Card operations business owner) On CCRM-BR-135, CCRM-BR-139.
- DEF-080: Is this intended? The decision paragraph has a branch for the committed state ('C') that resets the screen to show details and clears the account and card when there is no calling transaction, but it can never run: the main routine always handles 'C' (and 'L'/'F') before the decision paragraph is performed. (Subject-matter expert) On CCRM-BR-135, CCRM-BR-139.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (3 in all).
