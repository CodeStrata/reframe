# Design: Find cards in the card list (CCRM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Card operations users list credit cards seven to a page in card number order and narrow the list to one account (11-digit account number) or one card (16-digit card number). The list must never show a card that fails a valid filter, and must never run a search on a filter that fails its check. It must say plainly which filter is wrong. Today any signed-on user who leaves the account filter empty sees cards from every account. The program's own header promises to limit regular users to their own account, so the owner must decide which behaviour is wanted.

Runs as online. Journeys: J09, J10, J12.

## Screens and components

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
| CCRM-BR-001 | Filter cards by account and card number | business rule | WHEN a card is read for the list, THE Card List Filtering SHALL exclude the card when a valid account filter or a valid card number filter does not match it, and include it otherwise | medium | app/cbl/COCRDLIC.cbl:1382-1383,1385-1394,1396-1405, app/cbl/COCRDLIC.cbl:1382-1411 |
| CCRM-BR-002 | Validate account filter entry | business rule | WHEN the account filter is blank or all zeros, THE card list SHALL apply no account filter. | high | app/cbl/COCRDLIC.cbl:1003-1034, app/cpy/CVCRD01Y.cpy:34-36, app/bms/COCRDLI.bms:89-92, app/cbl/COCRDLIC.cbl:418-438 |
| CCRM-BR-003 | Validate account filter entry | business rule | WHEN the account filter is supplied but is not 11 digits (for example letters, or fewer digits), THE card list SHALL show 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER', show the entry in red with the cursor on it, lock the row selections and not read the card list. | high | app/cbl/COCRDLIC.cbl:1003-1034, app/cpy/CVCRD01Y.cpy:34-36, app/bms/COCRDLI.bms:89-92, app/cbl/COCRDLIC.cbl:418-438 |
| CCRM-BR-004 | Validate account filter entry | business rule | WHEN the account filter is 11 digits, THE card list SHALL list only cards that belong to that account. | high | app/cbl/COCRDLIC.cbl:1003-1034, app/cpy/CVCRD01Y.cpy:34-36, app/bms/COCRDLI.bms:89-92, app/cbl/COCRDLIC.cbl:418-438 |
| CCRM-BR-005 | Validate card number filter entry | business rule | WHEN the card number filter is blank or all zeros, THE card list SHALL apply no card number filter. | high | app/cbl/COCRDLIC.cbl:1036-1071, app/cpy/CVCRD01Y.cpy:37-39, app/bms/COCRDLI.bms:101-104, app/cbl/COCRDLIC.cbl:418-438 |
| CCRM-BR-006 | Validate card number filter entry | business rule | WHEN the card number filter is supplied but is not 16 digits, THE card list SHALL show the entry in red, lock the row selections, not read the card list, and show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless the account filter error is already shown. | high | app/cbl/COCRDLIC.cbl:1036-1071, app/cpy/CVCRD01Y.cpy:37-39, app/bms/COCRDLI.bms:101-104, app/cbl/COCRDLIC.cbl:418-438 |
| CCRM-BR-007 | Validate card number filter entry | business rule | WHEN the card number filter is 16 digits, THE card list SHALL list only the card with that number. | high | app/cbl/COCRDLIC.cbl:1036-1071, app/cpy/CVCRD01Y.cpy:37-39, app/bms/COCRDLI.bms:101-104, app/cbl/COCRDLIC.cbl:418-438 |
| CCRM-BR-008 | Load matching card into next page row | business rule | WHEN reading the card list forward, THE card list SHALL skip cards that fail the account or card number filter and fill up to 7 rows, in card number order, with each card's number, account number and active status, setting the page number to 1 if it was 0. | high | app/cbl/COCRDLIC.cbl:486-497, app/cbl/COCRDLIC.cbl:1123-1263, app/cbl/COCRDLIC.cbl:1382-1411, app/cbl/COCRDLIC.cbl:117-122 |
| CCRM-BR-009 | Default listing from first card key | legacy interaction | WHEN no specific action applies (for example first display from the menu, Enter without a card selected, or PF8 when no further page exists), THE Card List SHALL re-read up to 7 matching cards starting from the first card of the current page (from the start of the card file on first display) and show them. | medium | app/cbl/COCRDLIC.cbl:572-583, app/cbl/COCRDLIC.cbl:336-343, app/cbl/COCRDLIC.cbl:1123-1143 |
| CCRM-BR-010 | Establish list session context on entry | design note | WHEN the card list is started with no data passed to it, THE card list SHALL start a new session as a regular user, on the first page, with the last page marked as not shown. | high | app/cbl/COCRDLIC.cbl:315-343, app/cbl/COCRDLIC.cbl:458-482, app/cbl/COCRDLIC.cbl:572-582, app/cbl/COCRDLIC.cbl:1382-1409 |
| CCRM-BR-011 | Establish list session context on entry | business rule | WHEN the card list is entered for the first time from another program, such as the main menu, THE card list SHALL discard its saved page positions, return to page 1 with the last page marked as not shown, and show the first 7 cards with no filter applied. | high | app/cbl/COCRDLIC.cbl:315-343, app/cbl/COCRDLIC.cbl:458-482, app/cbl/COCRDLIC.cbl:572-582, app/cbl/COCRDLIC.cbl:1382-1409 |
| CCRM-BR-012 | Restart list for new arrivals | business rule | WHEN PF3 arrives from another program (for example, returning from the card detail screen) or another program re-enters the card list, THE card list SHALL clear all shared session data, mark the user as a regular user, and show the first page of cards. | high | app/cbl/COCRDLIC.cbl:315-343, app/cbl/COCRDLIC.cbl:458-482, app/cbl/COCRDLIC.cbl:572-582, app/cbl/COCRDLIC.cbl:1382-1409 |
| CCRM-BR-013 | Header-documented admin/non-admin card visibility is not enforced | business rule | WHEN any signed-on user, administrator or regular user, opens the credit card list and leaves the account filter blank, spaces or zero, THE card list screen SHALL list cards from the whole card file without restricting them to the user's own account, because it never checks the user type (the header comment promises that restriction). | medium | app/cbl/COCRDLIC.cbl:1-7, app/cbl/COCRDLIC.cbl:1003-1011, app/cbl/COCRDLIC.cbl:1385-1396, app/cbl/COCRDLIC.cbl:315-322 |
| CCRM-BR-014 | Redisplay list after input errors | error handling | WHEN the user's input has an error, THE Card List SHALL redisplay the list screen with the error message, re-reading the cards only when both the account and card filters are acceptable. | medium | app/cbl/COCRDLIC.cbl:418-438, app/cbl/COCRDLIC.cbl:1003-1025, app/cbl/COCRDLIC.cbl:1084-1113 |
| CCRM-BR-015 | Echo entered card filter on redisplay | formatting | WHEN the card list is redisplayed after the user's own input (not a first entry and not a fresh entry from the main menu 'COMEN01C') and the card number filter was entered, valid or not, THE Card List screen SHALL show the entered card number back in the card filter field, editable and returned with the next input. | medium | app/cbl/COCRDLIC.cbl:837-843, app/cbl/COCRDLIC.cbl:856-860, app/cbl/COCRDLIC.cbl:1036-1066 |
| CCRM-BR-016 | Echo entered account filter on redisplay | formatting | WHEN the card list is redisplayed after the user's own input (not a first entry and not a fresh entry from the main menu 'COMEN01C') and the account filter was entered, valid or not, THE Card List screen SHALL show the entered account number back in the account filter field, editable and returned with the next input. | medium | app/cbl/COCRDLIC.cbl:837-848, app/cbl/COCRDLIC.cbl:1003-1029 |
| CCRM-BR-017 | Show carried card filter from caller | legacy interaction | WHEN the card list is shown without a card filter having been entered on this screen (not a first entry and not a fresh entry from the main menu 'COMEN01C') and a card number was passed in from the calling program, THE Card List screen SHALL show that card number in the card filter field, editable. | medium | app/cbl/COCRDLIC.cbl:837-843, app/cbl/COCRDLIC.cbl:856-868 |
| CCRM-BR-018 | Blank card filter when none carried | legacy interaction | WHEN the card list is shown without a card filter entered (not a first entry and not a fresh entry from the main menu 'COMEN01C') and no card number is carried from the calling program, THE Card List screen SHALL leave the card filter field empty. | medium | app/cbl/COCRDLIC.cbl:856-862, app/cbl/COCRDLIC.cbl:1042-1047 |
| CCRM-BR-019 | Show carried account filter from caller | legacy interaction | WHEN the card list is shown without an account filter entered on this screen (not a first entry and not a fresh entry from the main menu 'COMEN01C') and an account number was passed in from the calling program, THE Card List screen SHALL show that account number in the account filter field, editable. | medium | app/cbl/COCRDLIC.cbl:837-854 |
| CCRM-BR-020 | Blank account filter when none carried | legacy interaction | WHEN the card list is shown without an account filter entered (not a first entry and not a fresh entry from the main menu 'COMEN01C') and no account number is carried from the calling program, THE Card List screen SHALL leave the account filter field empty. | medium | app/cbl/COCRDLIC.cbl:844-850, app/cbl/COCRDLIC.cbl:1007-1012 |
| CCRM-BR-021 | Choose list screen messages | formatting | WHEN the account or card filter is invalid, THE Card List screen SHALL show only the filter error message and no action guidance. | medium | app/cbl/COCRDLIC.cbl:895-930, app/cbl/COCRDLIC.cbl:665-671, app/cbl/COCRDLIC.cbl:112-122, app/cbl/COCRDLIC.cbl:1233-1245 |
| CCRM-BR-022 | Choose list screen messages | formatting | WHEN none of the above applies, THE Card List screen SHALL show the guidance 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD', unless the search found no cards ('NO RECORDS FOUND FOR THIS SEARCH CONDITION.'), when no guidance is shown. | medium | app/cbl/COCRDLIC.cbl:895-930, app/cbl/COCRDLIC.cbl:665-671, app/cbl/COCRDLIC.cbl:112-122, app/cbl/COCRDLIC.cbl:1233-1245 |
| CCRM-BR-023 | Selection rows protected when empty or after filter error | formatting | WHEN a row of the card list has no card, or the account or card filter entered was invalid, THE Card List screen SHALL protect that row's selection field so nothing can be typed in it. | medium | app/cbl/COCRDLIC.cbl:748-832, app/cbl/COCRDLIC.cbl:1017-1020, app/cbl/COCRDLIC.cbl:1052-1055, app/cbl/COCRDLIC.cbl:1084-1113 |

### Worked examples

- CCRM-BR-001: Account filter entered = 00000000011; Card's account id = 00000000022 → The card is left out of the list.
- CCRM-BR-001: Account filter entered = 00000000011; Card number filter entered = 4111111111111111; Card's account id = 00000000011; Card's number = 4111111111111111 → The card is shown in the list.
- CCRM-BR-001: Account filter = (blank); Card number filter = (blank) → Every card read is shown in the list.
- CCRM-BR-002: Account filter = 00000000000 → Cards of all accounts are listed
- CCRM-BR-003: Account filter = ABC12345678 → Message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'; field red; selections locked; the list is not refreshed
- CCRM-BR-003: Account filter = 12345 → Rejected with the same message
- CCRM-BR-004: Account filter = 00000000001 → Only cards of account 00000000001 are listed
- CCRM-BR-005: Card filter = blank → Cards are not filtered by card number
- CCRM-BR-006: Account filter = 00000000001; Card filter = 4111-1111-1111 → Message 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'; card field red; selections locked
- CCRM-BR-006: Account filter = ABC; Card filter = XYZ → Message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'; both fields red
- CCRM-BR-007: Card filter = 4111111111111111 → Only card 4111111111111111 is listed
- CCRM-BR-008: Account filter = 00000000011; Cards on file = 3 cards for account 00000000011, 5 for other accounts → Rows 1-3 show the 3 cards of account 00000000011; the other cards are skipped.
- CCRM-BR-009: Entry = Option 'Credit Card List' from main menu → The first 7 cards in the card file are listed, page 1.
- CCRM-BR-009: Current page first card = 4111000000000015; Key = Enter; Selection = none → The same page is shown again starting at card 4111000000000015.
- CCRM-BR-010: Transaction = CCLI started directly; Data passed = none → The first page of cards is shown
- CCRM-BR-011: Coming from = COMEN01C, menu option 3 'Credit Card List'; Previously viewed page = 3 → Page 1 is shown with the first 7 cards in the file
- CCRM-BR-012: Coming from = COCRDSLC (card detail); Key = PF3 → The card list restarts at page 1 with the first 7 cards
- CCRM-BR-013: User type = 'U' (regular user); Account in session = 00000000123; Account filter entered = (blank) → The list shows cards for every account in the card file, not only account 00000000123
- CCRM-BR-013: User type = 'U' (regular user); Account filter entered = 00000000456 → The list shows only the cards for account 00000000456, even though it is not the user's account
- CCRM-BR-014: Selections = 'S' on row 1 and 'U' on row 3 → Cards are re-read and the list is redisplayed with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'.
- CCRM-BR-014: Account filter typed = 12AB → Cards are not re-read; the screen is redisplayed with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'.
- CCRM-BR-015: Card filter typed = 4111000000000003; Key = Enter → The card filter field still shows 4111000000000003 on the redisplayed list.
- CCRM-BR-015: Card filter typed = 41X1; Key = Enter → The card filter field shows 41X1 again (in red, with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER').
- CCRM-BR-016: Account filter typed = 00000000123; Key = Enter → The account filter field still shows 00000000123 on the redisplayed list.
- CCRM-BR-016: Account filter typed = 12AB; Key = Enter → The account filter field shows 12AB again, in red, with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'.
- CCRM-BR-017: Passed card number = 4111000000000003; Card filter typed = none → The card filter field shows 4111000000000003.
- CCRM-BR-018: Card filter typed = blank; Key = Enter → The card filter field is empty on the redisplayed list.
- CCRM-BR-019: Passed account = 00000000123; Account filter typed = none → The account filter field shows 00000000123.
- CCRM-BR-020: Account filter typed = blank; Key = Enter → The account filter field is empty on the redisplayed list.
- CCRM-BR-021: Card filter typed = ABC → 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' is shown; no 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD'.
- CCRM-BR-022: Key = Enter; Cards found = 5 → 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' is shown.
- CCRM-BR-022: Account filter = 99999999999; Cards found = 0 → 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' is shown with no guidance.
- CCRM-BR-023: Cards on page = 4 → Selection fields of rows 5-7 are protected; rows 1-4 accept input.
- CCRM-BR-023: Card filter typed = ABC → All selection fields are protected.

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


## Design notes

- CCRM-BR-010: Opening the list with no carried context creates a new browse session for the user with these defaults: regular user, page 1, and 'last page shown' set to false. Keep this browse state (page number, first and next-page cards, filters) per user session on the server, not in the page.

## Open questions

- SME-095: On the card list screen, when the operator selects a single card to view ('S') or update ('U'), which screen should open next, and what information should be passed to it? (Card operations business analyst) On CCRM-BR-011, CCRM-BR-012.
- SME-096: The card list filter messages ask for an 11-digit account number and a 16-digit card number, but the screen only checks that the entries are numeric. Should the digit length be enforced? (Card operations business analyst) On CCRM-BR-014, CCRM-BR-004, CCRM-BR-007.
- SME-097: When the operator pages back on the card list and fewer than 7 earlier matching cards exist, what should the screen show? Options include a partial page, the first page refilled from the start of the file, or a message (and if so, which message). (Card operations business owner) On CCRM-BR-001, CCRM-BR-009, CCRM-BR-008.
- SME-098: Please confirm this card list rule: when paging forward, each card that matches the account and card number filters fills the next row with its card number, account and active status, and cards that do not match are skipped without using a row. (Card operations business analyst) On CCRM-BR-001, CCRM-BR-009, CCRM-BR-008.
- SME-099: On the card list, should non-admin users see only the cards on their own accounts, as the program's description says? Should the screen keep the caller's user type instead of resetting it to regular user? (Security and access control) On CCRM-BR-013.
- SME-100: How important is the card list filtering by account number and/or card number? Is it critical to the system's core purpose, or costly if it is wrong? (Card operations business owner) On CCRM-BR-001.
- SME-101: When paging forward on the card list, the next page starts with the last card of the previous page, and the 'more pages' indicator ignores the filters. Is this intended? (Card operations business owner) On CCRM-BR-008.
- SME-102: On the card list, the first selection row is handled slightly differently from rows 2 to 7 (screen attribute and cursor). Is this an accident, and should row 1 behave exactly like the other rows? (Application subject-matter expert) On CCRM-BR-023.
- DEF-019: Is this intended? The read-ahead card that sets 'next page exists' is not checked against the account or card filter. When a filter is applied, page 1 can show exactly 7 matching cards and still offer a next page. PF8 then shows an empty page 2 with 'NO MORE RECORDS TO SHOW'. Separately, the page number holds one digit, so it wraps after page 9. (Subject-matter expert) On CCRM-BR-008.
- DEF-078: Is this intended? Returning to the card list with PF3 from another program clears the whole shared session area, including the signed-on user ID, and forces the user type to regular user. An administrator who comes back to the list loses their identity and admin status. (Subject-matter expert) On CCRM-BR-011, CCRM-BR-012.
- DEF-143: Is this intended? On a selection error the re-read starts from a blank browse key (the key is cleared on every entry and this branch does not set it to the page's first card), so the list jumps back to the first matching cards in the file while the page number stays unchanged. (Subject-matter expert) On CCRM-BR-014.
- DEF-145: Is this intended? After PF7 from page 2 the page number is decreased to 1 before the message is chosen, so a successful page-back to page 1 shows 'NO PREVIOUS PAGES TO DISPLAY'; also the WHEN OTHER branch of the message choice can never run because the info message is always blank at that point. (Subject-matter expert) On CCRM-BR-022.
- DEF-178: Is this intended? Row 1 is handled differently from rows 2-7: it is protected with a different attribute, gets a '*' marker when blank, and never receives the cursor on error; and a stray 'I' after row 4's protect statement also moves the attribute into the loop counter. (Subject-matter expert) On CCRM-BR-023.
- DEF-183: Is this intended? The header says non-admin users should see only the cards of the account in their session, but the program never checks the user type. A blank filter lists every card, and any account number typed in is accepted, so a regular user can see other customers' cards. (Subject-matter expert) On CCRM-BR-013.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (28 in all).