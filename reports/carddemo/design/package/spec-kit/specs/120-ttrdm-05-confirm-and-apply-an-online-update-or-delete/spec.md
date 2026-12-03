# Feature specification: Confirm and apply an online update or delete

**Feature:** TTRDM-C05 · Transaction Type Reference Data Maintenance · Transaction Type Reference Maintenance

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TTRDM-C05)

As an online operator, I want to confirm a pending update or delete with F10, so that the transaction type table changes only when I deliberately confirm an unchanged selection.

Applies a pending update or delete of a transaction type from the list only when the operator confirms it with F10 on an unchanged selection. It must never change data if the filters or selection changed in the same submission, must keep the change pending when the database refuses it, and must refuse to delete a type other records still use.

**Acceptance scenarios:**

1. **Given** pending action: delete confirmation shown for row 4; type code filter entered: 05 (was blank); key: F10, **when** the transaction type list processes these inputs, **then** No record is deleted; the list is re-read for filter '05' (TTRDM-C05-AC-01)
2. **Given** Row marked: D on type '03'; Key: F10; Filters changed: no, **when** the Transaction Type List processes these inputs, **then** Type '03' is deleted (TTRDM-C05-AC-02)
3. **Given** Update result: success, **when** the transaction type list processes these inputs, **then** Same page redisplayed with the new description and message 'HIGHLIGHTED row was updated' (TTRDM-C05-AC-03)
4. **Given** Selected row type: '02'; Type 02 in table: deleted by another user, **when** the transaction type list processes these inputs, **then** Message 'Record not found. Deleted by others ? ' and the update stays pending (TTRDM-C05-AC-04)
5. **Given** Update result: SQLCODE -911, **when** the transaction type list processes these inputs, **then** Message 'Deadlock. Someone else updating ?' and input error (TTRDM-C05-AC-05)
6. **Given** Update result: SQLCODE -805, **when** the transaction type list processes these inputs, **then** Message 'Update failed with' and the code; update stays pending (TTRDM-C05-AC-06)
7. **Given** Selected type: '03'; Database result: deleted, **when** the Transaction Type List processes these inputs, **then** Message 'HIGHLIGHTED row deleted.Hit Enter to continue'; Enter then shows page 1 (TTRDM-C05-AC-07)
8. **Given** Selected type: '01'; Database result: child records exist (SQLCODE -532), **when** the Transaction Type List processes these inputs, **then** Not deleted; message starts 'Please delete associated child records first:'; delete stays pending (TTRDM-C05-AC-08)
9. **Given** An update of type '01' is pending with the edited description ' Purchase Return ' and the filters and selection are unchanged, **when** The operator presses F10, **then** Type '01' is stored with description 'Purchase Return' (leading and trailing spaces removed) and the change is committed (TTRDM-C05-AC-09)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C05-N-01**: The system shall apply a pending update or delete only when the operator confirms it with F10 and has changed neither the filters nor the selected row in that submission; otherwise nothing is changed. (restates TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-049)
- **TTRDM-C05-N-02**: The system shall save a confirmed update with the trimmed new description and show 'HIGHLIGHTED row was updated' on the refreshed page. (restates TTRDM-REQ-F-044, TTRDM-REQ-F-045)
- **TTRDM-C05-N-03**: The system shall delete a confirmed transaction type, show 'HIGHLIGHTED row deleted.Hit Enter to continue' and then restart the list from page 1 with no filters. (restates TTRDM-REQ-F-050)
- **TTRDM-C05-N-04**: The system shall keep an update pending and tell the operator why when it cannot be saved: 'Record not found. Deleted by others ? ', 'Deadlock. Someone else updating ?' or 'Update failed with', each with the database code. (restates TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048)
- **TTRDM-C05-N-05**: The system shall refuse to delete a transaction type that other records still refer to, keeping the delete pending and showing 'Please delete associated child records first:' with the error details. (restates TTRDM-REQ-F-051)

## Requirements

### Functional requirements

- **TTRDM-REQ-F-043** (business rule): The system shall apply a pending update or delete only when the operator confirms it with F10 and has changed neither the filters nor the selected row in that submission; otherwise nothing is changed. *As built today:* When the type code or description filter, or the row selection, has changed in the same submission in which the user presses F10 to confirm a pending delete or update, the system shall treat the key as Enter and shall not delete or update any record. Rules: TTRDM-BR-053, TTRDM-BR-054.
- **TTRDM-REQ-F-044** (business rule): The system shall apply a pending update or delete only when the operator confirms it with F10 and has changed neither the filters nor the selected row in that submission; otherwise nothing is changed. The system shall save a confirmed update with the trimmed new description and show 'HIGHLIGHTED row was updated' on the refreshed page. *As built today:* When the user presses F10 to confirm a pending update of a selected transaction type, the system shall replace that type's description in the transaction type table with the edited description (leading and trailing spaces removed) and, on success, commit the change. Rules: TTRDM-BR-055.
- **TTRDM-REQ-F-045** (formatting): The system shall save a confirmed update with the trimmed new description and show 'HIGHLIGHTED row was updated' on the refreshed page. *As built today:* When the update succeeds, the system shall re-read the current page from its first type code and show 'HIGHLIGHTED row was updated'. Rules: TTRDM-BR-056.
- **TTRDM-REQ-F-046** (error handling): The system shall keep an update pending and tell the operator why when it cannot be saved: 'Record not found. Deleted by others ? ', 'Deadlock. Someone else updating ?' or 'Update failed with', each with the database code. *As built today:* If the transaction type to update no longer exists, then the system shall keep the update pending, show 'Record not found. Deleted by others ? ' with the database code, and redisplay the current page. Rules: TTRDM-BR-057.
- **TTRDM-REQ-F-047** (error handling): The system shall keep an update pending and tell the operator why when it cannot be saved: 'Record not found. Deleted by others ? ', 'Deadlock. Someone else updating ?' or 'Update failed with', each with the database code. *As built today:* If the update hits a deadlock, then the system shall keep the update pending, treat it as an input error and show 'Deadlock. Someone else updating ?' with the database code. Rules: TTRDM-BR-058.
- **TTRDM-REQ-F-048** (error handling): The system shall keep an update pending and tell the operator why when it cannot be saved: 'Record not found. Deleted by others ? ', 'Deadlock. Someone else updating ?' or 'Update failed with', each with the database code. *As built today:* If the update fails for any other database reason, then the system shall keep the update pending and show 'Update failed with' and the database code. Rules: TTRDM-BR-058.
- **TTRDM-REQ-F-049** (business rule): The system shall apply a pending update or delete only when the operator confirms it with F10 and has changed neither the filters nor the selected row in that submission; otherwise nothing is changed. *As built today:* When the operator presses F10 to confirm a pending delete and has not changed the type filter, description filter or row selection, the system shall delete the selected transaction type from the transaction type table. Rules: TTRDM-BR-054.
- **TTRDM-REQ-F-050** (business rule): The system shall delete a confirmed transaction type, show 'HIGHLIGHTED row deleted.Hit Enter to continue' and then restart the list from page 1 with no filters. *As built today:* When the delete succeeds, the system shall commit the change, show 'HIGHLIGHTED row deleted.Hit Enter to continue', and reset the list so the next interaction starts again from page 1 with no filters. Rules: TTRDM-BR-059.
- **TTRDM-REQ-F-051** (error handling): The system shall refuse to delete a transaction type that other records still refer to, keeping the delete pending and showing 'Please delete associated child records first:' with the error details. *As built today:* If the database refuses the delete because other records still refer to the transaction type (SQLCODE -532), then the system shall keep the delete pending and show 'Please delete associated child records first:' followed by the database error details. Rules: TTRDM-BR-060.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-053 | Detect type filter change | business rule | WHEN the type code or description filter has changed in the same submission in which the user presses F10 to confirm a pending delete or update, THE transaction type list SHALL treat the key as Enter and SHALL NOT delete or update any record. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1125-1137, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1165-1175, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:397-410, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-678 |
| TTRDM-BR-054 | Delete transaction type record | business rule | WHEN the operator presses F10 to confirm a pending delete and has not changed the type filter, description filter or row selection, THE Transaction Type List SHALL delete the selected transaction type from the transaction type table; if anything was changed, F10 SHALL be treated as Enter and nothing is deleted. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:810-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1900-1940, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1508 |
| TTRDM-BR-055 | Confirm and perform update | business rule | WHEN the user presses F10 to confirm a pending update of a selected transaction type, THE transaction type list SHALL replace that type's description in the transaction type table with the edited description (leading and trailing spaces removed) and, on success, commit the change. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:854-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1841-1894, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1511, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:247-248 |
| TTRDM-BR-056 | Confirm and perform update | formatting | WHEN the update succeeds, THE transaction type list SHALL re-read the current page from its first type code and show 'HIGHLIGHTED row was updated'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:854-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1841-1894, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1511, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:247-248 |
| TTRDM-BR-057 | Report updated transaction type not found | error handling | WHEN the transaction type to update no longer exists, THE transaction type list SHALL keep the update pending, show 'Record not found. Deleted by others ? ' with the database code, and redisplay the current page. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:854-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1841-1894, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1511, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:247-248 |
| TTRDM-BR-058 | Update a transaction type description and commit | error handling | WHEN the update hits a deadlock, THE transaction type list SHALL keep the update pending, treat it as an input error and show 'Deadlock. Someone else updating ?' with the database code; for any other database failure it SHALL keep the update pending and show 'Update failed with' and the database code. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:854-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1841-1894, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1511, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:247-248 |
| TTRDM-BR-059 | Confirm and perform delete on F10 | business rule | WHEN the delete succeeds, THE Transaction Type List SHALL commit the change, show 'HIGHLIGHTED row deleted.Hit Enter to continue', and reset the list so the next interaction starts again from page 1 with no filters. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:810-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1900-1940, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1508 |
| TTRDM-BR-060 | Delete transaction type record | error handling | WHEN the database refuses the delete because other records still refer to the transaction type (SQLCODE -532), THE Transaction Type List SHALL keep the delete pending and show 'Please delete associated child records first:' followed by the database error details. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:810-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1900-1940, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1508 |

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

- SME-176: When a transaction type description is updated, should the stored description length be the length of the trimmed text rather than the full length of the input field? (Data owner) On TTRDM-BR-055, TTRDM-BR-056, TTRDM-BR-057, TTRDM-BR-059, TTRDM-BR-060.
- SME-177: After a transaction type is deleted, must the deletion be committed straight away, as is done after an update? (Business analyst) On TTRDM-BR-055, TTRDM-BR-056, TTRDM-BR-057, TTRDM-BR-059, TTRDM-BR-060.
- SME-178: After a confirmed delete, the transaction type list is shown again without being refreshed, so the deleted row may still appear until Enter is pressed. Must the new system keep this behaviour? (Business analyst) On TTRDM-BR-055, TTRDM-BR-056, TTRDM-BR-057, TTRDM-BR-059, TTRDM-BR-060.
- SME-185: How critical is the rule for updating a transaction type's description and committing the change, both to the system's core purpose and in the cost of getting it wrong? (Product owner) On TTRDM-BR-058.
- SME-186: How critical is the rule that a transaction type can be deleted only when no child records exist, both to the system's core purpose and in the cost of getting it wrong? (Product owner) On TTRDM-BR-060.
- DEF-068: Is this intended? The code is meant to clear row actions ('D'/'U') when a filter changes (lines 991-994), but it checks the filter-changed flags before the filter edits set them. The flags are reset at the start of every exchange, so a 'D' or 'U' typed together with a new filter is kept. It is then applied to whichever record falls in that row position on the re-read first page. (Subject-matter expert) On TTRDM-BR-053.
- DEF-069: Confirm this is deliberate: After a successful delete the screen is sent without re-reading the list, so the deleted row is still displayed until the operator presses Enter. (Subject-matter expert) On TTRDM-BR-059, TTRDM-BR-060.

### Decision table gaps

- F10 confirmation outcome: No rule states the outcome or message when the type to delete has already been removed.
- F10 confirmation outcome: No rule states the outcome or message for a delete failing for reasons other than SQLCODE -532.
