# Confirm and apply an online update or delete (TTRDM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Type Reference Maintenance · Transaction Type Reference Data Maintenance · runs as online · risk medium

## Introduction

Applies a pending update or delete of a transaction type from the list only when the operator confirms it with F10 on an unchanged selection. It must never change data if the filters or selection changed in the same submission, must keep the change pending when the database refuses it, and must refuse to delete a type other records still use.

**User story:** As an online operator, I want to confirm a pending update or delete with F10, so that the transaction type table changes only when I deliberately confirm an unchanged selection.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C05-N-01**: The system shall apply a pending update or delete only when the operator confirms it with F10 and has changed neither the filters nor the selected row in that submission; otherwise nothing is changed. (restates TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-049)
- **TTRDM-C05-N-02**: The system shall save a confirmed update with the trimmed new description and show 'HIGHLIGHTED row was updated' on the refreshed page. (restates TTRDM-REQ-F-044, TTRDM-REQ-F-045)
- **TTRDM-C05-N-03**: The system shall delete a confirmed transaction type, show 'HIGHLIGHTED row deleted.Hit Enter to continue' and then restart the list from page 1 with no filters. (restates TTRDM-REQ-F-050)
- **TTRDM-C05-N-04**: The system shall keep an update pending and tell the operator why when it cannot be saved: 'Record not found. Deleted by others ? ', 'Deadlock. Someone else updating ?' or 'Update failed with', each with the database code. (restates TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048)
- **TTRDM-C05-N-05**: The system shall refuse to delete a transaction type that other records still refer to, keeping the delete pending and showing 'Please delete associated child records first:' with the error details. (restates TTRDM-REQ-F-051)

## Requirements

### Requirement 1: TTRDM-REQ-F-043 (business rule)

**Business need (TTRDM-C05-N-01):** The system shall apply a pending update or delete only when the operator confirms it with F10 and has changed neither the filters nor the selected row in that submission; otherwise nothing is changed.

**As built today:** When the type code or description filter, or the row selection, has changed in the same submission in which the user presses F10 to confirm a pending delete or update, the system shall treat the key as Enter and shall not delete or update any record.

#### Acceptance criteria

1. When the type code or description filter, or the row selection, has changed in the same submission in which the user presses F10 to confirm a pending delete or update, the system shall treat the key as Enter and shall not delete or update any record. (rules TTRDM-BR-053, TTRDM-BR-054)
2. GIVEN pending action: delete confirmation shown for row 4; type code filter entered: 05 (was blank); key: F10 WHEN the transaction type list processes these inputs THEN No record is deleted; the list is re-read for filter '05' (TTRDM-C05-AC-01; TTRDM-BR-053) *Legacy interaction: F10, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: TTRDM-REQ-F-044 (business rule)

**Business need (TTRDM-C05-N-01, TTRDM-C05-N-02):** The system shall apply a pending update or delete only when the operator confirms it with F10 and has changed neither the filters nor the selected row in that submission; otherwise nothing is changed. The system shall save a confirmed update with the trimmed new description and show 'HIGHLIGHTED row was updated' on the refreshed page.

**As built today:** When the user presses F10 to confirm a pending update of a selected transaction type, the system shall replace that type's description in the transaction type table with the edited description (leading and trailing spaces removed) and, on success, commit the change.

#### Acceptance criteria

1. When the user presses F10 to confirm a pending update of a selected transaction type, the system shall replace that type's description in the transaction type table with the edited description (leading and trailing spaces removed) and, on success, commit the change. (rules TTRDM-BR-055)
2. GIVEN An update of type '01' is pending with the edited description ' Purchase Return ' and the filters and selection are unchanged WHEN The operator presses F10 THEN Type '01' is stored with description 'Purchase Return' (leading and trailing spaces removed) and the change is committed (TTRDM-C05-AC-09; TTRDM-BR-055)

### Requirement 3: TTRDM-REQ-F-045 (formatting)

**Business need (TTRDM-C05-N-02):** The system shall save a confirmed update with the trimmed new description and show 'HIGHLIGHTED row was updated' on the refreshed page.

**As built today:** When the update succeeds, the system shall re-read the current page from its first type code and show 'HIGHLIGHTED row was updated'.

#### Acceptance criteria

1. When the update succeeds, the system shall re-read the current page from its first type code and show 'HIGHLIGHTED row was updated'. (rules TTRDM-BR-056)
2. GIVEN Update result: success WHEN the transaction type list processes these inputs THEN Same page redisplayed with the new description and message 'HIGHLIGHTED row was updated' (TTRDM-C05-AC-03; TTRDM-BR-056)

### Requirement 4: TTRDM-REQ-F-046 (error handling)

**Business need (TTRDM-C05-N-04):** The system shall keep an update pending and tell the operator why when it cannot be saved: 'Record not found. Deleted by others ? ', 'Deadlock. Someone else updating ?' or 'Update failed with', each with the database code.

**As built today:** If the transaction type to update no longer exists, then the system shall keep the update pending, show 'Record not found. Deleted by others ? ' with the database code, and redisplay the current page.

#### Acceptance criteria

1. If the transaction type to update no longer exists, then the system shall keep the update pending, show 'Record not found. Deleted by others ? ' with the database code, and redisplay the current page. (rules TTRDM-BR-057)
2. GIVEN Selected row type: '02'; Type 02 in table: deleted by another user WHEN the transaction type list processes these inputs THEN Message 'Record not found. Deleted by others ? ' and the update stays pending (TTRDM-C05-AC-04; TTRDM-BR-057)

### Requirement 5: TTRDM-REQ-F-047 (error handling)

**Business need (TTRDM-C05-N-04):** The system shall keep an update pending and tell the operator why when it cannot be saved: 'Record not found. Deleted by others ? ', 'Deadlock. Someone else updating ?' or 'Update failed with', each with the database code.

**As built today:** If the update hits a deadlock, then the system shall keep the update pending, treat it as an input error and show 'Deadlock. Someone else updating ?' with the database code.

#### Acceptance criteria

1. If the update hits a deadlock, then the system shall keep the update pending, treat it as an input error and show 'Deadlock. Someone else updating ?' with the database code. (rules TTRDM-BR-058)
2. GIVEN Update result: SQLCODE -911 WHEN the transaction type list processes these inputs THEN Message 'Deadlock. Someone else updating ?' and input error (TTRDM-C05-AC-05; TTRDM-BR-058)

### Requirement 6: TTRDM-REQ-F-048 (error handling)

**Business need (TTRDM-C05-N-04):** The system shall keep an update pending and tell the operator why when it cannot be saved: 'Record not found. Deleted by others ? ', 'Deadlock. Someone else updating ?' or 'Update failed with', each with the database code.

**As built today:** If the update fails for any other database reason, then the system shall keep the update pending and show 'Update failed with' and the database code.

#### Acceptance criteria

1. If the update fails for any other database reason, then the system shall keep the update pending and show 'Update failed with' and the database code. (rules TTRDM-BR-058)
2. GIVEN Update result: SQLCODE -805 WHEN the transaction type list processes these inputs THEN Message 'Update failed with' and the code; update stays pending (TTRDM-C05-AC-06; TTRDM-BR-058)

### Requirement 7: TTRDM-REQ-F-049 (business rule)

**Business need (TTRDM-C05-N-01):** The system shall apply a pending update or delete only when the operator confirms it with F10 and has changed neither the filters nor the selected row in that submission; otherwise nothing is changed.

**As built today:** When the operator presses F10 to confirm a pending delete and has not changed the type filter, description filter or row selection, the system shall delete the selected transaction type from the transaction type table.

#### Acceptance criteria

1. When the operator presses F10 to confirm a pending delete and has not changed the type filter, description filter or row selection, the system shall delete the selected transaction type from the transaction type table. (rules TTRDM-BR-054)
2. GIVEN Row marked: D on type '03'; Key: F10; Filters changed: no WHEN the Transaction Type List processes these inputs THEN Type '03' is deleted (TTRDM-C05-AC-02; TTRDM-BR-054) *Legacy interaction: F10, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: TTRDM-REQ-F-050 (business rule)

**Business need (TTRDM-C05-N-03):** The system shall delete a confirmed transaction type, show 'HIGHLIGHTED row deleted.Hit Enter to continue' and then restart the list from page 1 with no filters.

**As built today:** When the delete succeeds, the system shall commit the change, show 'HIGHLIGHTED row deleted.Hit Enter to continue', and reset the list so the next interaction starts again from page 1 with no filters.

#### Acceptance criteria

1. When the delete succeeds, the system shall commit the change, show 'HIGHLIGHTED row deleted.Hit Enter to continue', and reset the list so the next interaction starts again from page 1 with no filters. (rules TTRDM-BR-059)
2. GIVEN Selected type: '03'; Database result: deleted WHEN the Transaction Type List processes these inputs THEN Message 'HIGHLIGHTED row deleted.Hit Enter to continue'; Enter then shows page 1 (TTRDM-C05-AC-07; TTRDM-BR-059) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 9: TTRDM-REQ-F-051 (error handling)

**Business need (TTRDM-C05-N-05):** The system shall refuse to delete a transaction type that other records still refer to, keeping the delete pending and showing 'Please delete associated child records first:' with the error details.

**As built today:** If the database refuses the delete because other records still refer to the transaction type (SQLCODE -532), then the system shall keep the delete pending and show 'Please delete associated child records first:' followed by the database error details.

#### Acceptance criteria

1. If the database refuses the delete because other records still refer to the transaction type (SQLCODE -532), then the system shall keep the delete pending and show 'Please delete associated child records first:' followed by the database error details. (rules TTRDM-BR-060)
2. GIVEN Selected type: '01'; Database result: child records exist (SQLCODE -532) WHEN the Transaction Type List processes these inputs THEN Not deleted; message starts 'Please delete associated child records first:'; delete stays pending (TTRDM-C05-AC-08; TTRDM-BR-060)

## Screens and components

### Transaction types (S-TRANTYPE-LIST)

Browse, filter and maintain the transaction type reference table in one place: filter by code or description, page through the table, edit a description in its row or delete a type after a confirmation, and start adding a new type.

Prototype: `ui-reference/index.html#/S-TRANTYPE-LIST`. Replaces the legacy screens CTRTLIA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Apply filters | button | Re-reads the table from the first page with the new filters; a row edit or delete in progress is cancelled, never saved | On a filter error the message says what to fix; the current page is re-read only when neither filter was rejected. |  | TTRDM-REQ-F-043 |
| Save | button | Validates and saves the trimmed description in one step, re-reads the page and confirms the row |  |  | TTRDM-REQ-F-044, TTRDM-REQ-F-045 |
| Delete transaction type? | dialog | Code and description of the type to delete and a warning that it cannot be undone; focus starts on Keep |  |  | TTRDM-REQ-F-049 |
| Delete | button | Deletes the type, commits, and returns to the first page with no filters |  |  | TTRDM-REQ-F-050 |
| Result | message | Success naming the type ('Transaction type 05 was updated', 'Transaction type 05 deleted') or the error, in a live region above the table; these replace the page-boundary hints | Update: 'Record not found. Deleted by others ?' - reload the list; 'Deadlock. Someone else updating ?' - try again; 'Update failed with' the database code. Delete: 'Please delete associated child records first:' with the database detail - remove the type's categories first; 'Delete failed with message:' with the database detail. The edit or delete stays open so it can be retried. |  | TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048, TTRDM-REQ-F-051 |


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
| TTRDM-BR-053 | Detect type filter change | business rule | WHEN the type code or description filter has changed in the same submission in which the user presses F10 to confirm a pending delete or update, THE transaction type list SHALL treat the key as Enter and SHALL NOT delete or update any record. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1125-1137, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1165-1175, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:397-410, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-678 |
| TTRDM-BR-054 | Delete transaction type record | business rule | WHEN the operator presses F10 to confirm a pending delete and has not changed the type filter, description filter or row selection, THE Transaction Type List SHALL delete the selected transaction type from the transaction type table; if anything was changed, F10 SHALL be treated as Enter and nothing is deleted. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:810-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1900-1940, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1508 |
| TTRDM-BR-055 | Confirm and perform update | business rule | WHEN the user presses F10 to confirm a pending update of a selected transaction type, THE transaction type list SHALL replace that type's description in the transaction type table with the edited description (leading and trailing spaces removed) and, on success, commit the change. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:854-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1841-1894, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1511, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:247-248 |
| TTRDM-BR-056 | Confirm and perform update | formatting | WHEN the update succeeds, THE transaction type list SHALL re-read the current page from its first type code and show 'HIGHLIGHTED row was updated'. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:854-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1841-1894, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1511, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:247-248 |
| TTRDM-BR-057 | Report updated transaction type not found | error handling | WHEN the transaction type to update no longer exists, THE transaction type list SHALL keep the update pending, show 'Record not found. Deleted by others ? ' with the database code, and redisplay the current page. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:854-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1841-1894, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1511, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:247-248 |
| TTRDM-BR-058 | Update a transaction type description and commit | error handling | WHEN the update hits a deadlock, THE transaction type list SHALL keep the update pending, treat it as an input error and show 'Deadlock. Someone else updating ?' with the database code; for any other database failure it SHALL keep the update pending and show 'Update failed with' and the database code. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:854-868, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1841-1894, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1511, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:247-248 |
| TTRDM-BR-059 | Confirm and perform delete on F10 | business rule | WHEN the delete succeeds, THE Transaction Type List SHALL commit the change, show 'HIGHLIGHTED row deleted.Hit Enter to continue', and reset the list so the next interaction starts again from page 1 with no filters. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:810-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1900-1940, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1508 |
| TTRDM-BR-060 | Delete transaction type record | error handling | WHEN the database refuses the delete because other records still refer to the transaction type (SQLCODE -532), THE Transaction Type List SHALL keep the delete pending and show 'Please delete associated child records first:' followed by the database error details. | high | app/app-transaction-type-db2/cbl/COTRTLIC.cbl:666-677, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:810-834, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1900-1940, app/app-transaction-type-db2/cbl/COTRTLIC.cbl:1504-1508 |

### Worked examples

- TTRDM-BR-053: pending action = delete confirmation shown for row 4; type code filter entered = 05 (was blank); key = F10 → No record is deleted; the list is re-read for filter '05'
- TTRDM-BR-054: Row marked = D on type '03'; Key = F10; Filters changed = no → Type '03' is deleted
- TTRDM-BR-056: Update result = success → Same page redisplayed with the new description and message 'HIGHLIGHTED row was updated'
- TTRDM-BR-057: Selected row type = '02'; Type 02 in table = deleted by another user → Message 'Record not found. Deleted by others ? ' and the update stays pending
- TTRDM-BR-058: Update result = SQLCODE -911 → Message 'Deadlock. Someone else updating ?' and input error
- TTRDM-BR-058: Update result = SQLCODE -805 → Message 'Update failed with' and the code; update stays pending
- TTRDM-BR-059: Selected type = '03'; Database result = deleted → Message 'HIGHLIGHTED row deleted.Hit Enter to continue'; Enter then shows page 1
- TTRDM-BR-060: Selected type = '01'; Database result = child records exist (SQLCODE -532) → Not deleted; message starts 'Please delete associated child records first:'; delete stays pending

## Decision tables

#### F10 confirmation outcome

| Pending action | Filters or selection changed | Database result | Change applied and message shown | Rule |
|---|---|---|---|---|
| update or delete | yes | - | F10 treated as Enter; nothing updated or deleted | TTRDM-BR-053 |
| update | no | success | Replace description, commit; re-read page; 'HIGHLIGHTED row was updated' | TTRDM-BR-055 |
| update | no | type no longer exists | Keep pending; 'Record not found. Deleted by others ? ' + code | TTRDM-BR-057 |
| update | no | deadlock | Keep pending; input error; 'Deadlock. Someone else updating ?' + code | TTRDM-BR-058 |
| update | no | other failure | Keep pending; 'Update failed with' + code | TTRDM-BR-058 |
| delete | no | success | Delete, commit; 'HIGHLIGHTED row deleted.Hit Enter to continue'; reset to page 1, no filters | TTRDM-BR-059 |
| delete | no | child records refer to type (SQLCODE -532) | Keep pending; 'Please delete associated child records first:' + details | TTRDM-BR-060 |
| delete | no | type no longer exists | **Gap:** No rule states the outcome or message when the type to delete has already been removed. | |
| delete | no | deadlock or other database failure | **Gap:** No rule states the outcome or message for a delete failing for reasons other than SQLCODE -532. | |


## Design notes

None.

## Open questions

- SME-176: When a transaction type description is updated, should the stored description length be the length of the trimmed text rather than the full length of the input field? (Data owner) On TTRDM-BR-055, TTRDM-BR-056, TTRDM-BR-057, TTRDM-BR-059, TTRDM-BR-060.
- SME-177: After a transaction type is deleted, must the deletion be committed straight away, as is done after an update? (Business analyst) On TTRDM-BR-055, TTRDM-BR-056, TTRDM-BR-057, TTRDM-BR-059, TTRDM-BR-060.
- SME-178: After a confirmed delete, the transaction type list is shown again without being refreshed, so the deleted row may still appear until Enter is pressed. Must the new system keep this behaviour? (Business analyst) On TTRDM-BR-055, TTRDM-BR-056, TTRDM-BR-057, TTRDM-BR-059, TTRDM-BR-060.
- SME-185: How critical is the rule for updating a transaction type's description and committing the change, both to the system's core purpose and in the cost of getting it wrong? (Product owner) On TTRDM-BR-058.
- SME-186: How critical is the rule that a transaction type can be deleted only when no child records exist, both to the system's core purpose and in the cost of getting it wrong? (Product owner) On TTRDM-BR-060.
- DEF-068: Is this intended? The code is meant to clear row actions ('D'/'U') when a filter changes (lines 991-994), but it checks the filter-changed flags before the filter edits set them. The flags are reset at the start of every exchange, so a 'D' or 'U' typed together with a new filter is kept. It is then applied to whichever record falls in that row position on the re-read first page. (Subject-matter expert) On TTRDM-BR-053.
- DEF-069: Confirm this is deliberate: After a successful delete the screen is sent without re-reading the list, so the deleted row is still displayed until the operator presses Enter. (Subject-matter expert) On TTRDM-BR-059, TTRDM-BR-060.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).
