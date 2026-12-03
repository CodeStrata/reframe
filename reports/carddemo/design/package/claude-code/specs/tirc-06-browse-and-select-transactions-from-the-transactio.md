# Browse and select transactions from the transaction list (TIRC-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Transaction Inquiry Reporting and Consolidation · runs as online · risk high

## Introduction

This is the screen behaviour of the transaction list. It covers sign-on, keys, search by Tran ID, paging limits and choosing a transaction to open in the detail view. Only signed-on users may use it, it must reject a non-numeric Tran ID, and it must open exactly the one transaction the user picked.

**User story:** As a signed-on user, I want to page through the transactions on file, search by Tran ID and pick one, so that I can find a transaction and open its details.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C06-N-01**: The system shall let only signed-on users see the transaction list, sending anyone else to sign on. (restates TIRC-REQ-F-063)
- **TIRC-C06-N-02**: The system shall show the first page of transactions when the user arrives at the list. (restates TIRC-REQ-F-064)
- **TIRC-C06-N-03**: The system shall let the user search or select, return to the main menu, and page backward and forward, and shall answer any other key with 'Invalid key pressed. Please see below...'. (restates TIRC-REQ-F-065, TIRC-REQ-F-066, TIRC-REQ-F-067, TIRC-REQ-F-071)
- **TIRC-C06-N-04**: The system shall reject a Tran ID search that is not all digits with 'Tran ID must be Numeric ...'. (restates TIRC-REQ-F-068)
- **TIRC-C06-N-05**: The system shall tell the user 'You are already at the top of the page...' or 'You are already at the bottom of the page...' when they try to page past the start or end of the list, and keep the current page shown. (restates TIRC-REQ-F-069, TIRC-REQ-F-070)
- **TIRC-C06-N-06**: The system shall open the transaction detail view for the first row marked 'S' or 's', ignoring any further marked rows, and shall forget any earlier selection when no row is marked. (restates TIRC-REQ-F-072, TIRC-REQ-F-073, TIRC-REQ-F-074)
- **TIRC-C06-N-07**: The system shall keep the user's place in the list between interactions until they leave it. (restates TIRC-REQ-N-001)

## Requirements

### Requirement 1: TIRC-REQ-F-063 (business rule)

**Business need (TIRC-C06-N-01):** The system shall let only signed-on users see the transaction list, sending anyone else to sign on.

**As built today:** When the transaction list is started without any session data, the system shall transfer the user to the sign-on screen (COSGN00C).

#### Acceptance criteria

1. When the transaction list is started without any session data, the system shall transfer the user to the sign-on screen (COSGN00C). (rules TIRC-BR-061)
2. GIVEN Session data: none (started directly by transaction CT00) WHEN the transaction list processes these inputs THEN The sign-on screen is shown. (TIRC-C06-AC-01; TIRC-BR-061)

### Requirement 2: TIRC-REQ-F-064 (formatting)

**Business need (TIRC-C06-N-02):** The system shall show the first page of transactions when the user arrives at the list.

**As built today:** When the transaction list is entered for the first time from another screen, the system shall clear any message, mark the session as already entered and show page 1 starting from the first transaction on file.

#### Acceptance criteria

1. When the transaction list is entered for the first time from another screen, the system shall clear any message, mark the session as already entered and show page 1 starting from the first transaction on file. (rules TIRC-BR-062)
2. GIVEN Menu option: 6 'Transaction List' WHEN the transaction list processes these inputs THEN The list opens on page 1 with the first 10 transactions. (TIRC-C06-AC-02; TIRC-BR-062) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TIRC-REQ-F-065 (legacy interaction)

**Business need (TIRC-C06-N-03):** The system shall let the user search or select, return to the main menu, and page backward and forward, and shall answer any other key with 'Invalid key pressed. Please see below...'.

**As built today:** When the user presses Enter on the transaction list, the system shall process the row selection or Tran ID search.

#### Acceptance criteria

1. When the user presses Enter on the transaction list, the system shall process the row selection or Tran ID search. (rules TIRC-BR-063)

### Requirement 4: TIRC-REQ-F-066 (legacy interaction)

**Business need (TIRC-C06-N-03):** The system shall let the user search or select, return to the main menu, and page backward and forward, and shall answer any other key with 'Invalid key pressed. Please see below...'.

**As built today:** When the user presses PF3 on the transaction list, the system shall return to the main menu (COMEN01C).

#### Acceptance criteria

1. When the user presses PF3 on the transaction list, the system shall return to the main menu (COMEN01C). (rules TIRC-BR-063)

### Requirement 5: TIRC-REQ-F-067 (legacy interaction)

**Business need (TIRC-C06-N-03):** The system shall let the user search or select, return to the main menu, and page backward and forward, and shall answer any other key with 'Invalid key pressed. Please see below...'.

**As built today:** When the user presses PF7 or PF8 on the transaction list, the system shall page backward or forward respectively.

#### Acceptance criteria

1. When the user presses PF7 or PF8 on the transaction list, the system shall page backward or forward respectively. (rules TIRC-BR-063)

### Requirement 6: TIRC-REQ-F-068 (business rule)

**Business need (TIRC-C06-N-04):** The system shall reject a Tran ID search that is not all digits with 'Tran ID must be Numeric ...'.

**As built today:** If the user presses Enter with a Tran ID that is not blank and not all digits, then the system shall show 'Tran ID must be Numeric ...' with the cursor on the Tran ID field and shall not show a new list.

#### Acceptance criteria

1. If the user presses Enter with a Tran ID that is not blank and not all digits, then the system shall show 'Tran ID must be Numeric ...' with the cursor on the Tran ID field and shall not show a new list. (rules TIRC-BR-064)
2. GIVEN Tran ID: ABC123; Key: Enter WHEN the transaction list processes these inputs THEN 'Tran ID must be Numeric ...' is shown and the list is not refreshed. (TIRC-C06-AC-03; TIRC-BR-064) *Legacy interaction: Enter, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: TIRC-REQ-F-069 (legacy interaction)

**Business need (TIRC-C06-N-05):** The system shall tell the user 'You are already at the top of the page...' or 'You are already at the bottom of the page...' when they try to page past the start or end of the list, and keep the current page shown.

**As built today:** If the user presses PF7 while on page 1 (or no page yet), then the system shall show 'You are already at the top of the page...' and redisplay the screen without clearing it and without reading the file.

#### Acceptance criteria

1. If the user presses PF7 while on page 1 (or no page yet), then the system shall show 'You are already at the top of the page...' and redisplay the screen without clearing it and without reading the file. (rules TIRC-BR-065)

### Requirement 8: TIRC-REQ-F-070 (legacy interaction)

**Business need (TIRC-C06-N-05):** The system shall tell the user 'You are already at the top of the page...' or 'You are already at the bottom of the page...' when they try to page past the start or end of the list, and keep the current page shown.

**As built today:** If the user presses PF8 and the last page shown found no further transactions (next page flag 'N'), then the system shall show 'You are already at the bottom of the page...' and redisplay the screen without clearing it and without reading the file.

#### Acceptance criteria

1. If the user presses PF8 and the last page shown found no further transactions (next page flag 'N'), then the system shall show 'You are already at the bottom of the page...' and redisplay the screen without clearing it and without reading the file. (rules TIRC-BR-066)

### Requirement 9: TIRC-REQ-F-071 (legacy interaction)

**Business need (TIRC-C06-N-03):** The system shall let the user search or select, return to the main menu, and page backward and forward, and shall answer any other key with 'Invalid key pressed. Please see below...'.

**As built today:** If the user presses any key other than Enter, PF3, PF7 or PF8 on the transaction list, then the system shall redisplay the screen with 'Invalid key pressed. Please see below...' and the cursor on the Tran ID field.

#### Acceptance criteria

1. If the user presses any key other than Enter, PF3, PF7 or PF8 on the transaction list, then the system shall redisplay the screen with 'Invalid key pressed. Please see below...' and the cursor on the Tran ID field. (rules TIRC-BR-067)

### Requirement 10: TIRC-REQ-F-072 (business rule)

**Business need (TIRC-C06-N-06):** The system shall open the transaction detail view for the first row marked 'S' or 's', ignoring any further marked rows, and shall forget any earlier selection when no row is marked.

**As built today:** When the user presses Enter on the transaction list, the system shall take the first row, checking rows 1 to 10 from the top, whose selection field is not blank, record that row's selection code and transaction ID as the selection, and ignore any further marked rows.

#### Acceptance criteria

1. When the user presses Enter on the transaction list, the system shall take the first row, checking rows 1 to 10 from the top, whose selection field is not blank, record that row's selection code and transaction ID as the selection, and ignore any further marked rows. (rules TIRC-BR-068)
2. GIVEN row 3 selection: S; row 3 transaction ID: 0000000000000013; rows 1-2 selection: blank WHEN the Transaction List processes these inputs THEN The selection is code 'S' with transaction 0000000000000013. (TIRC-C06-AC-04; TIRC-BR-068) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN row 2 selection: S; row 2 transaction ID: 0000000000000012; row 7 selection: S WHEN the Transaction List processes these inputs THEN Only row 2 (transaction 0000000000000012) is taken; the mark on row 7 is ignored. (TIRC-C06-AC-05; TIRC-BR-068) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 11: TIRC-REQ-F-073 (design note)

**Business need (TIRC-C06-N-06):** The system shall open the transaction detail view for the first row marked 'S' or 's', ignoring any further marked rows, and shall forget any earlier selection when no row is marked.

**As built today:** When the user presses Enter and no row on the transaction list is marked, the system shall clear any previous selection code and selected transaction ID.

#### Acceptance criteria

1. When the user presses Enter and no row on the transaction list is marked, the system shall clear any previous selection code and selected transaction ID. (rules TIRC-BR-069)
2. GIVEN rows 1-10 selection: all blank WHEN the Transaction List processes these inputs THEN No transaction is selected and the list is shown again. (TIRC-C06-AC-06; TIRC-BR-069) *Legacy interaction: Enter, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 12: TIRC-REQ-F-074 (business rule)

**Business need (TIRC-C06-N-06):** The system shall open the transaction detail view for the first row marked 'S' or 's', ignoring any further marked rows, and shall forget any earlier selection when no row is marked.

**As built today:** When the recorded selection code is 'S' or 's' and the selected transaction ID is not blank, the system shall open the transaction detail view (COTRN01C), passing the selected transaction ID, from-transaction 'CT00', from-program 'COTRN00C' and a fresh-entry context of 0.

#### Acceptance criteria

1. When the recorded selection code is 'S' or 's' and the selected transaction ID is not blank, the system shall open the transaction detail view (COTRN01C), passing the selected transaction ID, from-transaction 'CT00', from-program 'COTRN00C' and a fresh-entry context of 0. (rules TIRC-BR-070)
2. GIVEN row 3 selection: s; row 3 transaction ID: 0000000000000013 WHEN the Transaction List processes these inputs THEN The transaction detail view opens for transaction 0000000000000013. (TIRC-C06-AC-07; TIRC-BR-070)
3. GIVEN row 1 selection: S; row 1 transaction ID: blank WHEN the Transaction List processes these inputs THEN The detail view is not opened; the list is shown again. (TIRC-C06-AC-08; TIRC-BR-070)

### Requirement 13: TIRC-REQ-N-001 (design note)

**Business need (TIRC-C06-N-07):** The system shall keep the user's place in the list between interactions until they leave it.

**As built today:** The system shall, after handling each transaction list interaction that does not leave the screen, wait for the user's next input under transaction CT00, keeping the session data.

#### Acceptance criteria

1. The system shall, after handling each transaction list interaction that does not leave the screen, wait for the user's next input under transaction CT00, keeping the session data. (rules TIRC-BR-071)
2. GIVEN Key: Enter WHEN the transaction list processes these inputs THEN The list is shown and the next key press is handled again by the transaction list (CT00). (TIRC-C06-AC-09; TIRC-BR-071)

## Screens and components

### Transactions (S-TRANSACTION-LIST)

Browse the transactions on file ten at a time, jump to a transaction ID, and open any row to see its details.

Prototype: `ui-reference/index.html#/S-TRANSACTION-LIST`. Replaces the legacy screens COTRN0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Start at transaction ID | search | Optional transaction ID to start the list from (the next higher ID if it does not exist) | Digits only: 'Tran ID must be Numeric ...'. If no transaction is at or after it: 'You are at the top of the page...' |  |  |
| Go | button | Shows page 1 from the start ID, or from the first transaction when blank |  |  | TIRC-REQ-F-064, TIRC-REQ-F-065 |
| View | link | Row action on each transaction (the transaction ID is also a link); replaces typing S beside a row, so 'Invalid selection. Valid value is S' cannot occur |  | S-TRANSACTION-VIEW | TIRC-REQ-F-072 |
| Previous page / Next page | button | Table paging; Previous is disabled on page 1 and Next after the last transaction, with 'You have reached the top of the page' or 'You have reached the bottom of the page' as status text |  |  |  |
| Message | message | 'Unable to lookup transaction...' when the file cannot be read; keys other than the listed shortcuts do nothing instead of showing 'Invalid key pressed. Please see below...' |  |  | TIRC-REQ-F-071 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Signed in as | display | Signed-on user ID with a Sign out link; a screen opened without a session goes to sign-on |  |  | TIRC-REQ-F-063 |

Also in its journeys, with nothing of this capability: Transaction (S-TRANSACTION-VIEW).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TIRC-BR-063 Screen navigation and session entry rules: a paging key, an exit key.
- TIRC-BR-065 Warn already at top of list: a paging key.
- TIRC-BR-066 Warn already at bottom of list: a paging key.
- TIRC-BR-067 Reject unsupported key with message: an unsupported key, a paging key.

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
| TIRC-BR-061 | Screen navigation and session entry rules | business rule | WHEN the transaction list is started without any session data, THE transaction list SHALL transfer the user to the sign-on screen (COSGN00C). | high | app/cbl/COTRN00C.cbl:95-141, app/cbl/COTRN00C.cbl:510-521, app/cpy/CSMSG01Y.cpy:20-21, app/cbl/COTRN00C.cbl:36-37 |
| TIRC-BR-062 | Show first transaction page on entry | formatting | WHEN the transaction list is entered for the first time from another screen, THE transaction list SHALL clear any message, mark the session as already entered and show page 1 starting from the first transaction on file. | high | app/cbl/COTRN00C.cbl:95-141, app/cbl/COTRN00C.cbl:510-521, app/cpy/CSMSG01Y.cpy:20-21, app/cbl/COTRN00C.cbl:36-37 |
| TIRC-BR-063 | Screen navigation and session entry rules | legacy interaction | WHEN the user on the transaction list presses Enter, THE transaction list SHALL process the row selection or Tran ID search; PF3 SHALL return to the main menu (COMEN01C); PF7 and PF8 SHALL page backward and forward. | high | app/cbl/COTRN00C.cbl:95-141, app/cbl/COTRN00C.cbl:510-521, app/cpy/CSMSG01Y.cpy:20-21, app/cbl/COTRN00C.cbl:36-37 |
| TIRC-BR-064 | Reject non-numeric transaction ID entry | business rule | WHEN the user presses Enter with a Tran ID that is not blank and not all digits, THE transaction list SHALL show 'Tran ID must be Numeric ...' with the cursor on the Tran ID field and SHALL not show a new list. | high | app/cbl/COTRN00C.cbl:206-229, app/cbl/COTRN00C.cbl:279-289, app/cbl/COTRN00C.cbl:591-600 |
| TIRC-BR-065 | Warn already at top of list | legacy interaction | WHEN the user presses PF7 while on page 1 (or no page yet), THE transaction list SHALL show 'You are already at the top of the page...' and redisplay the screen without clearing it and without reading the file. | high | app/cbl/COTRN00C.cbl:234-274, app/cbl/COTRN00C.cbl:305-320, app/cbl/COTRN00C.cbl:61-68, app/cbl/COTRN00C.cbl:533-548 |
| TIRC-BR-066 | Warn already at bottom of list | legacy interaction | WHEN the user presses PF8 and the last page shown found no further transactions (next page flag 'N'), THE transaction list SHALL show 'You are already at the bottom of the page...' and redisplay the screen without clearing it and without reading the file. | high | app/cbl/COTRN00C.cbl:234-274, app/cbl/COTRN00C.cbl:305-320, app/cbl/COTRN00C.cbl:61-68, app/cbl/COTRN00C.cbl:533-548 |
| TIRC-BR-067 | Reject unsupported key with message | legacy interaction | WHEN the user presses any key other than Enter, PF3, PF7 or PF8, THE transaction list SHALL redisplay the screen with 'Invalid key pressed. Please see below...' and the cursor on the Tran ID field. | high | app/cbl/COTRN00C.cbl:95-141, app/cbl/COTRN00C.cbl:510-521, app/cpy/CSMSG01Y.cpy:20-21, app/cbl/COTRN00C.cbl:36-37 |
| TIRC-BR-068 | Capture selection from row one | business rule | WHEN the user presses Enter on the transaction list, THE Transaction List SHALL take the first row, checking rows 1 to 10 from the top, whose selection field is not blank, and record that row's selection code and transaction ID as the selection; any further marked rows are ignored. | high | app/cbl/COTRN00C.cbl:146-182, app/cbl/COTRN00C.cbl:183-195, app/cbl/COTRN00C.cbl:36-37 |
| TIRC-BR-069 | Selecting a transaction row with 'S' opens the transaction detail view | design note | WHEN the user presses Enter and no row on the transaction list is marked, THE Transaction List SHALL clear any previous selection code and selected transaction ID. | high | app/cbl/COTRN00C.cbl:146-182, app/cbl/COTRN00C.cbl:183-195, app/cbl/COTRN00C.cbl:36-37 |
| TIRC-BR-070 | Open selected transaction details | business rule | WHEN the recorded selection code is 'S' or 's' and the selected transaction ID is not blank, THE Transaction List SHALL open the transaction detail view (program COTRN01C), passing the selected transaction ID, from-transaction 'CT00', from-program 'COTRN00C' and a fresh-entry context of 0. | high | app/cbl/COTRN00C.cbl:146-182, app/cbl/COTRN00C.cbl:183-195, app/cbl/COTRN00C.cbl:36-37 |
| TIRC-BR-071 | Screen navigation and session entry rules | design note | THE transaction list SHALL, after handling each screen interaction that does not leave the screen, wait for the user's next input under transaction CT00, keeping the session data. | high | app/cbl/COTRN00C.cbl:95-141, app/cbl/COTRN00C.cbl:510-521, app/cpy/CSMSG01Y.cpy:20-21, app/cbl/COTRN00C.cbl:36-37 |

### Worked examples

- TIRC-BR-061: Session data = none (started directly by transaction CT00) → The sign-on screen is shown.
- TIRC-BR-062: Menu option = 6 'Transaction List' → The list opens on page 1 with the first 10 transactions.
- TIRC-BR-063: Key = PF3 → The main menu is shown.
- TIRC-BR-063: Key = PF8; Next page = available → The next 10 transactions are shown.
- TIRC-BR-064: Tran ID = ABC123; Key = Enter → 'Tran ID must be Numeric ...' is shown and the list is not refreshed.
- TIRC-BR-065: Page = 1; Key = PF7 → 'You are already at the top of the page...' is shown; the same 10 rows stay on screen.
- TIRC-BR-066: Rows after current page = none; Key = PF8 → 'You are already at the bottom of the page...' is shown; the screen is unchanged.
- TIRC-BR-067: Key = PF5 → 'Invalid key pressed. Please see below...' is shown.
- TIRC-BR-068: row 3 selection = S; row 3 transaction ID = 0000000000000013; rows 1-2 selection = blank → The selection is code 'S' with transaction 0000000000000013.
- TIRC-BR-068: row 2 selection = S; row 2 transaction ID = 0000000000000012; row 7 selection = S → Only row 2 (transaction 0000000000000012) is taken; the mark on row 7 is ignored.
- TIRC-BR-069: rows 1-10 selection = all blank → No transaction is selected and the list is shown again.
- TIRC-BR-070: row 3 selection = s; row 3 transaction ID = 0000000000000013 → The transaction detail view opens for transaction 0000000000000013.
- TIRC-BR-070: row 1 selection = S; row 1 transaction ID = blank → The detail view is not opened; the list is shown again.
- TIRC-BR-071: Key = Enter → The list is shown and the next key press is handled again by the transaction list (CT00).

## Decision tables

#### Transaction list key handling

| Key pressed | Page position | Transaction list response | Rule |
|---|---|---|---|
| Enter | any | Process the row selection or Tran ID search | TIRC-BR-063 |
| PF3 | any | Return to the main menu (COMEN01C) | TIRC-BR-063 |
| PF7 | after page 1 | Page backward | TIRC-BR-063 |
| PF7 | on page 1 (or no page yet) | Show 'You are already at the top of the page...'; redisplay without clearing and without reading the file | TIRC-BR-065 |
| PF8 | further transactions exist | Page forward | TIRC-BR-063 |
| PF8 | last page found no further transactions (next page flag 'N') | Show 'You are already at the bottom of the page...'; redisplay without clearing and without reading the file | TIRC-BR-066 |
| any other key | any | Redisplay with 'Invalid key pressed. Please see below...', cursor on Tran ID | TIRC-BR-067 |

#### Transaction list row selection on Enter

| Rows marked | Selection code | Selected transaction ID | Selection result | Rule |
|---|---|---|---|---|
| none | n/a | n/a | Clear any previous selection code and selected transaction ID | TIRC-BR-069 |
| one or more | first marked row's code | first marked row's ID | Record the first marked row (rows 1 to 10) as the selection; ignore further marked rows | TIRC-BR-068 |
| one or more | 'S' or 's' | not blank | Open the transaction detail view (COTRN01C) with the selected transaction ID | TIRC-BR-070 |
| one or more | any code other than 'S' or 's' | not blank | **Gap:** No rule says what happens when a row is marked with a code other than 'S'/'s'. | |
| one or more | 'S' or 's' | blank | **Gap:** No rule says what happens when 'S' is recorded but the selected transaction ID is blank. | |


## Design notes

- TIRC-BR-069: Hold the selected row and transaction ID only for the current request, and clear them from the screen state when no row is marked, so a stale selection never opens a transaction.
- TIRC-BR-071: Keep the list's paging state (page number, first and last IDs, next-page flag) in the user's session or the client between requests, so the screen stays stateful across interactions.

## Open questions

- SME-158: On the transaction list screen, what should happen when someone opens it directly, with no information passed in from a previous screen? (Business analyst) On TIRC-BR-064, TIRC-BR-065, TIRC-BR-066, TIRC-BR-062, TIRC-BR-067, TIRC-BR-068, TIRC-BR-070.
- SME-159: When paging back through the transaction list, what has to be true for the page number to go down by one? In particular, does there also have to be a 'next page' marker set, or is it enough that the earlier records were read without reaching the start of the list and without an error, and that the page number is above 1? Otherwise the page number is set to 1. (Business analyst) On TIRC-BR-064, TIRC-BR-065, TIRC-BR-066, TIRC-BR-062, TIRC-BR-067, TIRC-BR-068, TIRC-BR-070.
- SME-160: On the transaction list, do rows 2 to 9 show the same four values as rows 1 and 10: transaction ID, formatted date, description and formatted amount? (Business analyst) On TIRC-BR-064, TIRC-BR-065, TIRC-BR-066, TIRC-BR-062, TIRC-BR-067, TIRC-BR-068, TIRC-BR-070.
- SME-161: Which transaction data store does the transaction list screen read from? (Data architect) On TIRC-BR-064, TIRC-BR-065, TIRC-BR-066, TIRC-BR-062, TIRC-BR-067, TIRC-BR-068, TIRC-BR-070.
- SME-163: When a user searches the transaction list by a transaction ID shorter than 16 digits (for example '123'), should the search be accepted as entered, padded to 16 digits, or rejected? Today it is probably rejected. (Card operations SME) On TIRC-BR-064.
- DEF-056: Is this intended? After rejecting a non-numeric Tran ID the program still starts a file browse with the previous key and never ends it; if that start finds nothing, a second screen with 'You are at the top of the page...' replaces the error message. (Subject-matter expert) On TIRC-BR-064.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).
