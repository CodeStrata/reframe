# Requirements: Browse and page the transaction type list (TTRDM-C02)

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
