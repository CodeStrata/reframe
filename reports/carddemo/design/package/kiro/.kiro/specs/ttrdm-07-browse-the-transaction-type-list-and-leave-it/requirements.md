# Requirements: Browse the transaction type list and leave it (TTRDM-C07)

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
