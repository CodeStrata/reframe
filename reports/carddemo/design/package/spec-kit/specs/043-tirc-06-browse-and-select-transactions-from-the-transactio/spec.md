# Feature specification: Browse and select transactions from the transaction list

**Feature:** TIRC-C06 · Transaction Inquiry Reporting and Consolidation · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TIRC-C06)

As a signed-on user, I want to page through the transactions on file, search by Tran ID and pick one, so that I can find a transaction and open its details.

This is the screen behaviour of the transaction list. It covers sign-on, keys, search by Tran ID, paging limits and choosing a transaction to open in the detail view. Only signed-on users may use it, it must reject a non-numeric Tran ID, and it must open exactly the one transaction the user picked.

**Acceptance scenarios:**

1. **Given** Session data: none (started directly by transaction CT00), **when** the transaction list processes these inputs, **then** The sign-on screen is shown. (TIRC-C06-AC-01)
2. **Given** Menu option: 6 'Transaction List', **when** the transaction list processes these inputs, **then** The list opens on page 1 with the first 10 transactions. (TIRC-C06-AC-02)
3. **Given** Tran ID: ABC123; Key: Enter, **when** the transaction list processes these inputs, **then** 'Tran ID must be Numeric ...' is shown and the list is not refreshed. (TIRC-C06-AC-03)
4. **Given** row 3 selection: S; row 3 transaction ID: 0000000000000013; rows 1-2 selection: blank, **when** the Transaction List processes these inputs, **then** The selection is code 'S' with transaction 0000000000000013. (TIRC-C06-AC-04)
5. **Given** row 2 selection: S; row 2 transaction ID: 0000000000000012; row 7 selection: S, **when** the Transaction List processes these inputs, **then** Only row 2 (transaction 0000000000000012) is taken; the mark on row 7 is ignored. (TIRC-C06-AC-05)
6. **Given** rows 1-10 selection: all blank, **when** the Transaction List processes these inputs, **then** No transaction is selected and the list is shown again. (TIRC-C06-AC-06)
7. **Given** row 3 selection: s; row 3 transaction ID: 0000000000000013, **when** the Transaction List processes these inputs, **then** The transaction detail view opens for transaction 0000000000000013. (TIRC-C06-AC-07)
8. **Given** row 1 selection: S; row 1 transaction ID: blank, **when** the Transaction List processes these inputs, **then** The detail view is not opened; the list is shown again. (TIRC-C06-AC-08)
9. **Given** Key: Enter, **when** the transaction list processes these inputs, **then** The list is shown and the next key press is handled again by the transaction list (CT00). (TIRC-C06-AC-09)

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

### Functional requirements

- **TIRC-REQ-F-063** (business rule): The system shall let only signed-on users see the transaction list, sending anyone else to sign on. *As built today:* When the transaction list is started without any session data, the system shall transfer the user to the sign-on screen (COSGN00C). Rules: TIRC-BR-061.
- **TIRC-REQ-F-064** (formatting): The system shall show the first page of transactions when the user arrives at the list. *As built today:* When the transaction list is entered for the first time from another screen, the system shall clear any message, mark the session as already entered and show page 1 starting from the first transaction on file. Rules: TIRC-BR-062.
- **TIRC-REQ-F-065** (legacy interaction): The system shall let the user search or select, return to the main menu, and page backward and forward, and shall answer any other key with 'Invalid key pressed. Please see below...'. *As built today:* When the user presses Enter on the transaction list, the system shall process the row selection or Tran ID search. Rules: TIRC-BR-063.
- **TIRC-REQ-F-066** (legacy interaction): The system shall let the user search or select, return to the main menu, and page backward and forward, and shall answer any other key with 'Invalid key pressed. Please see below...'. *As built today:* When the user presses PF3 on the transaction list, the system shall return to the main menu (COMEN01C). Rules: TIRC-BR-063.
- **TIRC-REQ-F-067** (legacy interaction): The system shall let the user search or select, return to the main menu, and page backward and forward, and shall answer any other key with 'Invalid key pressed. Please see below...'. *As built today:* When the user presses PF7 or PF8 on the transaction list, the system shall page backward or forward respectively. Rules: TIRC-BR-063.
- **TIRC-REQ-F-068** (business rule): The system shall reject a Tran ID search that is not all digits with 'Tran ID must be Numeric ...'. *As built today:* If the user presses Enter with a Tran ID that is not blank and not all digits, then the system shall show 'Tran ID must be Numeric ...' with the cursor on the Tran ID field and shall not show a new list. Rules: TIRC-BR-064.
- **TIRC-REQ-F-069** (legacy interaction): The system shall tell the user 'You are already at the top of the page...' or 'You are already at the bottom of the page...' when they try to page past the start or end of the list, and keep the current page shown. *As built today:* If the user presses PF7 while on page 1 (or no page yet), then the system shall show 'You are already at the top of the page...' and redisplay the screen without clearing it and without reading the file. Rules: TIRC-BR-065.
- **TIRC-REQ-F-070** (legacy interaction): The system shall tell the user 'You are already at the top of the page...' or 'You are already at the bottom of the page...' when they try to page past the start or end of the list, and keep the current page shown. *As built today:* If the user presses PF8 and the last page shown found no further transactions (next page flag 'N'), then the system shall show 'You are already at the bottom of the page...' and redisplay the screen without clearing it and without reading the file. Rules: TIRC-BR-066.
- **TIRC-REQ-F-071** (legacy interaction): The system shall let the user search or select, return to the main menu, and page backward and forward, and shall answer any other key with 'Invalid key pressed. Please see below...'. *As built today:* If the user presses any key other than Enter, PF3, PF7 or PF8 on the transaction list, then the system shall redisplay the screen with 'Invalid key pressed. Please see below...' and the cursor on the Tran ID field. Rules: TIRC-BR-067.
- **TIRC-REQ-F-072** (business rule): The system shall open the transaction detail view for the first row marked 'S' or 's', ignoring any further marked rows, and shall forget any earlier selection when no row is marked. *As built today:* When the user presses Enter on the transaction list, the system shall take the first row, checking rows 1 to 10 from the top, whose selection field is not blank, record that row's selection code and transaction ID as the selection, and ignore any further marked rows. Rules: TIRC-BR-068.
- **TIRC-REQ-F-073** (design note): The system shall open the transaction detail view for the first row marked 'S' or 's', ignoring any further marked rows, and shall forget any earlier selection when no row is marked. *As built today:* When the user presses Enter and no row on the transaction list is marked, the system shall clear any previous selection code and selected transaction ID. Rules: TIRC-BR-069.
- **TIRC-REQ-F-074** (business rule): The system shall open the transaction detail view for the first row marked 'S' or 's', ignoring any further marked rows, and shall forget any earlier selection when no row is marked. *As built today:* When the recorded selection code is 'S' or 's' and the selected transaction ID is not blank, the system shall open the transaction detail view (COTRN01C), passing the selected transaction ID, from-transaction 'CT00', from-program 'COTRN00C' and a fresh-entry context of 0. Rules: TIRC-BR-070.
- **TIRC-REQ-N-001** (design note): The system shall keep the user's place in the list between interactions until they leave it. *As built today:* The system shall, after handling each transaction list interaction that does not leave the screen, wait for the user's next input under transaction CT00, keeping the session data. Rules: TIRC-BR-071.

### Business rules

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

### Key entities

- CVTRA05Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-158: On the transaction list screen, what should happen when someone opens it directly, with no information passed in from a previous screen? (Business analyst) On TIRC-BR-064, TIRC-BR-065, TIRC-BR-066, TIRC-BR-062, TIRC-BR-067, TIRC-BR-068, TIRC-BR-070.
- SME-159: When paging back through the transaction list, what has to be true for the page number to go down by one? In particular, does there also have to be a 'next page' marker set, or is it enough that the earlier records were read without reaching the start of the list and without an error, and that the page number is above 1? Otherwise the page number is set to 1. (Business analyst) On TIRC-BR-064, TIRC-BR-065, TIRC-BR-066, TIRC-BR-062, TIRC-BR-067, TIRC-BR-068, TIRC-BR-070.
- SME-160: On the transaction list, do rows 2 to 9 show the same four values as rows 1 and 10: transaction ID, formatted date, description and formatted amount? (Business analyst) On TIRC-BR-064, TIRC-BR-065, TIRC-BR-066, TIRC-BR-062, TIRC-BR-067, TIRC-BR-068, TIRC-BR-070.
- SME-161: Which transaction data store does the transaction list screen read from? (Data architect) On TIRC-BR-064, TIRC-BR-065, TIRC-BR-066, TIRC-BR-062, TIRC-BR-067, TIRC-BR-068, TIRC-BR-070.
- SME-163: When a user searches the transaction list by a transaction ID shorter than 16 digits (for example '123'), should the search be accepted as entered, padded to 16 digits, or rejected? Today it is probably rejected. (Card operations SME) On TIRC-BR-064.
- DEF-056: Is this intended? After rejecting a non-numeric Tran ID the program still starts a file browse with the previous key and never ends it; if that start finds nothing, a second screen with 'You are at the top of the page...' replaces the error message. (Subject-matter expert) On TIRC-BR-064.

### Decision table gaps

- Transaction list row selection on Enter: No rule says what happens when a row is marked with a code other than 'S'/'s'.
- Transaction list row selection on Enter: No rule says what happens when 'S' is recorded but the selected transaction ID is blank.
