# Feature specification: Browse the transaction type list and leave it

**Feature:** TTRDM-C07 · Transaction Type Reference Data Maintenance · Transaction Type Reference Maintenance

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TTRDM-C07)

As an administrator, I want to page through the transaction type list, see guidance for the next action, and move to the add screen or back to the menu, so that I can find and maintain reference data.

Guides administrators on the transaction type list: tells them when they are at the first or last page, shows what to do next, and lets them go to the add/update screen (PF2) or back to the admin menu (PF3). It must always show the most important message (success or filter error) rather than routine page guidance.

**Acceptance scenarios:**

1. **Given** Type code filter: AB, **when** the transaction type list screen processes these inputs, **then** Error 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER' is shown; info line is blank. (TTRDM-C07-AC-01)
2. **Given** Key pressed: Enter; Row actions: none, **when** the transaction type list screen processes these inputs, **then** Info line shows 'Type U to update, D to delete any record'. (TTRDM-C07-AC-02)
3. **Given** Info message: 'HIGHLIGHTED row was updated' (27 characters), **when** the transaction type list screen processes these inputs, **then** Message starts at position 10 of the 45-character line. (TTRDM-C07-AC-03)
4. **Given** A delete has just succeeded on the list, **when** The list screen is shown, **then** The message is 'HIGHLIGHTED row deleted.Hit Enter to continue' and neither 'No previous pages to display' nor 'No more pages to display' is shown (TTRDM-C07-AC-04)
5. **Given** The administrator is on page 1 and enters an invalid type code filter, **when** The administrator presses F7, **then** The filter error message is shown instead of 'No previous pages to display' (TTRDM-C07-AC-05)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C07-N-01**: The system shall tell the administrator 'No previous pages to display' when paging back from page 1, and at the end of the list show 'Type U to update, D to delete any record' on the first F8 and 'No more pages to display' on a second consecutive F8. (restates TTRDM-REQ-F-063, TTRDM-REQ-F-064)
- **TTRDM-C07-N-02**: The system shall give success and filter-error messages priority over page-boundary messages and guidance, and otherwise show 'Type U to update, D to delete any record', centred in its 45-character line and not shown when 'No records found for this search condition.' applies. (restates TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067, TTRDM-REQ-N-002)
- **TTRDM-C07-N-03**: The system shall take the administrator back to the admin menu (or the screen that opened the list) with PF3, saving work first, and to the transaction type add/update screen with PF2. (restates TTRDM-REQ-F-068, TTRDM-REQ-F-069)

## Requirements

### Functional requirements

- **TTRDM-REQ-F-063** (legacy interaction): The system shall tell the administrator 'No previous pages to display' when paging back from page 1, and at the end of the list show 'Type U to update, D to delete any record' on the first F8 and 'No more pages to display' on a second consecutive F8. *As built today:* When the operator presses F7 while on page 1, the system shall re-read and redisplay the first page and show 'No previous pages to display' with no information message. Rules: TTRDM-BR-073, TTRDM-BR-074.
- **TTRDM-REQ-F-064** (legacy interaction): The system shall tell the administrator 'No previous pages to display' when paging back from page 1, and at the end of the list show 'Type U to update, D to delete any record' on the first F8 and 'No more pages to display' on a second consecutive F8. *As built today:* When the operator presses F8 and there is no further page, the system shall redisplay the current page, show 'Type U to update, D to delete any record' on the first such press and note that the last page has been shown, and show 'No more pages to display' on a second consecutive F8. Rules: TTRDM-BR-075, TTRDM-BR-076.
- **TTRDM-REQ-F-065** (formatting): The system shall give success and filter-error messages priority over page-boundary messages and guidance, and otherwise show 'Type U to update, D to delete any record', centred in its 45-character line and not shown when 'No records found for this search condition.' applies. *As built today:* When the type code filter or the description filter is invalid or finds no records, the system shall show no information message, leaving only the error message. Rules: TTRDM-BR-077.
- **TTRDM-REQ-F-066** (formatting): The system shall give success and filter-error messages priority over page-boundary messages and guidance, and otherwise show 'Type U to update, D to delete any record', centred in its 45-character line and not shown when 'No records found for this search condition.' applies. *As built today:* When a delete or update has just succeeded or a filter is in error, the system shall show that message instead of the page-boundary messages. Rules: TTRDM-BR-078.
- **TTRDM-REQ-F-067** (formatting): The system shall give success and filter-error messages priority over page-boundary messages and guidance, and otherwise show 'Type U to update, D to delete any record', centred in its 45-character line and not shown when 'No records found for this search condition.' applies. *As built today:* When none of the other message cases applies, the system shall show 'Type U to update, D to delete any record'. Rules: TTRDM-BR-079.
- **TTRDM-REQ-N-002** (formatting): The system shall give success and filter-error messages priority over page-boundary messages and guidance, and otherwise show 'Type U to update, D to delete any record', centred in its 45-character line and not shown when 'No records found for this search condition.' applies. *As built today:* The system shall show the chosen information message centred in its 45-character line, and shall not show it when the message 'No records found for this search condition.' applies. Rules: TTRDM-BR-080.
- **TTRDM-REQ-F-068** (legacy interaction): The system shall take the administrator back to the admin menu (or the screen that opened the list) with PF3, saving work first, and to the transaction type add/update screen with PF2. *As built today:* When the user presses PF3 (or PF15) on the transaction type list, the system shall commit its work and transfer to the recorded calling program, or to the admin menu COADM01C (transaction 'CA00') when none is recorded or the recorded caller is the list itself. Rules: TTRDM-BR-081.
- **TTRDM-REQ-F-069** (legacy interaction): The system shall take the administrator back to the admin menu (or the screen that opened the list) with PF3, saving work first, and to the transaction type add/update screen with PF2. *As built today:* When the user presses PF2 (or PF14) on a list screen already displayed, the system shall transfer to the transaction type add/update program COTRTUPC without committing first. Rules: TTRDM-BR-082.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-073 | Selecting the guidance message shown to the user | legacy interaction | WHEN F7 is pressed on the first page, THE transaction type list screen SHALL show 'No previous pages to display' and no information message. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:236-248, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1276-1285, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1320-1322, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1580 |
| TTRDM-BR-074 | Refresh first page on page up | legacy interaction | WHEN the operator presses F7 while on page 1, THE Transaction Type List SHALL re-read and redisplay the first page and show 'No previous pages to display'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:721-734, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:657-661, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:766-767, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:870-878 |
| TTRDM-BR-075 | Guide actions on final page | legacy interaction | WHEN F8 is pressed with no further page for the first time, THE transaction type list screen SHALL show 'Type U to update, D to delete any record' and note that the last page has been shown; a further F8 SHALL show 'No more pages to display' instead. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:236-248, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1276-1285, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1320-1322, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1580 |
| TTRDM-BR-076 | Warn no more pages | legacy interaction | WHEN the operator presses F8 and there is no further page, THE Transaction Type List SHALL redisplay the current page; the first such press shows 'Type U to update, D to delete any record', and a second consecutive F8 shows 'No more pages to display'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:721-734, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:657-661, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:766-767, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:870-878 |
| TTRDM-BR-077 | Suppress guidance on filter errors | formatting | WHEN the type code filter or the description filter is invalid or finds no records, THE transaction type list screen SHALL show no information message, leaving only the error message. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:236-248, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1276-1285, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1320-1322, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1580 |
| TTRDM-BR-078 | Warn no previous pages | formatting | WHEN a delete or update has just succeeded or a filter is in error, THE Transaction Type List SHALL show that message instead of the page-boundary messages. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:721-734, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:657-661, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:766-767, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:870-878 |
| TTRDM-BR-079 | Show default record-action instructions | formatting | WHEN none of the above cases applies, THE transaction type list screen SHALL show 'Type U to update, D to delete any record'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:236-248, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1276-1285, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1320-1322, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1580 |
| TTRDM-BR-080 | Selecting the guidance message shown to the user | formatting | THE transaction type list screen SHALL show the chosen information message centred in its 45-character line, and SHALL not show it when the message 'No records found for this search condition.' applies. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:236-248, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1276-1285, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1320-1322, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1580 |
| TTRDM-BR-081 | Exit to calling program on PF3 | legacy interaction | WHEN the user presses PF3 (or PF15) on the transaction type list, THE list SHALL commit its work and transfer to the recorded calling program, or to the admin menu COADM01C (transaction 'CA00') when none is recorded or the recorded caller is the list itself; since each screen exchange records the list as caller, this is the admin menu in practice. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:591-625, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:630-652, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:899-903 |
| TTRDM-BR-082 | Navigate to add screen on PF2 | legacy interaction | WHEN the user presses PF2 (or PF14) on a list screen this program has already displayed, THE list SHALL transfer to the transaction type add/update program COTRTUPC without committing first. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:591-625, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:630-652, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:899-903 |

### Key entities

- TRANSACTION_TYPE (table)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSDB2RPY (working storage)
- CSDB2RWY (working storage)
- CSMSG01Y (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CVACT02Y (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-175: On the transaction type list screen, what should PF3 do? One rule says it returns to the screen the user came from. Other rules say that in some cases it clears the list and shows the first page again, or treats the key press as Enter (for example, when the user came from the add/update transaction). Which behaviour takes precedence, and when? (Business analyst) On TTRDM-BR-081, TTRDM-BR-082.
- SME-179: On the transaction type list, what counts as the type-code filter or the description filter having 'changed', and what check runs when the type-code filter is blank? (Business analyst) On TTRDM-BR-082.
- SME-180: The type-code filter's error message says it must be a 2-digit number, but only numeric entry is checked. Should exactly 2 digits be required? (Business analyst) On TTRDM-BR-082.
- SME-181: On the transaction type list, what should PF3 do when there is no recorded screen to return to? (Business analyst) On TTRDM-BR-082.
- SME-182: Should only administrators be able to maintain transaction types? If so, where is that enforced? This screen sets the user type to administrator when opened directly and to a regular user when going to the add screen. (Security officer) On TTRDM-BR-082.
- DEF-101: Is this intended? 2100-SCREEN-INIT always blanks the info message before 2500-SETUP-MESSAGE runs, so every 'only if no message is set yet' test is always true and the final WHEN OTHER (clear the message) can never be reached; success messages set in the update/delete paragraphs are also discarded and re-set here. (Subject-matter expert) On TTRDM-BR-077, TTRDM-BR-075, TTRDM-BR-079, TTRDM-BR-080.

### Decision table gaps

None.
