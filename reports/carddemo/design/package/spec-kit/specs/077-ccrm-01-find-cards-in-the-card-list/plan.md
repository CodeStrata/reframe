# Implementation plan: Find cards in the card list (CCRM-C01)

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
| Credit cards | page | Opening the list from the navigation starts at page 1 with no saved positions |  |  | CCRM-REQ-F-010, CCRM-REQ-F-011, CCRM-REQ-F-012 |
| Filter cards | form | Account number and card number filters submitted together; entered values stay in the fields when the list is redisplayed, valid or not, and values carried from the previous screen are pre-filled |  |  | CCRM-REQ-F-014, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017, CCRM-REQ-F-018, CCRM-REQ-F-019 |
| Account number | text | Account number filter, 11 digits, optional; numeric keypad on touch; focused when the screen opens | Optional; blank or all zeros means no account filter. If supplied and not an 11-digit number: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER', shown under the field, which is marked invalid and focused; the list is not re-read. Enter all 11 digits or clear the field. |  | CCRM-REQ-F-002, CCRM-REQ-F-003, CCRM-REQ-F-004 |
| Card number | text | Card number filter, 16 digits, optional | Optional; blank or all zeros means no card number filter. If supplied and not a 16-digit number: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER', shown under the field, which is marked invalid; the list is not re-read (the account message leads the summary if both fail). Enter all 16 digits or clear the field. |  | CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007 |
| Apply filter | button | Checks both filters; when both are acceptable re-reads the list from page 1 with only the matching cards, otherwise keeps the list and shows the filter error |  |  | CCRM-REQ-F-001, CCRM-REQ-F-009, CCRM-REQ-F-013 |
| Clear filters | button | New: empties both filters and lists all cards from page 1 |  |  |  |
| Filter error | message | Error summary linking to the failing filter field(s); while a filter is invalid only this message shows, with no action guidance, and the row actions are disabled |  |  | CCRM-REQ-F-020, CCRM-REQ-F-022 |
| Cards | table | Columns Card number, Account number, Status (Active / Inactive), in card number order; pages of 7 rows (page size selectable) with Previous / Next and the page number. Previous is disabled on page 1 and Next on the last page, replacing the paging messages. With no account filter it lists cards from the whole card file for every signed-on user, as the legacy did. |  |  | CCRM-REQ-F-008, CCRM-REQ-N-001 |
| View | button | Row action on each card: opens that card's details. One action per row replaces typing S, so selecting more than one card ('PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE') or an invalid code ('INVALID ACTION CODE') can no longer happen. Disabled on empty rows and while a filter is invalid. |  | S-CARD-DETAIL |  |
| List status | message | Empty state 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' with a Clear filters action when nothing matches; on the last page a polite live-region note 'NO MORE RECORDS TO SHOW'. The guidance 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' is replaced by the visible View and Edit row actions. |  |  | CCRM-REQ-F-021 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Card list | link |  |  | S-CARD-LIST | CCRM-REQ-F-011 |

Also in its journeys, with nothing of this capability: Card details (S-CARD-DETAIL), Update card (S-CARD-UPDATE).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-009 Default listing from first card key: a paging key.
- CCRM-BR-017 Show carried card filter from caller: session plumbing.
- CCRM-BR-018 Blank card filter when none carried: session plumbing.
- CCRM-BR-019 Show carried account filter from caller: session plumbing.
- CCRM-BR-020 Blank account filter when none carried: session plumbing.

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

- CCRM-BR-010: Opening the list with no carried context creates a new browse session for the user with these defaults: regular user, page 1, and 'last page shown' set to false. Keep this browse state (page number, first and next-page cards, filters) per user session on the server, not in the page.

## Decision tables

#### Account filter on the card list

| Account filter entry | Card list behaviour | Rule |
|---|---|---|
| Blank or all zeros | No account filter applied | CCRM-BR-002 |
| Supplied but not 11 digits | Show 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER', entry in red with cursor, row selections locked, card list not read | CCRM-BR-003 |
| 11 digits | List only cards that belong to that account | CCRM-BR-004 |

#### Card number filter on the card list

| Card number filter entry | Card list behaviour | Rule |
|---|---|---|
| Blank or all zeros | No card number filter applied | CCRM-BR-005 |
| Supplied but not 16 digits | Entry in red, row selections locked, card list not read, 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless the account filter error is already shown | CCRM-BR-006 |
| 16 digits | List only the card with that number | CCRM-BR-007 |

