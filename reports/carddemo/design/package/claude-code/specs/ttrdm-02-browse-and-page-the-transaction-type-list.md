# Browse and page the transaction type list (TTRDM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Type Reference Maintenance · Transaction Type Reference Data Maintenance · runs as online · risk low

## Introduction

Lets online operators page through the transaction types seven at a time, in code order, with any filters they have entered, so they can find the type to review or maintain. It must never skip or repeat types between pages, must say clearly when there is nothing more (or nothing at all) to show, and must start afresh when the operator arrives from elsewhere.

**User story:** As an online operator, I want to page through the transaction types seven at a time, so that I can find the type I need to review or maintain.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C02-N-01**: The system shall list transaction types at most 7 to a page, in ascending type-code order, honouring the type-code and description filters on screen, and know whether a further page exists. (restates TTRDM-REQ-F-010, TTRDM-REQ-F-014)
- **TTRDM-C02-N-02**: The system shall start the list afresh on page 1 with no filters or selections whenever the operator arrives from another screen or returns from the add/update screen with PF3. (restates TTRDM-REQ-F-011)
- **TTRDM-C02-N-03**: The system shall let the operator page forward with PF8 and back with PF7, clearing row selections on each move, staying on page 1 when already there, and simply refreshing the current page when no paging applies. (restates TTRDM-REQ-F-017, TTRDM-REQ-F-018, TTRDM-REQ-F-019, TTRDM-REQ-F-020)
- **TTRDM-C02-N-04**: The system shall tell the operator 'No more pages for these search conditions' when PF8 finds no further page, and 'No records found for this search condition.' when nothing matches on page 1. (restates TTRDM-REQ-F-015, TTRDM-REQ-F-016)
- **TTRDM-C02-N-05**: The system shall show the action guidance again at the end of the list after any key other than F8, keeping 'No more pages to display' for consecutive F8 presses only. (restates TTRDM-REQ-F-021)
- **TTRDM-C02-N-06**: The system shall check each submission in a fixed order (row actions, then the description filter, then the type-code filter, then whether the filters match anything), treating a row description of '*' or blank as not entered. (restates TTRDM-REQ-F-012, TTRDM-REQ-F-013)
- **TTRDM-C02-N-07**: The system shall show the operator the error for any rejected input and redisplay the screen, refreshing the page only when neither search filter was rejected. (restates TTRDM-REQ-F-022)

## Requirements

### Requirement 1: TTRDM-REQ-F-010 (formatting)

**Business need (TTRDM-C02-N-01):** The system shall list transaction types at most 7 to a page, in ascending type-code order, honouring the type-code and description filters on screen, and know whether a further page exists.

**As built today:** The system shall show at most 7 transaction types per page, in ascending type-code order, starting at the page's start code and applying any type-code and description filters on screen.

#### Acceptance criteria

1. The system shall show at most 7 transaction types per page, in ascending type-code order, starting at the page's start code and applying any type-code and description filters on screen. (rules TTRDM-BR-011)
2. GIVEN Types in table: 01 to 10; Filters: none WHEN the Transaction Type List processes these inputs THEN Page 1 shows types 01 to 07. (TTRDM-C02-AC-01; TTRDM-BR-011)

### Requirement 2: TTRDM-REQ-F-011 (business rule)

**Business need (TTRDM-C02-N-02):** The system shall start the list afresh on page 1 with no filters or selections whenever the operator arrives from another screen or returns from the add/update screen with PF3.

**As built today:** When the list is first entered from a program other than 'COTRTLIC', or PF3 is pressed on returning from the add/update transaction 'CTTU', the system shall discard its previous filters, page position and selections and show the first page as if Enter had been pressed.

#### Acceptance criteria

1. When the list is first entered from a program other than 'COTRTLIC', or PF3 is pressed on returning from the add/update transaction 'CTTU', the system shall discard its previous filters, page position and selections and show the first page as if Enter had been pressed. (rules TTRDM-BR-012, TTRDM-BR-013)
2. GIVEN coming from: admin menu COADM01C WHEN the transaction type list processes these inputs THEN The first page of all transaction types is shown (TTRDM-C02-AC-02; TTRDM-BR-012) *Legacy interaction: PF3, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN coming from: transaction 'CTTU'; key: PF3; earlier filter: 02 WHEN the transaction type list processes these inputs THEN The filter is dropped and page 1 of the full list is shown (TTRDM-C02-AC-03; TTRDM-BR-012) *Legacy interaction: PF3, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN calling program: COADM01C WHEN the transaction type list processes these inputs THEN Previous list state is discarded and page 1 is shown (TTRDM-C02-AC-04; TTRDM-BR-013) *Legacy interaction: PF3, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
5. GIVEN originating transaction: CTTU; key: PF3 WHEN the transaction type list processes these inputs THEN Processed as Enter on page 1, not as an exit (TTRDM-C02-AC-05; TTRDM-BR-013) *Legacy interaction: PF3, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TTRDM-REQ-F-012 (design note)

**Business need (TTRDM-C02-N-06):** The system shall check each submission in a fixed order (row actions, then the description filter, then the type-code filter, then whether the filters match anything), treating a row description of '*' or blank as not entered.

**As built today:** When the list screen is submitted back to 'COTRTLIC' (transaction 'CTLI') with session data, the system shall read the action code, type code and description of each of the 7 rows and then check in order the row actions, the description filter, the type-code filter, and whether the filters together match any record.

#### Acceptance criteria

1. When the list screen is submitted back to 'COTRTLIC' (transaction 'CTLI') with session data, the system shall read the action code, type code and description of each of the 7 rows and then check in order the row actions, the description filter, the type-code filter, and whether the filters together match any record. (rules TTRDM-BR-014, TTRDM-BR-015)
2. GIVEN Arrived from: COTRTLIC (own screen); Key: Enter WHEN the Transaction Type List processes these inputs THEN Screen entries are read and checked before the list is redisplayed (TTRDM-C02-AC-06; TTRDM-BR-014)
3. GIVEN Arrived from: COADM01C (admin menu) WHEN the Transaction Type List processes these inputs THEN No screen entries are read; the first page is shown (TTRDM-C02-AC-07; TTRDM-BR-014)

### Requirement 4: TTRDM-REQ-F-013 (design note)

**Business need (TTRDM-C02-N-06):** The system shall check each submission in a fixed order (row actions, then the description filter, then the type-code filter, then whether the filters match anything), treating a row description of '*' or blank as not entered.

**As built today:** When the list screen is received, the system shall treat a row description of '*' or all spaces as not supplied, and otherwise take the entered description with leading and trailing spaces removed.

#### Acceptance criteria

1. When the list screen is received, the system shall treat a row description of '*' or all spaces as not supplied, and otherwise take the entered description with leading and trailing spaces removed. (rules TTRDM-BR-016, TTRDM-BR-015)
2. GIVEN Row 2 description: * WHEN the Transaction Type List processes these inputs THEN Row 2's description is treated as not entered (TTRDM-C02-AC-08; TTRDM-BR-015)
3. GIVEN row description entered: * WHEN the transaction type list processes these inputs THEN The description is treated as not supplied (TTRDM-C02-AC-09; TTRDM-BR-016)

### Requirement 5: TTRDM-REQ-F-014 (business rule)

**Business need (TTRDM-C02-N-01):** The system shall list transaction types at most 7 to a page, in ascending type-code order, honouring the type-code and description filters on screen, and know whether a further page exists.

**As built today:** When a page has been filled with 7 types, the system shall read one more type ahead and, if one is found, record that a next page exists and remember that type's code as the start of the next page.

#### Acceptance criteria

1. When a page has been filled with 7 types, the system shall read one more type ahead and, if one is found, record that a next page exists and remember that type's code as the start of the next page. (rules TTRDM-BR-017)
2. GIVEN Types in table: 01 to 10; Page shown: 01 to 07 WHEN the Transaction Type List processes these inputs THEN Type 08 is read ahead; a next page exists and it will start at '08'. (TTRDM-C02-AC-10; TTRDM-BR-017)

### Requirement 6: TTRDM-REQ-F-015 (legacy interaction)

**Business need (TTRDM-C02-N-04):** The system shall tell the operator 'No more pages for these search conditions' when PF8 finds no further page, and 'No records found for this search condition.' when nothing matches on page 1.

**As built today:** When a full page of 7 types has no further matching type after it, or the matching types run out before 7 rows are filled, the system shall record that no next page exists and, if the user pressed PF8 and no other message is pending, show 'No more pages for these search conditions'.

#### Acceptance criteria

1. When a full page of 7 types has no further matching type after it, or the matching types run out before 7 rows are filled, the system shall record that no next page exists and, if the user pressed PF8 and no other message is pending, show 'No more pages for these search conditions'. (rules TTRDM-BR-018, TTRDM-BR-019)

### Requirement 7: TTRDM-REQ-F-016 (formatting)

**Business need (TTRDM-C02-N-04):** The system shall tell the operator 'No more pages for these search conditions' when PF8 finds no further page, and 'No records found for this search condition.' when nothing matches on page 1.

**As built today:** When no type matches at all on page 1, the system shall show 'No records found for this search condition.'

#### Acceptance criteria

1. When no type matches at all on page 1, the system shall show 'No records found for this search condition.' (rules TTRDM-BR-020)
2. GIVEN Description filter: text no type has WHEN the Transaction Type List processes these inputs THEN The list is empty with 'No records found for this search condition.' (TTRDM-C02-AC-11; TTRDM-BR-020)

### Requirement 8: TTRDM-REQ-F-017 (legacy interaction)

**Business need (TTRDM-C02-N-03):** The system shall let the operator page forward with PF8 and back with PF7, clearing row selections on each move, staying on page 1 when already there, and simply refreshing the current page when no paging applies.

**As built today:** When the user presses PF8 and a next page exists, the system shall add one to the page number, show the 7 types starting at the remembered next-page code, and clear any row selections.

#### Acceptance criteria

1. When the user presses PF8 and a next page exists, the system shall add one to the page number, show the 7 types starting at the remembered next-page code, and clear any row selections. (rules TTRDM-BR-021)

### Requirement 9: TTRDM-REQ-F-018 (legacy interaction)

**Business need (TTRDM-C02-N-03):** The system shall let the operator page forward with PF8 and back with PF7, clearing row selections on each move, staying on page 1 when already there, and simply refreshing the current page when no paging applies.

**As built today:** When the user presses PF7 and is not on page 1, the system shall subtract one from the page number, show the 7 types whose codes come just before the current page's first code in ascending order, and clear any row selections.

#### Acceptance criteria

1. When the user presses PF7 and is not on page 1, the system shall subtract one from the page number, show the 7 types whose codes come just before the current page's first code in ascending order, and clear any row selections. (rules TTRDM-BR-022)

### Requirement 10: TTRDM-REQ-F-019 (legacy interaction)

**Business need (TTRDM-C02-N-03):** The system shall let the operator page forward with PF8 and back with PF7, clearing row selections on each move, staying on page 1 when already there, and simply refreshing the current page when no paging applies.

**As built today:** When the user presses PF7 while on page 1, the system shall show page 1 again, starting from its current first code.

#### Acceptance criteria

1. When the user presses PF7 while on page 1, the system shall show page 1 again, starting from its current first code. (rules TTRDM-BR-023)

### Requirement 11: TTRDM-REQ-F-020 (legacy interaction)

**Business need (TTRDM-C02-N-03):** The system shall let the operator page forward with PF8 and back with PF7, clearing row selections on each move, staying on page 1 when already there, and simply refreshing the current page when no paging applies.

**As built today:** When no specific list action applies (for example Enter with no row action, or PF8 when there is no next page), the system shall read and display the page starting at the first type code currently shown.

#### Acceptance criteria

1. When no specific list action applies (for example Enter with no row action, or PF8 when there is no next page), the system shall read and display the page starting at the first type code currently shown. (rules TTRDM-BR-024)

### Requirement 12: TTRDM-REQ-F-021 (design note)

**Business need (TTRDM-C02-N-05):** The system shall show the action guidance again at the end of the list after any key other than F8, keeping 'No more pages to display' for consecutive F8 presses only.

**As built today:** When any key other than F8 is processed (keys not allowed on the screen count as Enter), the system shall forget that the last page was already shown, so that the next F8 at the end of the list shows the action guidance again instead of 'No more pages to display'.

#### Acceptance criteria

1. When any key other than F8 is processed (keys not allowed on the screen count as Enter), the system shall forget that the last page was already shown, so that the next F8 at the end of the list shows the action guidance again instead of 'No more pages to display'. (rules TTRDM-BR-025)
2. GIVEN Previous key: F8 at end of list (last page shown); Key pressed: Enter; Next key: F8 WHEN the Transaction Type List processes these inputs THEN The last page is shown with the action guidance, not 'No more pages to display' (TTRDM-C02-AC-12; TTRDM-BR-025) *Legacy interaction: F8, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Previous key: F8 at end of list (last page shown); Key pressed: F8 WHEN the Transaction Type List processes these inputs THEN The flag is kept and 'No more pages to display' is shown (TTRDM-C02-AC-13; TTRDM-BR-025) *Legacy interaction: F8, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 13: TTRDM-REQ-F-022 (error handling)

**Business need (TTRDM-C02-N-07):** The system shall show the operator the error for any rejected input and redisplay the screen, refreshing the page only when neither search filter was rejected.

**As built today:** If the user's input fails validation, then the system shall show the error message and redisplay the screen, re-reading the current page first only when neither search filter was rejected.

#### Acceptance criteria

1. If the user's input fails validation, then the system shall show the error message and redisplay the screen, re-reading the current page first only when neither search filter was rejected. (rules TTRDM-BR-026)
2. GIVEN type code filter: AB WHEN the transaction type list processes these inputs THEN 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER' is shown and the page is not re-read (TTRDM-C02-AC-14; TTRDM-BR-026)
3. GIVEN row actions: 'D' on row 1 and 'U' on row 3; filters: blank WHEN the transaction type list processes these inputs THEN The current page is re-read and redisplayed with the more-than-one-action error (TTRDM-C02-AC-15; TTRDM-BR-026)

## Screens and components

### Transaction types (S-TRANTYPE-LIST)

Browse, filter and maintain the transaction type reference table in one place: filter by code or description, page through the table, edit a description in its row or delete a type after a confirmation, and start adding a new type.

Prototype: `ui-reference/index.html#/S-TRANTYPE-LIST`. Replaces the legacy screens CTRTLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Apply filters | button | Re-reads the table from the first page with the new filters; a row edit or delete in progress is cancelled, never saved | On a filter error the message says what to fix; the current page is re-read only when neither filter was rejected. |  | TTRDM-REQ-F-022 |
| Clear filters | button | Empties both filters and shows the first page of all types |  |  | TTRDM-REQ-F-011 |
| No matching transaction types | message | Error under the filters, linked to the filter fields, with no other information message | When the filters match nothing: 'No Records found for these filter conditions' (filter fields marked, focus on the first) - change or clear the filters; when nothing matches on the first page: 'No records found for this search condition.'; when the count cannot be read: 'Error reading TRANSACTION_TYPE table' with the database code. |  | TTRDM-REQ-F-016 |
| Transaction types | table | Type code and description in ascending code order, 7 rows per page by default, Previous/Next page buttons with page number; Previous is disabled on the first page and Next on the last, announced as 'No previous pages to display' / 'No more pages to display'; each row has Edit and Delete actions |  |  | TTRDM-REQ-F-010, TTRDM-REQ-F-014, TTRDM-REQ-F-015, TTRDM-REQ-F-017, TTRDM-REQ-F-018, TTRDM-REQ-F-019, TTRDM-REQ-F-020, TTRDM-REQ-F-021 |
| Edit | button | Opens the row's description for editing in place and highlights the row; only one row can be edited or deleted at a time | Row actions replace typed U/D codes, so an invalid code ('Action code selected is invalid') or several actions ('Please select only 1 action') cannot be entered; starting an action on another row cancels the pending one. |  | TTRDM-REQ-F-012 |
| New description | text | Description of the row being edited, up to 50 characters; its accessible name includes the type code | Required: 'Transaction Desc must be supplied.'; letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.'; must differ from the stored description ignoring case and surrounding spaces: 'No change detected with respect to database values.' Shown under the field; first failing check only. |  | TTRDM-REQ-F-013 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Transaction types | link | Opens the list fresh: first page, no filters |  | S-TRANTYPE-LIST | TTRDM-REQ-F-011 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TTRDM-BR-018 Flag no further page after full page: a paging key.
- TTRDM-BR-019 Handle end of transaction types: a paging key.
- TTRDM-BR-021 Page down to next page: a paging key.
- TTRDM-BR-022 Page up to previous page: a paging key.
- TTRDM-BR-023 Page up to previous page: a paging key.
- TTRDM-BR-024 Show list for other requests: a paging key.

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
| TTRDM-BR-011 | Capture retrieved row into page | formatting | THE Transaction Type List SHALL show at most 7 transaction types per page, in ascending type-code order, starting at the page's start code and applying any type-code and description filters on screen. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-368, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:60, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:253-256, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:403-410 |
| TTRDM-BR-012 | Restart list when arriving fresh | business rule | WHEN the list is entered from another program, or PF3 is pressed on returning from the add/update transaction ('CTTU'), THE transaction type list SHALL discard its previous filters, page position and selections and show the first page as if Enter had been pressed. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:544-554, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:870-878 |
| TTRDM-BR-013 | Restart list on fresh entry | business rule | WHEN the list is first entered from a program other than 'COTRTLIC', or PF3 is pressed with the originating transaction 'CTTU', THE transaction type list SHALL discard its previous list state and process the request as Enter on the first page. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:538-539, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:544-554 |
| TTRDM-BR-014 | Capture and edit inputs on re-entry | design note | WHEN the list screen is submitted back to this program ('COTRTLIC', transaction 'CTLI') with session data, THE Transaction Type List SHALL read the screen entries, then check in order the row actions, the description filter, the type-code filter, and whether the filters together match any record. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:561-566, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:919-925, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:960-976 |
| TTRDM-BR-015 | Interpret row description entries | design note | WHEN the user submits the transaction type list screen, THE Transaction Type List SHALL take the action code, type code and description of each of the 7 rows, remove spaces around the description, and treat a description of '*' or all blanks as not entered. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:940-953, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:55, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:60 |
| TTRDM-BR-016 | Interpret row description entry | design note | WHEN the list screen is received, THE transaction type list SHALL treat a row description of '*' or all spaces as not supplied, and otherwise take the entered description with leading and trailing spaces removed. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:940-953, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:55 |
| TTRDM-BR-017 | Capture retrieved row into page | business rule | WHEN a page has been filled with 7 types, THE Transaction Type List SHALL read one more type ahead; if one is found it SHALL record that a next page exists and remember that type's code as the start of the next page. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-368, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:60, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:253-256, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:403-410 |
| TTRDM-BR-018 | Flag no further page after full page | legacy interaction | WHEN a full page of 7 types has no further matching type after it, THE Transaction Type List SHALL record that no next page exists and, if the user pressed PF8 and no other message is pending, show 'No more pages for these search conditions'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-368, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:60, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:253-256, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:403-410 |
| TTRDM-BR-019 | Handle end of transaction types | legacy interaction | WHEN the matching types run out before 7 rows are filled, THE Transaction Type List SHALL end the page and record that no next page exists, and SHALL show 'No more pages for these search conditions' if the user pressed PF8 and no other message is pending. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-368, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:60, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:253-256, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:403-410 |
| TTRDM-BR-020 | Handle end of transaction types | formatting | WHEN no type matches at all on page 1, THE Transaction Type List SHALL show 'No records found for this search condition.' | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-368, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:60, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:253-256, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:403-410 |
| TTRDM-BR-021 | Page down to next page | legacy interaction | WHEN the user presses PF8 and a next page exists, THE Transaction Type List SHALL add one to the page number, show the 7 types starting at the remembered next-page code, and clear any row selections. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-368, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:60, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:253-256, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:403-410 |
| TTRDM-BR-022 | Page up to previous page | legacy interaction | WHEN the user presses PF7 and is not on page 1, THE Transaction Type List SHALL subtract one from the page number, show the 7 types whose codes come just before the current page's first code, in ascending order, and clear any row selections. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-368, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:60, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:253-256, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:403-410 |
| TTRDM-BR-023 | Page up to previous page | legacy interaction | WHEN the user presses PF7 while on page 1, THE Transaction Type List SHALL show page 1 again, starting from its current first code. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:338-368, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:60, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:253-256, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:403-410 |
| TTRDM-BR-024 | Show list for other requests | legacy interaction | WHEN no specific list action applies (for example Enter with no row action, or PF8 when there is no next page), THE transaction type list SHALL read and display the page starting at the first type code currently shown. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:766-767, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:870-878, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:343 |
| TTRDM-BR-025 | Reset last page indicator unless paging down | design note | WHEN any key other than F8 is processed (keys not allowed on the screen count as Enter), THE Transaction Type List SHALL forget that the last page was already shown. The next F8 at the end of the list then shows the action guidance again instead of 'No more pages to display'. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:657-661, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1536-1549, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587 |
| TTRDM-BR-026 | Redisplay list after input error | error handling | WHEN the user's input fails validation, THE transaction type list SHALL show the error message and redisplay the screen, re-reading the current page first only when neither search filter was rejected. | medium | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:698-720, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1111-1118, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1049-1052 |

### Worked examples

- TTRDM-BR-011: Types in table = 01 to 10; Filters = none → Page 1 shows types 01 to 07.
- TTRDM-BR-012: coming from = admin menu COADM01C → The first page of all transaction types is shown
- TTRDM-BR-012: coming from = transaction 'CTTU'; key = PF3; earlier filter = 02 → The filter is dropped and page 1 of the full list is shown
- TTRDM-BR-013: calling program = COADM01C → Previous list state is discarded and page 1 is shown
- TTRDM-BR-013: originating transaction = CTTU; key = PF3 → Processed as Enter on page 1, not as an exit
- TTRDM-BR-014: Arrived from = COTRTLIC (own screen); Key = Enter → Screen entries are read and checked before the list is redisplayed
- TTRDM-BR-014: Arrived from = COADM01C (admin menu) → No screen entries are read; the first page is shown
- TTRDM-BR-015: Row 2 description = * → Row 2's description is treated as not entered
- TTRDM-BR-016: row description entered = * → The description is treated as not supplied
- TTRDM-BR-017: Types in table = 01 to 10; Page shown = 01 to 07 → Type 08 is read ahead; a next page exists and it will start at '08'.
- TTRDM-BR-018: Types in table = 01 to 14; Key pressed = PF8 from page 1 → Page 2 shows 08 to 14 with 'No more pages for these search conditions'.
- TTRDM-BR-019: Types in table = 01 to 10; Key pressed = PF8 from page 1 → Page 2 shows 08 to 10 and 'No more pages for these search conditions'.
- TTRDM-BR-020: Description filter = text no type has → The list is empty with 'No records found for this search condition.'
- TTRDM-BR-021: Page = 1 showing 01 to 07; Next page exists = yes, from '08'; Key pressed = PF8 → Page 2 shows types from 08 onward; no rows are selected.
- TTRDM-BR-022: Page = 2 showing 08 to 10; Key pressed = PF7 → Page 1 shows 01 to 07; the next page starts at '08' again.
- TTRDM-BR-023: Page = 1; Key pressed = PF7 → Page 1 is shown again; the page number stays 1.
- TTRDM-BR-024: first code on page = 05; key = Enter; row actions = none → The page starting at type '05' is shown again
- TTRDM-BR-024: next page exists = no; key = PF8 → The current page is shown again
- TTRDM-BR-025: Previous key = F8 at end of list (last page shown); Key pressed = Enter; Next key = F8 → The last page is shown with the action guidance, not 'No more pages to display'
- TTRDM-BR-025: Previous key = F8 at end of list (last page shown); Key pressed = F8 → The flag is kept and 'No more pages to display' is shown
- TTRDM-BR-026: type code filter = AB → 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER' is shown and the page is not re-read
- TTRDM-BR-026: row actions = 'D' on row 1 and 'U' on row 3; filters = blank → The current page is re-read and redisplayed with the more-than-one-action error

## Decision tables

#### Paging key handling

| Key pressed | Current page | Next page exists | Page shown | Rule |
|---|---|---|---|---|
| PF8 | - | yes | Page number + 1; show 7 types from remembered next-page code; clear selections | TTRDM-BR-021 |
| PF8 | - | no | Show page from first type code currently shown | TTRDM-BR-024 |
| PF7 | not page 1 | - | Page number - 1; show 7 types just before current first code; clear selections | TTRDM-BR-022 |
| PF7 | page 1 | - | Show page 1 again from its current first code | TTRDM-BR-023 |
| Enter (no row action) | - | - | Show page from first type code currently shown | TTRDM-BR-024 |


## Design notes

- TTRDM-BR-014: The list endpoint receives the whole submitted page (seven rows of action, code and description plus both filters) together with the saved list state, and runs its validations in a fixed order: row actions, description filter, type-code filter, then a match count for the filters.
- TTRDM-BR-015: Input mapping for each of the seven rows: capture action, type code and description; trim the description and normalise '*' or blank to 'not entered' before any validation.
- TTRDM-BR-016: Same normalisation as the row mapping: a shared helper that returns 'not supplied' for '*' or all spaces and the trimmed text otherwise, so list and maintenance screens agree.
- TTRDM-BR-025: Keep a 'last page already shown' flag in the operator's list session state; clear it on every request that is not a page-forward (unrecognised keys count as Enter) and set it only when page-forward hits the end.

## Open questions

- SME-175: On the transaction type list screen, what should PF3 do? One rule says it returns to the screen the user came from. Other rules say that in some cases it clears the list and shows the first page again, or treats the key press as Enter (for example, when the user came from the add/update transaction). Which behaviour takes precedence, and when? (Business analyst) On TTRDM-BR-012, TTRDM-BR-013, TTRDM-BR-015, TTRDM-BR-025, TTRDM-BR-014.
- SME-176: When a transaction type description is updated, should the stored description length be the length of the trimmed text rather than the full length of the input field? (Data owner) On TTRDM-BR-026, TTRDM-BR-024.
- SME-177: After a transaction type is deleted, must the deletion be committed straight away, as is done after an update? (Business analyst) On TTRDM-BR-026, TTRDM-BR-024.
- SME-178: After a confirmed delete, the transaction type list is shown again without being refreshed, so the deleted row may still appear until Enter is pressed. Must the new system keep this behaviour? (Business analyst) On TTRDM-BR-026, TTRDM-BR-024.
- SME-179: On the transaction type list, what counts as the type-code filter or the description filter having 'changed', and what check runs when the type-code filter is blank? (Business analyst) On TTRDM-BR-013, TTRDM-BR-015, TTRDM-BR-014.
- SME-180: The type-code filter's error message says it must be a 2-digit number, but only numeric entry is checked. Should exactly 2 digits be required? (Business analyst) On TTRDM-BR-013, TTRDM-BR-015, TTRDM-BR-014.
- SME-181: On the transaction type list, what should PF3 do when there is no recorded screen to return to? (Business analyst) On TTRDM-BR-013, TTRDM-BR-015, TTRDM-BR-014.
- DEF-013: Is this intended? When PF7 finds fewer than 7 types before the current page's first code (for example after types were deleted or the filters were changed), the end-of-data code (SQLCODE +100) falls into the WHEN OTHER branch of the backward read. The list then reports a database error ('Error on fetch Cursor C-TR-TYPE-BACKWARD') instead of a short page. Separately, the page number (WS-CA-SCREEN-NUM) holds only one digit (PIC 9(1)), so it wraps to 0 after page 9. (Subject-matter expert) On TTRDM-BR-017, TTRDM-BR-018, TTRDM-BR-020, TTRDM-BR-021, TTRDM-BR-022, TTRDM-BR-023.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (15 in all).
