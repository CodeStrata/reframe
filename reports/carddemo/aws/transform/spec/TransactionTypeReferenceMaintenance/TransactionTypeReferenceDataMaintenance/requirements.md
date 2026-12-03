# Transaction Type Reference Data Maintenance — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Transaction Type Reference Data Maintenance
As a batch operations team, I want a batch of transaction type maintenance requests applied to the transaction type reference data so that transaction type codes and descriptions can be added, changed or removed in bulk.

| Legacy element | Value |
|---|---|
| Trigger job | MNTTRDB2 |
| Maintenance program | COBTUPDT |
| Database plan | CARDDEMO |
| Database subsystem | DAZ1 |
| Maintenance input | INPFILE |
| Target data store | CARDDEMO.TRANSACTION_TYPE |

### Requirements

REQ-F-001: [Ubiquitous] The system shall read the transaction type maintenance requests from the maintenance input, apply each request to the transaction type data store (CARDDEMO.TRANSACTION_TYPE), and print its processing messages to the job output.

REQ-F-002: [Event-driven] When a maintenance request with record type 'A', 'U' or 'D' is processed, the system shall route 'A' to the add of a new transaction type, 'U' to the description update, and 'D' to the transaction type deletion.

REQ-F-003: [Unwanted] If the request record type is not 'A', 'U', 'D' or '*', then the system shall invoke the abnormal-termination routine instead of routing the request to an add, update or delete.

REQ-F-004: [Event-driven] When an add request is processed, the system shall insert a new row into the transaction type data store with the type code set from the input record number and the description set from the input record description.

REQ-F-005: [Unwanted] If the insert for an add request fails with a database error, then the system shall invoke the abnormal-termination routine.

REQ-F-006: [Event-driven] When an update request is processed, the system shall change the description to the input record description on only the row of the transaction type data store whose type code equals the input record number.

REQ-F-007: [Unwanted] If no row in the transaction type data store has a type code equal to the input record number of an update request, then the system shall invoke the abnormal-termination routine.

REQ-F-008: [Unwanted] If a database error occurs while processing an update request, then the system shall invoke the abnormal-termination routine.

REQ-F-009: [Event-driven] When a delete request is processed, the system shall remove the row of the transaction type data store whose type code equals the input record number.

REQ-F-010: [Unwanted] If no row in the transaction type data store has a type code equal to the input record number of a delete request, then the system shall invoke the abnormal-termination routine.

REQ-F-011: [Unwanted] If a database error occurs while processing a delete request, then the system shall invoke the abnormal-termination routine.


### Non-Functional Requirements

REQ-N-001: [State-driven] While the maintenance requests are being read, the system shall allow the maintenance input to be shared with other jobs.


### Open Questions

OQ-001: Comment records (record type '*') are recognised as a separate case, but their handling is not described; should they be skipped, logged, or otherwise processed? — Owner: business analyst

OQ-002: Handling after a successful add, update or delete (e.g., confirmation messages, commit timing) is not described; what commit and confirmation behaviour is required? — Owner: business analyst

OQ-003: The effect of the abnormal-termination routine on requests already applied earlier in the same run (rollback versus retention of partial updates) and on restart is not described; what recovery behaviour is required? — Owner: batch operations team

OQ-004: The job-level outcome of the abnormal-termination routine (completion status reported to batch scheduling) is not stated by the rules; what status must be reported? — Owner: batch operations team


---


## 2. Transaction Type List Entry and Navigation
As a transaction type maintenance operator, I want to enter, restart and leave the transaction type list in a predictable way so that I always start from a known list state and return to where I came from.

### Requirements

REQ-F-012: [Event-driven] When the operator presses PF3, the system shall transfer control to the recorded destination function together with the application context and end processing of the list.

REQ-F-013: [Event-driven] When the operator presses PF2 and the originating function is the transaction type list function, the system shall transfer control to the transaction type add/update function with the application context and end processing of the list.

REQ-F-014: [Event-driven] When the transaction type list is entered from a function other than itself, or the operator presses F3 while returning from the transaction type add/update function, the system shall clear the list context (filters, rows, paging) and treat the request as a fresh Enter on the first page with the last page marked as not shown.

REQ-F-015: [Event-driven] When no earlier case applies and either F3 is pressed or the list is re-entered from a function other than itself, the system shall reinitialize the shared context, the list context and the work areas, set the originating function to the transaction type list function, and flag the list as entered. The system shall then reset paging to the first page with the last page not shown, and read forward from the first transaction type code and display the list.

REQ-F-016: [Event-driven] When a key other than PF8 is processed, the system shall reset the last-page indicator to not shown (9); when PF8 is pressed, the system shall keep the last-page indicator at its current value.


### Open Questions

OQ-005: One rule states that PF3 transfers control to the recorded destination function and ends list processing, while another states that F3 (when no earlier case applies) reinitializes context and redisplays the first page; the precedence between these two PF3/F3 behaviors is not stated. — Owner: business analyst


---


## 3. Transaction Type List Filtering
As a transaction type maintenance operator, I want to filter the transaction type list by type code and description so that I only see the transaction types I need to maintain.

### Requirements

REQ-F-017: [Event-driven] When the type code filter is low values, spaces or zeros, the system shall treat the type filter as not supplied, set the type filter value to zeros, and continue to the filter change check.

REQ-F-018: [Unwanted] If a type code filter is supplied but is not numeric, then the system shall flag the input in error, mark the type filter invalid, protect the row selections, and set the message 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER'.

REQ-F-019: [Event-driven] When a supplied type code filter is numeric, the system shall apply the entered code as the type filter and mark the type filter valid.

REQ-F-020: [Event-driven] When the entered type code equals the previously applied type filter, or the type filter is blank and the previous type filter was zeros, low values or spaces, the system shall mark the type filter as unchanged.

REQ-F-021: [Event-driven] When the type code filter differs from the previously applied type filter (other than the unchanged cases), the system shall reset the paging state and mark the type filter as changed.

REQ-F-022: [Event-driven] When the entered description filter is low values or spaces, the system shall treat the description filter as not supplied.

REQ-F-023: [Event-driven] When a non-blank description filter is entered, the system shall mark the description filter valid and build a contains-match pattern by wrapping the trimmed text in '%' on each side.

REQ-F-024: [Event-driven] When the description filter equals the previously applied description filter, or it is blank and the previous description filter was low values or spaces, the system shall mark the description filter as unchanged; otherwise the system shall reset paging and mark the description filter as changed.

REQ-F-025: [Event-driven] When filter criteria are to be verified, the system shall count the rows of the transaction type data store (CARDDEMO.TRANSACTION_TYPE) that match the active filters, where a row matches the type filter only when the type filter status is '1' and the type code equals the filter value, and matches the description filter only when the description filter status is '1' and the description is LIKE the pattern. A filter whose status is not '1' shall be ignored in the count.

REQ-F-026: [Unwanted] If counting the matching transaction types fails, then the system shall flag the input in error and, when no message is pending, build the error message with the prefix 'Error reading TRANSACTION_TYPE table '.

REQ-F-027: [Unwanted] If at least one filter is valid and the count of matching transaction types is 0, then the system shall flag the input in error, mark each applied filter invalid, protect the row selections, and set the message 'No Records found for these filter conditions'.


---


## 4. Row Action Selection and Validation
As a transaction type maintenance operator, I want my row selections and edited descriptions validated so that only a single, valid update or delete is ever submitted.

### Requirements

REQ-F-028: [Event-driven] When row selections are received and either the type filter or the description filter changed, the system shall reset the action counters to zero, discard all row selections, and stop the row edit.

REQ-F-029: [Event-driven] When row selections are received and neither filter changed, the system shall count blank rows as no action, rows marked 'D' as deletes and rows marked 'U' as updates, and compute the actions requested as 7 minus the no-action rows and the valid actions as deletes plus updates.

REQ-F-030: [Event-driven] When the rows are checked from row 7 down to row 1, the system shall remember each row with action 'D' or 'U' as the selected row, skip blank rows, and edit the new description of a row marked 'U'.

REQ-F-031: [Unwanted] If more than one action is requested (2 through 7), then the system shall flag each row with action 'D' or 'U' in error ('1') and record that bad actions were selected.

REQ-F-032: [Event-driven] When the selected row equals the previously selected row, the system shall mark the row selection as unchanged; otherwise the system shall mark the row selection as changed.

REQ-F-033: [Unwanted] If a row action is something other than 'D', 'U' or blank, then the system shall flag the input in error, flag the row selection in error ('1'), record that bad actions were selected, and set the message 'Action code selected is invalid'.

REQ-F-034: [Unwanted] If between 2 and 7 row actions are requested, then the system shall flag the input in error and set the message 'Please select only 1 action'.

REQ-F-035: [Event-driven] When a row description is received from the operator, the system shall treat an asterisk ('*') or blank description as not supplied, and otherwise stage the trimmed entered description as the row's new description.

REQ-F-036: [Event-driven] When a row is marked for update and the new description equals the currently displayed description (ignoring case and surrounding spaces, with matching trimmed lengths), the system shall mark that no change was found, set the message 'No change detected with respect to database values.', and not edit the description further.

REQ-F-037: [Event-driven] When a row is marked for update and the new description differs from the currently displayed description, the system shall mark that changes have occurred and validate the description, labelled 'Transaction Desc', as a required alphanumeric field of length 50, keeping the outcome as the row description status.

REQ-F-038: [Unwanted] If a required text value, up to its length, is low values, spaces, or empty once trimmed, then the system shall flag the input in error, flag the text blank ('B'), and, when no message is pending, set the message '<field name> must be supplied.' using the field label.

REQ-F-039: [Unwanted] If a required text value contains characters other than letters, digits and spaces, then the system shall flag the input in error, flag the text invalid ('0'), and, when no message is pending, set the message '<field name> can have numbers or alphabets only.'.

REQ-F-040: [Event-driven] When a required text value is present and contains only letters, digits and spaces, the system shall mark the value valid.


---


## 5. Transaction Type Update and Deletion
As a transaction type maintenance operator, I want to confirm and apply a single update or deletion of a transaction type so that the transaction type reference data stays correct.

### Requirements

REQ-F-041: [Event-driven] When the operator's input failed validation, the system shall set the originating function to the transaction type list function, re-read the current page from its first type code only if neither the type filter nor the description filter is invalid, and show the screen with the error message.

REQ-F-042: [Event-driven] When PF10 is pressed and either no delete or update is pending, or the type filter changed, or the description filter changed, or the row selection changed, the system shall treat the PF10 as a plain Enter so that nothing is deleted or updated.

REQ-F-043: [Event-driven] When Enter is pressed with at least one row marked for delete and the originating function is the transaction type list function, the system shall re-read the current page from its first code only if neither filter is invalid, and show the screen so the delete can be confirmed.

REQ-F-044: [Event-driven] When Enter is pressed with at least one row marked for update from the transaction type list function, the system shall re-read the current page from its first code only if neither filter is invalid, and show the screen so the update can be confirmed.

REQ-F-045: [Event-driven] When the operator presses F10 with a row marked for delete on the transaction type list, the system shall delete the selected transaction type, flag the deletion as completed when the delete succeeded or as not completed otherwise, and show the screen without re-reading the list.

REQ-F-046: [Event-driven] When the operator confirms a delete, the system shall delete the row from the transaction type data store whose type code matches the selected row's type code and mark the delete as succeeded on success.

REQ-F-047: [Unwanted] If dependent child records prevent the deletion of the selected transaction type, then the system shall keep the delete pending and, when no other message is pending, show the message 'Please delete associated child records first:'.

REQ-F-048: [Unwanted] If the deletion of the selected transaction type fails for any reason other than dependent child records, then the system shall show the message 'Delete failed with message:' when no other message is pending.

REQ-F-049: [Event-driven] When the operator confirms a pending update with PF10 from the transaction type list function, the system shall update the selected transaction type's description, mark the update completed ('Y') when the update succeeded, and re-read the current page from its first code and show it.

REQ-F-050: [Event-driven] When the operator confirms the update of exactly one row marked 'U' with F10 and the update succeeds, the system shall set the description of the transaction type whose type code equals the selected row's code in the transaction type data store to the trimmed entered description, commit the change, and mark the update as succeeded.

REQ-F-051: [Unwanted] If the transaction type selected for update no longer exists, then the system shall keep the update pending ('Y') and, when no return message is already set, prepare the message 'Record not found. Deleted by others ? ' with the database diagnostic message formatted for display, and end processing of the update.

REQ-F-052: [Event-driven] When no specific list action applies, including a plain Enter, the system shall read forward and display the page starting at the first code of the current page.


### Non-Functional Requirements

REQ-N-002: [Ubiquitous] The system shall commit the transaction type description update in the transaction type data store only after the update succeeds, so that the description change is applied as a single unit of work.

REQ-N-003: [Unwanted] If a transaction type selected for update has been removed by another user between selection and confirmation, then the system shall detect the missing row at update time and leave the update pending rather than applying it.


### Open Questions

OQ-006: The description length stored on update is set to the length of the entered description field rather than the trimmed text length; it is unclear whether the stored length should reflect the trimmed description. — Owner: data owner

OQ-007: The rules state a commit after a successful update but do not state a commit after a successful delete; confirm whether deletions must be committed explicitly. — Owner: business analyst

OQ-008: After a confirmed delete the screen is shown without re-reading the list, so the deleted row may still be displayed until Enter is pressed; confirm whether this behavior must be preserved. — Owner: business analyst


---


## 6. Transaction Type List Paging and Display
As a transaction type maintenance operator, I want to page forward and backward through transaction types seven rows at a time so that I can review and select any transaction type.

### Requirements

REQ-F-053: [Event-driven] When there is no input error, PF7 is pressed and the list is already on the first page (1), the system shall re-read forward from the first code of the page, redisplay the same first page, and end the interaction.

REQ-F-054: [Event-driven] When PF7 is pressed and the list is not on the first page, the system shall set the start key to the first code of the current page, decrease the page number by 1, read the previous page backwards, clear all row selections, and show the screen.

REQ-F-055: [Event-driven] When PF8 is pressed and a next page exists ('Y'), the system shall set the start key to the last code of the current page, increase the page number by 1, read the next page forward, clear all row selections, and show the screen.

REQ-F-056: [Complex] While the forward listing is filling the current page, when a transaction type row is retrieved successfully from the transaction type data store, the system shall add the row's type code and description to the next page slot and, for the first row, raise the page number by 1 when it is still 0.

REQ-F-057: [Complex] While the forward listing is filling the current page, when the row number reaches seven rows, the system shall stop filling the page and read one more transaction type row ahead to determine whether a further page exists.

REQ-F-058: [Complex] While the current page is full with seven transaction type rows, when the look-ahead read finds another matching row, the system shall set the next-page indicator to 'Y'.

REQ-F-059: [Complex] While the current page is full with seven transaction type rows, when the look-ahead read finds no further matching row, the system shall mark that no further page exists and, when no return message is pending and the operator pressed PF8, set the message 'No more pages for these search conditions'.

REQ-F-060: [Complex] While the page is being filled, when no further transaction type records remain, the system shall end the page, mark that no next page exists, and set the message 'No more pages for these search conditions' when the operator pressed PF8 and no message is set yet.

REQ-F-061: [Complex] While the page is being filled, when no further transaction type records remain and the page number is 1 with no rows retrieved, the system shall set the message 'No records found for this search condition.' instead.

REQ-F-062: [Event-driven] When the operator requests the previous page and is not on the first page, the system shall clear the page rows, set the next-page indicator to 'Y', and retrieve from the transaction type data store the transaction types whose code is below the first code of the current page, applying any validated type and description filters, in descending code order.

REQ-F-063: [State-driven] While previous-page rows remain to be placed and the row position has not reached 0, the system shall place each retrieved transaction type into the current row position starting at row 7 and moving upward by one, and stop filling when row position 0 is reached, so the page shows the 7 preceding types in ascending order from top to bottom.

REQ-F-064: [Complex] While the row is the single validly selected update row ('U') and its description has changed, when the edited description is not blank, the system shall show the operator's entered description in the row's description column instead of the stored value.

REQ-F-065: [Event-driven] When the row is the single validly selected update row ('U') with no description change detected, or the row is any populated row that is not the single validly selected update row, the system shall show the stored transaction type description in the row's description column.


---


## 7. Transaction Type List Guidance Messages
As a transaction type maintenance operator, I want clear guidance and outcome messages on the list so that I know what happened and what I can do next.

### Requirements

REQ-F-066: [Event-driven] When the selected transaction type row has just been deleted ('Y'), the system shall set the informational message to 'HIGHLIGHTED row deleted.Hit Enter to continue', overriding every other guidance choice.

REQ-F-067: [Complex] While no deletion has just completed, when the update of the selected row has completed ('Y'), the system shall set the informational message to 'HIGHLIGHTED row was updated'.

REQ-F-068: [Complex] While no deletion or update has just completed, when the type code filter or the description filter is flagged invalid ('0'), the system shall leave the informational message unchanged and choose no guidance message.

REQ-F-069: [Complex] While no deletion or update has just completed and both filters are valid, when the operator presses Enter with exactly one action requested and exactly one valid action which is a delete, the system shall set the informational message to 'Delete HIGHLIGHTED row ? Press F10 to confirm' when no informational message is yet set and neither filter changed, and otherwise leave it unchanged.

REQ-F-070: [Complex] While no deletion or update has just completed, both filters are valid and no single delete is pending, when the operator presses Enter with exactly one action requested and exactly one valid action which is an update, the system shall set the informational message to 'Update HIGHLIGHTED row. Press F10 to save' when no informational message is yet set and neither filter changed, and otherwise leave it unchanged.

REQ-F-071: [Complex] While no earlier success, filter-error or pending-action case applies, when the operator presses PF7 while on the first page (1), the system shall set the return message to 'No previous pages to display'.

REQ-F-072: [Complex] While no earlier success, filter-error, pending-action or first-page case applies, when the operator presses PF8, no next page exists and the last page was already shown (0), the system shall set the return message to 'No more pages to display'.

REQ-F-073: [Complex] While no earlier case applies and the last page has not been flagged as shown, when the operator presses PF8 and no next page exists, the system shall set the informational message to 'Type U to update, D to delete any record' when no informational message is set, and otherwise leave it unchanged.

REQ-F-074: [Complex] While no earlier success, filter-error, pending-action or paging-limit case applies, when no informational message is set or a next page exists ('Y'), the system shall set the informational message to 'Type U to update, D to delete any record'.

REQ-F-075: [Unwanted] If no guidance case applies (an informational message already exists and no next page is flagged), then the system shall clear the informational message to blank.


---


## 8. Transaction Type List and Review
As an operator, I want to filter the transaction type list, select a single row action, and navigate to adding or exiting so that I can review and maintain transaction type reference data with validated input.

| Legacy reference | Meaning in this section |
|---|---|
| COTRTLIC | the transaction type list function |
| COTRTUPC | the transaction type add/update function |
| CTTU | the transaction type add/update transaction |
| CTLI | trigger for the transaction type list function |

### Requirements

REQ-F-077: [Event-driven] When the operator presses PF2 and the originating function is the transaction type list function (originating program identifier 'COTRTLIC'), the system shall transfer control to the transaction type add/update function together with the application context and end processing of the list.

REQ-F-078: [Event-driven] When the transaction type list function is entered for the first time from a function other than the transaction type list function (originating program identifier not equal to 'COTRTLIC'), the system shall clear the saved list-screen data and process the request as Enter.

REQ-F-079: [Event-driven] When the operator pressed PF3 and the originating transaction is the transaction type add/update transaction (originating transaction identifier 'CTTU'), the system shall clear the saved list-screen data and process the request as Enter.

REQ-F-080: [Event-driven] When the operator submits the list screen back to the transaction type list function (originating program identifier 'COTRTLIC') with caller data present, the system shall capture the screen entries and then edit, in this order, the row action selections, the description filter, the type-code filter, and the cross-filter check.

REQ-F-081: [State-driven] While rows 1 through 7 of the list remain to be processed, the system shall stage each row's action code as the row selection and clear the row's staged description before interpreting the entered description.

REQ-F-082: [Event-driven] When a row's entered description is an asterisk ('*') or blank, the system shall treat the description as not supplied and leave the staged row description empty.

REQ-F-083: [Event-driven] When a row's entered description is neither an asterisk ('*') nor blank, the system shall stage the trimmed entered description for that row.

REQ-F-084: [Ubiquitous] The system shall reset the action, no-action, delete, update and valid-action counts to zero before row actions are tallied.

REQ-F-085: [State-driven] While either the type-code filter or the description filter has changed ('Y'), the system shall skip tallying of the row selections.

REQ-F-086: [State-driven] While neither the type-code filter nor the description filter has changed, the system shall count blank rows as no action, 'D' rows as deletes and 'U' rows as updates, and compute the actions requested as the 7 screen lines minus the no-action rows.

REQ-F-087: [Complex] While neither the type-code filter nor the description filter has changed, when the rows are checked from row 7 down to row 1, the system shall edit the description of each row whose selection is 'U' and accept each row whose selection is blank with no action.

REQ-F-088: [Unwanted] If a row's selection is not 'D', 'U' or blank, then the system shall set the message 'Action code selected is invalid'.

REQ-F-089: [Unwanted] If, after all rows are checked, the actions requested fall in the range 2 through 7, then the system shall set the message 'Please select only 1 action'.

REQ-F-090: [Unwanted] If the entered description of a row marked for update equals the previously displayed description, compared after trimming both values, ignoring case, and with matching trimmed lengths, then the system shall set the message 'No change detected with respect to database values.' and stop editing that row's description.

REQ-F-091: [Unwanted] If the first 50 characters of the changed row description, edited under the field name 'Transaction Desc', are empty, spaces, or blank after trimming, then the system shall set the message 'Transaction Desc must be supplied.' only when no earlier message exists, and stop editing the description.

REQ-F-092: [Ubiquitous] The system shall accept a supplied description only when it contains nothing other than letters (A-Z, a-z), digits (0-9) and spaces.

REQ-F-093: [Unwanted] If a supplied description contains any character other than a letter (A-Z, a-z), digit (0-9) or space, then the system shall set the message '<field name> can have numbers or alphabets only.' using the field name being edited, only when no earlier message exists.

REQ-F-094: [Event-driven] When the entered type-code filter is low values, spaces or zeros, the system shall treat the type filter as not supplied, set the type-code filter value to zeros, and continue to the change check.

REQ-F-095: [Unwanted] If the supplied type-code filter is not numeric, then the system shall mark the type filter invalid, set the message 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER', and end the type-code edit.

REQ-F-096: [Event-driven] When the supplied type-code filter is numeric, the system shall set the type-code filter to the entered code and mark the type filter valid ('1').

REQ-F-097: [Event-driven] When the entered description filter is empty or spaces, the system shall mark the description filter as not supplied and end the description filter edit.

REQ-F-098: [Event-driven] When a non-blank description filter is entered, the system shall mark the description filter valid ('1') and build the search pattern as '%' plus the trimmed description plus '%' so that it matches any description containing the entered text.

REQ-F-099: [Event-driven] When the type filter or the description filter is valid ('1'), the system shall run the matching-records check; when neither filter is valid, the system shall end the cross-filter edit without checking.

REQ-F-100: [Event-driven] When the matching-records check runs, the system shall count the rows in the transaction type data store (CARDDEMO.TRANSACTION_TYPE) whose type code equals the type-code filter when the type filter is valid ('1') and whose description matches the description pattern when the description filter is valid ('1'), ignoring any filter that is not valid.

REQ-F-101: [Unwanted] If counting the matching rows in the transaction type data store fails, then the system shall, only when no other message is pending, set the current action to 'Error reading TRANSACTION_TYPE table ' and build a formatted error message, and end the check.


### Open Questions

OQ-009: One rule transfers control to the recorded destination when PF3 is pressed, while another clears the saved list state and processes the request as Enter when PF3 was pressed and the originating transaction is the add/update transaction. The precedence between these two PF3 behaviors is not stated. — Owner: business analyst

OQ-010: The "change check" referenced after a blank type-code filter, and the criteria that set the type-code and description filters to "changed" ('Y'), are not defined by the rules. — Owner: business analyst

OQ-011: The type-code filter message states it must be a 2 digit number, but the rule only checks that the entry is numeric. Should a length of exactly 2 digits be enforced? — Owner: business analyst

OQ-012: The rules do not state what happens when PF3 is pressed and no destination function has been recorded. — Owner: business analyst


---


## 9. Transaction Type Maintenance Input Handling and Error Notification
As a transaction type maintenance operator, I want my key presses and entered transaction type code and description to be checked, staged and routed according to the current maintenance state so that invalid entries are flagged with a clear message, valid changes move to confirmation, and completed or cancelled cycles return me to a fresh search.

### Requirements

REQ-F-102: [Event-driven] When PF12 is pressed while the maintenance state is changes awaiting confirmation 'N', delete awaiting confirmation '9' or details shown 'S', the system shall proceed directly to the next-action decision without processing the entered screen inputs.

REQ-F-103: [Event-driven] When the request is not one of the separately handled cases (PF3 exit; first entry from the administration or list function; initial entry with details not fetched; PF4 delete request; PF5 save or create request; invalid key) and is not the PF12 case in state 'N', '9' or 'S', the system shall process the entered screen inputs and then proceed to the next-action decision.

REQ-F-104: [Event-driven] When PF12 is pressed while the maintenance state is details shown 'S', creating a new record 'R' or details not found 'X', the system shall mark the function as first entered and the details as not fetched so that a new search begins.

REQ-F-105: [Event-driven] When the maintenance state is changes done 'C', changes failed 'L' or 'F', delete done '7' or delete failed '6', the system shall mark the function as first entered and the details as not fetched so that a new search begins.

REQ-F-106: [Event-driven] When the maintenance state is backed out 'B' and no old details exist (old details blank or low-values), the system shall mark the function as first entered and the details as not fetched so that a new search begins.

REQ-F-107: [Event-driven] When the maintenance state is details not found 'X', PF5 was not pressed, and the trimmed entered transaction type code equals the staged new transaction type code, the system shall leave the staged new details unchanged and stop storing the entries.

REQ-F-108: [Event-driven] When the user enters a transaction type code that is '*' or blank, the system shall stage the new transaction type code as not supplied (low-values); otherwise the system shall stage the trimmed entered code.

REQ-F-109: [Event-driven] When the user enters a transaction type description that is '*' or blank, the system shall stage the new transaction type description as not supplied (low-values); otherwise the system shall stage the trimmed entered description.

REQ-F-110: [Event-driven] When editing of the entered inputs starts, the system shall first mark the input as valid before applying the check for a previous search that found no details ('X') where the trimmed entered code equals the staged new code.

REQ-F-111: [Complex] While the maintenance state is details not found 'X', when the trimmed entered transaction type code equals the staged new code and PF5 was pressed, the system shall keep the details-not-found state and skip the remaining edits.

REQ-F-112: [Complex] While the maintenance state is details not found 'X', when the trimmed entered transaction type code equals the staged new code and PF5 was not pressed, the system shall set the state to details not fetched and skip the remaining edits.

REQ-F-113: [State-driven] While the maintenance state is creating a new record 'R' or changes awaiting confirmation 'N', the system shall not edit the transaction type code search key again.

REQ-F-114: [State-driven] While the maintenance state is neither 'R' nor 'N', the system shall edit the transaction type code as a required, non-zero number with the label 'Tran Type code' and a length of 2, and copy the edit result to the transaction type filter flag.

REQ-F-115: [Unwanted] If the transaction type code filter result is blank 'B' or invalid '0', then the system shall set the details to not fetched and stop editing.

REQ-F-116: [State-driven] While the details are not fetched, the system shall stop editing after the search key edit.

REQ-F-117: [Unwanted] If the entered transaction type code is low-values, all spaces, or empty after trimming, then the system shall flag the input in error ('1'), mark the code as blank ('B'), set the message 'Tran Type code must be supplied.' when no message is already pending, and run no further checks on the code.

REQ-F-118: [Unwanted] If a supplied transaction type code is not a valid numeric value, then the system shall flag the input in error ('1'), mark the code as not OK ('0'), set the message 'Tran Type code must be numeric.' when no message is already pending, and run no further checks on the code.

REQ-F-119: [Unwanted] If a supplied numeric transaction type code has a numeric value of 0, then the system shall flag the input in error ('1'), mark the code as not OK ('0'), set the message 'Tran Type code must not be zero.' when no message is already pending, and run no further checks on the code.

REQ-F-120: [Event-driven] When the transaction type code is supplied, numeric and non-zero, the system shall mark the transaction type code as valid.

REQ-F-121: [Event-driven] When the transaction type code passes the required numeric edit, the system shall convert the code to its numeric value, format it as two digits with zero padding (spaces replaced by zeros), and store it as the new transaction type code.

REQ-F-122: [Ubiquitous] The system shall begin the comparison of new and old details by assuming no changes were found.

REQ-F-123: [Event-driven] When the upper-cased new code differs from the upper-cased old code, or the trimmed upper-cased new description differs from the trimmed upper-cased old description, or the trimmed lengths of the descriptions differ, and no message is pending, the system shall record that a change has occurred.

REQ-F-124: [Unwanted] If a message is pending when new and old details are compared, then the system shall leave the no-changes indicator as is.

REQ-F-125: [Event-driven] When no change is found, or the maintenance state is changes awaiting confirmation 'N' or changes done 'C', the system shall stop the details edit without re-validating the description.

REQ-F-126: [Event-driven] When the entered details differ from the old details, the system shall set the maintenance state to changes with errors 'E' and validate the new description as a required alphanumeric value over its 50-character length.

REQ-F-127: [Unwanted] If validation of the changed description finds an input error, then the system shall leave the maintenance state at 'E'.

REQ-F-128: [Event-driven] When validation of the changed description finds no input error, the system shall set the maintenance state to changes validated awaiting confirmation 'N'.

REQ-F-129: [Unwanted] If the checked description value is low-values, spaces or empty after trimming, then the system shall flag an input error without setting a message.

REQ-F-130: [Unwanted] If the checked description value contains any characters other than upper-case letters, lower-case letters, digits and spaces, then the system shall flag an input error without setting a message.

REQ-F-131: [State-driven] While details are fetched, PF12 was not pressed, details are not merely shown, and the maintenance state is edit errors 'E', invalid search keys 'K' or changes validated not confirmed 'N', the system shall take no further next-action step and present the current details again.


### Open Questions

OQ-013: The description alphanumeric check flags an input error but sets no message; it is not stated what message, if any, the operator sees when the description is missing or contains disallowed characters. Should the modernized system show a description-specific error message? — Owner: business analyst, transaction type maintenance

OQ-014: This flow is described as ending abnormally with a termination message to the terminal when the maintenance state is one that is not expected, but no rule states the unexpected states or the message content. What states and notification behavior must be preserved? — Owner: application owner, transaction type maintenance


---


## 10. Transaction Type Search and Lookup
As a reference data operator, I want to look up a transaction type by its code so that I can view and maintain its details.

### Requirements

REQ-F-132: [Event-driven] When F3 was not pressed and the function is entered fresh from the administration menu or from the list function, or is in the entry state with details not fetched, the system shall clear the maintenance state, the work areas and the account identifier, display the blank search screen, and return control to the operator.

REQ-F-133: [Event-driven] When the function is entered for the first time (entry context 0), the system shall leave the transaction type code and description blank on the screen.

REQ-F-134: [Event-driven] When the function is re-entered, the system shall select the transaction type values displayed on the screen according to the update action state.

REQ-F-135: [Event-driven] When the maintenance screen is prepared on first entry (entry context 0), the system shall set the informational message to 'Enter transaction type to be maintained', whatever the current maintenance state.

REQ-F-136: [Event-driven] When the state is details-not-fetched or F12 is pressed, and the transaction type filter is valid, the system shall clear the return message and read the transaction type, setting the state to show details ('S') when found and to details not found ('X') when not found.

REQ-F-137: [Event-driven] When a transaction type lookup is requested, the system shall clear the original details and the guidance message, read the type code and description from the transaction type data store (CARDDEMO.TRANSACTION_TYPE) filtered by the entered code, and mark the type as found when the row exists.

REQ-F-138: [Unwanted] If the lookup finds no row for the entered code, then the system shall mark the filter not ok and set the message 'No record found for this key in database' when no other message exists.

REQ-F-139: [Unwanted] If the read of the transaction type data store fails, then the system shall mark the filter not ok and set the message 'Error accessing: TRANSACTION_TYPE table. SQLCODE:' followed by the code and the error text, when no other message exists.

REQ-F-140: [Event-driven] When a transaction type is successfully fetched and the filter is not marked not ok, the system shall store the fetched type code as the original code and the fetched description, cut to its fetched length, as the original description.


---


## 11. Input Staging and Validation
As a reference data operator, I want my entries staged and validated so that only well-formed transaction type data proceeds to confirmation.

### Requirements

REQ-F-141: [Event-driven] When the operator enters a transaction type code or description that is '*' or blank, the system shall mark that attribute as not supplied (low-values); otherwise the system shall stage the trimmed entered value as the new code or new description.

REQ-F-142: [Event-driven] When the state is details-not-found ('X'), PF5 was not pressed, and the trimmed entered code equals the staged new code, the system shall leave the staged new details unchanged and stop storing the entries.

REQ-F-143: [Event-driven] When input validation starts, the system shall mark the input as valid ('0').

REQ-F-144: [Event-driven] When details were not found ('X') and the trimmed entered code equals the staged new code, the system shall keep the not-found state if PF5 was pressed or reset the state to details-not-fetched otherwise, mark the type filter valid, and skip the remaining edits.

REQ-F-145: [Event-driven] When the state is neither create new record ('R') nor awaiting confirmation ('N'), the system shall validate the entered transaction type code.

REQ-F-146: [Unwanted] If the transaction type code validation result is blank ('B'), then the system shall set the message 'No input received' when no message is pending, set the state to details-not-fetched, and stop the remaining edits.

REQ-F-147: [Unwanted] If the transaction type code validation result is invalid ('0'), then the system shall set the state to details-not-fetched and stop the remaining edits.

REQ-F-148: [State-driven] While the state is still details-not-fetched after a valid transaction type code, the system shall stop the remaining edits so the type can be looked up.

REQ-F-149: [Unwanted] If the entered 2-character transaction type code is low-values, all spaces, or empty after trimming, then the system shall flag the input in error ('1'), mark the code blank ('B'), set the message 'Tran Type code must be supplied.' when no message is pending, and stop further checks on the code.

REQ-F-150: [Unwanted] If a supplied transaction type code is not a valid numeric value, then the system shall flag the input in error ('1'), mark the code not OK ('0'), set the message 'Tran Type code must be numeric.' when no message is pending, and stop further checks on the code.

REQ-F-151: [Unwanted] If a supplied numeric transaction type code has a numeric value of 0, then the system shall flag the input in error ('1'), mark the code not OK ('0'), set the message 'Tran Type code must not be zero.' when no message is pending, and stop further checks on the code.

REQ-F-152: [Event-driven] When the transaction type code is supplied, numeric and non-zero, the system shall mark the transaction type code as valid (low-values).

REQ-F-153: [Event-driven] When the transaction type code passes the required numeric edit (label 'Tran Type code', length 2), the system shall copy the edit result to the transaction type filter flag and store the code back as the new code normalized to a two-digit, zero-padded numeric value.

REQ-F-154: [Event-driven] When no change is found, or the state is 'N' or 'C', the system shall clear the description validation flags and end validation.

REQ-F-155: [Event-driven] When the operator changed the transaction type data, the system shall set the state to changes-not-ok ('E') and validate the new description, labelled 'Transaction Desc', as required alphanumeric text of length 50.

REQ-F-156: [Event-driven] When description validation finds no input error, the system shall set the state to awaiting save confirmation ('N'); otherwise the state shall remain 'E'.

REQ-F-157: [Unwanted] If a required alphanumeric value is empty or blank over its given length, then the system shall mark the input in error and blank ('B') and set the message '<field> must be supplied.' when no other message exists.

REQ-F-158: [Unwanted] If a required alphanumeric value contains any character other than letters, digits or spaces, then the system shall mark the input in error and invalid ('0') and set the message '<field> can have numbers or alphabets only.' when no other message exists.

REQ-F-159: [Event-driven] When a required alphanumeric value is neither blank nor contains disallowed characters, the system shall mark the value valid.


---


## 12. Change Detection, Confirmation and Cancellation
As a reference data operator, I want the system to detect real changes and ask for confirmation so that I only save intended edits and can cancel pending actions.

### Requirements

REQ-F-160: [Event-driven] When the operator submits values for an existing transaction type, the system shall assume no changes, then compare case-insensitively the new code with the original code and the trimmed new description with the trimmed original description, including their trimmed lengths.

REQ-F-161: [Event-driven] When the compared code and description all match and no message is pending, the system shall set the message 'No change detected with respect to values fetched.'; when any differs and no message is pending, the system shall record that a change occurred ('1').

REQ-F-162: [Complex] While details are shown ('S'), when the entered values have no input error ('1'), differ from the fetched values, and no invalid-key message is pending, the system shall set the state to awaiting confirmation ('N'); otherwise the state shall be kept.

REQ-F-163: [Event-driven] When F5 is pressed while the state is changes-ok-not-confirmed ('N'), the system shall save the transaction type changes and redisplay the screen with the outcome.

REQ-F-164: [Event-driven] When the state is changes-ok-not-confirmed ('N'), the system shall keep state 'N' unchanged; when the state is changes-okayed-and-done ('C'), the system shall move the state to show details ('S').

REQ-F-165: [Event-driven] When the state is changes-not-ok ('E') or invalid-search-keys ('K'), the system shall keep the state unchanged; when the state is changes-backed-out ('B'), the system shall move the state back to 'E'.

REQ-F-166: [Event-driven] When F12 is pressed while the state is changes-ok-not-confirmed ('N'), confirm-delete ('9') or show-details ('S'), the system shall mark the transaction type as found, determine the next maintenance state, and redisplay the screen.

REQ-F-167: [Complex] While the state is details-not-fetched or F12 is pressed and the transaction type filter is not valid, when the state is confirm-delete ('9'), the system shall set the message 'Delete was cancelled' and reset the state to details-not-fetched.

REQ-F-168: [Complex] While the state is details-not-fetched or F12 is pressed and the transaction type filter is not valid, when the state is changes-ok-not-confirmed ('N'), the system shall set the message 'Update was cancelled' and set the state to changes-backed-out ('B').

REQ-F-169: [Complex] While the state is details-not-fetched or F12 is pressed and the transaction type filter is not valid, when the state is neither '9' nor 'N', the system shall reset the state to details-not-fetched.


---


## 13. Transaction Type Creation
As a reference data operator, I want to add a transaction type that does not yet exist so that new types are available as reference data.

### Requirements

REQ-F-170: [Event-driven] When PF5 is pressed while details were not found ('X'), the system shall set the state to create new record ('R') and show the screen so the operator can enter the new type's details.

REQ-F-171: [Event-driven] When the searched transaction type was not found ('X') on re-entry, the system shall set the guidance message to 'Press F05 to add. F12 to cancel'.

REQ-F-172: [Event-driven] When a new transaction type is being created ('R') on re-entry, the system shall set the guidance message to 'Enter new transaction type details.'.

REQ-F-173: [Event-driven] When the save finds no existing transaction type row for the type code, the system shall insert a new row carrying the type code and description into the transaction type data store.

REQ-F-174: [Unwanted] If the insert into the transaction type data store does not succeed, then the system shall set the message 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:' followed by the code and error text.


---


## 14. Saving Transaction Type Changes
As a reference data operator, I want confirmed changes persisted with a clear outcome so that I know whether the transaction type data store was updated.

### Requirements

REQ-F-175: [Event-driven] When validated changes are confirmed for saving, the system shall build the record from the new code and the trimmed new description and update the description in the transaction type data store for the matching type code.

REQ-F-176: [Event-driven] When the update matches no existing row, the system shall insert the record as a new transaction type instead.

REQ-F-177: [Event-driven] When a save attempt completes, the system shall set the state to lock-error ('L') on a lock failure, to failed ('F') on 'Update of record failed', to show details ('S') on 'Record changed by some one else. Please review', and to committed ('C') in all other cases.

REQ-F-178: [Event-driven] When validated changes await confirmation ('N') on re-entry, the system shall set the guidance message to 'Changes validated.Press F5 to save'.

REQ-F-179: [Event-driven] When confirmed changes were saved ('C') on re-entry, the system shall set the guidance message to 'Changes committed to database'.

REQ-F-180: [Event-driven] When the maintenance state is changes-okayed-lock-error ('L') and no earlier message condition applied, the system shall set the informational message to 'Changes unsuccessful'.

REQ-F-181: [Event-driven] When the maintenance state is changes-okayed-but-failed ('F') and no earlier message condition applied, the system shall set the informational message to 'Changes unsuccessful'.


### Non-Functional Requirements

REQ-N-004: [Unwanted] If the record cannot be locked for update or the save reports that the record was changed by someone else, then the system shall not commit the confirmed changes and shall set the state to 'L' for the lock condition or return the state to show details ('S') for the changed-by-someone-else condition.


---


## 15. Transaction Type Deletion
As a reference data operator, I want to delete a transaction type only after explicit confirmation so that reference data is not removed by mistake.

### Requirements

REQ-F-182: [Event-driven] When PF4 is pressed while details are shown ('S'), the system shall set the state to awaiting delete confirmation ('9') and redisplay the screen without deleting.

REQ-F-183: [Event-driven] When a deletion awaits confirmation ('9') on re-entry, the system shall set the guidance message to 'Delete this record ? Press F4 to confirm'.

REQ-F-184: [Event-driven] When F4 is pressed while the state is confirm-delete ('9'), the system shall mark the delete as started ('8'), delete the transaction type, and redisplay the screen with the result.

REQ-F-185: [Event-driven] When a delete of a transaction type is confirmed, the system shall delete the row matching the original type code from the transaction type data store and set the state to delete done ('7') on success.

REQ-F-186: [Unwanted] If dependent child records block the delete, then the system shall set the message 'Please delete associated child records first:' followed by the code and the error text.

REQ-F-187: [Unwanted] If the delete fails for any other reason, then the system shall set the state to delete failed ('6') and set the message 'Delete failed with message:' followed by the code.

REQ-F-188: [Event-driven] When the deletion completed ('7') on re-entry, the system shall set the guidance message to 'Delete successful.'.

REQ-F-189: [Event-driven] When the maintenance state is delete-failed ('6') and no earlier message condition applied, the system shall set the informational message to 'Changes unsuccessful' and display it centred on the screen.


---


## 16. Screen Value Display and Guidance
As a reference data operator, I want the screen to show the appropriate values and prompt for each maintenance state so that I know what to do next.

### Requirements

REQ-F-190: [Complex] While the function is being re-entered, when the update action state is details-not-fetched (low-values or spaces), the system shall clear the displayed transaction type code so that an empty search key is shown.

REQ-F-191: [Complex] While the function is being re-entered, when the update action state is 'S', '9', '6', '7', 'B', or any state not handled by another display arm, the system shall reset the description validation flags and display the original transaction type code and description.

REQ-F-192: [Complex] While the function is being re-entered, when the update action state is 'E', 'N', 'L', 'F', 'X', 'K', 'R' or 'C', the system shall display the newly entered transaction type code and description.

REQ-F-193: [Event-driven] When the function is re-entered and the update action state is details-not-fetched (low-values or spaces) or invalid-search-keys ('K'), the system shall set the informational message to 'Enter transaction type to be maintained'.

REQ-F-194: [Event-driven] When the function is re-entered and the update action state is show-details ('S'), or is changes-backed-out ('B') with the original transaction type code blank or low-values, the system shall set the informational message to 'Enter transaction type to be maintained'.

REQ-F-195: [Event-driven] When the function is re-entered and the state is changes-not-ok ('E'), or changes-backed-out ('B') with a non-blank original type code, the system shall set the guidance message to 'Update transaction type details shown.'.

REQ-F-196: [Event-driven] When no earlier message selection arm matched and the informational message is empty (spaces or low-values), the system shall default the informational message to 'Enter transaction type to be maintained'; if a message is already present, it shall be left as is.


---


## 17. Maintenance Cycle Control
As a reference data operator, I want each completed or abandoned maintenance cycle to return me to a fresh search so that I can start the next maintenance task cleanly.

### Requirements

REQ-F-197: [Event-driven] When PF12 is pressed in state 'S', 'R' or 'X', or the state is 'C', 'L', 'F', '7', '6', or 'B' with no original details, the system shall mark the function as first entered and the details as not fetched so a new search begins.

REQ-F-198: [Event-driven] When the message is 'Invalid key pressed' and no earlier case applied, the system shall redisplay the screen without processing input or changing data.

REQ-F-199: [Event-driven] When no specific key and state combination applies, the system shall receive, store and validate the entered data, determine the next maintenance state, and redisplay the screen.


### Open Questions

OQ-015: The invalid-key message appears as 'Invalid key pressed' in the redisplay rule and as 'Invalid Key pressed. ' in the confirmation-readiness rule; which exact text is authoritative for the modernized system? — Owner: business analyst

OQ-016: A failed delete ('6') shows the informational message 'Changes unsuccessful', the same text used for failed updates; should the modernized system use a delete-specific failure message? — Owner: product owner

OQ-017: The success outcome of the update and insert operations is not described beyond the resulting committed state ('C'); confirm whether any additional success handling is required. — Owner: business analyst

OQ-018: Fresh entry clears an account identifier from the session context even though the function maintains transaction types; confirm whether this clearing must be preserved. — Owner: application architect


---


## 18. Transaction Type Reference Data Creation
As a batch operations team, I want the transaction type reference database defined and loaded with the standard transaction types and their categories so that the card application has a populated, keyed transaction type reference in which every category is tied to an existing type.

**Category:** setup
**Purpose:** Defines the card database with the transaction type data store and the transaction category data store, their keys, the category-to-type link and public access. It then loads the seven transaction types and the eighteen transaction type categories.
**Migration relevance:** Defines the initial schema and reference data state for transaction types and categories.

### Requirements

REQ-F-200: [Ubiquitous] The system shall define the database `CARDDEMO` on the existing storage group `AWST1STG`, with the type tablespace data store (`CARDSPC1`) and the category tablespace data store (`CARDSTTC`).

REQ-F-201: [Ubiquitous] The system shall define the transaction type data store (`CARDDEMO.TRANSACTION_TYPE`) with a 2-character type code (`TR_TYPE`) as primary key enforced by the unique index `CARDDEMO.XTRAN_TYPE`, and a description (`TR_DESCRIPTION`) of up to 50 characters.

REQ-F-202: [Ubiquitous] The system shall define the transaction category data store (`CARDDEMO.TRANSACTION_TYPE_CATEGORY`) keyed on type code (`TRC_TYPE_CODE`) plus a 4-character category (`TRC_TYPE_CATEGORY`) enforced by the unique index `CARDDEMO.X_TRAN_TYPE_CATG`, with category text (`TRC_CAT_DATA`) of up to 50 characters.

REQ-F-203: [Ubiquitous] The system shall require each category in the transaction category data store to reference an existing transaction type in the transaction type data store.

REQ-F-204: [Unwanted] If a delete targets a transaction type that still has categories referencing it in the transaction category data store, then the system shall restrict the delete.

REQ-F-205: [Ubiquitous] The system shall grant public users delete, insert, select and update on both the transaction type data store and the transaction category data store, use of the type tablespace data store and the category tablespace data store, and database administration on the database `CARDDEMO`.

REQ-F-206: [Event-driven] When the database has been defined, the system shall insert and commit the following seven type code and description pairs into the transaction type data store: '01' 'PURCHASE'; '02' 'PAYMENT'; '03' 'CREDIT'; '04' 'AUTHORIZATION'; '05' 'REFUND'; '06' 'REVERAL'; '07' 'ADJUSTMENT'.

REQ-F-207: [Ubiquitous] The system shall run the transaction type load regardless of the completion codes of earlier steps.

REQ-F-208: [Event-driven] When every earlier step of the job ended with return code 0, the system shall, as the last step, insert and commit eighteen rows of type code, category and category text into the transaction category data store: '01' '0001' REGULAR SALES DRAFT; '01' '0002' REGULAR CASH ADVANCE; '01' '0003' CONVENIENCE CHECK DEBIT; '01' '0004' ATM CASH ADVANCE; '01' '0005' INTEREST AMOUNT; '02' '0001' CASH PAYMENT; '02' '0002' ELECTRONIC PAYMENT; '02' '0003' CHECK PAYMENT; '03' '0001' CREDIT TO ACCOUNT; '03' '0002' CREDIT TO PURCHASE BALANCE; '03' '0003' CREDIT TO CASH BALANCE; '04' '0001' ZERO DOLLAR AUTHORIZATION; '04' '0002' ONLINE PURCHASE AUTHORIZATION; '04' '0003' TRAVEL BOOKING AUTHORIZATION; '05' '0001' REFUND CREDIT; '06' '0001' FRAUD REVERSAL; '06' '0002' NON FRAUD REVERSAL; '07' '0001' SALES DRAFT CREDIT ADJUSTMENT.

REQ-F-209: [Unwanted] If any earlier step of the job ended with a non-zero return code, including return code 8 from the release step, then the system shall bypass the transaction category load.


### Open Questions

OQ-019: The type description for code '06' is stated as 'REVERAL', while its categories are FRAUD REVERSAL and NON FRAUD REVERSAL; should the modernized reference data preserve 'REVERAL' verbatim or correct it to 'REVERSAL'? — Owner: business data owner

OQ-020: The category load is bypassed on any non-zero earlier return code, including return code 8 from the release step (for example when there is nothing to release on a first run), while the type load runs unconditionally; is it intended that a first-time run may load types but no categories? — Owner: batch operations team

OQ-021: The transaction type load runs regardless of earlier return codes, including a failed database definition; should the modernized setup halt the type load when schema definition fails? — Owner: batch operations team


---


## 19. Transaction Reference Data Backup
As a batch operations team, I want the current transaction type, transaction category and disclosure group reference data copied into backup versions so that a first backup copy of each reference data set exists and can be kept as history.

**Restart/Recovery:** Each copy runs only when every earlier step that ran completed with return code 0. A failure in an earlier step prevents the later copies from running.

### Requirements

REQ-F-210: [Event-driven] When the transaction reference data backup job runs and every earlier step of the job ended with return code 0, the system shall copy the transaction type source file (`AWS.M2.CARDDEMO.TRANTYPE.PS`) into a new version of the transaction type backup file (`AWS.M2.CARDDEMO.TRANTYPE.BKUP`), which becomes the first backup of the transaction type data.

REQ-F-211: [Unwanted] If any earlier step of the job ended with a nonzero return code, then the system shall skip the copy of the transaction type source file into the transaction type backup file.

REQ-F-212: [Event-driven] When the transaction reference data backup job runs and every earlier step that ran ended with return code 0, the system shall copy the transaction category source file (`AWS.M2.CARDDEMO.TRANCATG.PS`) record-for-record into a new version of the transaction category backup file (`AWS.M2.CARDDEMO.TRANCATG.PS.BKUP`).

REQ-F-213: [Unwanted] If any earlier step ended with a return code other than 0, then the system shall skip the copy of the transaction category source file into the transaction category backup file.

REQ-F-214: [Event-driven] When the transaction reference data backup job runs and every earlier step that ran ended with return code 0, the system shall copy the disclosure group source file (`AWS.M2.CARDDEMO.DISCGRP.PS`) record-for-record into a new version of the disclosure group backup file (`AWS.M2.CARDDEMO.DISCGRP.BKUP`).

REQ-F-215: [Unwanted] If any earlier step ended with a return code other than 0, then the system shall skip the copy of the disclosure group source file into the disclosure group backup file.

REQ-F-216: [Ubiquitous] The system shall make each new backup version of the transaction type backup file, the transaction category backup file and the disclosure group backup file registered and available for later retrieval when its copy step ends.


### Non-Functional Requirements

REQ-N-005: [Ubiquitous] The system shall read the transaction type source file, the transaction category source file and the disclosure group source file in shared mode, so that other processes can read these sources while the backup copy runs.


### Open Questions

OQ-022: The backup copies are described as loading the "first" version of each backup. Should the modernized job be rerunnable to produce additional backup versions, and if so how many versions are retained and how older versions are removed? — Owner: batch operations team

OQ-023: The copies depend only on earlier steps ending with return code 0. Should a failure in one reference data copy (for example, transaction type) prevent backup of the other reference data sets in the modernized design, or should each set be backed up independently? — Owner: business owner, transaction type reference data maintenance


---


## 20. Transaction Category Reference Data Loading
As a batch operations team, I want every transaction category record loaded from the flat-file source into the keyed transaction category store so that the keyed store is populated from the flat-file source.

**Data flow:** Reads the transaction category source file (AWS.M2.CARDDEMO.TRANCATG.PS) and writes into the transaction category master file (AWS.M2.CARDDEMO.TRANCATG.VSAM.KSDS), a keyed data store.

### Requirements

REQ-F-217: [Event-driven] When the transaction category reference load executes, the system shall copy every transaction category record from the transaction category source file into the transaction category master file.

REQ-F-218: [Event-driven] When the transaction category reference load executes, the system shall write the load's processing report to the job output.


### Non-Functional Requirements

REQ-N-006: [State-driven] While the transaction category reference load is reading the transaction category source file, the system shall read it under shared access so that other jobs may read the transaction category source file at the same time.

REQ-N-007: [State-driven] While the transaction category reference load is writing to the transaction category master file, the system shall hold the transaction category master file for exclusive use so that no other process can update it mid-load.


### Open Questions

OQ-024: The rule does not state what happens when a source record's key already exists in the transaction category master file (replace, skip, or fail the load). What behavior is required? — Owner: reference data owner

OQ-025: The rule does not state the expected outcome if the load is interrupted or fails partway (whether the transaction category master file is left partially loaded, rolled back, or reloaded on restart). What recovery behavior is required? — Owner: batch operations team

OQ-026: The rule does not state the content of the processing report beyond its destination (the job output). Which details must the report contain? — Owner: batch operations team


---


## 21. Transaction Type and Category Reference Data Extraction
As a batch operations team, I want the transaction type and transaction category reference data unloaded into fresh extracts in key order so that up-to-date reference extracts are available after each run.

### Requirements

REQ-F-219: [Event-driven] When the extraction job reaches the transaction type extract and every earlier stage of the job ended with return code 0, the system shall run the data store unload with parameter 'SQL' to read every row of the transaction type data store (CARDDEMO.TRANSACTION_TYPE) ordered by type code.

REQ-F-220: [Event-driven] When the transaction type extract runs, the system shall write each transaction type row to a new transaction type source file (AWS.M2.CARDDEMO.TRANTYPE.PS) as a 60-character record made of the type code, then the description padded to 50 characters, then eight '0' characters.

REQ-F-221: [Unwanted] If any earlier stage of the job ended with a return code other than 0, then the system shall not run the transaction type extract.

REQ-F-222: [Event-driven] When the extraction job reaches the transaction category extract and no earlier stage of the job ended with a return code above 4, the system shall run the data store unload with parameter 'SQL' to read every row of the transaction category data store (CARDDEMO.TRANSACTION_TYPE_CATEGORY) ordered by type code and then by category.

REQ-F-223: [Event-driven] When the transaction category extract runs, the system shall write each transaction category row to a new transaction category source file (AWS.M2.CARDDEMO.TRANCATG.PS) as a 60-character record made of the type code, then the category, then the category description padded to 50 characters, then four '0' characters.

REQ-F-224: [Unwanted] If any earlier stage of the job ended with a return code above 4, then the system shall skip the transaction category extract.


### Non-Functional Requirements

REQ-N-008: [Unwanted] If the transaction type extract fails, then the system shall delete the new transaction type source file so that no partial extract survives, and shall retain it only when the extract completes successfully.

REQ-N-009: [Unwanted] If the transaction category extract step fails, then the system shall delete the new transaction category extract, and shall catalog it only when the step completes successfully.


### Open Questions

OQ-027: The transaction type extract requires every earlier stage to end with return code 0, while the transaction category extract tolerates earlier return codes up to 4. Is this difference in gating intentional, and should the modernized job apply a single consistent success condition? — Owner: batch operations / reference data owner

OQ-028: The trailing filler differs between the extracts (eight '0' characters for transaction types, four '0' characters for transaction categories). What is the business purpose of these trailing characters, and must downstream consumers continue to receive them? — Owner: reference data owner

OQ-029: The job is described as retaining the previous transaction type and transaction category extracts as backup generations before rebuilding them, but no rule defines this backup behavior. Should backup retention of prior extracts be a requirement of the modernized job? — Owner: batch operations


---


## 22. Transaction Type Reference Data Loading
As a batch operations team, I want the transaction type reference records loaded from their sequential source into the keyed transaction type master so that the master holds the source file's transaction type reference records.

### Requirements

REQ-F-225: [Event-driven] When the transaction type reference load executes, the system shall copy every record of the transaction type source file (AWS.M2.CARDDEMO.TRANTYPE.PS) into the keyed transaction type master file (AWS.M2.CARDDEMO.TRANTYPE.VSAM.KSDS), so that the transaction type master file holds the transaction type source file's reference records.

REQ-F-226: [Event-driven] When the transaction type reference load completes the copy, the system shall write the copy's processing report to the job's printed output.


### Non-Functional Requirements

REQ-N-010: [State-driven] While the transaction type reference load is reading the transaction type source file, the system shall read it under shared access so that other processes may read the transaction type source file at the same time.

REQ-N-011: [State-driven] While the transaction type reference load is populating the transaction type master file, the system shall hold the transaction type master file for exclusive use for the full duration of the load so that no other process updates it during the load.


### Open Questions

OQ-030: The rule does not state whether the load replaces existing records in the transaction type master file, adds only new records, or fails when a record's key already exists in the master. What behavior is required for records already present? — Owner: reference data owner

OQ-031: The rule does not describe the outcome when the copy fails partway through, such as whether partially loaded records remain in the transaction type master file or whether the load is restartable. What recovery behavior is required? — Owner: batch operations team

OQ-032: The rule does not state the contents or format of the copy's processing report written to the job's printed output. Which information must the report contain, and must it be retained? — Owner: batch operations team


---



## Job Dependencies

Batch processing schedules and execution dependencies (source: Control-M).

### WEEKLY-TransactionTypesDBRefresh

**Schedule:** Weekly, completes by 23:00
**Recovery:** RERUN

| Step | Job |
|------|-----|
| 1 | MNTTRDB2 |
| 2 | TRANEXTR |

### Cross-Schedule Dependencies

- WEEKLY-TransactionTypesDBRefresh/MNTTRDB2 → WEEKLY-DisclosureGroupsRefresh/CLOSEFIL




## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
