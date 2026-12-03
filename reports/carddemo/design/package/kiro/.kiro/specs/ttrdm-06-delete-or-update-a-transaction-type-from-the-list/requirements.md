# Requirements: Delete or update a transaction type from the list with F10 confirmation (TTRDM-C06)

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
