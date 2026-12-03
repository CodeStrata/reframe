# Start over after an update (CCRM-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Credit Card Record Management · Credit Card Record Management · runs as online · risk medium

## Introduction

Once a card update has been saved or has failed, the Update card screen resets so the card operations user can start the next piece of work cleanly. Users who came from the card list go back to the card list, and everyone else is asked for a new account and card number. The screen must never carry the previous account and card numbers into the next interaction, because a later change could then land on the wrong card.

**User story:** As a card operations user, I want the screen to reset after an update is committed or fails, so that I can start a new search or go back to the card list I came from.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C13-N-01**: The system shall, after a card update has been saved or has failed, clear the account and card numbers on the next interaction and ask a user who did not come from the card list for new search keys. (restates CCRM-REQ-F-118)
- **CCRM-C13-N-02**: The system shall, after a card update has been saved or has failed, clear the account and card numbers on the next interaction and return a user who came from the card list to that list. (restates CCRM-REQ-F-119)

## Requirements

### Requirement 1: CCRM-REQ-F-118 (business rule)

**Business need (CCRM-C13-N-01):** The system shall, after a card update has been saved or has failed, clear the account and card numbers on the next interaction and ask a user who did not come from the card list for new search keys.

**As built today:** When an update has been committed ('C') or has failed ('L' or 'F') and the user did not come from the card list screen, the system shall on the next interaction clear the account and card numbers and ask for fresh search keys.

#### Acceptance criteria

1. When an update has been committed ('C') or has failed ('L' or 'F') and the user did not come from the card list screen, the system shall on the next interaction clear the account and card numbers and ask for fresh search keys. (rules CCRM-BR-140)
2. GIVEN State: 'C'; Came from: main menu option 5; Key pressed: Enter WHEN the Card Update screen processes these inputs THEN Account and card fields are cleared and the user is asked to enter new search keys. (CCRM-C13-AC-01; CCRM-BR-140) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: CCRM-REQ-F-119 (business rule)

**Business need (CCRM-C13-N-02):** The system shall, after a card update has been saved or has failed, clear the account and card numbers on the next interaction and return a user who came from the card list to that list.

**As built today:** When an update has been committed ('C') or has failed ('L' or 'F') and the user came from the card list screen, the system shall on the next interaction clear the account and card numbers and return the user to the card list.

#### Acceptance criteria

1. When an update has been committed ('C') or has failed ('L' or 'F') and the user came from the card list screen, the system shall on the next interaction clear the account and card numbers and return the user to the card list. (rules CCRM-BR-141)
2. GIVEN State: 'C'; Came from: card list screen; Key pressed: Enter WHEN the Card Update screen processes these inputs THEN The user is returned to the card list program. (CCRM-C13-AC-02; CCRM-BR-141) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### Update card (S-CARD-UPDATE)

Change a card's name on card, status or expiry month/year and save it safely: find the card (or arrive with it from the list or details), edit, review the checked changes, then save; a change by someone else since loading is caught. Tab order: account number, card number, Find card, name, status, expiry month, expiry year, Review changes, Save changes, Discard changes.

Prototype: `ui-reference/index.html#/S-CARD-UPDATE`. Replaces the legacy screens CCRDUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Update another card | button | After a save or a failed save, clears the account and card numbers and the details for a fresh search (when the card was not opened from the card list) |  |  | CCRM-REQ-F-118 |
| Back to card list | link | Returns to the card list; when the card was opened from the list, that is where the user lands after a save or failed save. Unsaved edits ask for confirmation first. |  | S-CARD-LIST | CCRM-REQ-F-119 |

Also in its journeys, with nothing of this capability: Credit cards (S-CARD-LIST).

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
| CCRM-BR-140 | Restart search after completed or failed update | business rule | WHEN an update has been committed ('C') or has failed ('L' or 'F') and the user did not come from the card list screen, THE Card Update screen SHALL on the next interaction clear the account and card numbers and ask for fresh search keys. | high | app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:413-419, app/cbl/COCRDUPC.cbl:434-475, app/cbl/COCRDUPC.cbl:517-528 |
| CCRM-BR-141 | Restart search after completed or failed update | business rule | WHEN an update has been committed ('C') or has failed ('L' or 'F') and the user came from the card list screen, THE Card Update screen SHALL on the next interaction clear the account and card numbers and return the user to the card list. | high | app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:413-419, app/cbl/COCRDUPC.cbl:434-475, app/cbl/COCRDUPC.cbl:517-528 |

### Worked examples

- CCRM-BR-140: State = 'C'; Came from = main menu option 5; Key pressed = Enter → Account and card fields are cleared and the user is asked to enter new search keys.
- CCRM-BR-141: State = 'C'; Came from = card list screen; Key pressed = Enter → The user is returned to the card list program.

## Decision tables

None.

## Design notes

None.

## Open questions

- SME-109: On the card update screen, should the operator be allowed to change the card's expiry day? (Card operations business owner) On CCRM-BR-141.
- SME-110: When the card update process reaches a state it does not recognise, what should the operator see, what diagnostic details should be recorded, and how should the system recover? (Application architecture) On CCRM-BR-141.
- SME-111: When a card update finds that someone else changed the card in the meantime, should the screen show the newly stored values or the operator's own entries? Which message should take priority? (Card operations business owner) On CCRM-BR-141.
- DEF-080: Is this intended? The decision paragraph has a branch for the committed state ('C') that resets the screen to show details and clears the account and card when there is no calling transaction, but it can never run: the main routine always handles 'C' (and 'L'/'F') before the decision paragraph is performed. (Subject-matter expert) On CCRM-BR-140, CCRM-BR-141.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (2 in all).
