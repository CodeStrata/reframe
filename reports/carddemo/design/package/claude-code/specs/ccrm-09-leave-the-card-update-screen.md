# Leave the card update screen (CCRM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Credit Card Record Management · Credit Card Record Management · runs as online · risk medium

## Introduction

Card operations users leave the card update screen and go back to where they came from: the card list, the calling screen, or the main menu. After a save has finished or failed, a user who came from the card list goes back to it on their next key. The card list must not keep the card that was selected.

**User story:** As a card operations user, I want to leave the card update screen and return to where I came from, so that I can carry on with my work once I have finished with a card.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C09-N-01**: When the user exits the card update screen, the system shall finish any pending work and return to the screen the user came from, or to the main menu when there is none. (restates CCRM-REQ-F-097)
- **CCRM-C09-N-02**: When the user came from the card list and the save has completed or failed, the system shall return to the card list on the user's next action without requiring exit. (restates CCRM-REQ-F-098)
- **CCRM-C09-N-03**: When returning to the card list, the system shall clear the selected account and card so the list does not keep the selection. (restates CCRM-REQ-F-099)

## Requirements

### Requirement 1: CCRM-REQ-F-097 (legacy interaction)

**Business need (CCRM-C09-N-01):** When the user exits the card update screen, the system shall finish any pending work and return to the screen the user came from, or to the main menu when there is none.

**As built today:** When the user presses PF3 on the card update screen, the system shall commit any pending work and return to the program the user came from, or to the main menu ('COMEN01C') when there is no calling program.

#### Acceptance criteria

1. When the user presses PF3 on the card update screen, the system shall commit any pending work and return to the program the user came from, or to the main menu ('COMEN01C') when there is no calling program. (rules CCRM-BR-118)

### Requirement 2: CCRM-REQ-F-098 (legacy interaction)

**Business need (CCRM-C09-N-02):** When the user came from the card list and the save has completed or failed, the system shall return to the card list on the user's next action without requiring exit.

**As built today:** When the user reached the card update screen from the card list ('COCRDLIC') and the update has been committed ('C') or has failed ('L' or 'F'), the system shall, on the user's next key, commit pending work and return to the card list without needing PF3.

#### Acceptance criteria

1. When the user reached the card update screen from the card list ('COCRDLIC') and the update has been committed ('C') or has failed ('L' or 'F'), the system shall, on the user's next key, commit pending work and return to the card list without needing PF3. (rules CCRM-BR-119)

### Requirement 3: CCRM-REQ-F-099 (design note)

**Business need (CCRM-C09-N-03):** When returning to the card list, the system shall clear the selected account and card so the list does not keep the selection.

**As built today:** When the card update screen is left while the previous screen was the card list ('COCRDLI'), the system shall clear the selected account and card number before returning, so the list does not keep the selection.

#### Acceptance criteria

1. When the card update screen is left while the previous screen was the card list ('COCRDLI'), the system shall clear the selected account and card number before returning, so the list does not keep the selection. (rules CCRM-BR-120)
2. GIVEN previous screen: 'COCRDLI'; selected account: 00000000001 WHEN the Card Update function processes these inputs THEN Account and card number are set to zeros before returning (CCRM-C09-AC-01; CCRM-BR-120) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### Update card (S-CARD-UPDATE)

Change a card's name on card, status or expiry month/year and save it safely: find the card (or arrive with it from the list or details), edit, review the checked changes, then save; a change by someone else since loading is caught. Tab order: account number, card number, Find card, name, status, expiry month, expiry year, Review changes, Save changes, Discard changes.

Prototype: `ui-reference/index.html#/S-CARD-UPDATE`. Replaces the legacy screens CCRDUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Back to card list | link | Returns to the card list; when the card was opened from the list, that is where the user lands after a save or failed save. Unsaved edits ask for confirmation first. |  | S-CARD-LIST | CCRM-REQ-F-097, CCRM-REQ-F-098, CCRM-REQ-F-099 |

Also in its journeys, with nothing of this capability: Credit cards (S-CARD-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-118 Exit navigation returns to the caller or the main menu: an exit key, session plumbing.
- CCRM-BR-119 Exit navigation returns to the caller or the main menu: session plumbing.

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
| CCRM-BR-118 | Exit navigation returns to the caller or the main menu | legacy interaction | WHEN the user presses PF3 on the card update screen, THE Card Update function SHALL commit any pending work and return to the program the user came from, or to the main menu ('COMEN01C') when there is no calling program. | medium | app/cbl/COCRDUPC.cbl:435-476, app/cbl/COCRDUPC.cbl:227-241, app/cbl/COCRDLIC.cbl:550-552 |
| CCRM-BR-119 | Exit navigation returns to the caller or the main menu | legacy interaction | WHEN the user reached the card update screen from the card list ('COCRDLIC') and the update has been committed ('C') or has failed ('L' or 'F'), THE Card Update function SHALL, on the user's next key, commit pending work and return to the card list without needing PF3. | medium | app/cbl/COCRDUPC.cbl:435-476, app/cbl/COCRDUPC.cbl:227-241, app/cbl/COCRDLIC.cbl:550-552 |
| CCRM-BR-120 | Exit navigation returns to the caller or the main menu | design note | WHEN the card update screen is left while the previous screen was the card list ('COCRDLI'), THE Card Update function SHALL clear the selected account and card number before returning, so the list does not keep the selection. | medium | app/cbl/COCRDUPC.cbl:435-476, app/cbl/COCRDUPC.cbl:227-241, app/cbl/COCRDLIC.cbl:550-552 |

### Worked examples

- CCRM-BR-118: key pressed = PF3; came from = 'COCRDLIC' → Control passes to the card list 'COCRDLIC'
- CCRM-BR-118: key pressed = PF3; came from = (none) → Control passes to the main menu 'COMEN01C'
- CCRM-BR-119: came from = 'COCRDLIC'; change action = 'C'; key pressed = Enter → Returns to the card list
- CCRM-BR-119: came from = 'COCRDLIC'; change action = 'L'; key pressed = Enter → Returns to the card list
- CCRM-BR-120: previous screen = 'COCRDLI'; selected account = 00000000001 → Account and card number are set to zeros before returning

## Decision tables

None.

## Design notes

- CCRM-BR-120: When navigating back to the card list, remove the selected account and card number from the navigation context passed to it.

## Open questions

- SME-108: When the operator leaves the card detail or card update screen, the user type is reset to regular user. Is this intended, or should the signed-on user's type (for example admin) be kept? (Security and access control) On CCRM-BR-120.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (1 in all).
