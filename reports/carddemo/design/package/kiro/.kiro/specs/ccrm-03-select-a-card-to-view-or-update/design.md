# Design: Select a card to view or update (CCRM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

From the card list, card operations users mark exactly one card with 'S' to view its details or 'U' to update it, and the system opens that card for the right account. It must never open a card when more than one row is marked, when a row has an action code other than 'S' or 'U', or when a filter is invalid.

Runs as online. Journeys: J10, J12.

## Screens and components

### Credit cards (S-CARD-LIST)

Find a card: filter all cards by account number and/or card number, page through the matches in a table, and open a card to view or edit it straight from its row. Tab order: account filter, card number filter, Apply filter, Clear filters, table rows, pager.

Prototype: `ui-reference/index.html#/S-CARD-LIST`. Replaces the legacy screens CCRDLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Apply filter | button | Checks both filters; when both are acceptable re-reads the list from page 1 with only the matching cards, otherwise keeps the list and shows the filter error |  |  | CCRM-REQ-F-041 |
| Filter error | message | Error summary linking to the failing filter field(s); while a filter is invalid only this message shows, with no action guidance, and the row actions are disabled |  |  | CCRM-REQ-F-040 |
| View | button | Row action on each card: opens that card's details. One action per row replaces typing S, so selecting more than one card ('PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE') or an invalid code ('INVALID ACTION CODE') can no longer happen. Disabled on empty rows and while a filter is invalid. |  | S-CARD-DETAIL | CCRM-REQ-F-035, CCRM-REQ-F-037, CCRM-REQ-F-038, CCRM-REQ-F-039 |
| Edit | button | Row action on each card: opens the card for update with its details loaded; replaces typing U. Disabled on empty rows and while a filter is invalid. |  | S-CARD-UPDATE | CCRM-REQ-F-036, CCRM-REQ-F-037, CCRM-REQ-F-038 |

Also in its journeys, with nothing of this capability: Card details (S-CARD-DETAIL), Update card (S-CARD-UPDATE).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-038 Routing of selected card to detail view or update program: an exit key.
- CCRM-BR-040 Routing of selected card to detail view or update program: an exit key.
- CCRM-BR-045 Function key handling and exit to main menu: an unsupported key, a paging key.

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
| CCRM-BR-038 | Routing of selected card to detail view or update program | legacy interaction | WHEN the user presses Enter on the card list with no input errors and exactly one row marked 'S', THE Card List SHALL transfer to the card detail program 'COCRDSLC', passing that row's account number and card number. | medium | app/cbl/COCRDLIC.cbl:514-569, app/cbl/COCRDLIC.cbl:195-210, app/cbl/COCRDLIC.cbl:1073-1115, app/cbl/COCRDLIC.cbl:252-260 |
| CCRM-BR-039 | Validate each row action code | business rule | WHEN exactly one card row is marked 'S' (view) or 'U' (update), blank rows are ignored and no error was found, THE card list SHALL take that row as the selected card. | high | app/cbl/COCRDLIC.cbl:1073-1121, app/cbl/COCRDLIC.cbl:72-88, app/cbl/COCRDLIC.cbl:123-126, app/cbl/COCRDLIC.cbl:418-438 |
| CCRM-BR-040 | Routing of selected card to detail view or update program | legacy interaction | WHEN the user presses Enter on the card list with no input errors and exactly one row marked 'U', THE Card List SHALL transfer to the card update program 'COCRDUPC', passing that row's account number and card number. | medium | app/cbl/COCRDLIC.cbl:514-569, app/cbl/COCRDLIC.cbl:195-210, app/cbl/COCRDLIC.cbl:1073-1115, app/cbl/COCRDLIC.cbl:252-260 |
| CCRM-BR-041 | Reject multiple row selections | business rule | WHEN both filters are valid and more than one card row is marked 'S' or 'U', THE card list SHALL reject the request with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE', show every marked row in red, transfer to no other screen and redisplay the list. | high | app/cbl/COCRDLIC.cbl:1073-1121, app/cbl/COCRDLIC.cbl:72-88, app/cbl/COCRDLIC.cbl:123-126, app/cbl/COCRDLIC.cbl:418-438 |
| CCRM-BR-042 | Validate each row action code | business rule | WHEN both filters are valid and a card row holds an action code other than 'S', 'U' or blank, THE card list SHALL show that row in red and reject the request with 'INVALID ACTION CODE', unless another error message is already set. | high | app/cbl/COCRDLIC.cbl:1073-1121, app/cbl/COCRDLIC.cbl:72-88, app/cbl/COCRDLIC.cbl:123-126, app/cbl/COCRDLIC.cbl:418-438 |
| CCRM-BR-043 | Selection rows protected when empty or after filter error | formatting | WHEN a row with a card had a selection error (more than one row selected, or a code other than 'S' or 'U'), THE Card List screen SHALL show that row's selection field in red and keep it enterable. | medium | app/cbl/COCRDLIC.cbl:748-832, app/cbl/COCRDLIC.cbl:1017-1020, app/cbl/COCRDLIC.cbl:1052-1055, app/cbl/COCRDLIC.cbl:1084-1113 |
| CCRM-BR-044 | Reject multiple row selections | business rule | WHEN the account or card filter has failed its check, THE card list SHALL skip checking the row action codes. | high | app/cbl/COCRDLIC.cbl:1073-1121, app/cbl/COCRDLIC.cbl:72-88, app/cbl/COCRDLIC.cbl:123-126, app/cbl/COCRDLIC.cbl:418-438 |
| CCRM-BR-045 | Function key handling and exit to main menu | legacy interaction | WHEN the user presses any key other than Enter, PF3, PF7 or PF8 on the card list (for example PF5), THE card list SHALL treat it as Enter. | high | app/cbl/COCRDLIC.cbl:363-414, app/cbl/COCRDLIC.cbl:119-120, app/cbl/COCRDLIC.cbl:187-188, app/cpy/CSSTRPFY.cpy:38-39 |

### Worked examples

- CCRM-BR-038: Row 3 = account 00000000123, card 4111000000000003; Row 3 selection = S; Key = Enter → Control passes to 'COCRDSLC' with account 00000000123 and card 4111000000000003.
- CCRM-BR-039: Row 4 action = S; Other rows = blank → Row 4 is the selected card and its details are opened
- CCRM-BR-040: Row 3 = account 00000000123, card 4111000000000003; Row 3 selection = U; Key = Enter → Control passes to 'COCRDUPC' with account 00000000123 and card 4111000000000003.
- CCRM-BR-041: Row 2 action = S; Row 5 action = U; Key = Enter → Message 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'; rows 2 and 5 shown in red; the list stays on screen
- CCRM-BR-042: Row 3 action = X; Key = Enter → Row 3 shown in red with message 'INVALID ACTION CODE'; no transfer
- CCRM-BR-042: Row 1 action = S; Row 2 action = U; Row 4 action = X → Message stays 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'; rows 1, 2 and 4 shown in red
- CCRM-BR-043: Row 3 selection = X → Row 3 selection is red with 'INVALID ACTION CODE'; the cursor is placed on it.
- CCRM-BR-043: Row 1 selection = S; Row 2 selection = U → Rows 1 and 2 selection fields are red with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'.
- CCRM-BR-044: Account filter = ABC12345678; Row 2 action = S; Row 5 action = U → Only 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' is shown; the selections are not checked
- CCRM-BR-045: Key = PF5 → Handled as Enter: the list for the current filters is redisplayed

## Decision tables

#### Row selection on Enter

| Filters valid | Rows marked 'S' or 'U' | Any row with a code other than 'S', 'U' or blank | Result | Rule |
|---|---|---|---|---|
| No | - | - | Row action codes are not checked | CCRM-BR-044 |
| Yes | More than one | - | Reject with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE', marked rows in red, redisplay the list | CCRM-BR-041 |
| Yes | - | Yes | Row in red, reject with 'INVALID ACTION CODE' unless another error message is already set | CCRM-BR-042 |
| Yes | Exactly one 'S' | No | Transfer to card detail program 'COCRDSLC' with the row's account and card numbers | CCRM-BR-038 |
| Yes | Exactly one 'U' | No | Transfer to card update program 'COCRDUPC' with the row's account and card numbers | CCRM-BR-040 |
| Yes | None | No | Re-read and show up to 7 matching cards from the first card of the current page |  |


## Design notes

None.

## Open questions

- SME-096: The card list filter messages ask for an 11-digit account number and a 16-digit card number, but the screen only checks that the entries are numeric. Should the digit length be enforced? (Card operations business analyst) On CCRM-BR-042, CCRM-BR-044.
- SME-102: On the card list, the first selection row is handled slightly differently from rows 2 to 7 (screen attribute and cursor). Is this an accident, and should row 1 behave exactly like the other rows? (Application subject-matter expert) On CCRM-BR-043.
- DEF-178: Is this intended? Row 1 is handled differently from rows 2-7: it is protected with a different attribute, gets a '*' marker when blank, and never receives the cursor on error; and a stray 'I' after row 4's protect statement also moves the attribute into the loop counter. (Subject-matter expert) On CCRM-BR-043.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).