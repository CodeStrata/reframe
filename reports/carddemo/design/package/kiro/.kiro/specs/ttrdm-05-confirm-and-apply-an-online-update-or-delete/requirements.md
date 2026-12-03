# Requirements: Confirm and apply an online update or delete (TTRDM-C05)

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
