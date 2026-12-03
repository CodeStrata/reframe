# Requirements: Browse the transaction list (TIRC-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Transaction Inquiry Reporting and Consolidation · runs as online · risk high

## Introduction

Signed-on users page through the transactions ten at a time in transaction-ID order. They can start from an ID they type and pick a transaction to open. Paging must never skip or repeat a transaction, and the list must say clearly when the top or bottom has been reached.

**User story:** As a signed-on user, I want to page through transactions ten at a time starting from a transaction ID and select one to view, so that I can find and inspect transactions online.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C05-N-01**: The system shall show page 1 of up to 10 transactions in transaction-ID order, starting at the ID typed or, if it does not exist, the next higher one, and starting at the first transaction when none is typed. (restates TIRC-REQ-F-044, TIRC-REQ-F-045, TIRC-REQ-F-046)
- **TIRC-C05-N-02**: The system shall clear the starting ID entry once the page has been built, unless an error was found. (restates TIRC-REQ-F-047)
- **TIRC-C05-N-03**: The system shall open a transaction only when its row is marked 'S' or 's', simply redisplay the list when no row is marked, and reply 'Invalid selection. Valid value is S' to any other mark. (restates TIRC-REQ-F-048, TIRC-REQ-F-049)
- **TIRC-C05-N-04**: The system shall show for each listed transaction its ID, its date as MM/DD/YY, its description and its amount as signed currency. (restates TIRC-REQ-F-050, TIRC-REQ-F-051)
- **TIRC-C05-N-05**: The system shall page forward and backward from the transactions shown, without repeating or skipping any, keeping the page number in step. (restates TIRC-REQ-F-052, TIRC-REQ-F-053, TIRC-REQ-F-057, TIRC-REQ-F-058)
- **TIRC-C05-N-06**: The system shall tell the user when no further page exists, showing 'You have reached the bottom of the page...' when the end is reached and 'You have reached the top of the page...' when the beginning is reached. (restates TIRC-REQ-F-054, TIRC-REQ-F-055, TIRC-REQ-F-056, TIRC-REQ-F-059, TIRC-REQ-F-060)
- **TIRC-C05-N-07**: The system shall show 'You are at the top of the page...' when no transaction exists at or after the starting point, and 'Unable to lookup transaction...' when the transactions cannot be read. (restates TIRC-REQ-F-061, TIRC-REQ-F-062)

## Requirements

### Requirement 1: TIRC-REQ-F-044 (business rule)

**Business need (TIRC-C05-N-01):** The system shall show page 1 of up to 10 transactions in transaction-ID order, starting at the ID typed or, if it does not exist, the next higher one, and starting at the first transaction when none is typed.

**As built today:** When the user opens the Transaction List from the menu or presses Enter, the system shall start at the transaction ID typed as the starting point (or at the first transaction when none is typed), show up to 10 transactions in transaction-ID order, and show page number 1.

#### Acceptance criteria

1. When the user opens the Transaction List from the menu or presses Enter, the system shall start at the transaction ID typed as the starting point (or at the first transaction when none is typed), show up to 10 transactions in transaction-ID order, and show page number 1. (rules TIRC-BR-042)
2. GIVEN Transactions on file: IDs 0000000000000001 to 0000000000000025; Starting transaction ID: (blank); Key: Enter WHEN the transaction list processes these inputs THEN Rows show IDs ...0001 to ...0010 and the page number is 1 (TIRC-C05-AC-01; TIRC-BR-042) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Transactions on file: IDs 0000000000000001 to 0000000000000025; Starting transaction ID: 0000000000000005; Key: Enter WHEN the transaction list processes these inputs THEN Rows show IDs ...0005 to ...0014 and the page number is 1 (TIRC-C05-AC-02; TIRC-BR-042) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: TIRC-REQ-F-045 (business rule)

**Business need (TIRC-C05-N-01):** The system shall show page 1 of up to 10 transactions in transaction-ID order, starting at the ID typed or, if it does not exist, the next higher one, and starting at the first transaction when none is typed.

**As built today:** When the user presses Enter with the Tran ID search field blank, the system shall show page 1 starting from the first transaction on file.

#### Acceptance criteria

1. When the user presses Enter with the Tran ID search field blank, the system shall show page 1 starting from the first transaction on file. (rules TIRC-BR-043)
2. GIVEN Tran ID: (blank); Key: Enter WHEN the transaction list processes these inputs THEN Page 1 shows the first 10 transactions on file. (TIRC-C05-AC-03; TIRC-BR-043) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TIRC-REQ-F-046 (business rule)

**Business need (TIRC-C05-N-01):** The system shall show page 1 of up to 10 transactions in transaction-ID order, starting at the ID typed or, if it does not exist, the next higher one, and starting at the first transaction when none is typed.

**As built today:** When the user presses Enter with an all-digit Tran ID, the system shall show page 1 starting at that transaction ID, or at the next higher ID if that one does not exist.

#### Acceptance criteria

1. When the user presses Enter with an all-digit Tran ID, the system shall show page 1 starting at that transaction ID, or at the next higher ID if that one does not exist. (rules TIRC-BR-044)
2. GIVEN Tran ID: 0000000000000050; Key: Enter WHEN the transaction list processes these inputs THEN Page 1 starts at transaction 0000000000000050, or the next higher ID on file. (TIRC-C05-AC-04; TIRC-BR-044) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: TIRC-REQ-F-047 (formatting)

**Business need (TIRC-C05-N-02):** The system shall clear the starting ID entry once the page has been built, unless an error was found.

**As built today:** When the page has been built after Enter, the system shall clear the starting transaction ID entry on the screen, unless an error was found.

#### Acceptance criteria

1. When the page has been built after Enter, the system shall clear the starting transaction ID entry on the screen, unless an error was found. (rules TIRC-BR-045)
2. GIVEN Starting transaction ID: 0000000000000005; Key: Enter WHEN the transaction list processes these inputs THEN The page is shown from ...0005 and the starting ID entry is blank (TIRC-C05-AC-05; TIRC-BR-045) *Legacy interaction: Enter, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: TIRC-REQ-F-048 (business rule)

**Business need (TIRC-C05-N-03):** The system shall open a transaction only when its row is marked 'S' or 's', simply redisplay the list when no row is marked, and reply 'Invalid selection. Valid value is S' to any other mark.

**As built today:** When the user presses Enter on the transaction list and none of the ten rows has a selection code, the system shall clear any remembered action code and selected transaction ID so that no transaction is opened and the list is simply redisplayed.

#### Acceptance criteria

1. When the user presses Enter on the transaction list and none of the ten rows has a selection code, the system shall clear any remembered action code and selected transaction ID so that no transaction is opened and the list is simply redisplayed. (rules TIRC-BR-046)
2. GIVEN Key pressed: Enter; Selection codes on rows 1-10: all blank WHEN the Transaction List processes these inputs THEN No transaction is selected; the transaction list is shown again with no detail screen opened. (TIRC-C05-AC-06; TIRC-BR-046) *Legacy interaction: Enter, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: TIRC-REQ-F-049 (business rule)

**Business need (TIRC-C05-N-03):** The system shall open a transaction only when its row is marked 'S' or 's', simply redisplay the list when no row is marked, and reply 'Invalid selection. Valid value is S' to any other mark.

**As built today:** If the first row marked on the transaction list carries a selection code other than 'S' or 's', then the system shall not open the transaction, shall show the message 'Invalid selection. Valid value is S' with the redisplayed list, and shall place the cursor on the transaction ID search field.

#### Acceptance criteria

1. If the first row marked on the transaction list carries a selection code other than 'S' or 's', then the system shall not open the transaction, shall show the message 'Invalid selection. Valid value is S' with the redisplayed list, and shall place the cursor on the transaction ID search field. (rules TIRC-BR-047)
2. GIVEN Selection code on row 3: X; Key pressed: Enter WHEN the Transaction List processes these inputs THEN Message 'Invalid selection. Valid value is S' is shown on the transaction list; no detail screen opens. (TIRC-C05-AC-07; TIRC-BR-047) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Selection code on row 2: s WHEN the Transaction List processes these inputs THEN The transaction on row 2 opens in the transaction detail screen (COTRN01C); no error message. (TIRC-C05-AC-08; TIRC-BR-047) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: TIRC-REQ-F-050 (legacy interaction)

**Business need (TIRC-C05-N-04):** The system shall show for each listed transaction its ID, its date as MM/DD/YY, its description and its amount as signed currency.

**As built today:** The system shall show each row's transaction ID, date, description and amount, and shall remember the ID in row 10 as the page's last transaction for paging forward.

#### Acceptance criteria

1. The system shall show each row's transaction ID, date, description and amount, and shall remember the ID in row 10 as the page's last transaction for paging forward. (rules TIRC-BR-048)

### Requirement 8: TIRC-REQ-F-051 (formatting)

**Business need (TIRC-C05-N-04):** The system shall show for each listed transaction its ID, its date as MM/DD/YY, its description and its amount as signed currency.

**As built today:** When a transaction is retrieved for display, the system shall format the amount as signed currency and the origination timestamp as an MM/DD/YY date.

#### Acceptance criteria

1. When a transaction is retrieved for display, the system shall format the amount as signed currency and the origination timestamp as an MM/DD/YY date. (rules TIRC-BR-049, TIRC-BR-048)
2. GIVEN a transaction with amount -125.50 and origination timestamp 2023-07-14 10:22:33 WHEN it is shown on the transaction list THEN its amount is shown as signed currency (-125.50) and its date as 07/14/23 (TIRC-C05-AC-19; TIRC-BR-049, TIRC-BR-048)

### Requirement 9: TIRC-REQ-F-052 (design note)

**Business need (TIRC-C05-N-05):** The system shall page forward and backward from the transactions shown, without repeating or skipping any, keeping the page number in step.

**As built today:** The system shall remember the transaction ID shown in row 1 as the page's first transaction for paging backward.

#### Acceptance criteria

1. The system shall remember the transaction ID shown in row 1 as the page's first transaction for paging backward. (rules TIRC-BR-050)
2. GIVEN Row 1 transaction ID: 0000000000000011 WHEN the transaction list processes these inputs THEN The next PF7 starts from ...0011 (TIRC-C05-AC-09; TIRC-BR-050)

### Requirement 10: TIRC-REQ-F-053 (legacy interaction)

**Business need (TIRC-C05-N-05):** The system shall page forward and backward from the transactions shown, without repeating or skipping any, keeping the page number in step.

**As built today:** When the user presses PF8 and a next page is available ('Y'), the system shall start at the last transaction ID shown on the current page, skip that already-shown transaction, show the next up to 10 transactions and add 1 to the page number.

#### Acceptance criteria

1. When the user presses PF8 and a next page is available ('Y'), the system shall start at the last transaction ID shown on the current page, skip that already-shown transaction, show the next up to 10 transactions and add 1 to the page number. (rules TIRC-BR-051)

### Requirement 11: TIRC-REQ-F-054 (business rule)

**Business need (TIRC-C05-N-06):** The system shall tell the user when no further page exists, showing 'You have reached the bottom of the page...' when the end is reached and 'You have reached the top of the page...' when the beginning is reached.

**As built today:** When a page has been filled with 10 transactions, the system shall read one transaction ahead and mark a next page as available ('Y') if one exists, or not available ('N') if none exists.

#### Acceptance criteria

1. When a page has been filled with 10 transactions, the system shall read one transaction ahead and mark a next page as available ('Y') if one exists, or not available ('N') if none exists. (rules TIRC-BR-052)
2. GIVEN Page shown: ...0011 to ...0020; Transaction ...0021: exists WHEN the transaction list processes these inputs THEN Next page available is 'Y' (TIRC-C05-AC-10; TIRC-BR-052)
3. GIVEN Page shown: ...0011 to ...0020; Transactions after ...0020: none WHEN the transaction list processes these inputs THEN Next page available is 'N' and the message 'You have reached the bottom of the page...' is shown (TIRC-C05-AC-11; TIRC-BR-052)

### Requirement 12: TIRC-REQ-F-055 (business rule)

**Business need (TIRC-C05-N-06):** The system shall tell the user when no further page exists, showing 'You have reached the bottom of the page...' when the end is reached and 'You have reached the top of the page...' when the beginning is reached.

**As built today:** When the last transaction on file is reached before 10 rows are filled, the system shall leave the remaining rows blank, mark no next page ('N'), show 'You have reached the bottom of the page...', and add 1 to the page number only if at least one row was filled.

#### Acceptance criteria

1. When the last transaction on file is reached before 10 rows are filled, the system shall leave the remaining rows blank, mark no next page ('N'), show 'You have reached the bottom of the page...', and add 1 to the page number only if at least one row was filled. (rules TIRC-BR-053, TIRC-BR-054)
2. GIVEN Current page: 2, rows ...0011 to ...0020; Transactions on file: up to ...0025; Key: PF8 WHEN the transaction list processes these inputs THEN Page 3 shows ...0021 to ...0025, rows 6-10 are blank, next page is 'N', message 'You have reached the bottom of the page...' (TIRC-C05-AC-12; TIRC-BR-053)
3. GIVEN Transactions left from start key: 4; Key: PF8 WHEN the transaction list processes these inputs THEN 4 rows are shown with 'You have reached the bottom of the page...'. (TIRC-C05-AC-13; TIRC-BR-054)

### Requirement 13: TIRC-REQ-F-056 (formatting)

**Business need (TIRC-C05-N-06):** The system shall tell the user when no further page exists, showing 'You have reached the bottom of the page...' when the end is reached and 'You have reached the top of the page...' when the beginning is reached.

**As built today:** When reading forward through the transactions reaches the end of the file, the system shall stop filling the page, mark that no next page exists and show 'You have reached the bottom of the page...'.

#### Acceptance criteria

1. When reading forward through the transactions reaches the end of the file, the system shall stop filling the page, mark that no next page exists and show 'You have reached the bottom of the page...'. (rules TIRC-BR-054)
2. GIVEN Transactions left from start key: 4; Key: PF8 WHEN the transaction list processes these inputs THEN 4 rows are shown with 'You have reached the bottom of the page...'. (TIRC-C05-AC-13; TIRC-BR-054)
3. GIVEN Transactions left from start key: exactly 10 WHEN the transaction list processes these inputs THEN 10 rows are shown and the look-ahead read also shows 'You have reached the bottom of the page...'. (TIRC-C05-AC-14; TIRC-BR-054)

### Requirement 14: TIRC-REQ-F-057 (legacy interaction)

**Business need (TIRC-C05-N-05):** The system shall page forward and backward from the transactions shown, without repeating or skipping any, keeping the page number in step.

**As built today:** When the user presses PF7 and the page number is greater than 1, the system shall start at the first transaction ID shown on the current page, skip that transaction, and fill rows 10 up to 1 with the up to 10 transactions before it, so they show in transaction-ID order.

#### Acceptance criteria

1. When the user presses PF7 and the page number is greater than 1, the system shall start at the first transaction ID shown on the current page, skip that transaction, and fill rows 10 up to 1 with the up to 10 transactions before it, so they show in transaction-ID order. (rules TIRC-BR-055)

### Requirement 15: TIRC-REQ-F-058 (legacy interaction)

**Business need (TIRC-C05-N-05):** The system shall page forward and backward from the transactions shown, without repeating or skipping any, keeping the page number in step.

**As built today:** When the user pages backward with PF7, the system shall mark a next page as available ('Y').

#### Acceptance criteria

1. When the user pages backward with PF7, the system shall mark a next page as available ('Y'). (rules TIRC-BR-056)

### Requirement 16: TIRC-REQ-F-059 (business rule)

**Business need (TIRC-C05-N-06):** The system shall tell the user when no further page exists, showing 'You have reached the bottom of the page...' when the end is reached and 'You have reached the top of the page...' when the beginning is reached.

**As built today:** When a backward page has been filled, the system shall read one more earlier transaction and subtract 1 from the page number if one exists, or set the page number to 1 and show 'You have reached the top of the page...' if none exists.

#### Acceptance criteria

1. When a backward page has been filled, the system shall read one more earlier transaction and subtract 1 from the page number if one exists, or set the page number to 1 and show 'You have reached the top of the page...' if none exists. (rules TIRC-BR-057)
2. GIVEN Current page: 3; Transaction before ...0011: ...0010 exists; Key: PF7 WHEN the transaction list processes these inputs THEN Page number becomes 2 (TIRC-C05-AC-15; TIRC-BR-057)
3. GIVEN Current page: 2; Transaction before ...0001: none; Key: PF7 WHEN the transaction list processes these inputs THEN Page number becomes 1 and 'You have reached the top of the page...' is shown (TIRC-C05-AC-16; TIRC-BR-057)

### Requirement 17: TIRC-REQ-F-060 (legacy interaction)

**Business need (TIRC-C05-N-06):** The system shall tell the user when no further page exists, showing 'You have reached the bottom of the page...' when the end is reached and 'You have reached the top of the page...' when the beginning is reached.

**As built today:** When paging backward with PF7 reaches the first transaction on file, the system shall stop reading, mark the end of the list and show 'You have reached the top of the page...'.

#### Acceptance criteria

1. When paging backward with PF7 reaches the first transaction on file, the system shall stop reading, mark the end of the list and show 'You have reached the top of the page...'. (rules TIRC-BR-058)

### Requirement 18: TIRC-REQ-F-061 (error handling)

**Business need (TIRC-C05-N-07):** The system shall show 'You are at the top of the page...' when no transaction exists at or after the starting point, and 'Unable to lookup transaction...' when the transactions cannot be read.

**As built today:** If no transaction exists at or after the key the list starts from, then the system shall mark the end of the list and show 'You are at the top of the page...' with the cursor on the Tran ID field.

#### Acceptance criteria

1. If no transaction exists at or after the key the list starts from, then the system shall mark the end of the list and show 'You are at the top of the page...' with the cursor on the Tran ID field. (rules TIRC-BR-059)
2. GIVEN Tran ID: 9999999999999999; Highest Tran ID on file: 0000000000000500; Key: Enter WHEN the transaction list processes these inputs THEN 'You are at the top of the page...' is shown and no rows are listed. (TIRC-C05-AC-17; TIRC-BR-059) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 19: TIRC-REQ-F-062 (error handling)

**Business need (TIRC-C05-N-07):** The system shall show 'You are at the top of the page...' when no transaction exists at or after the starting point, and 'Unable to lookup transaction...' when the transactions cannot be read.

**As built today:** If reading the transaction file fails for any reason other than not found or end of file, then the system shall stop filling the page and show 'Unable to lookup transaction...'.

#### Acceptance criteria

1. If reading the transaction file fails for any reason other than not found or end of file, then the system shall stop filling the page and show 'Unable to lookup transaction...'. (rules TIRC-BR-060)
2. GIVEN Transaction file: unavailable; Key: Enter WHEN the transaction list processes these inputs THEN Message 'Unable to lookup transaction...' is shown (TIRC-C05-AC-18; TIRC-BR-060)
