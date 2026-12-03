# Delete or update a transaction type from the list with F10 confirmation (TTRDM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Type Reference Maintenance · Transaction Type Reference Data Maintenance · runs as online · risk medium

## Introduction

Gives administrators a two-step change on the transaction type list: mark one row 'D' or 'U' and press Enter to see it highlighted with a confirmation prompt, then press F10 to apply it. It must never delete or update anything on the first step, or on F10 when the filters or selected row have changed, and must report a failed delete plainly.

**User story:** As an administrator, I want to mark one transaction type on the list for delete or update and confirm it with F10, so that reference data is changed only when I have confirmed the highlighted row.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C06-N-01**: The system shall ask the administrator to confirm a single marked delete ('Delete HIGHLIGHTED row ? Press F10 to confirm') or update ('Update HIGHLIGHTED row. Press F10 to save') with the row highlighted, changing nothing until F10 is pressed. (restates TTRDM-REQ-F-052, TTRDM-REQ-F-053)
- **TTRDM-C06-N-02**: The system shall apply the confirmed change on F10 only when the same row is still selected and neither filter has changed, and otherwise treat F10 as Enter and change nothing. (restates TTRDM-REQ-F-054, TTRDM-REQ-F-055, TTRDM-REQ-F-058)
- **TTRDM-C06-N-03**: The system shall treat any key other than Enter, PF2, PF3, PF7, PF8 or F10 as Enter while a confirmation is pending. (restates TTRDM-REQ-F-060)
- **TTRDM-C06-N-04**: The system shall reject more than one marked row with 'Please select only 1 action', marking each 'D' or 'U' row in error. (restates TTRDM-REQ-F-057)
- **TTRDM-C06-N-05**: The system shall offer an update for confirmation only when the new description differs from the stored one (ignoring case and surrounding spaces), is supplied and is alphanumeric, saying 'No change detected with respect to database values.' when it does not differ. (restates TTRDM-REQ-F-059)
- **TTRDM-C06-N-06**: The system shall show 'Delete failed with message:' and the error details when a delete fails, and confirm success with 'HIGHLIGHTED row deleted.Hit Enter to continue' or 'HIGHLIGHTED row was updated'. (restates TTRDM-REQ-F-056, TTRDM-REQ-F-061, TTRDM-REQ-F-062)

## Requirements

### Requirement 1: TTRDM-REQ-F-052 (business rule)

**Business need (TTRDM-C06-N-01):** The system shall ask the administrator to confirm a single marked delete ('Delete HIGHLIGHTED row ? Press F10 to confirm') or update ('Update HIGHLIGHTED row. Press F10 to save') with the row highlighted, changing nothing until F10 is pressed.

**As built today:** When the user marks exactly one row 'D' and presses Enter with both filters valid and unchanged, the system shall redisplay the current page with that row highlighted, show 'Delete HIGHLIGHTED row ? Press F10 to confirm', remember that a delete awaits confirmation, and delete nothing yet.

#### Acceptance criteria

1. When the user marks exactly one row 'D' and presses Enter with both filters valid and unchanged, the system shall redisplay the current page with that row highlighted, show 'Delete HIGHLIGHTED row ? Press F10 to confirm', remember that a delete awaits confirmation, and delete nothing yet. (rules TTRDM-BR-061)
2. GIVEN Row 3 action: D; Key pressed: Enter; Filters: unchanged WHEN the transaction type list screen processes these inputs THEN Page is redisplayed with row 3 highlighted and 'Delete HIGHLIGHTED row ? Press F10 to confirm'; the record is still in the table. (TTRDM-C06-AC-01; TTRDM-BR-061) *Legacy interaction: Enter, F10. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: TTRDM-REQ-F-053 (business rule)

**Business need (TTRDM-C06-N-01):** The system shall ask the administrator to confirm a single marked delete ('Delete HIGHLIGHTED row ? Press F10 to confirm') or update ('Update HIGHLIGHTED row. Press F10 to save') with the row highlighted, changing nothing until F10 is pressed.

**As built today:** When the user marks exactly one row 'U' and presses Enter with both filters valid and unchanged, the system shall redisplay the current page with that row highlighted and its description open for editing, show 'Update HIGHLIGHTED row. Press F10 to save', remember that an update awaits confirmation, and save nothing yet.

#### Acceptance criteria

1. When the user marks exactly one row 'U' and presses Enter with both filters valid and unchanged, the system shall redisplay the current page with that row highlighted and its description open for editing, show 'Update HIGHLIGHTED row. Press F10 to save', remember that an update awaits confirmation, and save nothing yet. (rules TTRDM-BR-062, TTRDM-BR-063)
2. GIVEN Row 2 action: U; Key pressed: Enter WHEN the transaction type list screen processes these inputs THEN Page is redisplayed with row 2's description editable; the database is not changed. (TTRDM-C06-AC-02; TTRDM-BR-062) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Row 2 action: U; Key pressed: Enter; Filters: unchanged WHEN the transaction type list screen processes these inputs THEN Info line shows 'Update HIGHLIGHTED row. Press F10 to save'. (TTRDM-C06-AC-03; TTRDM-BR-063) *Legacy interaction: Enter, F10. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TTRDM-REQ-F-054 (business rule)

**Business need (TTRDM-C06-N-02):** The system shall apply the confirmed change on F10 only when the same row is still selected and neither filter has changed, and otherwise treat F10 as Enter and change nothing.

**As built today:** When the user presses F10 while a delete awaits confirmation, both filters are unchanged and the same row is still marked 'D', the system shall delete that transaction type from the transaction type table.

#### Acceptance criteria

1. When the user presses F10 while a delete awaits confirmation, both filters are unchanged and the same row is still marked 'D', the system shall delete that transaction type from the transaction type table. (rules TTRDM-BR-064)
2. GIVEN Previous step: Row 3 (type '03') marked 'D', Enter pressed; Key pressed: F10; Filters and selected row: unchanged WHEN the transaction type list screen processes these inputs THEN Transaction type '03' is deleted. (TTRDM-C06-AC-04; TTRDM-BR-064) *Legacy interaction: F10. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: TTRDM-REQ-F-055 (business rule)

**Business need (TTRDM-C06-N-02):** The system shall apply the confirmed change on F10 only when the same row is still selected and neither filter has changed, and otherwise treat F10 as Enter and change nothing.

**As built today:** When the user presses F10 but no delete or update awaits confirmation, or the type filter or description filter has changed, or a different row is now selected, the system shall treat F10 as Enter and neither delete nor update any record.

#### Acceptance criteria

1. When the user presses F10 but no delete or update awaits confirmation, or the type filter or description filter has changed, or a different row is now selected, the system shall treat F10 as Enter and neither delete nor update any record. (rules TTRDM-BR-065)
2. GIVEN Previous step: Row 3 marked 'D', Enter pressed; Type filter: changed from blank to '05'; Key pressed: F10 WHEN the transaction type list screen processes these inputs THEN F10 is handled as Enter; nothing is deleted. (TTRDM-C06-AC-05; TTRDM-BR-065) *Legacy interaction: F10, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Previous step: Row 3 marked 'D', Enter pressed; Selection: moved to row 5 'D'; Key pressed: F10 WHEN the transaction type list screen processes these inputs THEN F10 is handled as Enter; row 5 is shown for confirmation instead of being deleted. (TTRDM-C06-AC-06; TTRDM-BR-065) *Legacy interaction: F10, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: TTRDM-REQ-F-056 (error handling)

**Business need (TTRDM-C06-N-06):** The system shall show 'Delete failed with message:' and the error details when a delete fails, and confirm success with 'HIGHLIGHTED row deleted.Hit Enter to continue' or 'HIGHLIGHTED row was updated'.

**As built today:** If the delete fails for any other database reason, then the system shall show 'Delete failed with message:' followed by the database error details and shall not delete the type.

#### Acceptance criteria

1. If the delete fails for any other database reason, then the system shall show 'Delete failed with message:' followed by the database error details and shall not delete the type. (rules TTRDM-BR-066)
2. GIVEN Selected type: '05'; Database result: other error WHEN the Transaction Type List processes these inputs THEN Message starts 'Delete failed with message:'; type not deleted (TTRDM-C06-AC-07; TTRDM-BR-066)

### Requirement 6: TTRDM-REQ-F-057 (business rule)

**Business need (TTRDM-C06-N-04):** The system shall reject more than one marked row with 'Please select only 1 action', marking each 'D' or 'U' row in error.

**As built today:** If more than one row carries an action code, then the system shall mark each row marked 'D' or 'U' in error and reject the request with 'Please select only 1 action'.

#### Acceptance criteria

1. If more than one row carries an action code, then the system shall mark each row marked 'D' or 'U' in error and reject the request with 'Please select only 1 action'. (rules TTRDM-BR-067)
2. GIVEN Row 1 action: D; Row 4 action: U WHEN the transaction type list screen processes these inputs THEN Rows 1 and 4 shown in error with 'Please select only 1 action'; nothing is changed. (TTRDM-C06-AC-08; TTRDM-BR-067)

### Requirement 7: TTRDM-REQ-F-058 (design note)

**Business need (TTRDM-C06-N-02):** The system shall apply the confirmed change on F10 only when the same row is still selected and neither filter has changed, and otherwise treat F10 as Enter and change nothing.

**As built today:** The system shall remember which screen row (the topmost one) carries an action and note whether it differs from the row selected on the previous interaction, so that a changed selection cancels a pending confirmation.

#### Acceptance criteria

1. The system shall remember which screen row (the topmost one) carries an action and note whether it differs from the row selected on the previous interaction, so that a changed selection cancels a pending confirmation. (rules TTRDM-BR-068)
2. GIVEN Previously selected row: 3; Now selected row: 3 WHEN the transaction type list screen processes these inputs THEN Selection is treated as unchanged. (TTRDM-C06-AC-09; TTRDM-BR-068)
3. GIVEN Previously selected row: 3; Now selected row: 5 WHEN the transaction type list screen processes these inputs THEN Selection is treated as changed and row 5 is remembered. (TTRDM-C06-AC-10; TTRDM-BR-068)

### Requirement 8: TTRDM-REQ-F-059 (business rule)

**Business need (TTRDM-C06-N-05):** The system shall offer an update for confirmation only when the new description differs from the stored one (ignoring case and surrounding spaces), is supplied and is alphanumeric, saying 'No change detected with respect to database values.' when it does not differ.

**As built today:** When a row is marked 'U', the system shall compare the entered description with the stored one, ignoring case and surrounding spaces, showing 'No change detected with respect to database values.' if they match, and otherwise checking that the new description is supplied and alphanumeric.

#### Acceptance criteria

1. When a row is marked 'U', the system shall compare the entered description with the stored one, ignoring case and surrounding spaces, showing 'No change detected with respect to database values.' if they match, and otherwise checking that the new description is supplied and alphanumeric. (rules TTRDM-BR-069)
2. GIVEN Row action: U; Stored description: Purchase; Entered description: PURCHASE WHEN the transaction type list screen processes these inputs THEN 'No change detected with respect to database values.' (TTRDM-C06-AC-11; TTRDM-BR-069)

### Requirement 9: TTRDM-REQ-F-060 (legacy interaction)

**Business need (TTRDM-C06-N-03):** The system shall treat any key other than Enter, PF2, PF3, PF7, PF8 or F10 as Enter while a confirmation is pending.

**As built today:** While a delete or update confirmation is pending, the system shall process any key other than Enter, PF2, PF3, PF7, PF8 or F10 as Enter.

#### Acceptance criteria

1. While a delete or update confirmation is pending, the system shall process any key other than Enter, PF2, PF3, PF7, PF8 or F10 as Enter. (rules TTRDM-BR-070)

### Requirement 10: TTRDM-REQ-F-061 (formatting)

**Business need (TTRDM-C06-N-06):** The system shall show 'Delete failed with message:' and the error details when a delete fails, and confirm success with 'HIGHLIGHTED row deleted.Hit Enter to continue' or 'HIGHLIGHTED row was updated'.

**As built today:** When a delete has just succeeded, the system shall show the information message 'HIGHLIGHTED row deleted.Hit Enter to continue'.

#### Acceptance criteria

1. When a delete has just succeeded, the system shall show the information message 'HIGHLIGHTED row deleted.Hit Enter to continue'. (rules TTRDM-BR-071)
2. GIVEN Key pressed: F10; Delete result: succeeded WHEN the transaction type list screen processes these inputs THEN Info line shows 'HIGHLIGHTED row deleted.Hit Enter to continue'. (TTRDM-C06-AC-12; TTRDM-BR-071) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 11: TTRDM-REQ-F-062 (formatting)

**Business need (TTRDM-C06-N-06):** The system shall show 'Delete failed with message:' and the error details when a delete fails, and confirm success with 'HIGHLIGHTED row deleted.Hit Enter to continue' or 'HIGHLIGHTED row was updated'.

**As built today:** When an update has just succeeded, the system shall show the information message 'HIGHLIGHTED row was updated'.

#### Acceptance criteria

1. When an update has just succeeded, the system shall show the information message 'HIGHLIGHTED row was updated'. (rules TTRDM-BR-072)
2. GIVEN Key pressed: F10; Update result: succeeded WHEN the transaction type list screen processes these inputs THEN Info line shows 'HIGHLIGHTED row was updated'. (TTRDM-C06-AC-13; TTRDM-BR-072)

## Screens and components

### Transaction types (S-TRANTYPE-LIST)

Browse, filter and maintain the transaction type reference table in one place: filter by code or description, page through the table, edit a description in its row or delete a type after a confirmation, and start adding a new type.

Prototype: `ui-reference/index.html#/S-TRANTYPE-LIST`. Replaces the legacy screens CTRTLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Edit | button | Opens the row's description for editing in place and highlights the row; only one row can be edited or deleted at a time | Row actions replace typed U/D codes, so an invalid code ('Action code selected is invalid') or several actions ('Please select only 1 action') cannot be entered; starting an action on another row cancels the pending one. |  | TTRDM-REQ-F-053, TTRDM-REQ-F-057, TTRDM-REQ-F-058, TTRDM-REQ-F-060 |
| New description | text | Description of the row being edited, up to 50 characters; its accessible name includes the type code | Required: 'Transaction Desc must be supplied.'; letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.'; must differ from the stored description ignoring case and surrounding spaces: 'No change detected with respect to database values.' Shown under the field; first failing check only. |  | TTRDM-REQ-F-059 |
| Save | button | Validates and saves the trimmed description in one step, re-reads the page and confirms the row |  |  | TTRDM-REQ-F-055, TTRDM-REQ-F-062 |
| Delete | button | Highlights the row and opens the delete confirmation |  |  | TTRDM-REQ-F-052 |
| Delete transaction type? | dialog | Code and description of the type to delete and a warning that it cannot be undone; focus starts on Keep |  |  | TTRDM-REQ-F-054 |
| Delete | button | Deletes the type, commits, and returns to the first page with no filters |  |  | TTRDM-REQ-F-061 |
| Result | message | Success naming the type ('Transaction type 05 was updated', 'Transaction type 05 deleted') or the error, in a live region above the table; these replace the page-boundary hints | Update: 'Record not found. Deleted by others ?' - reload the list; 'Deadlock. Someone else updating ?' - try again; 'Update failed with' the database code. Delete: 'Please delete associated child records first:' with the database detail - remove the type's categories first; 'Delete failed with message:' with the database detail. The edit or delete stays open so it can be retried. |  | TTRDM-REQ-F-056 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TTRDM-BR-070 Navigation keys: exit, add, and invalid keys treated as Enter: an unsupported key, a paging key.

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
| TTRDM-BR-061 | Show delete request for confirmation | business rule | WHEN the user marks exactly one row 'D' and presses Enter with both filters valid and unchanged, THE transaction type list screen SHALL redisplay the current page with that row highlighted, show 'Delete HIGHLIGHTED row ? Press F10 to confirm', remember that a delete awaits confirmation, and delete nothing yet. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-678, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:794-806, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:810-834 |
| TTRDM-BR-062 | Show update request for confirmation | business rule | WHEN the user marks exactly one row 'U' and presses Enter, THE transaction type list screen SHALL redisplay the current page with that row highlighted and its description open for editing, remember that an update awaits confirmation, and save nothing yet. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-678, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:794-806, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:810-834 |
| TTRDM-BR-063 | Prompt update confirmation | formatting | WHEN Enter is pressed with exactly one row marked 'U' and both filters valid and unchanged, THE transaction type list screen SHALL show 'Update HIGHLIGHTED row. Press F10 to save'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:236-248, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1276-1285, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1320-1322, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1580 |
| TTRDM-BR-064 | Delete and update need a two-step confirmation with F10 | business rule | WHEN the user presses F10 while a delete awaits confirmation, both filters are unchanged and the same row is still marked 'D', THE transaction type list screen SHALL delete that transaction type from the transaction type table. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-678, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:794-806, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:810-834 |
| TTRDM-BR-065 | Downgrade confirmation when criteria changed | business rule | WHEN the user presses F10 but no delete or update awaits confirmation, or the type filter or description filter has changed, or a different row is now selected, THE transaction type list screen SHALL treat F10 as Enter and neither delete nor update any record. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-678, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:794-806, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:810-834 |
| TTRDM-BR-066 | Delete transaction type record | error handling | WHEN the delete fails for any other database reason, THE Transaction Type List SHALL show 'Delete failed with message:' followed by the database error details and SHALL not delete the type. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:810-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1900-1940, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1508 |
| TTRDM-BR-067 | Track selected row and selection change | business rule | WHEN more than one row carries an action code, THE transaction type list screen SHALL mark each row marked 'D' or 'U' in error and reject the request with 'Please select only 1 action'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-678, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:794-806, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:810-834 |
| TTRDM-BR-068 | Track selected row and selection change | design note | THE transaction type list screen SHALL remember which screen row (the topmost one) carries an action and note whether it differs from the row selected on the previous interaction, so that a changed selection cancels a pending confirmation (selected-row tracking). | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-678, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:794-806, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:810-834 |
| TTRDM-BR-069 | Track selected row and selection change | business rule | WHEN a row is marked 'U', THE transaction type list screen SHALL compare the entered description with the stored one, ignoring case and surrounding spaces, showing 'No change detected with respect to database values.' if they match, and otherwise checking the new description is supplied and alphanumeric. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-678, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:794-806, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:810-834 |
| TTRDM-BR-070 | Navigation keys: exit, add, and invalid keys treated as Enter | legacy interaction | WHEN the user presses any key other than Enter, PF2, PF3, PF7, PF8, or F10 while a delete or update confirmation is pending, THE transaction type list SHALL process it as Enter. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:574-587, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:591-625, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:630-652, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:899-903 |
| TTRDM-BR-071 | Selecting the guidance message shown to the user | formatting | WHEN a delete has just succeeded, THE transaction type list screen SHALL show the information message 'HIGHLIGHTED row deleted.Hit Enter to continue'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:236-248, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1276-1285, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1320-1322, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1580 |
| TTRDM-BR-072 | Selecting the guidance message shown to the user | formatting | WHEN an update has just succeeded, THE transaction type list screen SHALL show the information message 'HIGHLIGHTED row was updated'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:236-248, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1276-1285, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1320-1322, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1580 |

### Worked examples

- TTRDM-BR-061: Row 3 action = D; Key pressed = Enter; Filters = unchanged → Page is redisplayed with row 3 highlighted and 'Delete HIGHLIGHTED row ? Press F10 to confirm'; the record is still in the table.
- TTRDM-BR-062: Row 2 action = U; Key pressed = Enter → Page is redisplayed with row 2's description editable; the database is not changed.
- TTRDM-BR-063: Row 2 action = U; Key pressed = Enter; Filters = unchanged → Info line shows 'Update HIGHLIGHTED row. Press F10 to save'.
- TTRDM-BR-064: Previous step = Row 3 (type '03') marked 'D', Enter pressed; Key pressed = F10; Filters and selected row = unchanged → Transaction type '03' is deleted.
- TTRDM-BR-065: Previous step = Row 3 marked 'D', Enter pressed; Type filter = changed from blank to '05'; Key pressed = F10 → F10 is handled as Enter; nothing is deleted.
- TTRDM-BR-065: Previous step = Row 3 marked 'D', Enter pressed; Selection = moved to row 5 'D'; Key pressed = F10 → F10 is handled as Enter; row 5 is shown for confirmation instead of being deleted.
- TTRDM-BR-066: Selected type = '05'; Database result = other error → Message starts 'Delete failed with message:'; type not deleted
- TTRDM-BR-067: Row 1 action = D; Row 4 action = U → Rows 1 and 4 shown in error with 'Please select only 1 action'; nothing is changed.
- TTRDM-BR-068: Previously selected row = 3; Now selected row = 3 → Selection is treated as unchanged.
- TTRDM-BR-068: Previously selected row = 3; Now selected row = 5 → Selection is treated as changed and row 5 is remembered.
- TTRDM-BR-069: Row action = U; Stored description = Purchase; Entered description = PURCHASE → 'No change detected with respect to database values.'
- TTRDM-BR-070: key = PF5 → Processed as Enter: the current page is shown again
- TTRDM-BR-070: key = F10; pending delete or update = none → Processed as Enter; nothing is deleted or updated
- TTRDM-BR-071: Key pressed = F10; Delete result = succeeded → Info line shows 'HIGHLIGHTED row deleted.Hit Enter to continue'.
- TTRDM-BR-072: Key pressed = F10; Update result = succeeded → Info line shows 'HIGHLIGHTED row was updated'.

## Decision tables

#### F10 on the transaction type list

| Confirmation pending | Type and description filters | Selected row | Result of F10 | Rule |
|---|---|---|---|---|
| Delete | Unchanged | Same row still marked 'D' | Delete the transaction type from the transaction type table | TTRDM-BR-064 |
| None | Any | Any | Treat F10 as Enter; neither delete nor update | TTRDM-BR-065 |
| Delete or update | Changed | Any | Treat F10 as Enter; neither delete nor update | TTRDM-BR-065 |
| Delete or update | Unchanged | Different row | Treat F10 as Enter; neither delete nor update | TTRDM-BR-065 |
| Update | Unchanged | Same row still marked 'U' | **Gap:** No rule states that F10 saves the updated description to the transaction type table; only the success message 'HIGHLIGHTED row was updated' (R13) is given. | |


## Design notes

- TTRDM-BR-068: Keep the selected row's position (the topmost marked row) in the operator's list session state and compare it with the previous request's selection; a difference clears any pending delete or update confirmation.

## Open questions

- SME-176: When a transaction type description is updated, should the stored description length be the length of the trimmed text rather than the full length of the input field? (Data owner) On TTRDM-BR-066, TTRDM-BR-061, TTRDM-BR-062, TTRDM-BR-065.
- SME-177: After a transaction type is deleted, must the deletion be committed straight away, as is done after an update? (Business analyst) On TTRDM-BR-066, TTRDM-BR-061, TTRDM-BR-062, TTRDM-BR-065.
- SME-178: After a confirmed delete, the transaction type list is shown again without being refreshed, so the deleted row may still appear until Enter is pressed. Must the new system keep this behaviour? (Business analyst) On TTRDM-BR-066, TTRDM-BR-061, TTRDM-BR-062, TTRDM-BR-065.
- SME-182: Should only administrators be able to maintain transaction types? If so, where is that enforced? This screen sets the user type to administrator when opened directly and to a regular user when going to the add screen. (Security officer) On TTRDM-BR-070.
- SME-184: How critical is the rule that deleting or updating a transaction type needs a second confirmation with F10, both to the system's core purpose and in the cost of getting it wrong? (Product owner) On TTRDM-BR-065.
- SME-186: How critical is the rule that a transaction type can be deleted only when no child records exist, both to the system's core purpose and in the cost of getting it wrong? (Product owner) On TTRDM-BR-066.
- DEF-069: Confirm this is deliberate: After a successful delete the screen is sent without re-reading the list, so the deleted row is still displayed until the operator presses Enter. (Subject-matter expert) On TTRDM-BR-066.
- DEF-101: Is this intended? 2100-SCREEN-INIT always blanks the info message before 2500-SETUP-MESSAGE runs, so every 'only if no message is set yet' test is always true and the final WHEN OTHER (clear the message) can never be reached; success messages set in the update/delete paragraphs are also discarded and re-set here. (Subject-matter expert) On TTRDM-BR-072, TTRDM-BR-063.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (13 in all).
