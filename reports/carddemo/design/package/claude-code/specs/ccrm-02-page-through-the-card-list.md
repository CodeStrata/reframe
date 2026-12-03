# Page through the card list (CCRM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Credit Card Record Management · Credit Card Record Management · runs as online · risk medium

## Introduction

Card operations users move forward and back through the filtered card list 7 cards at a time. Paging must never skip or repeat a matching card. It must clearly tell the user when there are no more pages, no previous pages, or no cards at all for the search.

**User story:** As a card operations user, I want to page forward and backward through the card list, 7 cards at a time, so that I can browse all cards that match my search.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C02-N-01**: When the user asks for the next page and one exists, the system shall show the next up to 7 matching cards and advance the page number, and shall know whether a further page exists. (restates CCRM-REQ-F-023, CCRM-REQ-F-024)
- **CCRM-C02-N-02**: When the user asks for the previous page and the current page is not page 1, the system shall show the 7 matching cards that come before the current page, in card number order, and reduce the page number. (restates CCRM-REQ-F-028, CCRM-REQ-F-029, CCRM-REQ-F-030)
- **CCRM-C02-N-03**: When the last matching card has been shown, the system shall say 'NO MORE RECORDS TO SHOW' if no other message applies. The first time the user pages forward on the last page it shall show 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD', and after that 'NO MORE PAGES TO DISPLAY'. Any other action shall start this warning over. (restates CCRM-REQ-F-025, CCRM-REQ-F-026, CCRM-REQ-F-032, CCRM-REQ-F-033, CCRM-REQ-F-034)
- **CCRM-C02-N-04**: When no card matches the search, the system shall show 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.'. (restates CCRM-REQ-F-027)
- **CCRM-C02-N-05**: When the user asks for the previous page while on page 1, the system shall keep showing the current page and say 'NO PREVIOUS PAGES TO DISPLAY'. (restates CCRM-REQ-F-031)

## Requirements

### Requirement 1: CCRM-REQ-F-023 (legacy interaction)

**Business need (CCRM-C02-N-01):** When the user asks for the next page and one exists, the system shall show the next up to 7 matching cards and advance the page number, and shall know whether a further page exists.

**As built today:** When the user presses PF8 and a next page exists (next-page indicator 'Y'), the system shall add one to the page number, read the card file forward starting at the card saved as the start of the next page, and display the page.

#### Acceptance criteria

1. When the user presses PF8 and a next page exists (next-page indicator 'Y'), the system shall add one to the page number, read the card file forward starting at the card saved as the start of the next page, and display the page. (rules CCRM-BR-024)

### Requirement 2: CCRM-REQ-F-024 (business rule)

**Business need (CCRM-C02-N-01):** When the user asks for the next page and one exists, the system shall show the next up to 7 matching cards and advance the page number, and shall know whether a further page exists.

**As built today:** When 7 rows have been filled, the system shall stop filling the page, read one more card record and, if one exists, mark that a next page exists and save that card as the start of the next page, without checking it against the filters.

#### Acceptance criteria

1. When 7 rows have been filled, the system shall stop filling the page, read one more card record and, if one exists, mark that a next page exists and save that card as the start of the next page, without checking it against the filters. (rules CCRM-BR-025)
2. GIVEN Matching cards: 9; Page: 1 WHEN the card list processes these inputs THEN Rows show cards 1-7, the 8th card is read ahead and saved as the start of page 2, and the next page indicator is 'Y'. (CCRM-C02-AC-01; CCRM-BR-025)

### Requirement 3: CCRM-REQ-F-025 (formatting)

**Business need (CCRM-C02-N-03):** When the last matching card has been shown, the system shall say 'NO MORE RECORDS TO SHOW' if no other message applies. The first time the user pages forward on the last page it shall show 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD', and after that 'NO MORE PAGES TO DISPLAY'. Any other action shall start this warning over.

**As built today:** When the page is full and the read-ahead finds no further card record, the system shall mark that no next page exists and, if no other message is set, show 'NO MORE RECORDS TO SHOW'.

#### Acceptance criteria

1. When the page is full and the read-ahead finds no further card record, the system shall mark that no next page exists and, if no other message is set, show 'NO MORE RECORDS TO SHOW'. (rules CCRM-BR-026)
2. GIVEN Matching cards: 7; Page: 1 WHEN the card list processes these inputs THEN Rows 1-7 are filled, no next page exists, and 'NO MORE RECORDS TO SHOW' is shown. (CCRM-C02-AC-02; CCRM-BR-026)

### Requirement 4: CCRM-REQ-F-026 (formatting)

**Business need (CCRM-C02-N-03):** When the last matching card has been shown, the system shall say 'NO MORE RECORDS TO SHOW' if no other message applies. The first time the user pages forward on the last page it shall show 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD', and after that 'NO MORE PAGES TO DISPLAY'. Any other action shall start this warning over.

**As built today:** When the end of the card file is reached before 7 rows are filled, the system shall stop reading, mark that no next page exists and, if no other message is set, show 'NO MORE RECORDS TO SHOW'.

#### Acceptance criteria

1. When the end of the card file is reached before 7 rows are filled, the system shall stop reading, mark that no next page exists and, if no other message is set, show 'NO MORE RECORDS TO SHOW'. (rules CCRM-BR-027)
2. GIVEN Matching cards: 9; Page: 1; Key pressed: PF8 WHEN the card list processes these inputs THEN Page 2 shows cards 8-9, the next page indicator is cleared and 'NO MORE RECORDS TO SHOW' is shown. (CCRM-C02-AC-03; CCRM-BR-027)

### Requirement 5: CCRM-REQ-F-027 (formatting)

**Business need (CCRM-C02-N-04):** When no card matches the search, the system shall show 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.'.

**As built today:** When the end of the card file is reached on page 1 with no rows filled, the system shall show 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' instead of 'NO MORE RECORDS TO SHOW'.

#### Acceptance criteria

1. When the end of the card file is reached on page 1 with no rows filled, the system shall show 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' instead of 'NO MORE RECORDS TO SHOW'. (rules CCRM-BR-028)
2. GIVEN Card number filter: 4111111111111111; Card on file: none with that number WHEN the card list processes these inputs THEN No rows are shown and the message 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' appears. (CCRM-C02-AC-04; CCRM-BR-028)

### Requirement 6: CCRM-REQ-F-028 (legacy interaction)

**Business need (CCRM-C02-N-02):** When the user asks for the previous page and the current page is not page 1, the system shall show the 7 matching cards that come before the current page, in card number order, and reduce the page number.

**As built today:** When the user presses PF7 and the current page is not page 1, the system shall reduce the page number by one, read the card file backward from the first card currently shown, and display the page.

#### Acceptance criteria

1. When the user presses PF7 and the current page is not page 1, the system shall reduce the page number by one, read the card file backward from the first card currently shown, and display the page. (rules CCRM-BR-029)

### Requirement 7: CCRM-REQ-F-029 (design note)

**Business need (CCRM-C02-N-02):** When the user asks for the previous page and the current page is not page 1, the system shall show the 7 matching cards that come before the current page, in card number order, and reduce the page number.

**As built today:** When paging backward, the system shall clear the 7 rows, position at the current page's first card and step past it, mark that a next page exists, and keep that card as the start of the next page.

#### Acceptance criteria

1. When paging backward, the system shall clear the 7 rows, position at the current page's first card and step past it, mark that a next page exists, and keep that card as the start of the next page. (rules CCRM-BR-030)
2. GIVEN Current page first card: 4111000000000008; Key pressed: PF7 WHEN the card list processes these inputs THEN Card 4111000000000008 is not shown on the new page; the next page indicator is 'Y' and PF8 returns to the page starting at 4111000000000008. (CCRM-C02-AC-05; CCRM-BR-030) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: CCRM-REQ-F-030 (business rule)

**Business need (CCRM-C02-N-02):** When the user asks for the previous page and the current page is not page 1, the system shall show the 7 matching cards that come before the current page, in card number order, and reduce the page number.

**As built today:** When reading backward, the system shall skip cards that fail the account or card number filter and place matching cards into rows 7 down to 1, stopping when row 1 is filled and saving that card as the new page's first card.

#### Acceptance criteria

1. When reading backward, the system shall skip cards that fail the account or card number filter and place matching cards into rows 7 down to 1, stopping when row 1 is filled and saving that card as the new page's first card. (rules CCRM-BR-031)
2. GIVEN Current page: 2; First card shown: 4111000000000008; Key pressed: PF7 WHEN the card list processes these inputs THEN Rows 7 down to 1 hold the 7 matching cards before 4111000000000008, so page 1 is shown in card number order. (CCRM-C02-AC-06; CCRM-BR-031)

### Requirement 9: CCRM-REQ-F-031 (legacy interaction)

**Business need (CCRM-C02-N-05):** When the user asks for the previous page while on page 1, the system shall keep showing the current page and say 'NO PREVIOUS PAGES TO DISPLAY'.

**As built today:** When the user presses PF7 on page 1 and there is no input error, the system shall re-read the list forward from the first card currently shown, redisplay it, and show 'NO PREVIOUS PAGES TO DISPLAY'.

#### Acceptance criteria

1. When the user presses PF7 on page 1 and there is no input error, the system shall re-read the list forward from the first card currently shown, redisplay it, and show 'NO PREVIOUS PAGES TO DISPLAY'. (rules CCRM-BR-032, CCRM-BR-033)

### Requirement 10: CCRM-REQ-F-032 (legacy interaction)

**Business need (CCRM-C02-N-03):** When the last matching card has been shown, the system shall say 'NO MORE RECORDS TO SHOW' if no other message applies. The first time the user pages forward on the last page it shall show 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD', and after that 'NO MORE PAGES TO DISPLAY'. Any other action shall start this warning over.

**As built today:** When the user presses PF8 on the last page for the first time, the system shall show the guidance 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' and record that the last page has been shown.

#### Acceptance criteria

1. When the user presses PF8 on the last page for the first time, the system shall show the guidance 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' and record that the last page has been shown. (rules CCRM-BR-034)

### Requirement 11: CCRM-REQ-F-033 (legacy interaction)

**Business need (CCRM-C02-N-03):** When the last matching card has been shown, the system shall say 'NO MORE RECORDS TO SHOW' if no other message applies. The first time the user pages forward on the last page it shall show 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD', and after that 'NO MORE PAGES TO DISPLAY'. Any other action shall start this warning over.

**As built today:** When the user presses PF8 again on the last page after it has already been shown, the system shall show 'NO MORE PAGES TO DISPLAY'.

#### Acceptance criteria

1. When the user presses PF8 again on the last page after it has already been shown, the system shall show 'NO MORE PAGES TO DISPLAY'. (rules CCRM-BR-035)

### Requirement 12: CCRM-REQ-F-034 (design note)

**Business need (CCRM-C02-N-03):** When the last matching card has been shown, the system shall say 'NO MORE RECORDS TO SHOW' if no other message applies. The first time the user pages forward on the last page it shall show 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD', and after that 'NO MORE PAGES TO DISPLAY'. Any other action shall start this warning over.

**As built today:** When the user presses any key other than PF8 (page down), the system shall record that the last page has not yet been shown, so the end-of-list warning starts over.

#### Acceptance criteria

1. When the user presses any key other than PF8 (page down), the system shall record that the last page has not yet been shown, so the end-of-list warning starts over. (rules CCRM-BR-036, CCRM-BR-037)
2. GIVEN Key: Enter; Last page shown before: yes WHEN the Card List paging processes these inputs THEN Last page is marked as not shown; a later PF8 at the end shows the guidance first, not 'NO MORE PAGES TO DISPLAY'. (CCRM-C02-AC-07; CCRM-BR-036) *Legacy interaction: PF8. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key: PF8; Last page shown before: yes WHEN the Card List paging processes these inputs THEN The last-page mark is kept. (CCRM-C02-AC-08; CCRM-BR-036) *Legacy interaction: PF8. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Key: Enter; Last page shown: yes WHEN the card list processes these inputs THEN Last page shown is reset to not shown (CCRM-C02-AC-09; CCRM-BR-037) *Legacy interaction: PF8. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### Credit cards (S-CARD-LIST)

Find a card: filter all cards by account number and/or card number, page through the matches in a table, and open a card to view or edit it straight from its row. Tab order: account filter, card number filter, Apply filter, Clear filters, table rows, pager.

Prototype: `ui-reference/index.html#/S-CARD-LIST`. Replaces the legacy screens CCRDLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Cards | table | Columns Card number, Account number, Status (Active / Inactive), in card number order; pages of 7 rows (page size selectable) with Previous / Next and the page number. Previous is disabled on page 1 and Next on the last page, replacing the paging messages. With no account filter it lists cards from the whole card file for every signed-on user, as the legacy did. |  |  | CCRM-REQ-F-023, CCRM-REQ-F-024, CCRM-REQ-F-028, CCRM-REQ-F-029, CCRM-REQ-F-030, CCRM-REQ-F-034 |
| List status | message | Empty state 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' with a Clear filters action when nothing matches; on the last page a polite live-region note 'NO MORE RECORDS TO SHOW'. The guidance 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' is replaced by the visible View and Edit row actions. |  |  | CCRM-REQ-F-025, CCRM-REQ-F-026, CCRM-REQ-F-027 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-024 Page down to next card page: a paging key.
- CCRM-BR-029 Page up to previous card page: a paging key.
- CCRM-BR-032 Page up on first page rereads first page: a paging key.
- CCRM-BR-033 Choose list screen messages: a paging key.
- CCRM-BR-034 Choose list screen messages: a paging key.
- CCRM-BR-035 Choose list screen messages: a paging key.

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
| CCRM-BR-024 | Page down to next card page | legacy interaction | WHEN the user presses PF8 and a next page exists (next-page indicator 'Y'), THE card list SHALL add one to the page number, read the card file forward starting at the card saved as the start of the next page, and display the page. | high | app/cbl/COCRDLIC.cbl:486-497, app/cbl/COCRDLIC.cbl:1123-1263, app/cbl/COCRDLIC.cbl:1382-1411, app/cbl/COCRDLIC.cbl:117-122 |
| CCRM-BR-025 | Stop at full page and confirm next page | business rule | WHEN 7 rows have been filled, THE card list SHALL stop filling the page, read one more card record and, if one exists, mark that a next page exists and save that card as the start of the next page, without checking it against the filters. | high | app/cbl/COCRDLIC.cbl:486-497, app/cbl/COCRDLIC.cbl:1123-1263, app/cbl/COCRDLIC.cbl:1382-1411, app/cbl/COCRDLIC.cbl:117-122 |
| CCRM-BR-026 | Flag last page on look-ahead end | formatting | WHEN the page is full and the read-ahead finds no further card record, THE card list SHALL mark that no next page exists and, if no other message is set, show 'NO MORE RECORDS TO SHOW'. | high | app/cbl/COCRDLIC.cbl:486-497, app/cbl/COCRDLIC.cbl:1123-1263, app/cbl/COCRDLIC.cbl:1382-1411, app/cbl/COCRDLIC.cbl:117-122 |
| CCRM-BR-027 | Report end of card data and empty search | formatting | WHEN the end of the card file is reached before 7 rows are filled, THE card list SHALL stop reading, mark that no next page exists and, if no other message is set, show 'NO MORE RECORDS TO SHOW'. | high | app/cbl/COCRDLIC.cbl:486-497, app/cbl/COCRDLIC.cbl:1123-1263, app/cbl/COCRDLIC.cbl:1382-1411, app/cbl/COCRDLIC.cbl:117-122 |
| CCRM-BR-028 | Report end of card data and empty search | formatting | WHEN the end of the card file is reached on page 1 with no rows filled, THE card list SHALL show 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' instead of 'NO MORE RECORDS TO SHOW'. | high | app/cbl/COCRDLIC.cbl:486-497, app/cbl/COCRDLIC.cbl:1123-1263, app/cbl/COCRDLIC.cbl:1382-1411, app/cbl/COCRDLIC.cbl:117-122 |
| CCRM-BR-029 | Page up to previous card page | legacy interaction | WHEN the user presses PF7 and the current page is not page 1, THE card list SHALL reduce the page number by one, read the card file backward from the first card currently shown, and display the page. | high | app/cbl/COCRDLIC.cbl:439-454, app/cbl/COCRDLIC.cbl:501-513, app/cbl/COCRDLIC.cbl:1264-1380, app/cbl/COCRDLIC.cbl:895-903 |
| CCRM-BR-030 | Position backward browse at page anchor | design note | WHEN paging backward, THE card list SHALL clear the 7 rows, position at the current page's first card and step past it, mark that a next page exists, and keep that card as the start of the next page. | high | app/cbl/COCRDLIC.cbl:439-454, app/cbl/COCRDLIC.cbl:501-513, app/cbl/COCRDLIC.cbl:1264-1380, app/cbl/COCRDLIC.cbl:895-903 |
| CCRM-BR-031 | Fill page rows in reverse order | business rule | WHEN reading backward, THE card list SHALL skip cards that fail the account or card number filter and place matching cards into rows 7 down to 1, stopping when row 1 is filled and saving that card as the new page's first card. | high | app/cbl/COCRDLIC.cbl:439-454, app/cbl/COCRDLIC.cbl:501-513, app/cbl/COCRDLIC.cbl:1264-1380, app/cbl/COCRDLIC.cbl:895-903 |
| CCRM-BR-032 | Page up on first page rereads first page | legacy interaction | WHEN the user presses PF7 on page 1 and there is no input error, THE card list SHALL re-read the list forward from the first card currently shown, redisplay it, and show 'NO PREVIOUS PAGES TO DISPLAY'. | high | app/cbl/COCRDLIC.cbl:439-454, app/cbl/COCRDLIC.cbl:501-513, app/cbl/COCRDLIC.cbl:1264-1380, app/cbl/COCRDLIC.cbl:895-903 |
| CCRM-BR-033 | Choose list screen messages | legacy interaction | WHEN the user presses PF7 and the list is on page 1, THE Card List screen SHALL show 'NO PREVIOUS PAGES TO DISPLAY'. | medium | app/cbl/COCRDLIC.cbl:895-930, app/cbl/COCRDLIC.cbl:665-671, app/cbl/COCRDLIC.cbl:112-122, app/cbl/COCRDLIC.cbl:1233-1245 |
| CCRM-BR-034 | Choose list screen messages | legacy interaction | WHEN the user presses PF8 on the last page for the first time, THE Card List screen SHALL show the guidance 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' and record that the last page has been shown. | medium | app/cbl/COCRDLIC.cbl:895-930, app/cbl/COCRDLIC.cbl:665-671, app/cbl/COCRDLIC.cbl:112-122, app/cbl/COCRDLIC.cbl:1233-1245 |
| CCRM-BR-035 | Choose list screen messages | legacy interaction | WHEN the user presses PF8 again on the last page after it has already been shown, THE Card List screen SHALL show 'NO MORE PAGES TO DISPLAY'. | medium | app/cbl/COCRDLIC.cbl:895-930, app/cbl/COCRDLIC.cbl:665-671, app/cbl/COCRDLIC.cbl:112-122, app/cbl/COCRDLIC.cbl:1233-1245 |
| CCRM-BR-036 | Reset last-page indicator unless paging down | design note | WHEN the user presses any key other than PF8 (page down), THE Card List paging SHALL record that the last page has not yet been shown, so the end-of-list warning starts over. | medium | app/cbl/COCRDLIC.cbl:407-414, app/cbl/COCRDLIC.cbl:905-916 |
| CCRM-BR-037 | Function key handling and exit to main menu | design note | WHEN the user presses any key other than PF8, THE card list SHALL reset its marker that the last page has been shown. | high | app/cbl/COCRDLIC.cbl:363-414, app/cbl/COCRDLIC.cbl:119-120, app/cbl/COCRDLIC.cbl:187-188, app/cpy/CSSTRPFY.cpy:38-39 |

### Worked examples

- CCRM-BR-024: Key pressed = PF8; Current page = 1; Next page indicator = 'Y' → Page number becomes 2 and the list is read forward from the card saved as the start of page 2.
- CCRM-BR-025: Matching cards = 9; Page = 1 → Rows show cards 1-7, the 8th card is read ahead and saved as the start of page 2, and the next page indicator is 'Y'.
- CCRM-BR-026: Matching cards = 7; Page = 1 → Rows 1-7 are filled, no next page exists, and 'NO MORE RECORDS TO SHOW' is shown.
- CCRM-BR-027: Matching cards = 9; Page = 1; Key pressed = PF8 → Page 2 shows cards 8-9, the next page indicator is cleared and 'NO MORE RECORDS TO SHOW' is shown.
- CCRM-BR-028: Card number filter = 4111111111111111; Card on file = none with that number → No rows are shown and the message 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' appears.
- CCRM-BR-029: Key pressed = PF7; Current page = 2; First card shown = 4111000000000008 → Page number becomes 1 and the list is read backward from card 4111000000000008.
- CCRM-BR-030: Current page first card = 4111000000000008; Key pressed = PF7 → Card 4111000000000008 is not shown on the new page; the next page indicator is 'Y' and PF8 returns to the page starting at 4111000000000008.
- CCRM-BR-031: Current page = 2; First card shown = 4111000000000008; Key pressed = PF7 → Rows 7 down to 1 hold the 7 matching cards before 4111000000000008, so page 1 is shown in card number order.
- CCRM-BR-032: Key pressed = PF7; Current page = 1 → Page 1 is shown again with the message 'NO PREVIOUS PAGES TO DISPLAY'.
- CCRM-BR-033: Page = 1; Key = PF7 → Page 1 is shown again with 'NO PREVIOUS PAGES TO DISPLAY'.
- CCRM-BR-034: Page = last page; Key = PF8 (first time) → Same page shown with 'NO MORE RECORDS TO SHOW' and 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD'.
- CCRM-BR-035: Page = last page; Key = PF8 (second time in a row) → 'NO MORE PAGES TO DISPLAY' is shown.
- CCRM-BR-036: Key = Enter; Last page shown before = yes → Last page is marked as not shown; a later PF8 at the end shows the guidance first, not 'NO MORE PAGES TO DISPLAY'.
- CCRM-BR-036: Key = PF8; Last page shown before = yes → The last-page mark is kept.
- CCRM-BR-037: Key = Enter; Last page shown = yes → Last page shown is reset to not shown

## Decision tables

#### Paging keys on the card list

| Key pressed | Current page | Next page exists | Last page already shown | Paging result | Rule |
|---|---|---|---|---|---|
| PF8 | Any | Yes ('Y') | - | Add one to page number, read forward from the saved start of the next page, display the page | CCRM-BR-024 |
| PF8 | Last page | No | No | Show 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' and record that the last page has been shown | CCRM-BR-034 |
| PF8 | Last page | No | Yes | Show 'NO MORE PAGES TO DISPLAY' | CCRM-BR-035 |
| PF7 | Page 1 | - | - | Re-read forward from the first card shown, redisplay, show 'NO PREVIOUS PAGES TO DISPLAY' | CCRM-BR-032 |
| PF7 | Not page 1 | - | - | Reduce page number by one, read backward from the first card shown, display the page | CCRM-BR-029 |


## Design notes

- CCRM-BR-030: Page backward with a keyset query: read cards whose number is below the current page's first card, in descending card number order, applying the filters, until 7 match. Show them in ascending order. Remember the current page's first card as the start of the next page and mark that a next page exists.
- CCRM-BR-036: Keep a per-session 'last page shown' flag. Every request other than next page sets it to false, so the two-step end-of-list warning starts over.
- CCRM-BR-037: This is the same reset as the 'last page shown' flag: clear it on every list action except next page. One flag in the browse session serves both rules.

## Open questions

- SME-097: When the operator pages back on the card list and fewer than 7 earlier matching cards exist, what should the screen show? Options include a partial page, the first page refilled from the start of the file, or a message (and if so, which message). (Card operations business owner) On CCRM-BR-036, CCRM-BR-024, CCRM-BR-025, CCRM-BR-026, CCRM-BR-028, CCRM-BR-029, CCRM-BR-030, CCRM-BR-031, CCRM-BR-032.
- SME-098: Please confirm this card list rule: when paging forward, each card that matches the account and card number filters fills the next row with its card number, account and active status, and cards that do not match are skipped without using a row. (Card operations business analyst) On CCRM-BR-036, CCRM-BR-024, CCRM-BR-025, CCRM-BR-026, CCRM-BR-028, CCRM-BR-029, CCRM-BR-030, CCRM-BR-031, CCRM-BR-032.
- SME-101: When paging forward on the card list, the next page starts with the last card of the previous page, and the 'more pages' indicator ignores the filters. Is this intended? (Card operations business owner) On CCRM-BR-027.
- DEF-019: Is this intended? The read-ahead card that sets 'next page exists' is not checked against the account or card filter. When a filter is applied, page 1 can show exactly 7 matching cards and still offer a next page. PF8 then shows an empty page 2 with 'NO MORE RECORDS TO SHOW'. Separately, the page number holds one digit, so it wraps after page 9. (Subject-matter expert) On CCRM-BR-024, CCRM-BR-025, CCRM-BR-026, CCRM-BR-027, CCRM-BR-028.
- DEF-020: Is this intended? Reaching the start of the card file during a backward read is handled as a file error. The user sees 'File Error: READ on CARDDAT returned RESP ...', the upper rows stay blank, and the first-card key is not updated. This can happen when cards are added or removed between pages, or when there are fewer than 7 matching cards before the current page. (Subject-matter expert) On CCRM-BR-029, CCRM-BR-030, CCRM-BR-031, CCRM-BR-032.
- DEF-145: Is this intended? After PF7 from page 2 the page number is decreased to 1 before the message is chosen, so a successful page-back to page 1 shows 'NO PREVIOUS PAGES TO DISPLAY'; also the WHEN OTHER branch of the message choice can never run because the info message is always blank at that point. (Subject-matter expert) On CCRM-BR-035.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).
