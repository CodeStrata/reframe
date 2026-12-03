# Design: Return to the main menu (CCRM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Card operations users leave the card list and return to the main menu. The menu must open fresh, as a first entry. No exit message is shown to the user.

Runs as online. Journeys: J09.

## Screens and components

No screens: it runs as online. Also in its journeys, with nothing of this capability: Credit cards (S-CARD-LIST).

## Data models

#### CVACT02Y

File record of COCRDLIC. Source: `app/cpy/CVACT02Y.cpy`.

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

- COCOM01Y (working storage of COCRDLIC): see data-contracts.md.
- COTTL01Y (working storage of COCRDLIC): see data-contracts.md.
- CSDAT01Y (working storage of COCRDLIC): see data-contracts.md.
- CSMSG01Y (working storage of COCRDLIC): see data-contracts.md.
- CSSTRPFY (working storage of COCRDLIC): see data-contracts.md.
- CSUSR01Y (working storage of COCRDLIC): see data-contracts.md.
- CVCRD01Y (working storage of COCRDLIC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-046 | Exit to main menu on F3 | legacy interaction | WHEN the user presses PF3 on the card list screen, THE card list SHALL transfer to the main menu program 'COMEN01C', passing the shared session data marked as a first entry from 'COCRDLIC'. | high | app/cbl/COCRDLIC.cbl:363-414, app/cbl/COCRDLIC.cbl:119-120, app/cbl/COCRDLIC.cbl:187-188, app/cpy/CSSTRPFY.cpy:38-39 |
| CCRM-BR-047 | Function key handling and exit to main menu | legacy interaction | WHEN the user presses PF3 to leave the card list, THE card list SHALL set the message 'PF03 PRESSED.EXITING', which is never displayed because the message is not passed to the main menu. | high | app/cbl/COCRDLIC.cbl:363-414, app/cbl/COCRDLIC.cbl:119-120, app/cbl/COCRDLIC.cbl:187-188, app/cpy/CSSTRPFY.cpy:38-39 |

### Worked examples

- CCRM-BR-046: Screen = Card list; Key = PF3 → The main menu (COMEN01C) is shown
- CCRM-BR-047: Key = PF3 → The main menu shows without 'PF03 PRESSED.EXITING'

## Decision tables

None.

## Design notes

None.

## Open questions

- SME-095: On the card list screen, when the operator selects a single card to view ('S') or update ('U'), which screen should open next, and what information should be passed to it? (Card operations business analyst) On CCRM-BR-046.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (0 in all).