# Requirements: Find cards in the card list (CCRM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Credit Card Record Management · Credit Card Record Management · runs as online · risk high

## Introduction

Card operations users list credit cards seven to a page in card number order and narrow the list to one account (11-digit account number) or one card (16-digit card number). The list must never show a card that fails a valid filter, and must never run a search on a filter that fails its check. It must say plainly which filter is wrong. Today any signed-on user who leaves the account filter empty sees cards from every account. The program's own header promises to limit regular users to their own account, so the owner must decide which behaviour is wanted.

**User story:** As a card operations user, I want to list credit cards and narrow the list by account number or card number, so that I can find the card record I need to work on.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C01-N-01**: The system shall list cards in card number order, up to 7 per page, showing each card's number, account number and active status, starting from the first card when the list is first opened. (restates CCRM-REQ-F-008, CCRM-REQ-F-009)
- **CCRM-C01-N-02**: The system shall let the user limit the list to the cards of one account by entering an 11-digit account number, and shall apply no account filter when the entry is blank or all zeros. (restates CCRM-REQ-F-001, CCRM-REQ-F-002, CCRM-REQ-F-004)
- **CCRM-C01-N-03**: The system shall let the user limit the list to one card by entering a 16-digit card number, and shall apply no card filter when the entry is blank or all zeros. (restates CCRM-REQ-F-001, CCRM-REQ-F-005, CCRM-REQ-F-007)
- **CCRM-C01-N-04**: If an account filter is entered that is not an 11-digit number, the system shall not search, shall highlight the entry with the cursor on it and shall show 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' with no other guidance. (restates CCRM-REQ-F-003, CCRM-REQ-F-013, CCRM-REQ-F-020)
- **CCRM-C01-N-05**: If a card filter is entered that is not a 16-digit number, the system shall not search, shall highlight the entry and shall show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless the account filter error is already shown, with no other guidance. (restates CCRM-REQ-F-006, CCRM-REQ-F-013, CCRM-REQ-F-020)
- **CCRM-C01-N-06**: The system shall keep the account and card filters the user entered, valid or not, on screen for correction, and shall prefill them with the account or card number passed in from the screen the user came from when the user has entered none. (restates CCRM-REQ-F-014, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017, CCRM-REQ-F-018, CCRM-REQ-F-019)
- **CCRM-C01-N-07**: When the user opens the card list fresh, whether from the main menu, with no prior context or returning from another screen, the system shall start a new regular-user browse on page 1 with no filters and the first 7 cards shown. (restates CCRM-REQ-F-010, CCRM-REQ-F-011, CCRM-REQ-F-012)
- **CCRM-C01-N-08**: The system shall show the guidance 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' when no other message applies, and no guidance when the search found no cards. (restates CCRM-REQ-F-021)
- **CCRM-C01-N-09**: The system shall let the user mark a row for action only when that row holds a card and the filters entered are valid. (restates CCRM-REQ-F-022)
- **CCRM-C01-N-10**: When no account filter is given, the system shall list cards from all accounts to any signed-on user, administrator or regular. The legacy design promised a restriction to the user's own account but never applied it, so the owner must confirm which behaviour is wanted. (restates CCRM-REQ-N-001)

## Requirements

### Requirement 1: CCRM-REQ-F-001 (business rule)

**Business need (CCRM-C01-N-02, CCRM-C01-N-03):** The system shall let the user limit the list to the cards of one account by entering an 11-digit account number, and shall apply no account filter when the entry is blank or all zeros. The system shall let the user limit the list to one card by entering a 16-digit card number, and shall apply no card filter when the entry is blank or all zeros.

**As built today:** When a card is read for the list, the system shall exclude the card if a valid account filter or a valid card number filter does not match it, and include it otherwise.

#### Acceptance criteria

1. When a card is read for the list, the system shall exclude the card if a valid account filter or a valid card number filter does not match it, and include it otherwise. (rules CCRM-BR-001)
2. GIVEN Account filter entered: 00000000011; Card's account id: 00000000022 WHEN the Card List Filtering processes these inputs THEN The card is left out of the list. (CCRM-C01-AC-01; CCRM-BR-001)
3. GIVEN Account filter entered: 00000000011; Card number filter entered: 4111111111111111; Card's account id: 00000000011; Card's number: 4111111111111111 WHEN the Card List Filtering processes these inputs THEN The card is shown in the list. (CCRM-C01-AC-02; CCRM-BR-001)
4. GIVEN Account filter: (blank); Card number filter: (blank) WHEN the Card List Filtering processes these inputs THEN Every card read is shown in the list. (CCRM-C01-AC-03; CCRM-BR-001)

### Requirement 2: CCRM-REQ-F-002 (business rule)

**Business need (CCRM-C01-N-02):** The system shall let the user limit the list to the cards of one account by entering an 11-digit account number, and shall apply no account filter when the entry is blank or all zeros.

**As built today:** When the account filter is blank or all zeros, the system shall apply no account filter.

#### Acceptance criteria

1. When the account filter is blank or all zeros, the system shall apply no account filter. (rules CCRM-BR-002)
2. GIVEN Account filter: 00000000000 WHEN the card list processes these inputs THEN Cards of all accounts are listed (CCRM-C01-AC-04; CCRM-BR-002)

### Requirement 3: CCRM-REQ-F-003 (business rule)

**Business need (CCRM-C01-N-04):** If an account filter is entered that is not an 11-digit number, the system shall not search, shall highlight the entry with the cursor on it and shall show 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' with no other guidance.

**As built today:** If the account filter is supplied but is not 11 digits (for example letters, or fewer digits), then the system shall show 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER', show the entry in red with the cursor on it, lock the row selections and not read the card list.

#### Acceptance criteria

1. If the account filter is supplied but is not 11 digits (for example letters, or fewer digits), then the system shall show 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER', show the entry in red with the cursor on it, lock the row selections and not read the card list. (rules CCRM-BR-003)
2. GIVEN Account filter: ABC12345678 WHEN the card list processes these inputs THEN Message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'; field red; selections locked; the list is not refreshed (CCRM-C01-AC-05; CCRM-BR-003) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account filter: 12345 WHEN the card list processes these inputs THEN Rejected with the same message (CCRM-C01-AC-06; CCRM-BR-003) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: CCRM-REQ-F-004 (business rule)

**Business need (CCRM-C01-N-02):** The system shall let the user limit the list to the cards of one account by entering an 11-digit account number, and shall apply no account filter when the entry is blank or all zeros.

**As built today:** When the account filter is 11 digits, the system shall list only cards that belong to that account.

#### Acceptance criteria

1. When the account filter is 11 digits, the system shall list only cards that belong to that account. (rules CCRM-BR-004)
2. GIVEN Account filter: 00000000001 WHEN the card list processes these inputs THEN Only cards of account 00000000001 are listed (CCRM-C01-AC-07; CCRM-BR-004)

### Requirement 5: CCRM-REQ-F-005 (business rule)

**Business need (CCRM-C01-N-03):** The system shall let the user limit the list to one card by entering a 16-digit card number, and shall apply no card filter when the entry is blank or all zeros.

**As built today:** When the card number filter is blank or all zeros, the system shall apply no card number filter.

#### Acceptance criteria

1. When the card number filter is blank or all zeros, the system shall apply no card number filter. (rules CCRM-BR-005)
2. GIVEN Card filter: blank WHEN the card list processes these inputs THEN Cards are not filtered by card number (CCRM-C01-AC-08; CCRM-BR-005)

### Requirement 6: CCRM-REQ-F-006 (business rule)

**Business need (CCRM-C01-N-05):** If a card filter is entered that is not a 16-digit number, the system shall not search, shall highlight the entry and shall show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless the account filter error is already shown, with no other guidance.

**As built today:** If the card number filter is supplied but is not 16 digits, then the system shall show the entry in red, lock the row selections, not read the card list, and show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless the account filter error is already shown.

#### Acceptance criteria

1. If the card number filter is supplied but is not 16 digits, then the system shall show the entry in red, lock the row selections, not read the card list, and show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless the account filter error is already shown. (rules CCRM-BR-006)
2. GIVEN Account filter: 00000000001; Card filter: 4111-1111-1111 WHEN the card list processes these inputs THEN Message 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'; card field red; selections locked (CCRM-C01-AC-09; CCRM-BR-006)
3. GIVEN Account filter: ABC; Card filter: XYZ WHEN the card list processes these inputs THEN Message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'; both fields red (CCRM-C01-AC-10; CCRM-BR-006)

### Requirement 7: CCRM-REQ-F-007 (business rule)

**Business need (CCRM-C01-N-03):** The system shall let the user limit the list to one card by entering a 16-digit card number, and shall apply no card filter when the entry is blank or all zeros.

**As built today:** When the card number filter is 16 digits, the system shall list only the card with that number.

#### Acceptance criteria

1. When the card number filter is 16 digits, the system shall list only the card with that number. (rules CCRM-BR-007)
2. GIVEN Card filter: 4111111111111111 WHEN the card list processes these inputs THEN Only card 4111111111111111 is listed (CCRM-C01-AC-11; CCRM-BR-007)

### Requirement 8: CCRM-REQ-F-008 (business rule)

**Business need (CCRM-C01-N-01):** The system shall list cards in card number order, up to 7 per page, showing each card's number, account number and active status, starting from the first card when the list is first opened.

**As built today:** When reading the card list forward, the system shall skip cards that fail the account or card number filter and fill up to 7 rows, in card number order, with each card's number, account number and active status, setting the page number to 1 if it was 0.

#### Acceptance criteria

1. When reading the card list forward, the system shall skip cards that fail the account or card number filter and fill up to 7 rows, in card number order, with each card's number, account number and active status, setting the page number to 1 if it was 0. (rules CCRM-BR-008)
2. GIVEN Account filter: 00000000011; Cards on file: 3 cards for account 00000000011, 5 for other accounts WHEN the card list processes these inputs THEN Rows 1-3 show the 3 cards of account 00000000011; the other cards are skipped. (CCRM-C01-AC-12; CCRM-BR-008)

### Requirement 9: CCRM-REQ-F-009 (legacy interaction)

**Business need (CCRM-C01-N-01):** The system shall list cards in card number order, up to 7 per page, showing each card's number, account number and active status, starting from the first card when the list is first opened.

**As built today:** When no specific action applies (for example first display from the menu, Enter without a card selected, or PF8 when no further page exists), the system shall re-read up to 7 matching cards starting from the first card of the current page (from the start of the card file on first display) and show them.

#### Acceptance criteria

1. When no specific action applies (for example first display from the menu, Enter without a card selected, or PF8 when no further page exists), the system shall re-read up to 7 matching cards starting from the first card of the current page (from the start of the card file on first display) and show them. (rules CCRM-BR-009)

### Requirement 10: CCRM-REQ-F-010 (design note)

**Business need (CCRM-C01-N-07):** When the user opens the card list fresh, whether from the main menu, with no prior context or returning from another screen, the system shall start a new regular-user browse on page 1 with no filters and the first 7 cards shown.

**As built today:** When the card list is started with no data passed to it, the system shall start a new session as a regular user, on the first page, with the last page marked as not shown.

#### Acceptance criteria

1. When the card list is started with no data passed to it, the system shall start a new session as a regular user, on the first page, with the last page marked as not shown. (rules CCRM-BR-010)
2. GIVEN Transaction: CCLI started directly; Data passed: none WHEN the card list processes these inputs THEN The first page of cards is shown (CCRM-C01-AC-13; CCRM-BR-010)

### Requirement 11: CCRM-REQ-F-011 (business rule)

**Business need (CCRM-C01-N-07):** When the user opens the card list fresh, whether from the main menu, with no prior context or returning from another screen, the system shall start a new regular-user browse on page 1 with no filters and the first 7 cards shown.

**As built today:** When the card list is entered for the first time from another program, such as the main menu, the system shall discard its saved page positions, return to page 1 with the last page marked as not shown, and show the first 7 cards with no filter applied.

#### Acceptance criteria

1. When the card list is entered for the first time from another program, such as the main menu, the system shall discard its saved page positions, return to page 1 with the last page marked as not shown, and show the first 7 cards with no filter applied. (rules CCRM-BR-011)
2. GIVEN Coming from: COMEN01C, menu option 3 'Credit Card List'; Previously viewed page: 3 WHEN the card list processes these inputs THEN Page 1 is shown with the first 7 cards in the file (CCRM-C01-AC-14; CCRM-BR-011)

### Requirement 12: CCRM-REQ-F-012 (business rule)

**Business need (CCRM-C01-N-07):** When the user opens the card list fresh, whether from the main menu, with no prior context or returning from another screen, the system shall start a new regular-user browse on page 1 with no filters and the first 7 cards shown.

**As built today:** When PF3 arrives from another program (for example, returning from the card detail screen) or another program re-enters the card list, the system shall clear all shared session data, mark the user as a regular user, and show the first page of cards.

#### Acceptance criteria

1. When PF3 arrives from another program (for example, returning from the card detail screen) or another program re-enters the card list, the system shall clear all shared session data, mark the user as a regular user, and show the first page of cards. (rules CCRM-BR-012)
2. GIVEN Coming from: COCRDSLC (card detail); Key: PF3 WHEN the card list processes these inputs THEN The card list restarts at page 1 with the first 7 cards (CCRM-C01-AC-15; CCRM-BR-012) *Legacy interaction: PF3, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 13: CCRM-REQ-N-001 (business rule)

**Business need (CCRM-C01-N-10):** When no account filter is given, the system shall list cards from all accounts to any signed-on user, administrator or regular. The legacy design promised a restriction to the user's own account but never applied it, so the owner must confirm which behaviour is wanted.

**As built today:** When any signed-on user, administrator or regular user, opens the credit card list and leaves the account filter blank, spaces or zero, the system shall list cards from the whole card file without restricting them to the user's own account, because it never checks the user type (the header comment promises that restriction).

#### Acceptance criteria

1. When any signed-on user, administrator or regular user, opens the credit card list and leaves the account filter blank, spaces or zero, the system shall list cards from the whole card file without restricting them to the user's own account, because it never checks the user type (the header comment promises that restriction). (rules CCRM-BR-013)
2. GIVEN User type: 'U' (regular user); Account in session: 00000000123; Account filter entered: (blank) WHEN the card list screen processes these inputs THEN The list shows cards for every account in the card file, not only account 00000000123 (CCRM-C01-AC-16; CCRM-BR-013)
3. GIVEN User type: 'U' (regular user); Account filter entered: 00000000456 WHEN the card list screen processes these inputs THEN The list shows only the cards for account 00000000456, even though it is not the user's account (CCRM-C01-AC-17; CCRM-BR-013)

### Requirement 14: CCRM-REQ-F-013 (error handling)

**Business need (CCRM-C01-N-04, CCRM-C01-N-05):** If an account filter is entered that is not an 11-digit number, the system shall not search, shall highlight the entry with the cursor on it and shall show 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' with no other guidance. If a card filter is entered that is not a 16-digit number, the system shall not search, shall highlight the entry and shall show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless the account filter error is already shown, with no other guidance.

**As built today:** If the user's input has an error, then the system shall redisplay the list screen with the error message, re-reading the cards only when both the account and card filters are acceptable.

#### Acceptance criteria

1. If the user's input has an error, then the system shall redisplay the list screen with the error message, re-reading the cards only when both the account and card filters are acceptable. (rules CCRM-BR-014)
2. GIVEN Selections: 'S' on row 1 and 'U' on row 3 WHEN the Card List processes these inputs THEN Cards are re-read and the list is redisplayed with 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE'. (CCRM-C01-AC-18; CCRM-BR-014)
3. GIVEN Account filter typed: 12AB WHEN the Card List processes these inputs THEN Cards are not re-read; the screen is redisplayed with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. (CCRM-C01-AC-19; CCRM-BR-014)

### Requirement 15: CCRM-REQ-F-014 (formatting)

**Business need (CCRM-C01-N-06):** The system shall keep the account and card filters the user entered, valid or not, on screen for correction, and shall prefill them with the account or card number passed in from the screen the user came from when the user has entered none.

**As built today:** When the card list is redisplayed after the user's own input (not a first entry and not a fresh entry from the main menu 'COMEN01C') and the card number filter was entered, valid or not, the system shall show the entered card number back in the card filter field, editable and returned with the next input.

#### Acceptance criteria

1. When the card list is redisplayed after the user's own input (not a first entry and not a fresh entry from the main menu 'COMEN01C') and the card number filter was entered, valid or not, the system shall show the entered card number back in the card filter field, editable and returned with the next input. (rules CCRM-BR-015)
2. GIVEN Card filter typed: 4111000000000003; Key: Enter WHEN the Card List screen processes these inputs THEN The card filter field still shows 4111000000000003 on the redisplayed list. (CCRM-C01-AC-20; CCRM-BR-015)
3. GIVEN Card filter typed: 41X1; Key: Enter WHEN the Card List screen processes these inputs THEN The card filter field shows 41X1 again (in red, with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'). (CCRM-C01-AC-21; CCRM-BR-015)

### Requirement 16: CCRM-REQ-F-015 (formatting)

**Business need (CCRM-C01-N-06):** The system shall keep the account and card filters the user entered, valid or not, on screen for correction, and shall prefill them with the account or card number passed in from the screen the user came from when the user has entered none.

**As built today:** When the card list is redisplayed after the user's own input (not a first entry and not a fresh entry from the main menu 'COMEN01C') and the account filter was entered, valid or not, the system shall show the entered account number back in the account filter field, editable and returned with the next input.

#### Acceptance criteria

1. When the card list is redisplayed after the user's own input (not a first entry and not a fresh entry from the main menu 'COMEN01C') and the account filter was entered, valid or not, the system shall show the entered account number back in the account filter field, editable and returned with the next input. (rules CCRM-BR-016)
2. GIVEN Account filter typed: 00000000123; Key: Enter WHEN the Card List screen processes these inputs THEN The account filter field still shows 00000000123 on the redisplayed list. (CCRM-C01-AC-22; CCRM-BR-016)
3. GIVEN Account filter typed: 12AB; Key: Enter WHEN the Card List screen processes these inputs THEN The account filter field shows 12AB again, in red, with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. (CCRM-C01-AC-23; CCRM-BR-016)

### Requirement 17: CCRM-REQ-F-016 (legacy interaction)

**Business need (CCRM-C01-N-06):** The system shall keep the account and card filters the user entered, valid or not, on screen for correction, and shall prefill them with the account or card number passed in from the screen the user came from when the user has entered none.

**As built today:** When the card list is shown without a card filter having been entered on this screen (not a first entry and not a fresh entry from the main menu 'COMEN01C') and a card number was passed in from the calling program, the system shall show that card number in the card filter field, editable.

#### Acceptance criteria

1. When the card list is shown without a card filter having been entered on this screen (not a first entry and not a fresh entry from the main menu 'COMEN01C') and a card number was passed in from the calling program, the system shall show that card number in the card filter field, editable. (rules CCRM-BR-017)

### Requirement 18: CCRM-REQ-F-017 (legacy interaction)

**Business need (CCRM-C01-N-06):** The system shall keep the account and card filters the user entered, valid or not, on screen for correction, and shall prefill them with the account or card number passed in from the screen the user came from when the user has entered none.

**As built today:** When the card list is shown without a card filter entered (not a first entry and not a fresh entry from the main menu 'COMEN01C') and no card number is carried from the calling program, the system shall leave the card filter field empty.

#### Acceptance criteria

1. When the card list is shown without a card filter entered (not a first entry and not a fresh entry from the main menu 'COMEN01C') and no card number is carried from the calling program, the system shall leave the card filter field empty. (rules CCRM-BR-018)

### Requirement 19: CCRM-REQ-F-018 (legacy interaction)

**Business need (CCRM-C01-N-06):** The system shall keep the account and card filters the user entered, valid or not, on screen for correction, and shall prefill them with the account or card number passed in from the screen the user came from when the user has entered none.

**As built today:** When the card list is shown without an account filter entered on this screen (not a first entry and not a fresh entry from the main menu 'COMEN01C') and an account number was passed in from the calling program, the system shall show that account number in the account filter field, editable.

#### Acceptance criteria

1. When the card list is shown without an account filter entered on this screen (not a first entry and not a fresh entry from the main menu 'COMEN01C') and an account number was passed in from the calling program, the system shall show that account number in the account filter field, editable. (rules CCRM-BR-019)

### Requirement 20: CCRM-REQ-F-019 (legacy interaction)

**Business need (CCRM-C01-N-06):** The system shall keep the account and card filters the user entered, valid or not, on screen for correction, and shall prefill them with the account or card number passed in from the screen the user came from when the user has entered none.

**As built today:** When the card list is shown without an account filter entered (not a first entry and not a fresh entry from the main menu 'COMEN01C') and no account number is carried from the calling program, the system shall leave the account filter field empty.

#### Acceptance criteria

1. When the card list is shown without an account filter entered (not a first entry and not a fresh entry from the main menu 'COMEN01C') and no account number is carried from the calling program, the system shall leave the account filter field empty. (rules CCRM-BR-020)

### Requirement 21: CCRM-REQ-F-020 (formatting)

**Business need (CCRM-C01-N-04, CCRM-C01-N-05):** If an account filter is entered that is not an 11-digit number, the system shall not search, shall highlight the entry with the cursor on it and shall show 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' with no other guidance. If a card filter is entered that is not a 16-digit number, the system shall not search, shall highlight the entry and shall show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' unless the account filter error is already shown, with no other guidance.

**As built today:** If the account or card filter is invalid, then the system shall show only the filter error message and no action guidance on the card list screen.

#### Acceptance criteria

1. If the account or card filter is invalid, then the system shall show only the filter error message and no action guidance on the card list screen. (rules CCRM-BR-021)
2. GIVEN Card filter typed: ABC WHEN the Card List screen processes these inputs THEN 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' is shown; no 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD'. (CCRM-C01-AC-24; CCRM-BR-021)

### Requirement 22: CCRM-REQ-F-021 (formatting)

**Business need (CCRM-C01-N-08):** The system shall show the guidance 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' when no other message applies, and no guidance when the search found no cards.

**As built today:** When no other list message applies, the system shall show the guidance 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD', unless the search found no cards ('NO RECORDS FOUND FOR THIS SEARCH CONDITION.'), when no guidance is shown.

#### Acceptance criteria

1. When no other list message applies, the system shall show the guidance 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD', unless the search found no cards ('NO RECORDS FOUND FOR THIS SEARCH CONDITION.'), when no guidance is shown. (rules CCRM-BR-022)
2. GIVEN Key: Enter; Cards found: 5 WHEN the Card List screen processes these inputs THEN 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' is shown. (CCRM-C01-AC-25; CCRM-BR-022)
3. GIVEN Account filter: 99999999999; Cards found: 0 WHEN the Card List screen processes these inputs THEN 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.' is shown with no guidance. (CCRM-C01-AC-26; CCRM-BR-022)

### Requirement 23: CCRM-REQ-F-022 (formatting)

**Business need (CCRM-C01-N-09):** The system shall let the user mark a row for action only when that row holds a card and the filters entered are valid.

**As built today:** When a row of the card list has no card, or the account or card filter entered was invalid, the system shall protect that row's selection field so nothing can be typed in it.

#### Acceptance criteria

1. When a row of the card list has no card, or the account or card filter entered was invalid, the system shall protect that row's selection field so nothing can be typed in it. (rules CCRM-BR-023)
2. GIVEN Cards on page: 4 WHEN the Card List screen processes these inputs THEN Selection fields of rows 5-7 are protected; rows 1-4 accept input. (CCRM-C01-AC-27; CCRM-BR-023)
3. GIVEN Card filter typed: ABC WHEN the Card List screen processes these inputs THEN All selection fields are protected. (CCRM-C01-AC-28; CCRM-BR-023)
