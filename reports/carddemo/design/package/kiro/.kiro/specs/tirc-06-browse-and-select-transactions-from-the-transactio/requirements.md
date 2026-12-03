# Requirements: Browse and select transactions from the transaction list (TIRC-C06)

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
