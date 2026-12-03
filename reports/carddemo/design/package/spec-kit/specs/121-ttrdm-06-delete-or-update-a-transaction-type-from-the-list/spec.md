# Feature specification: Delete or update a transaction type from the list with F10 confirmation

**Feature:** TTRDM-C06 · Transaction Type Reference Data Maintenance · Transaction Type Reference Maintenance

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TTRDM-C06)

As an administrator, I want to mark one transaction type on the list for delete or update and confirm it with F10, so that reference data is changed only when I have confirmed the highlighted row.

Gives administrators a two-step change on the transaction type list: mark one row 'D' or 'U' and press Enter to see it highlighted with a confirmation prompt, then press F10 to apply it. It must never delete or update anything on the first step, or on F10 when the filters or selected row have changed, and must report a failed delete plainly.

**Acceptance scenarios:**

1. **Given** Row 3 action: D; Key pressed: Enter; Filters: unchanged, **when** the transaction type list screen processes these inputs, **then** Page is redisplayed with row 3 highlighted and 'Delete HIGHLIGHTED row ? Press F10 to confirm'; the record is still in the table. (TTRDM-C06-AC-01)
2. **Given** Row 2 action: U; Key pressed: Enter, **when** the transaction type list screen processes these inputs, **then** Page is redisplayed with row 2's description editable; the database is not changed. (TTRDM-C06-AC-02)
3. **Given** Row 2 action: U; Key pressed: Enter; Filters: unchanged, **when** the transaction type list screen processes these inputs, **then** Info line shows 'Update HIGHLIGHTED row. Press F10 to save'. (TTRDM-C06-AC-03)
4. **Given** Previous step: Row 3 (type '03') marked 'D', Enter pressed; Key pressed: F10; Filters and selected row: unchanged, **when** the transaction type list screen processes these inputs, **then** Transaction type '03' is deleted. (TTRDM-C06-AC-04)
5. **Given** Previous step: Row 3 marked 'D', Enter pressed; Type filter: changed from blank to '05'; Key pressed: F10, **when** the transaction type list screen processes these inputs, **then** F10 is handled as Enter; nothing is deleted. (TTRDM-C06-AC-05)
6. **Given** Previous step: Row 3 marked 'D', Enter pressed; Selection: moved to row 5 'D'; Key pressed: F10, **when** the transaction type list screen processes these inputs, **then** F10 is handled as Enter; row 5 is shown for confirmation instead of being deleted. (TTRDM-C06-AC-06)
7. **Given** Selected type: '05'; Database result: other error, **when** the Transaction Type List processes these inputs, **then** Message starts 'Delete failed with message:'; type not deleted (TTRDM-C06-AC-07)
8. **Given** Row 1 action: D; Row 4 action: U, **when** the transaction type list screen processes these inputs, **then** Rows 1 and 4 shown in error with 'Please select only 1 action'; nothing is changed. (TTRDM-C06-AC-08)
9. **Given** Previously selected row: 3; Now selected row: 3, **when** the transaction type list screen processes these inputs, **then** Selection is treated as unchanged. (TTRDM-C06-AC-09)
10. **Given** Previously selected row: 3; Now selected row: 5, **when** the transaction type list screen processes these inputs, **then** Selection is treated as changed and row 5 is remembered. (TTRDM-C06-AC-10)
11. **Given** Row action: U; Stored description: Purchase; Entered description: PURCHASE, **when** the transaction type list screen processes these inputs, **then** 'No change detected with respect to database values.' (TTRDM-C06-AC-11)
12. **Given** Key pressed: F10; Delete result: succeeded, **when** the transaction type list screen processes these inputs, **then** Info line shows 'HIGHLIGHTED row deleted.Hit Enter to continue'. (TTRDM-C06-AC-12)
13. **Given** Key pressed: F10; Update result: succeeded, **when** the transaction type list screen processes these inputs, **then** Info line shows 'HIGHLIGHTED row was updated'. (TTRDM-C06-AC-13)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C06-N-01**: The system shall ask the administrator to confirm a single marked delete ('Delete HIGHLIGHTED row ? Press F10 to confirm') or update ('Update HIGHLIGHTED row. Press F10 to save') with the row highlighted, changing nothing until F10 is pressed. (restates TTRDM-REQ-F-052, TTRDM-REQ-F-053)
- **TTRDM-C06-N-02**: The system shall apply the confirmed change on F10 only when the same row is still selected and neither filter has changed, and otherwise treat F10 as Enter and change nothing. (restates TTRDM-REQ-F-054, TTRDM-REQ-F-055, TTRDM-REQ-F-058)
- **TTRDM-C06-N-03**: The system shall treat any key other than Enter, PF2, PF3, PF7, PF8 or F10 as Enter while a confirmation is pending. (restates TTRDM-REQ-F-060)
- **TTRDM-C06-N-04**: The system shall reject more than one marked row with 'Please select only 1 action', marking each 'D' or 'U' row in error. (restates TTRDM-REQ-F-057)
- **TTRDM-C06-N-05**: The system shall offer an update for confirmation only when the new description differs from the stored one (ignoring case and surrounding spaces), is supplied and is alphanumeric, saying 'No change detected with respect to database values.' when it does not differ. (restates TTRDM-REQ-F-059)
- **TTRDM-C06-N-06**: The system shall show 'Delete failed with message:' and the error details when a delete fails, and confirm success with 'HIGHLIGHTED row deleted.Hit Enter to continue' or 'HIGHLIGHTED row was updated'. (restates TTRDM-REQ-F-056, TTRDM-REQ-F-061, TTRDM-REQ-F-062)

## Requirements

### Functional requirements

- **TTRDM-REQ-F-052** (business rule): The system shall ask the administrator to confirm a single marked delete ('Delete HIGHLIGHTED row ? Press F10 to confirm') or update ('Update HIGHLIGHTED row. Press F10 to save') with the row highlighted, changing nothing until F10 is pressed. *As built today:* When the user marks exactly one row 'D' and presses Enter with both filters valid and unchanged, the system shall redisplay the current page with that row highlighted, show 'Delete HIGHLIGHTED row ? Press F10 to confirm', remember that a delete awaits confirmation, and delete nothing yet. Rules: TTRDM-BR-061.
- **TTRDM-REQ-F-053** (business rule): The system shall ask the administrator to confirm a single marked delete ('Delete HIGHLIGHTED row ? Press F10 to confirm') or update ('Update HIGHLIGHTED row. Press F10 to save') with the row highlighted, changing nothing until F10 is pressed. *As built today:* When the user marks exactly one row 'U' and presses Enter with both filters valid and unchanged, the system shall redisplay the current page with that row highlighted and its description open for editing, show 'Update HIGHLIGHTED row. Press F10 to save', remember that an update awaits confirmation, and save nothing yet. Rules: TTRDM-BR-062, TTRDM-BR-063.
- **TTRDM-REQ-F-054** (business rule): The system shall apply the confirmed change on F10 only when the same row is still selected and neither filter has changed, and otherwise treat F10 as Enter and change nothing. *As built today:* When the user presses F10 while a delete awaits confirmation, both filters are unchanged and the same row is still marked 'D', the system shall delete that transaction type from the transaction type table. Rules: TTRDM-BR-064.
- **TTRDM-REQ-F-055** (business rule): The system shall apply the confirmed change on F10 only when the same row is still selected and neither filter has changed, and otherwise treat F10 as Enter and change nothing. *As built today:* When the user presses F10 but no delete or update awaits confirmation, or the type filter or description filter has changed, or a different row is now selected, the system shall treat F10 as Enter and neither delete nor update any record. Rules: TTRDM-BR-065.
- **TTRDM-REQ-F-056** (error handling): The system shall show 'Delete failed with message:' and the error details when a delete fails, and confirm success with 'HIGHLIGHTED row deleted.Hit Enter to continue' or 'HIGHLIGHTED row was updated'. *As built today:* If the delete fails for any other database reason, then the system shall show 'Delete failed with message:' followed by the database error details and shall not delete the type. Rules: TTRDM-BR-066.
- **TTRDM-REQ-F-057** (business rule): The system shall reject more than one marked row with 'Please select only 1 action', marking each 'D' or 'U' row in error. *As built today:* If more than one row carries an action code, then the system shall mark each row marked 'D' or 'U' in error and reject the request with 'Please select only 1 action'. Rules: TTRDM-BR-067.
- **TTRDM-REQ-F-058** (design note): The system shall apply the confirmed change on F10 only when the same row is still selected and neither filter has changed, and otherwise treat F10 as Enter and change nothing. *As built today:* The system shall remember which screen row (the topmost one) carries an action and note whether it differs from the row selected on the previous interaction, so that a changed selection cancels a pending confirmation. Rules: TTRDM-BR-068.
- **TTRDM-REQ-F-059** (business rule): The system shall offer an update for confirmation only when the new description differs from the stored one (ignoring case and surrounding spaces), is supplied and is alphanumeric, saying 'No change detected with respect to database values.' when it does not differ. *As built today:* When a row is marked 'U', the system shall compare the entered description with the stored one, ignoring case and surrounding spaces, showing 'No change detected with respect to database values.' if they match, and otherwise checking that the new description is supplied and alphanumeric. Rules: TTRDM-BR-069.
- **TTRDM-REQ-F-060** (legacy interaction): The system shall treat any key other than Enter, PF2, PF3, PF7, PF8 or F10 as Enter while a confirmation is pending. *As built today:* While a delete or update confirmation is pending, the system shall process any key other than Enter, PF2, PF3, PF7, PF8 or F10 as Enter. Rules: TTRDM-BR-070.
- **TTRDM-REQ-F-061** (formatting): The system shall show 'Delete failed with message:' and the error details when a delete fails, and confirm success with 'HIGHLIGHTED row deleted.Hit Enter to continue' or 'HIGHLIGHTED row was updated'. *As built today:* When a delete has just succeeded, the system shall show the information message 'HIGHLIGHTED row deleted.Hit Enter to continue'. Rules: TTRDM-BR-071.
- **TTRDM-REQ-F-062** (formatting): The system shall show 'Delete failed with message:' and the error details when a delete fails, and confirm success with 'HIGHLIGHTED row deleted.Hit Enter to continue' or 'HIGHLIGHTED row was updated'. *As built today:* When an update has just succeeded, the system shall show the information message 'HIGHLIGHTED row was updated'. Rules: TTRDM-BR-072.

### Business rules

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

- SME-176: When a transaction type description is updated, should the stored description length be the length of the trimmed text rather than the full length of the input field? (Data owner) On TTRDM-BR-066, TTRDM-BR-061, TTRDM-BR-062, TTRDM-BR-065.
- SME-177: After a transaction type is deleted, must the deletion be committed straight away, as is done after an update? (Business analyst) On TTRDM-BR-066, TTRDM-BR-061, TTRDM-BR-062, TTRDM-BR-065.
- SME-178: After a confirmed delete, the transaction type list is shown again without being refreshed, so the deleted row may still appear until Enter is pressed. Must the new system keep this behaviour? (Business analyst) On TTRDM-BR-066, TTRDM-BR-061, TTRDM-BR-062, TTRDM-BR-065.
- SME-182: Should only administrators be able to maintain transaction types? If so, where is that enforced? This screen sets the user type to administrator when opened directly and to a regular user when going to the add screen. (Security officer) On TTRDM-BR-070.
- SME-184: How critical is the rule that deleting or updating a transaction type needs a second confirmation with F10, both to the system's core purpose and in the cost of getting it wrong? (Product owner) On TTRDM-BR-065.
- SME-186: How critical is the rule that a transaction type can be deleted only when no child records exist, both to the system's core purpose and in the cost of getting it wrong? (Product owner) On TTRDM-BR-066.
- DEF-069: Confirm this is deliberate: After a successful delete the screen is sent without re-reading the list, so the deleted row is still displayed until the operator presses Enter. (Subject-matter expert) On TTRDM-BR-066.
- DEF-101: Is this intended? 2100-SCREEN-INIT always blanks the info message before 2500-SETUP-MESSAGE runs, so every 'only if no message is set yet' test is always true and the final WHEN OTHER (clear the message) can never be reached; success messages set in the update/delete paragraphs are also discarded and re-set here. (Subject-matter expert) On TTRDM-BR-072, TTRDM-BR-063.

### Decision table gaps

- F10 on the transaction type list: No rule states that F10 saves the updated description to the transaction type table; only the success message 'HIGHLIGHTED row was updated' (R13) is given.
