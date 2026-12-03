# Browse the transaction list (TIRC-C05)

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

## Screens and components

### Transactions (S-TRANSACTION-LIST)

Browse the transactions on file ten at a time, jump to a transaction ID, and open any row to see its details.

Prototype: `ui-reference/index.html#/S-TRANSACTION-LIST`. Replaces the legacy screens COTRN0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Start at transaction ID | search | Optional transaction ID to start the list from (the next higher ID if it does not exist) | Digits only: 'Tran ID must be Numeric ...'. If no transaction is at or after it: 'You are at the top of the page...' |  | TIRC-REQ-F-045, TIRC-REQ-F-046, TIRC-REQ-F-047 |
| Go | button | Shows page 1 from the start ID, or from the first transaction when blank |  |  | TIRC-REQ-F-044 |
| Transactions | table | Columns: Transaction ID, Date (from the original timestamp), Description, Amount (signed currency, right-aligned); 10 rows a page; arrow keys move between rows |  |  | TIRC-REQ-F-050, TIRC-REQ-F-051, TIRC-REQ-F-052 |
| View | link | Row action on each transaction (the transaction ID is also a link); replaces typing S beside a row, so 'Invalid selection. Valid value is S' cannot occur |  | S-TRANSACTION-VIEW | TIRC-REQ-F-048, TIRC-REQ-F-049 |
| Previous page / Next page | button | Table paging; Previous is disabled on page 1 and Next after the last transaction, with 'You have reached the top of the page' or 'You have reached the bottom of the page' as status text |  |  | TIRC-REQ-F-053, TIRC-REQ-F-054, TIRC-REQ-F-055 |
| Message | message | 'Unable to lookup transaction...' when the file cannot be read; keys other than the listed shortcuts do nothing instead of showing 'Invalid key pressed. Please see below...' |  |  | TIRC-REQ-F-062 |

Also in its journeys, with nothing of this capability: Transaction (S-TRANSACTION-VIEW).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TIRC-BR-048 Place last row and record page end: a paging key.
- TIRC-BR-051 Page forward from last shown transaction: a paging key.
- TIRC-BR-055 Page backward from first shown transaction: a paging key.
- TIRC-BR-056 Page backward from first shown transaction: a paging key.
- TIRC-BR-058 Report top of transaction list: a paging key.

## Data models

#### CVTRA05Y

File record of COTRN00C. Source: `app/cpy/CVTRA05Y.cpy`.

Record `TRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-ID |  | X(16) | text, 16 characters |  |  |  |
| TRAN-TYPE-CD |  | X(02) | text, 2 characters |  |  |  |
| TRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) |  |  |  |
| TRAN-SOURCE |  | X(10) | text, 10 characters |  |  |  |
| TRAN-DESC |  | X(100) | text, 100 characters |  |  |  |
| TRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) |  |  |  |
| TRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| TRAN-MERCHANT-NAME |  | X(50) | text, 50 characters |  |  |  |
| TRAN-MERCHANT-CITY |  | X(50) | text, 50 characters |  |  |  |
| TRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters |  |  |  |
| TRAN-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| TRAN-ORIG-TS |  | X(26) | text, 26 characters |  |  |  |
| TRAN-PROC-TS |  | X(26) | text, 26 characters |  |  |  |
| FILLER |  | X(20) | text, 20 characters |  |  |  |

- COCOM01Y (working storage of COTRN00C): see data-contracts.md.
- COTTL01Y (working storage of COTRN00C): see data-contracts.md.
- CSDAT01Y (working storage of COTRN00C): see data-contracts.md.
- CSMSG01Y (working storage of COTRN00C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TIRC-BR-042 | Reset paging and load first page | business rule | WHEN the user opens the Transaction List from the menu or presses Enter, THE transaction list SHALL start at the transaction ID typed as the starting point (or at the first transaction when none is typed), show up to 10 transactions in transaction-ID order, and show page number 1. | high | app/cbl/COTRN00C.cbl:206-229, app/cbl/COTRN00C.cbl:257-274, app/cbl/COTRN00C.cbl:279-328, app/cbl/COTRN00C.cbl:381-445 |
| TIRC-BR-043 | Set list start from entered ID | business rule | WHEN the user presses Enter with the Tran ID search field blank, THE transaction list SHALL show page 1 starting from the first transaction on file. | high | app/cbl/COTRN00C.cbl:206-229, app/cbl/COTRN00C.cbl:279-289, app/cbl/COTRN00C.cbl:591-600 |
| TIRC-BR-044 | Set list start from entered ID | business rule | WHEN the user presses Enter with an all-digit Tran ID, THE transaction list SHALL show page 1 starting at that transaction ID, or at the next higher ID if that one does not exist. | high | app/cbl/COTRN00C.cbl:206-229, app/cbl/COTRN00C.cbl:279-289, app/cbl/COTRN00C.cbl:591-600 |
| TIRC-BR-045 | Reset paging and load first page | formatting | WHEN the page has been built after Enter, THE transaction list SHALL clear the starting transaction ID entry on the screen, unless an error was found. | high | app/cbl/COTRN00C.cbl:206-229, app/cbl/COTRN00C.cbl:257-274, app/cbl/COTRN00C.cbl:279-328, app/cbl/COTRN00C.cbl:381-445 |
| TIRC-BR-046 | Clear selection when no row marked | business rule | WHEN the user presses Enter on the transaction list and none of the ten rows has a selection code (all blank), THE Transaction List SHALL clear any remembered action code and selected transaction ID (CDEMO-CT00-TRN-SEL-FLG, CDEMO-CT00-TRN-SELECTED), so no transaction is opened and the list is simply redisplayed. | medium | app/cbl/COTRN00C.cbl:146-182, app/cbl/COTRN00C.cbl:183-185, app/cbl/COTRN00C.cbl:226-233 |
| TIRC-BR-047 | Reject invalid selection code | business rule | WHEN the first row marked on the transaction list carries a selection code other than 'S' or 's', THE Transaction List SHALL not open the transaction, SHALL show the message 'Invalid selection. Valid value is S' with the redisplayed list, and SHALL place the cursor on the transaction ID search field. | medium | app/cbl/COTRN00C.cbl:183-205, app/cbl/COTRN00C.cbl:226-233, app/cbl/COTRN00C.cbl:527-531 |
| TIRC-BR-048 | Place last row and record page end | legacy interaction | THE transaction list SHALL show each row's transaction ID, date (MM/DD/YY from the transaction's original timestamp), description and amount, and SHALL remember the ID in row 10 as the page's last transaction (CDEMO-CT00-TRNID-LAST) for paging forward. | high | app/cbl/COTRN00C.cbl:206-229, app/cbl/COTRN00C.cbl:257-274, app/cbl/COTRN00C.cbl:279-328, app/cbl/COTRN00C.cbl:381-445 |
| TIRC-BR-049 | Format transaction amount and date | formatting | WHEN a transaction is retrieved for display, THE Transaction List Formatting SHALL format the amount as signed currency and the origination timestamp as an MM/DD/YY date | medium | app/cbl/COTRN00C.cbl:381,383-388, app/cbl/COTRN00C.cbl:381-445 |
| TIRC-BR-050 | Place first row and record page start | design note | THE transaction list SHALL remember the transaction ID shown in row 1 as the page's first transaction (CDEMO-CT00-TRNID-FIRST) for paging backward. | high | app/cbl/COTRN00C.cbl:234-252, app/cbl/COTRN00C.cbl:333-376, app/cbl/COTRN00C.cbl:390-396, app/cbl/COTRN00C.cbl:658-687 |
| TIRC-BR-051 | Page forward from last shown transaction | legacy interaction | WHEN the user presses PF8 and a next page is available ('Y'), THE transaction list SHALL start at the last transaction ID shown on the current page, skip that already-shown transaction, show the next up to 10 transactions and add 1 to the page number. | high | app/cbl/COTRN00C.cbl:206-229, app/cbl/COTRN00C.cbl:257-274, app/cbl/COTRN00C.cbl:279-328, app/cbl/COTRN00C.cbl:381-445 |
| TIRC-BR-052 | Advance page number and display forward page | business rule | WHEN a page has been filled with 10 transactions, THE transaction list SHALL read one transaction ahead and mark a next page as available ('Y') if one exists, or not available ('N') if none exists. | high | app/cbl/COTRN00C.cbl:206-229, app/cbl/COTRN00C.cbl:257-274, app/cbl/COTRN00C.cbl:279-328, app/cbl/COTRN00C.cbl:381-445 |
| TIRC-BR-053 | Assemble forward page of ten transactions | business rule | WHEN the last transaction on file is reached before 10 rows are filled, THE transaction list SHALL leave the remaining rows blank, mark no next page ('N'), show 'You have reached the bottom of the page...', and add 1 to the page number only if at least one row was filled. | high | app/cbl/COTRN00C.cbl:206-229, app/cbl/COTRN00C.cbl:257-274, app/cbl/COTRN00C.cbl:279-328, app/cbl/COTRN00C.cbl:381-445 |
| TIRC-BR-054 | Report bottom of transaction list | formatting | WHEN reading forward through the transactions reaches the end of the file, THE transaction list SHALL stop filling the page, mark that no next page exists and show 'You have reached the bottom of the page...'. | medium | app/cbl/COTRN00C.cbl:624-645, app/cbl/COTRN00C.cbl:297-320 |
| TIRC-BR-055 | Page backward from first shown transaction | legacy interaction | WHEN the user presses PF7 and the page number is greater than 1, THE transaction list SHALL start at the first transaction ID shown on the current page, skip that transaction, and fill rows 10 up to 1 with the up to 10 transactions before it, so they show in transaction-ID order. | high | app/cbl/COTRN00C.cbl:234-252, app/cbl/COTRN00C.cbl:333-376, app/cbl/COTRN00C.cbl:390-396, app/cbl/COTRN00C.cbl:658-687 |
| TIRC-BR-056 | Page backward from first shown transaction | legacy interaction | WHEN the user pages backward with PF7, THE transaction list SHALL mark a next page as available ('Y'). | high | app/cbl/COTRN00C.cbl:234-252, app/cbl/COTRN00C.cbl:333-376, app/cbl/COTRN00C.cbl:390-396, app/cbl/COTRN00C.cbl:658-687 |
| TIRC-BR-057 | Decrease page number and display backward page | business rule | WHEN a backward page has been filled, THE transaction list SHALL read one more earlier transaction and subtract 1 from the page number if one exists, or set the page number to 1 and show 'You have reached the top of the page...' if none exists. | high | app/cbl/COTRN00C.cbl:234-252, app/cbl/COTRN00C.cbl:333-376, app/cbl/COTRN00C.cbl:390-396, app/cbl/COTRN00C.cbl:658-687 |
| TIRC-BR-058 | Report top of transaction list | legacy interaction | WHEN paging backward with PF7 reaches the first transaction on file, THE transaction list SHALL stop reading, mark the end of the list and show 'You have reached the top of the page...'. | medium | app/cbl/COTRN00C.cbl:658-679, app/cbl/COTRN00C.cbl:333-376 |
| TIRC-BR-059 | Report start key not found | error handling | WHEN no transaction exists at or after the key the list starts from, THE transaction list SHALL mark the end of the list and show 'You are at the top of the page...' with the cursor on the Tran ID field. | medium | app/cbl/COTRN00C.cbl:591-611 |
| TIRC-BR-060 | Assemble forward page of ten transactions | error handling | WHEN reading the transaction file fails for any reason other than not found or end of file, THE transaction list SHALL stop filling the page and show 'Unable to lookup transaction...'. | high | app/cbl/COTRN00C.cbl:206-229, app/cbl/COTRN00C.cbl:257-274, app/cbl/COTRN00C.cbl:279-328, app/cbl/COTRN00C.cbl:381-445 |

### Worked examples

- TIRC-BR-042: Transactions on file = IDs 0000000000000001 to 0000000000000025; Starting transaction ID = (blank); Key = Enter → Rows show IDs ...0001 to ...0010 and the page number is 1
- TIRC-BR-042: Transactions on file = IDs 0000000000000001 to 0000000000000025; Starting transaction ID = 0000000000000005; Key = Enter → Rows show IDs ...0005 to ...0014 and the page number is 1
- TIRC-BR-043: Tran ID = (blank); Key = Enter → Page 1 shows the first 10 transactions on file.
- TIRC-BR-044: Tran ID = 0000000000000050; Key = Enter → Page 1 starts at transaction 0000000000000050, or the next higher ID on file.
- TIRC-BR-045: Starting transaction ID = 0000000000000005; Key = Enter → The page is shown from ...0005 and the starting ID entry is blank
- TIRC-BR-046: Key pressed = Enter; Selection codes on rows 1-10 = all blank → No transaction is selected; the transaction list is shown again with no detail screen opened.
- TIRC-BR-047: Selection code on row 3 = X; Key pressed = Enter → Message 'Invalid selection. Valid value is S' is shown on the transaction list; no detail screen opens.
- TIRC-BR-047: Selection code on row 2 = s → The transaction on row 2 opens in the transaction detail screen (COTRN01C); no error message.
- TIRC-BR-048: Row 10 transaction ID = 0000000000000010; Original timestamp = 2022-07-19 10:15:00; Amount = 125.50 → Row 10 shows date 07/19/22 and amount +00000125.50; ...0010 is remembered as the last ID for PF8
- TIRC-BR-050: Row 1 transaction ID = 0000000000000011 → The next PF7 starts from ...0011
- TIRC-BR-051: Current page = 1, rows ...0001 to ...0010; Next page available = Y; Key = PF8 → Page 2 shows ...0011 to ...0020
- TIRC-BR-052: Page shown = ...0011 to ...0020; Transaction ...0021 = exists → Next page available is 'Y'
- TIRC-BR-052: Page shown = ...0011 to ...0020; Transactions after ...0020 = none → Next page available is 'N' and the message 'You have reached the bottom of the page...' is shown
- TIRC-BR-053: Current page = 2, rows ...0011 to ...0020; Transactions on file = up to ...0025; Key = PF8 → Page 3 shows ...0021 to ...0025, rows 6-10 are blank, next page is 'N', message 'You have reached the bottom of the page...'
- TIRC-BR-054: Transactions left from start key = 4; Key = PF8 → 4 rows are shown with 'You have reached the bottom of the page...'.
- TIRC-BR-054: Transactions left from start key = exactly 10 → 10 rows are shown and the look-ahead read also shows 'You have reached the bottom of the page...'.
- TIRC-BR-055: Current page = 3, rows ...0021 to ...0025; Key = PF7 → Rows 1 to 10 show ...0011 to ...0020
- TIRC-BR-056: Current page = 3; Next page available = N; Key = PF7 → Next page available becomes 'Y', so PF8 works from the new page
- TIRC-BR-057: Current page = 3; Transaction before ...0011 = ...0010 exists; Key = PF7 → Page number becomes 2
- TIRC-BR-057: Current page = 2; Transaction before ...0001 = none; Key = PF7 → Page number becomes 1 and 'You have reached the top of the page...' is shown
- TIRC-BR-058: Page = 2; Transactions before current page = 6; Key = PF7 → The 6 earlier transactions are shown with 'You have reached the top of the page...'.
- TIRC-BR-059: Tran ID = 9999999999999999; Highest Tran ID on file = 0000000000000500; Key = Enter → 'You are at the top of the page...' is shown and no rows are listed.
- TIRC-BR-060: Transaction file = unavailable; Key = Enter → Message 'Unable to lookup transaction...' is shown

## Decision tables

#### Transaction list navigation

| Key pressed | Page number | Next page available | Page shown | Rule |
|---|---|---|---|---|
| Enter | Any | Any | Show page 1 from the typed transaction ID, or from the first transaction when none is typed | TIRC-BR-042 |
| PF8 | Any | 'Y' | Skip the last shown transaction, show the next up to 10 transactions, add 1 to the page number | TIRC-BR-051 |
| PF7 | Greater than 1 | Any | Skip the first shown transaction, show the up to 10 transactions before it, mark next page available | TIRC-BR-055 |
| PF8 | Any | 'N' | **Gap:** No rule says what the list shows or which message appears when PF8 is pressed and no next page is available. | |
| PF7 | 1 | Any | **Gap:** No rule says what the list shows or which message appears when PF7 is pressed on page 1. | |
| Any other key | Any | Any | **Gap:** No rule covers keys other than Enter, PF7 and PF8 on the transaction list (for example returning to the menu or an invalid key). | |


## Design notes

- TIRC-BR-050: Keep the first and last transaction IDs of the current page in the paging state (keyset or cursor pagination), so the previous page is read backward from the first ID and the next page forward from the last ID.

## Open questions

- SME-158: On the transaction list screen, what should happen when someone opens it directly, with no information passed in from a previous screen? (Business analyst) On TIRC-BR-049, TIRC-BR-054, TIRC-BR-059, TIRC-BR-058, TIRC-BR-046, TIRC-BR-047, TIRC-BR-051, TIRC-BR-053, TIRC-BR-048, TIRC-BR-045, TIRC-BR-060, TIRC-BR-055, TIRC-BR-056, TIRC-BR-057, TIRC-BR-050, TIRC-BR-044.
- SME-159: When paging back through the transaction list, what has to be true for the page number to go down by one? In particular, does there also have to be a 'next page' marker set, or is it enough that the earlier records were read without reaching the start of the list and without an error, and that the page number is above 1? Otherwise the page number is set to 1. (Business analyst) On TIRC-BR-049, TIRC-BR-054, TIRC-BR-059, TIRC-BR-058, TIRC-BR-046, TIRC-BR-047, TIRC-BR-051, TIRC-BR-053, TIRC-BR-048, TIRC-BR-045, TIRC-BR-060, TIRC-BR-055, TIRC-BR-056, TIRC-BR-057, TIRC-BR-050, TIRC-BR-044.
- SME-160: On the transaction list, do rows 2 to 9 show the same four values as rows 1 and 10: transaction ID, formatted date, description and formatted amount? (Business analyst) On TIRC-BR-049, TIRC-BR-054, TIRC-BR-059, TIRC-BR-058, TIRC-BR-046, TIRC-BR-047, TIRC-BR-051, TIRC-BR-053, TIRC-BR-048, TIRC-BR-045, TIRC-BR-060, TIRC-BR-055, TIRC-BR-056, TIRC-BR-057, TIRC-BR-050, TIRC-BR-044.
- SME-161: Which transaction data store does the transaction list screen read from? (Data architect) On TIRC-BR-049, TIRC-BR-054, TIRC-BR-059, TIRC-BR-058, TIRC-BR-046, TIRC-BR-047, TIRC-BR-051, TIRC-BR-053, TIRC-BR-048, TIRC-BR-045, TIRC-BR-060, TIRC-BR-055, TIRC-BR-056, TIRC-BR-057, TIRC-BR-050, TIRC-BR-044.
- SME-162: When paging back and there are fewer than 10 earlier transactions, should page 1 be refilled with the first 10 transactions? The alternative is a partly filled page with blank rows at the top and an unchanged page number. (Card operations SME) On TIRC-BR-057.
- SME-163: When a user searches the transaction list by a transaction ID shorter than 16 digits (for example '123'), should the search be accepted as entered, padded to 16 digits, or rejected? Today it is probably rejected. (Card operations SME) On TIRC-BR-044.
- DEF-021: Is this intended? When the starting ID typed is higher than every transaction on file, the start of the browse gets 'not found' and the screen says 'You are at the top of the page...' (a misleading message), and the program still ends a browse that never started, with no response check, which may abend the transaction. (Subject-matter expert) On TIRC-BR-051, TIRC-BR-053, TIRC-BR-048, TIRC-BR-045, TIRC-BR-060.
- DEF-022: Is this intended? If the start of the file is reached before all 10 rows are filled (possible only when transactions were removed after paging forward), the top rows stay blank, the page number is left unchanged and the first ID is not updated, so PF7 repeats the same partial page. The check that next page is 'Y' before changing the page number is always true because PF7 has just set it. (Subject-matter expert) On TIRC-BR-055, TIRC-BR-056, TIRC-BR-057, TIRC-BR-050.
- DEF-056: Is this intended? After rejecting a non-numeric Tran ID the program still starts a file browse with the previous key and never ends it; if that start finds nothing, a second screen with 'You are at the top of the page...' replaces the error message. (Subject-matter expert) On TIRC-BR-044.
- DEF-131: Is this intended? The message says 'top' when the start key is actually past the last transaction, and after this failed browse start the program still issues an end-browse without a response check, which can abend the task. (Subject-matter expert) On TIRC-BR-059.
- DEF-135: Is this intended? Only the first marked row is examined; codes on later rows are silently ignored. Also, because the error flag is not set, a later message on the same Enter (e.g. 'Tran ID must be Numeric ...' or 'You are at the top of the page...') replaces the invalid-selection message. (Subject-matter expert) On TIRC-BR-047.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (19 in all).
