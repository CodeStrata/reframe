# Implementation plan: Select a card to view or update (CCRM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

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

## Data model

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

## Design notes

None.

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

