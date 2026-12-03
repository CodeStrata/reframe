# Browse the transaction type list and leave it (TTRDM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Type Reference Maintenance · Transaction Type Reference Data Maintenance · runs as online · risk low

## Introduction

Guides administrators on the transaction type list: tells them when they are at the first or last page, shows what to do next, and lets them go to the add/update screen (PF2) or back to the admin menu (PF3). It must always show the most important message (success or filter error) rather than routine page guidance.

**User story:** As an administrator, I want to page through the transaction type list, see guidance for the next action, and move to the add screen or back to the menu, so that I can find and maintain reference data.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C07-N-01**: The system shall tell the administrator 'No previous pages to display' when paging back from page 1, and at the end of the list show 'Type U to update, D to delete any record' on the first F8 and 'No more pages to display' on a second consecutive F8. (restates TTRDM-REQ-F-063, TTRDM-REQ-F-064)
- **TTRDM-C07-N-02**: The system shall give success and filter-error messages priority over page-boundary messages and guidance, and otherwise show 'Type U to update, D to delete any record', centred in its 45-character line and not shown when 'No records found for this search condition.' applies. (restates TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067, TTRDM-REQ-N-002)
- **TTRDM-C07-N-03**: The system shall take the administrator back to the admin menu (or the screen that opened the list) with PF3, saving work first, and to the transaction type add/update screen with PF2. (restates TTRDM-REQ-F-068, TTRDM-REQ-F-069)

## Requirements

### Requirement 1: TTRDM-REQ-F-063 (legacy interaction)

**Business need (TTRDM-C07-N-01):** The system shall tell the administrator 'No previous pages to display' when paging back from page 1, and at the end of the list show 'Type U to update, D to delete any record' on the first F8 and 'No more pages to display' on a second consecutive F8.

**As built today:** When the operator presses F7 while on page 1, the system shall re-read and redisplay the first page and show 'No previous pages to display' with no information message.

#### Acceptance criteria

1. When the operator presses F7 while on page 1, the system shall re-read and redisplay the first page and show 'No previous pages to display' with no information message. (rules TTRDM-BR-073, TTRDM-BR-074)

### Requirement 2: TTRDM-REQ-F-064 (legacy interaction)

**Business need (TTRDM-C07-N-01):** The system shall tell the administrator 'No previous pages to display' when paging back from page 1, and at the end of the list show 'Type U to update, D to delete any record' on the first F8 and 'No more pages to display' on a second consecutive F8.

**As built today:** When the operator presses F8 and there is no further page, the system shall redisplay the current page, show 'Type U to update, D to delete any record' on the first such press and note that the last page has been shown, and show 'No more pages to display' on a second consecutive F8.

#### Acceptance criteria

1. When the operator presses F8 and there is no further page, the system shall redisplay the current page, show 'Type U to update, D to delete any record' on the first such press and note that the last page has been shown, and show 'No more pages to display' on a second consecutive F8. (rules TTRDM-BR-075, TTRDM-BR-076)

### Requirement 3: TTRDM-REQ-F-065 (formatting)

**Business need (TTRDM-C07-N-02):** The system shall give success and filter-error messages priority over page-boundary messages and guidance, and otherwise show 'Type U to update, D to delete any record', centred in its 45-character line and not shown when 'No records found for this search condition.' applies.

**As built today:** When the type code filter or the description filter is invalid or finds no records, the system shall show no information message, leaving only the error message.

#### Acceptance criteria

1. When the type code filter or the description filter is invalid or finds no records, the system shall show no information message, leaving only the error message. (rules TTRDM-BR-077)
2. GIVEN Type code filter: AB WHEN the transaction type list screen processes these inputs THEN Error 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER' is shown; info line is blank. (TTRDM-C07-AC-01; TTRDM-BR-077)

### Requirement 4: TTRDM-REQ-F-066 (formatting)

**Business need (TTRDM-C07-N-02):** The system shall give success and filter-error messages priority over page-boundary messages and guidance, and otherwise show 'Type U to update, D to delete any record', centred in its 45-character line and not shown when 'No records found for this search condition.' applies.

**As built today:** When a delete or update has just succeeded or a filter is in error, the system shall show that message instead of the page-boundary messages.

#### Acceptance criteria

1. When a delete or update has just succeeded or a filter is in error, the system shall show that message instead of the page-boundary messages. (rules TTRDM-BR-078)
2. GIVEN A delete has just succeeded on the list WHEN The list screen is shown THEN The message is 'HIGHLIGHTED row deleted.Hit Enter to continue' and neither 'No previous pages to display' nor 'No more pages to display' is shown (TTRDM-C07-AC-04; TTRDM-BR-078)
3. GIVEN The administrator is on page 1 and enters an invalid type code filter WHEN The administrator presses F7 THEN The filter error message is shown instead of 'No previous pages to display' (TTRDM-C07-AC-05; TTRDM-BR-078)

### Requirement 5: TTRDM-REQ-F-067 (formatting)

**Business need (TTRDM-C07-N-02):** The system shall give success and filter-error messages priority over page-boundary messages and guidance, and otherwise show 'Type U to update, D to delete any record', centred in its 45-character line and not shown when 'No records found for this search condition.' applies.

**As built today:** When none of the other message cases applies, the system shall show 'Type U to update, D to delete any record'.

#### Acceptance criteria

1. When none of the other message cases applies, the system shall show 'Type U to update, D to delete any record'. (rules TTRDM-BR-079)
2. GIVEN Key pressed: Enter; Row actions: none WHEN the transaction type list screen processes these inputs THEN Info line shows 'Type U to update, D to delete any record'. (TTRDM-C07-AC-02; TTRDM-BR-079)

### Requirement 6: TTRDM-REQ-N-002 (formatting)

**Business need (TTRDM-C07-N-02):** The system shall give success and filter-error messages priority over page-boundary messages and guidance, and otherwise show 'Type U to update, D to delete any record', centred in its 45-character line and not shown when 'No records found for this search condition.' applies.

**As built today:** The system shall show the chosen information message centred in its 45-character line, and shall not show it when the message 'No records found for this search condition.' applies.

#### Acceptance criteria

1. The system shall show the chosen information message centred in its 45-character line, and shall not show it when the message 'No records found for this search condition.' applies. (rules TTRDM-BR-080)
2. GIVEN Info message: 'HIGHLIGHTED row was updated' (27 characters) WHEN the transaction type list screen processes these inputs THEN Message starts at position 10 of the 45-character line. (TTRDM-C07-AC-03; TTRDM-BR-080)

### Requirement 7: TTRDM-REQ-F-068 (legacy interaction)

**Business need (TTRDM-C07-N-03):** The system shall take the administrator back to the admin menu (or the screen that opened the list) with PF3, saving work first, and to the transaction type add/update screen with PF2.

**As built today:** When the user presses PF3 (or PF15) on the transaction type list, the system shall commit its work and transfer to the recorded calling program, or to the admin menu COADM01C (transaction 'CA00') when none is recorded or the recorded caller is the list itself.

#### Acceptance criteria

1. When the user presses PF3 (or PF15) on the transaction type list, the system shall commit its work and transfer to the recorded calling program, or to the admin menu COADM01C (transaction 'CA00') when none is recorded or the recorded caller is the list itself. (rules TTRDM-BR-081)

### Requirement 8: TTRDM-REQ-F-069 (legacy interaction)

**Business need (TTRDM-C07-N-03):** The system shall take the administrator back to the admin menu (or the screen that opened the list) with PF3, saving work first, and to the transaction type add/update screen with PF2.

**As built today:** When the user presses PF2 (or PF14) on a list screen already displayed, the system shall transfer to the transaction type add/update program COTRTUPC without committing first.

#### Acceptance criteria

1. When the user presses PF2 (or PF14) on a list screen already displayed, the system shall transfer to the transaction type add/update program COTRTUPC without committing first. (rules TTRDM-BR-082)

## Screens and components

### Transaction types (S-TRANTYPE-LIST)

Browse, filter and maintain the transaction type reference table in one place: filter by code or description, page through the table, edit a description in its row or delete a type after a confirmation, and start adding a new type.

Prototype: `ui-reference/index.html#/S-TRANTYPE-LIST`. Replaces the legacy screens CTRTLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| No matching transaction types | message | Error under the filters, linked to the filter fields, with no other information message | When the filters match nothing: 'No Records found for these filter conditions' (filter fields marked, focus on the first) - change or clear the filters; when nothing matches on the first page: 'No records found for this search condition.'; when the count cannot be read: 'Error reading TRANSACTION_TYPE table' with the database code. |  | TTRDM-REQ-F-065 |
| Add transaction type | button | Opens the details screen ready to enter a new code |  | S-TRANTYPE-DETAIL | TTRDM-REQ-F-069 |
| Transaction types | table | Type code and description in ascending code order, 7 rows per page by default, Previous/Next page buttons with page number; Previous is disabled on the first page and Next on the last, announced as 'No previous pages to display' / 'No more pages to display'; each row has Edit and Delete actions |  |  | TTRDM-REQ-F-063, TTRDM-REQ-F-064 |
| Result | message | Success naming the type ('Transaction type 05 was updated', 'Transaction type 05 deleted') or the error, in a live region above the table; these replace the page-boundary hints | Update: 'Record not found. Deleted by others ?' - reload the list; 'Deadlock. Someone else updating ?' - try again; 'Update failed with' the database code. Delete: 'Please delete associated child records first:' with the database detail - remove the type's categories first; 'Delete failed with message:' with the database detail. The edit or delete stays open so it can be retried. |  | TTRDM-REQ-F-066, TTRDM-REQ-F-067, TTRDM-REQ-N-002 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Admin menu | link | Returns to the administration menu, keeping the administrator role; nothing unsaved is applied |  |  | TTRDM-REQ-F-068 |

Also in its journeys, with nothing of this capability: Transaction type details (S-TRANTYPE-DETAIL).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TTRDM-BR-073 Selecting the guidance message shown to the user: a paging key.
- TTRDM-BR-074 Refresh first page on page up: a paging key.
- TTRDM-BR-075 Guide actions on final page: a paging key.
- TTRDM-BR-076 Warn no more pages: a paging key.
- TTRDM-BR-081 Exit to calling program on PF3: an exit key, session plumbing.
- TTRDM-BR-082 Navigate to add screen on PF2: an exit key.

## Data models

#### TRANSACTION_TYPE

Table of COTRTLIC. Source: `app/app-transaction-type-db2/ddl/TRNTYPE.ddl`.

Table `TRANSACTION_TYPE`:

| Column | Key | Declared as | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TR_TYPE | primary | CHAR(2) NOT NULL | text, 2 characters |  |  |  |
| TR_DESCRIPTION |  | VARCHAR(50) NOT NULL | text, 50 characters |  |  |  |

Host variables: copybook DCLTRTYP, declared as the table is.
Also defined in: `app/app-transaction-type-db2/ctl/DB2CREAT.ctl`.

- COCOM01Y (working storage of COTRTLIC): see data-contracts.md.
- COTTL01Y (working storage of COTRTLIC): see data-contracts.md.
- CSDAT01Y (working storage of COTRTLIC): see data-contracts.md.
- CSDB2RPY (working storage of COTRTLIC): see data-contracts.md.
- CSDB2RWY (working storage of COTRTLIC): see data-contracts.md.
- CSMSG01Y (working storage of COTRTLIC): see data-contracts.md.
- CSSTRPFY (working storage of COTRTLIC): see data-contracts.md.
- CSUSR01Y (working storage of COTRTLIC): see data-contracts.md.
- CVACT02Y (working storage of COTRTLIC): see data-contracts.md.
- CVCRD01Y (working storage of COTRTLIC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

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

### Worked examples

- TTRDM-BR-073: Page = 1; Key pressed = F7 → 'No previous pages to display'.
- TTRDM-BR-074: Page = 1; Key = F7 → Page 1 shown again with 'No previous pages to display'
- TTRDM-BR-075: Next page exists = no; Key pressed = F8 (first time) → Info line shows 'Type U to update, D to delete any record'.
- TTRDM-BR-075: Next page exists = no; Key pressed = F8 again → 'No more pages to display'.
- TTRDM-BR-076: Page = last page; Key = F8 (first time) → Same page shown with 'Type U to update, D to delete any record'
- TTRDM-BR-076: Page = last page; Key = F8 again → Same page shown with 'No more pages to display'
- TTRDM-BR-077: Type code filter = AB → Error 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER' is shown; info line is blank.
- TTRDM-BR-079: Key pressed = Enter; Row actions = none → Info line shows 'Type U to update, D to delete any record'.
- TTRDM-BR-080: Info message = 'HIGHLIGHTED row was updated' (27 characters) → Message starts at position 10 of the 45-character line.
- TTRDM-BR-081: screen = transaction type list, page 2; key = PF3 → Work is committed and the admin menu COADM01C is shown
- TTRDM-BR-082: screen = transaction type list; key = PF2 → Control passes to COTRTUPC to add a transaction type

## Decision tables

#### Information message on the transaction type list

| Situation | Information message shown | Rule |
|---|---|---|
| Delete has just succeeded | 'HIGHLIGHTED row deleted.Hit Enter to continue' |  |
| Update has just succeeded | 'HIGHLIGHTED row was updated' |  |
| Filter invalid or finds no records | No information message; only the error message | TTRDM-BR-077 |
| F7 on the first page | 'No previous pages to display' and no information message | TTRDM-BR-073 |
| F8 with no further page, first press | 'Type U to update, D to delete any record' | TTRDM-BR-075 |
| F8 with no further page, second consecutive press | 'No more pages to display' | TTRDM-BR-076 |
| Exactly one row 'U', Enter, filters valid and unchanged | 'Update HIGHLIGHTED row. Press F10 to save' |  |
| None of the above | 'Type U to update, D to delete any record' | TTRDM-BR-079 |


## Design notes

None.

## Open questions

- SME-175: On the transaction type list screen, what should PF3 do? One rule says it returns to the screen the user came from. Other rules say that in some cases it clears the list and shows the first page again, or treats the key press as Enter (for example, when the user came from the add/update transaction). Which behaviour takes precedence, and when? (Business analyst) On TTRDM-BR-081, TTRDM-BR-082.
- SME-179: On the transaction type list, what counts as the type-code filter or the description filter having 'changed', and what check runs when the type-code filter is blank? (Business analyst) On TTRDM-BR-082.
- SME-180: The type-code filter's error message says it must be a 2-digit number, but only numeric entry is checked. Should exactly 2 digits be required? (Business analyst) On TTRDM-BR-082.
- SME-181: On the transaction type list, what should PF3 do when there is no recorded screen to return to? (Business analyst) On TTRDM-BR-082.
- SME-182: Should only administrators be able to maintain transaction types? If so, where is that enforced? This screen sets the user type to administrator when opened directly and to a regular user when going to the add screen. (Security officer) On TTRDM-BR-082.
- DEF-101: Is this intended? 2100-SCREEN-INIT always blanks the info message before 2500-SETUP-MESSAGE runs, so every 'only if no message is set yet' test is always true and the final WHEN OTHER (clear the message) can never be reached; success messages set in the update/delete paragraphs are also discarded and re-set here. (Subject-matter expert) On TTRDM-BR-077, TTRDM-BR-075, TTRDM-BR-079, TTRDM-BR-080.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (5 in all).
