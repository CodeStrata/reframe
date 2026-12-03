# Requirements: Page through the card list (CCRM-C02)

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
