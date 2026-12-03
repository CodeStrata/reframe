# Transaction Inquiry Reporting and Consolidation — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Combined Transaction Master File Loading
As a batch operations team, I want the existing transaction backup and the system-generated transactions combined into one transaction-ID-ordered file and loaded into the transaction master, so that the transaction master holds both existing and system-generated transactions in transaction-ID order.

**Category:** migrate

**Restart/Recovery:** If the combine phase fails, no new combined transactions file is kept. No rule describes how a failed load into the transaction master is handled.

### Requirements

REQ-F-001: [Event-driven] When the combined transaction master reload job executes, the system shall read the current version of the transaction backup file (AWS.M2.CARDDEMO.TRANSACT.BKUP) and the current version of the system transaction file (AWS.M2.CARDDEMO.SYSTRAN) and write them together as a new version of the combined transactions file (AWS.M2.CARDDEMO.TRANSACT.COMBINED).

REQ-F-002: [Ubiquitous] The system shall order the combined transactions file ascending by the transaction ID, which is the first 16 bytes of each record compared as characters.

REQ-F-003: [Ubiquitous] The system shall write records to the combined transactions file with the same record layout as the transaction backup file.

REQ-F-004: [Event-driven] When the new version of the combined transactions file has been produced, the system shall copy all records of the combined transactions file into the transaction master data store (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS). As a result, the transaction master data store reflects the combined existing and system-generated transactions in transaction-ID order.


### Non-Functional Requirements

REQ-N-001: [Unwanted] If production of the combined transactions file fails, then the system shall discard the new version, so that no partial combined transactions file survives a failed run.

REQ-N-002: [Event-driven] When the system produces the new version of the combined transactions file successfully, the system shall retain it as the current version of the combined transactions file.

REQ-N-003: [Ubiquitous] The system shall access the transaction backup file, the system transaction file, the combined transactions file and the transaction master data store in shared mode during this processing.


### Open Questions

OQ-001: No rule states whether loading the combined transactions file replaces the existing contents of the transaction master data store or adds to them. — Owner: transaction data owner

OQ-002: No rule states how the system handles records with the same transaction ID, either between the transaction backup file and the system transaction file or against records already in the transaction master data store. — Owner: transaction data owner

OQ-003: No rule describes what happens if copying the combined transactions file into the transaction master data store fails partway, such as rollback or restart behavior. — Owner: batch operations team


---


## 2. Date Validation with Diagnostic Message
As a calling function, I want a supplied date checked against a supplied format mask and a diagnostic message returned so that I can accept or reject the date and report why it failed.

### Requirements

REQ-F-005: [Event-driven] When a caller requests a date check and supplies a date value, a format mask and a result area, the system shall clear the validation message, blank its tested-date part, perform the date validation, and return the completed validation message to the caller's result area. The message holds the severity, the message number, the verdict text, the tested date and the mask used.

REQ-F-006: [Ubiquitous] The system shall perform the date validation by packaging the caller's date and format mask as length-prefixed strings, each with its length set to the full 10-character field size. It shall then submit them to the date conversion service together with an output day number reset to 0 and a feedback area.

REQ-F-007: [Event-driven] When the date conversion service responds, the system shall record the mask used, the feedback severity and the message number in the validation message. It shall also overwrite the tested date in the message with the whole length-prefixed date string.

REQ-F-008: [Event-driven] When the date conversion feedback token is all zeros (X'0000000000000000'), the system shall set the verdict text, which is limited to 15 characters, to 'Date is valid'.

REQ-F-009: [Unwanted] If the date conversion feedback reports insufficient data (X'000309CB59C3C5C5'), then the system shall set the verdict text to 'Insufficient' and return it to the caller in the result message.

REQ-F-010: [Unwanted] If the date conversion feedback reports a bad date value (X'000309CC59C3C5C5'), then the system shall set the verdict text to 'Datevalue error' and return it to the caller in the result message.

REQ-F-011: [Unwanted] If the date conversion feedback reports an invalid era (X'000309CD59C3C5C5'), then the system shall set the verdict text to 'Invalid Era    ' and return it to the caller in the result message.

REQ-F-012: [Unwanted] If the date conversion feedback reports that the date is outside the supported range (X'000309D159C3C5C5'), then the system shall set the verdict text to 'Unsupp. Range  ' and return it to the caller in the result message.

REQ-F-013: [Unwanted] If the date conversion feedback reports an invalid month (X'000309D559C3C5C5'), then the system shall set the verdict text to 'Invalid month  ' and return it to the caller in the result message.

REQ-F-014: [Unwanted] If the date conversion feedback reports that the caller's format mask is an invalid picture string (X'000309D659C3C5C5'), then the system shall set the verdict text to 'Bad Pic String ' and return it to the caller in the result message.

REQ-F-015: [Unwanted] If the date conversion feedback reports that the date contains non-numeric data (X'000309D859C3C5C5'), then the system shall set the verdict text to 'Nonnumeric data' and return it to the caller in the result message.

REQ-F-016: [Unwanted] If the date conversion feedback reports that the year within the era is zero (X'000309D959C3C5C5'), then the system shall set the verdict text to 'YearInEra is 0 ' and return it to the caller in the result message.

REQ-F-017: [Unwanted] If the date conversion feedback matches neither the all-zero valid token nor any of the eight recognized error conditions, then the system shall treat the date as invalid and set the verdict text to 'Date is invalid'.


### Open Questions

OQ-004: The feedback conditions are identified by platform-specific condition token values (for example X'000309CB59C3C5C5'). What equivalent outcome codes should the modernized date validation return while preserving the same verdict texts? — Owner: architecture team

OQ-005: The legacy condition that represents the all-zero "valid" token is named as an invalid-date condition, although it results in 'Date is valid'. Confirm that an all-zero feedback token must always be treated as a valid date. — Owner: business analyst


---


## 3. Transaction Report Request Submission
As a user, I want to request a monthly, yearly or custom date-range transaction report and confirm its submission so that the report job is submitted for printing with the correct reporting period.

### Requirements

REQ-F-018: [Event-driven] When the user submits a report request with the monthly option filled, the system shall set the report name to 'Monthly' and set the start date to the current year and month with day '01'. It shall then place the start and end dates in YYYY-MM-DD form into the job's start and end date parameters and request job submission.

REQ-F-019: [Event-driven] When the monthly report period is computed, the system shall derive the end date as the first day of the following month minus one day. To find the following month, the system shall increase the month by 1, and if the month goes past 12 it shall increase the year by 1 and set the month to 1.

REQ-F-020: [Event-driven] When the user submits a report request with the monthly option empty and the yearly option filled, the system shall set the report name to 'Yearly', set the start date to January 1 ('01'/'01') of the current year and the end date to December 31 ('12'/'31') of the current year. It shall then place both dates into the job's start and end date parameters and request job submission.

REQ-F-021: [Unwanted] If the monthly, yearly and custom options are all empty, then the system shall process no report and redisplay the screen with 'Select a report type to print report...'.

REQ-F-022: [Complex] While the custom option is filled and the monthly and yearly options are empty, when any custom date part is blank, the system shall check the parts in order and redisplay the screen with the message for the first missing part. The messages are: start month 'Start Date - Month can NOT be empty...'; start day 'Start Date - Day can NOT be empty...'; start year 'Start Date - Year can NOT be empty...'; end month 'End Date - Month can NOT be empty...'; end day 'End Date - Day can NOT be empty...'; end year 'End Date - Year can NOT be empty...'.

REQ-F-023: [Event-driven] When all custom date parts are present, the system shall convert each entered start and end month, day and year to its numeric value and store it back, with months and days as zero-padded two-digit values and years as four-digit values.

REQ-F-024: [Unwanted] If a custom month is non-numeric or greater than '12', a custom day is non-numeric or greater than '31', or a custom year is non-numeric, then the system shall check the parts in order and redisplay the screen with the message for the first failure. The messages are: 'Start Date - Not a valid Month...'; 'Start Date - Not a valid Day...'; 'Start Date - Not a valid Year...'; 'End Date - Not a valid Month...'; 'End Date - Not a valid Day...'; 'End Date - Not a valid Year...'.

REQ-F-025: [Event-driven] When the custom date parts pass the range checks, the system shall assemble the start date and end date in YYYY-MM-DD form and validate the start date using the date validation with format 'YYYY-MM-DD'. It shall accept the start date when the result severity is '0000' or the result message number is '2513'.

REQ-F-026: [Unwanted] If the custom start date is not accepted by the date validation, then the system shall redisplay the screen with 'Start Date - Not a valid date...' and stop processing the request.

REQ-F-027: [Event-driven] When the custom start date is accepted, the system shall validate the end date using the date validation with format 'YYYY-MM-DD' and accept it when the result severity is '0000' or the result message number is '2513'.

REQ-F-028: [Unwanted] If the custom end date is not accepted by the date validation, then the system shall redisplay the screen with 'End Date - Not a valid date...' and stop processing the request.

REQ-F-029: [Complex] While no error is flagged, when both custom dates are accepted, the system shall place the custom start and end dates into the job's start and end date parameters, set the report name to 'Custom', and request job submission.

REQ-F-030: [Unwanted] If a report job is ready to submit but the confirmation field is blank or empty, then the system shall redisplay the screen with 'Please confirm to print the <report name> report...' using the report name, and shall not submit the job.

REQ-F-031: [Complex] While no error is flagged, when the confirmation is 'Y' or 'y', the system shall accept the submission and proceed to write the report job.

REQ-F-032: [Event-driven] When the confirmation is 'N' or 'n', the system shall reset all screen inputs, redisplay the screen, and stop without writing the report job.

REQ-F-033: [Unwanted] If the confirmation is any value other than 'Y', 'y', 'N' or 'n', then the system shall redisplay the screen with '"<value>" is not a valid value to confirm...' and shall not submit the job.

REQ-F-034: [State-driven] While prepared report job lines remain, fewer than 1000 lines have been processed, and no error is flagged, the system shall write each prepared report job line, including the job card, the procedure step and the start and end date parameters, to the job submission queue. Writing shall stop after 1000 lines, when an error is flagged, or after the line equal to '/*EOF' or a blank line has been written.

REQ-F-035: [Event-driven] When report processing finishes with no error flagged, the system shall reset all screen inputs and redisplay the screen with the message '<report name> report submitted for printing ...' shown in green.


### Open Questions

OQ-006: Start and end dates are accepted when the date validation returns message number '2513', even if the severity is not '0000'. What business condition does '2513' represent, and should the modernized system keep accepting it? — Owner: business analyst

OQ-007: No rule states a check that the custom start date is on or before the custom end date. Is this check required in the modernized system? — Owner: business analyst

OQ-008: Job submission stops at 1000 lines. Is this limit a business constraint, or a legacy buffer size that does not need to be kept? — Owner: architecture team


---


## 4. Transaction List Browse and Selection
As an operator, I want to browse transactions ten at a time, page forward and backward, start the list from a chosen transaction ID, and select a transaction to view its details, so that I can locate and inspect individual transactions.

### Requirements

REQ-F-036: [Event-driven] When the transaction list is invoked with caller data while the session is not in re-entry mode, the system shall reset the error state, the end-of-list indicator and the message text, mark the session as re-entered, build the first page of transactions using the Enter-key processing, and display the transaction list screen.

REQ-F-037: [Unwanted] If the operator presses a key other than Enter, PF3, PF7 or PF8, then the system shall redisplay the transaction list with the message 'Invalid key pressed. Please see below...'.

REQ-F-038: [Event-driven] When the operator submits the list with Enter and no transaction ID is entered, the system shall set the browse starting key to the lowest possible value so that the list starts at the beginning.

REQ-F-039: [Event-driven] When the operator submits the list with Enter and the entered transaction ID is numeric, the system shall use the entered transaction ID as the browse starting key.

REQ-F-040: [Unwanted] If the entered transaction ID is non-blank and not numeric, then the system shall flag an error and display the transaction list screen with the message 'Tran ID must be Numeric ...'.

REQ-F-041: [Event-driven] When Enter processing has determined the list starting key, the system shall reset the page number to 0 and page forward from the starting key to build and display the page.

REQ-F-042: [Event-driven] When Enter processing has paged forward and no error was recorded, the system shall clear the transaction ID entry.

REQ-F-043: [Event-driven] When the operator presses PF7 while the page number is greater than 1, the system shall set the browse key to the first transaction ID of the current page (or to the lowest possible value if that ID is blank), mark that a next page is available, and page backward.

REQ-F-044: [Unwanted] If the operator presses PF7 while the page number is 1 or less, then the system shall perform no paging and redisplay the screen without clearing its current content, showing the message 'You are already at the top of the page...'.

REQ-F-045: [Event-driven] When the operator presses PF8 while a next page is available ('Y'), the system shall set the browse key to the last transaction ID of the current page (or to the highest possible value if that ID is blank) and page forward.

REQ-F-046: [Unwanted] If the operator presses PF8 while no next page is available (next-page indicator not 'Y'), then the system shall perform no paging and redisplay the screen without clearing its current content, showing the message 'You are already at the bottom of the page...'.

REQ-F-047: [Event-driven] When forward paging starts, the system shall position the browse at the browse key in the transaction store and, if positioning succeeds without error and the key pressed is not Enter, PF7 or PF3, read and skip one record as the already-shown boundary record.

REQ-F-048: [State-driven] While fewer than 10 rows are filled, the list has not ended and no error has occurred during forward paging, the system shall read the next transaction and place it in the next row, starting at row 1 after clearing all ten rows, and stop after 10 rows, at the end of the list, or on error.

REQ-F-049: [Event-driven] When a forward page has been assembled and the list has not ended and no error occurred, the system shall increase the page number by 1 and read ahead one more record.

REQ-F-050: [Event-driven] When a forward page has been assembled and the list has ended or an error occurred, the system shall increase the page number by 1 only if at least one row was filled.

REQ-F-051: [Event-driven] When a forward page has been assembled, the system shall show the page number on the screen, clear the transaction ID entry, and display the transaction list screen.

REQ-F-052: [Event-driven] When backward paging starts, the system shall position the browse at the browse key in the transaction store and, if positioning succeeds and the key pressed is not Enter or PF8, read and skip one previous record as the boundary record.

REQ-F-053: [State-driven] While unfilled rows remain, the start of the list is not reached and no error has occurred during backward paging, the system shall read the previous transaction and place it in the next row up, starting at row 10 after clearing all ten rows, and stop when row 1 is filled, at the start of the list, or on error.

REQ-F-054: [Event-driven] When a backward page has been assembled and the list has not ended and no error occurred, the system shall read one more previous record.

REQ-F-055: [Event-driven] When a backward page has been assembled, the system shall reduce the page number by 1 if the additional previous-record read did not end the list, no error occurred and the page number is greater than 1, otherwise set the page number to 1, and then show the page number and display the list.

REQ-F-056: [Event-driven] When a transaction is retrieved for display, the system shall format the transaction amount as a signed currency value and build the display date in MM/DD/YY form from the origination timestamp using its month, day and the last two digits of its year.

REQ-F-057: [Complex] While a page of the transaction list is being filled with transactions read from the transaction store, when the transaction's row position is 1, the system shall show the transaction ID, formatted date, description and formatted amount in the first row and record that transaction ID as the page's first transaction ID for use as the start point of a later page-backward request.

REQ-F-058: [Complex] While a page of the transaction list is being filled with transactions read from the transaction store, when the transaction's row position is 10, the system shall show the transaction ID, formatted date, description and formatted amount in the tenth row and record that transaction ID as the page's last transaction ID for use as the start point of a later page-forward request.

REQ-F-059: [Unwanted] If no transaction exists at or after the browse key, then the system shall mark the end of the list and display the screen with the message 'You are at the top of the page...'.

REQ-F-060: [Unwanted] If forward reading reaches the end of the transaction store, then the system shall mark the end of the list and display the screen with the message 'You have reached the bottom of the page...'.

REQ-F-061: [Unwanted] If backward reading reaches the beginning of the transaction store, then the system shall mark the end of the list and display the screen with the message 'You have reached the top of the page...'.

REQ-F-062: [Event-driven] When the transaction list is submitted with Enter or entered for the first time, the system shall check the ten rows' selection codes from row 1 to row 10 and, for the first row whose selection code is not blank (neither spaces nor empty), record that row's selection code as the chosen action and that row's transaction ID as the selected transaction, without considering the rows below it.

REQ-F-063: [Event-driven] When the transaction list is submitted and all ten rows' selection codes are blank (spaces or empty), the system shall clear the chosen action and the selected transaction to blanks so that no transaction is treated as selected.

REQ-F-064: [Event-driven] When both a chosen action and a selected transaction are present and the chosen action is 'S' or 's', the system shall transfer to the transaction detail view with the navigation context so that the selected transaction's details can be viewed, and end processing of the list.

REQ-F-065: [Unwanted] If both a chosen action and a selected transaction are present and the chosen action is anything other than 'S' or 's', then the system shall set the message 'Invalid selection. Valid value is S' and continue Enter processing to rebuild the page.


### Open Questions

OQ-009: The behavior when the transaction list is started with no caller data is not described; the required handling for this entry case must be defined. — Owner: business analyst

OQ-010: The backward-page completion rule states both that the page number is reduced when a next page is marked and that it is reduced by 1 only when the additional read did not end the list, no error occurred and the page number is greater than 1 (otherwise set to 1); confirm whether the next-page indicator is a further precondition for the reduction. — Owner: business analyst

OQ-011: Only rows 1 and 10 have stated display content (transaction ID, formatted date, description, formatted amount); confirm that rows 2 through 9 display the same four values. — Owner: business analyst

OQ-012: The rules refer to the browsed data only as the "transaction store"; confirm which canonical transaction data store this list reads. — Owner: data architect


---


## 5. Credit Card Transaction Detail View
As a card operations user, I want to view the full details of a single card transaction by its transaction ID, either typed in or pre-selected from a calling screen, so that I can inspect a transaction's card, type, category, source, amount, description, timestamps and merchant data.

### Requirements

REQ-F-066: [Ubiquitous] On every invocation of the transaction view, the system shall set the error indicator to no error ('N') and blank the screen message.

REQ-F-067: [Event-driven] When caller data is passed to the transaction view, the system shall load that data into the session context.

REQ-F-068: [Complex] While the transaction view is entered for the first time in the conversation (not a re-entry) with caller data present, when the transaction view is opened, the system shall reset the screen and place input focus on the transaction ID input.

REQ-F-069: [Complex] While the transaction view is entered for the first time in the conversation with caller data present, when the calling screen has pre-selected a transaction ID that is neither blank nor empty, the system shall copy that ID into the transaction ID input and look it up immediately, as if the user had pressed Enter.

REQ-F-070: [Complex] While the transaction view is entered for the first time in the conversation with caller data present, when first-entry processing completes, the system shall display the transaction view screen.

REQ-F-071: [Complex] While the transaction view is being re-entered after a previous display, when the user presses Enter, the system shall look up and display the requested transaction.

REQ-F-072: [Complex] While the transaction view is being re-entered after a previous display, when the user presses PF4, the system shall clear the current screen.

REQ-F-073: [Complex] While the transaction view is being re-entered after a previous display, when the user presses PF3 or PF5, the system shall recognise the key and route it to its separate handling outside the transaction detail inquiry.

REQ-F-074: [Unwanted] If the user presses a key other than Enter, PF3, PF4 or PF5, then the system shall redisplay the transaction view screen with the message 'Invalid key pressed. Please see below...'.

REQ-F-075: [Unwanted] If the entered transaction ID is blank or empty, then the system shall set the error indicator to 'Y', place input focus on the transaction ID input, and redisplay the screen with the message 'Tran ID can NOT be empty...'.

REQ-F-076: [Event-driven] When the entered transaction ID is not blank or empty, the system shall place input focus on the transaction ID input and continue processing the lookup.

REQ-F-077: [Event-driven] When a non-empty transaction ID has passed validation with no error detected, the system shall blank the transaction detail fields on the screen and retrieve the transaction record keyed by the entered transaction ID from the transaction master data store (TRANSACT).

REQ-F-078: [Unwanted] If no transaction exists in the transaction master data store for the entered transaction ID, then the system shall set the error indicator to 'Y', place input focus on the transaction ID input, and redisplay the screen with the message 'Transaction ID NOT found...'.

REQ-F-079: [Event-driven] When the requested transaction is retrieved without error, the system shall display the transaction's transaction ID; card number; type code; category code; source; description; origination timestamp; processing timestamp; merchant ID; merchant name; merchant city; merchant ZIP; and amount, and then display the screen.

REQ-F-080: [Event-driven] When the retrieved transaction's amount is displayed, the system shall format it as a signed currency value using the pattern +99999999.99.


### Non-Functional Requirements

REQ-N-004: [Ubiquitous] The system shall perform the read of the transaction record, keyed by the transaction ID, from the transaction store (TRANSACT) using the update option, so that when the read succeeds the record is available for display.


### Open Questions

OQ-013: The legacy retrieval of the transaction record uses the update option even though the flow only displays the record; should the modernized inquiry acquire an update lock on the transaction record, or is a read-only retrieval sufficient? — Owner: transaction inquiry product owner

OQ-014: The behaviour of the transaction view when it is invoked with no caller data is not described; what should the modernized system do in that case? — Owner: transaction inquiry product owner

OQ-015: Lookup failures other than "transaction not found" are mentioned in the function description but no rule defines their handling or message; what outcome is required for other retrieval failures? — Owner: transaction inquiry product owner

OQ-016: The legacy transaction file referenced by the lookup is identified only as TRANSACT; confirm that it corresponds to the transaction master data store. — Owner: data migration team


---


## 6. Transaction Entry Session Start and Operator Actions
As a card operations operator, I want the add-transaction screen to start cleanly, optionally pre-filled from a prior selection, and to respond to my process, clear and copy actions so that I can enter new card transactions efficiently.

### Requirements

REQ-F-081: [Event-driven] When the add-transaction function starts, the system shall reset the error indicator to no error ('N') and clear both the working message and the on-screen error message.

REQ-F-082: [Event-driven] When the add-transaction function is started from another screen with caller data supplied and it is not a re-entry, the system shall clear the add-transaction screen and present the account ID field as the starting entry point.

REQ-F-083: [Event-driven] When the add-transaction function is started from another screen and a non-blank selected transaction value is passed in from the prior screen, the system shall place that value into the card number field and process the entry immediately as if Enter had been pressed.

REQ-F-084: [Event-driven] When the add-transaction function is started from another screen and no non-blank selected transaction value is passed in, the system shall display an empty add-transaction screen.

REQ-F-085: [Event-driven] When the operator submits the add-transaction screen with Enter, the system shall capture the operator's entries and validate and process the transaction entry.

REQ-F-086: [Event-driven] When the operator submits the add-transaction screen with the clear action (PF4), the system shall capture the operator's entries and clear the current screen.

REQ-F-087: [Event-driven] When the operator submits the add-transaction screen with the copy action (PF5), the system shall capture the operator's entries and copy the last recorded transaction's data onto the screen.

REQ-F-088: [Event-driven] When the operator requests a copy of the last transaction, the system shall first validate the account or card key fields and then read the most recent transaction from the transaction master data store (TRANSACT).

REQ-F-089: [Complex] While the error indicator is not on, when the most recent transaction has been read for a copy request, the system shall place onto the screen its type, category, source, amount in signed edited form, description, origination and processing timestamps, merchant ID, merchant name, merchant city and merchant ZIP, and then process the entry as if Enter had been pressed.


### Open Questions

OQ-017: The exit action (PF3) is recognized on the add-transaction screen, but its handling is not described; what should the exit action do? — Owner: business analyst

OQ-018: The behaviour when the add-transaction function starts with no caller data supplied is not described; what should the system do in that case? — Owner: business analyst


---


## 7. Account and Card Key Resolution
As a card operations operator, I want to identify a transaction by either account ID or card number and have the other filled in automatically so that every transaction is linked to a valid account and card.

### Requirements

REQ-F-090: [Ubiquitous] The system shall validate the account ID before the card number during key validation.

REQ-F-091: [Unwanted] If an account ID is entered but is not numeric, then the system shall reject the entry with 'Account ID must be Numeric...'.

REQ-F-092: [Event-driven] When a numeric account ID is entered, the system shall convert it to a number, redisplay it in normalized form, look up the card cross-reference by account through the account xref index file (CXACAIX), and place the linked card number into the card number field.

REQ-F-093: [Unwanted] If the account-based card cross-reference lookup finds no entry, then the system shall reject the entry with 'Account ID NOT found...'.

REQ-F-094: [Unwanted] If the account-based card cross-reference lookup fails for any reason other than no entry found, then the system shall reject the entry with 'Unable to lookup Acct in XREF AIX file...'.

REQ-F-095: [Unwanted] If no account ID is entered and the entered card number is not numeric, then the system shall reject the entry with 'Card Number must be Numeric...'.

REQ-F-096: [Event-driven] When no account ID is entered and a numeric card number is entered, the system shall normalize the card number, look up the card cross-reference file (CCXREF) by card number, and place the linked account ID into the account ID field.

REQ-F-097: [Unwanted] If the card-based cross-reference lookup finds no entry, then the system shall reject the entry with 'Card Number NOT found...'.

REQ-F-098: [Unwanted] If the card-based cross-reference lookup fails for any reason other than no entry found, then the system shall reject the entry with 'Unable to lookup Card # in XREF file...'.

REQ-F-099: [Unwanted] If both the account ID and the card number are blank, then the system shall reject the entry with 'Account or Card Number must be entered...'.


---


## 8. Mandatory Transaction Field Presence
As a card operations operator, I want every mandatory transaction field checked for presence in a fixed order so that incomplete transactions are never recorded and I am told exactly which field is missing.

### Requirements

REQ-F-100: [Unwanted] If, after the account or card key fields have been checked, the transaction type code is blank or low-values, then the system shall set the message 'Type CD can NOT be empty...', redisplay the add-transaction screen and end processing without running any later field check or adding a transaction.

REQ-F-101: [Complex] While the transaction type code has been entered, when the transaction category code is blank or low-values, the system shall set the message 'Category CD can NOT be empty...', redisplay the screen and end processing without adding the transaction.

REQ-F-102: [Complex] While the type and category codes have been entered, when the transaction source is blank or low-values, the system shall set the message 'Source can NOT be empty...', redisplay the screen and end processing.

REQ-F-103: [Complex] While the type code, category code and source have been entered, when the transaction description is blank or low-values, the system shall set the message 'Description can NOT be empty...', redisplay the screen and end processing.

REQ-F-104: [Complex] While the type code, category code, source and description have been entered, when the transaction amount is blank or low-values, the system shall set the message 'Amount can NOT be empty...', redisplay the screen and end processing.

REQ-F-105: [Complex] While all fields from type code through amount have been entered, when the origination date is blank or low-values, the system shall set the message 'Orig Date can NOT be empty...', redisplay the screen and end processing.

REQ-F-106: [Complex] While all fields from type code through origination date have been entered, when the processing date is blank or low-values, the system shall set the message 'Proc Date can NOT be empty...', redisplay the screen and end processing.

REQ-F-107: [Complex] While all fields from type code through processing date have been entered, when the merchant ID is blank or low-values, the system shall set the message 'Merchant ID can NOT be empty...', redisplay the screen and end processing.

REQ-F-108: [Complex] While all fields from type code through merchant ID have been entered, when the merchant name is blank or low-values, the system shall set the message 'Merchant Name can NOT be empty...', redisplay the screen and end processing.

REQ-F-109: [Complex] While all fields from type code through merchant name have been entered, when the merchant city is blank or low-values, the system shall set the message 'Merchant City can NOT be empty...', redisplay the screen and end processing.

REQ-F-110: [Complex] While all fields from type code through merchant city have been entered, when the merchant ZIP code is blank or low-values, the system shall set the message 'Merchant Zip can NOT be empty...', redisplay the screen and end processing.

REQ-F-111: [Event-driven] When all eleven mandatory fields (type code; category code; source; description; amount; origination date; processing date; merchant ID; merchant name; merchant city; merchant ZIP code) are non-blank and not low-values, the system shall pass the presence check without setting a message and continue to the numeric and format checks.


---


## 9. Transaction Data Numeric, Format and Date Validation
As a card operations operator, I want codes, amounts, dates and merchant IDs checked for correct format and calendar validity so that only well-formed transactions are recorded.

### Requirements

REQ-F-112: [Unwanted] If the transaction type code is not numeric, then the system shall reject the entry with 'Type CD must be Numeric...'.

REQ-F-113: [Unwanted] If the transaction type code is numeric and the transaction category code is not numeric, then the system shall reject the entry with 'Category CD must be Numeric...'.

REQ-F-114: [Unwanted] If the amount's first character is not '-' or '+', positions 2-9 are not numeric, position 10 is not '.', or positions 11-12 are not numeric, then the system shall reject the entry with 'Amount should be in format -99999999.99'.

REQ-F-115: [Event-driven] When the amount format is accepted, the system shall convert the entered amount to a signed numeric value with two decimals and redisplay it in the amount field in the signed edited form +99999999.99.

REQ-F-116: [Unwanted] If the origination date does not have numeric positions 1-4, '-' at position 5, numeric positions 6-7, '-' at position 8 and numeric positions 9-10, then the system shall reject the entry with 'Orig Date should be in format YYYY-MM-DD'.

REQ-F-117: [Unwanted] If the processing date does not have numeric positions 1-4, '-' at position 5, numeric positions 6-7, '-' at position 8 and numeric positions 9-10, then the system shall reject the entry with 'Proc Date should be in format YYYY-MM-DD'.

REQ-F-118: [Event-driven] When the origination date is checked for calendar validity, the system shall submit it to the date validation service with the format 'YYYY-MM-DD' and treat a result severity of '0000' as valid.

REQ-F-119: [Unwanted] If the date validation service returns a severity other than '0000' for the origination date and a message number other than '2513', then the system shall reject the entry with 'Orig Date - Not a valid date...'; a message number of '2513' shall be tolerated and validation shall continue.

REQ-F-120: [Event-driven] When the processing date is checked for calendar validity, the system shall submit it to the date validation service with the format 'YYYY-MM-DD' and treat a result severity of '0000' as valid.

REQ-F-121: [Unwanted] If the date validation service returns a severity other than '0000' for the processing date and a message number other than '2513', then the system shall reject the entry with 'Proc Date - Not a valid date...'; a message number of '2513' shall be tolerated.

REQ-F-122: [Unwanted] If the merchant ID is not numeric, then the system shall reject the entry with 'Merchant ID must be Numeric...'.


### Open Questions

OQ-019: Dates whose validation returns a non-'0000' severity with message number '2513' are accepted; the business meaning of this tolerated condition is not stated. Should the modernized system continue to accept such dates? — Owner: business analyst


---


## 10. Transaction Confirmation and Recording
As a card operations operator, I want to confirm a validated transaction before it is recorded under the next sequential transaction ID so that only intended transactions are added and I receive the new ID.

### Requirements

REQ-F-123: [Event-driven] When the entry passes key and data validation and the confirmation indicator is 'Y' or 'y', the system shall add the transaction to the transaction master data store.

REQ-F-124: [Event-driven] When a validated entry has a confirmation indicator of 'N', 'n', blank or empty, the system shall not add the transaction and shall redisplay the screen with 'Confirm to add this transaction...' directing the operator to the confirmation field.

REQ-F-125: [Unwanted] If the confirmation indicator is not 'Y', 'y', 'N', 'n', blank or empty, then the system shall not add the transaction and shall reject the entry with 'Invalid value. Valid values are (Y/N)...' directing the operator to the confirmation field.

REQ-F-126: [Event-driven] When the operator confirms adding a validated transaction, the system shall read the most recently stored transaction (the one with the highest key) from the transaction master data store and assign the new transaction ID as that transaction's ID plus 1.

REQ-F-127: [Unwanted] If the transaction master data store holds no transactions, then the system shall treat the last transaction ID as zeros without reporting an error, so that the first new transaction ID is 1.

REQ-F-128: [Event-driven] When the new transaction ID has been assigned, the system shall build a new transaction record from the entered data containing the type code, category code, source, description, amount converted from the entered text, card number, merchant ID, merchant name, merchant city, merchant ZIP, and the origination and processing dates as timestamps.

REQ-F-129: [Event-driven] When the new transaction record is written successfully to the transaction master data store keyed by its transaction ID, the system shall clear all entry fields and display 'Transaction added successfully.  Your Tran ID is <ID>.' with the new transaction ID inserted.

REQ-F-130: [Unwanted] If writing the new transaction fails because the transaction ID already exists, then the system shall display 'Tran ID already exist...'.

REQ-F-131: [Unwanted] If writing the new transaction fails for any reason other than a duplicate transaction ID, then the system shall display 'Unable to Add Transaction...'.


### Non-Functional Requirements

REQ-N-005: [Unwanted] If recording the new transaction fails because the transaction ID already exists in the transaction store, the system shall show the message 'Tran ID already exist...' on the add-transaction screen.


### Open Questions

OQ-020: The data type and length of the transaction ID are not stated in the provided rules; the format constraints for the generated ID must be confirmed from the transaction master data store schema. — Owner: data architect

OQ-021: The next transaction ID is derived by reading the last stored ID and then writing; the rules do not state how concurrent adds by multiple operators are serialized beyond duplicate-ID rejection. Should the modernized system guarantee unique ID assignment under concurrency? — Owner: solution architect


---


## 11. Date Validity Check with Diagnostic Message
As a calling function, I want a supplied date checked against a supplied format mask and a diagnostic message returned so that I can decide whether to accept the date.

### Requirements

REQ-F-132: [Ubiquitous] The date validation service shall accept a date value, a format mask and a result area from the caller, clear the result message and blank its tested-date part, run the date validation, and return the completed message containing the severity, the message number, the verdict text, the tested date and the mask used in the caller's result area.

REQ-F-133: [Ubiquitous] The date validation service shall submit the caller's date (as a 10-character date string) and format mask to the date conversion service with a day-number output reset to 0 and a feedback area, record the tested date and the mask used in the message, and copy the returned feedback severity and message number into the message.

REQ-F-134: [Ubiquitous] The date validation service shall limit the verdict text to 15 characters.

REQ-F-135: [Event-driven] When the date conversion feedback token is all zeros (X'0000000000000000'), the date validation service shall set the verdict text to 'Date is valid'.

REQ-F-136: [Unwanted] If the date conversion feedback reports insufficient data (X'000309CB59C3C5C5'), then the date validation service shall set the verdict text to 'Insufficient'.

REQ-F-137: [Unwanted] If the date conversion feedback reports a bad date value (X'000309CC59C3C5C5'), then the date validation service shall set the verdict text to 'Datevalue error'.

REQ-F-138: [Unwanted] If the date conversion feedback reports an invalid era (X'000309CD59C3C5C5'), then the date validation service shall set the verdict text to 'Invalid Era'.

REQ-F-139: [Unwanted] If the date conversion feedback reports an unsupported range (X'000309D159C3C5C5'), then the date validation service shall set the verdict text to 'Unsupp. Range'.

REQ-F-140: [Unwanted] If the date conversion feedback reports an invalid month (X'000309D559C3C5C5'), then the date validation service shall set the verdict text to 'Invalid month'.

REQ-F-141: [Unwanted] If the date conversion feedback reports that the caller's format mask is a bad picture string (X'000309D659C3C5C5'), then the date validation service shall set the verdict text to 'Bad Pic String'.

REQ-F-142: [Unwanted] If the date conversion feedback reports non-numeric data (X'000309D859C3C5C5'), then the date validation service shall set the verdict text to 'Nonnumeric data'.

REQ-F-143: [Unwanted] If the date conversion feedback reports that the year within the era is zero (X'000309D959C3C5C5'), then the date validation service shall set the verdict text to 'YearInEra is 0'.

REQ-F-144: [Unwanted] If the date conversion feedback matches neither the all-zero valid token nor any of the eight recognized error conditions, then the date validation service shall set the verdict text to 'Date is invalid'.


---


## 12. Transaction Category Balance Backup and Report
As a batch operations team, I want each new category balance backup turned into an ordered, readable balance report so that transaction category balances can be reviewed by account, transaction type and category.

**Category:** migrate
**Restart/Recovery:** The report is kept only when report production completes. If report production fails, the report is deleted, so a rerun starts from the backup again.

### Requirements

REQ-F-145: [Event-driven] When a new version of the category balance backup file (AWS.M2.CARDDEMO.TCATBALF.BKUP) has been produced, the system shall read the backup records and order them ascending by account id, then transaction type code, then transaction category code.

REQ-F-146: [Event-driven] When the ordered backup records are available, the system shall write one line per record to the category balance report file (AWS.M2.CARDDEMO.TCATBALF.REPT), in the same ascending order of account id, transaction type code and transaction category code.

REQ-F-147: [Ubiquitous] The system shall lay out each category balance report line in this order: the account id; a single space; the transaction type code; a single space; the transaction category code; a single space; the category balance; nine trailing spaces.

REQ-F-148: [Ubiquitous] The system shall edit the category balance on each report line into a printable decimal amount using the mask TTTTTTTTT.TT, which is nine integer digits, a decimal point and two decimal digits.

REQ-F-149: [Event-driven] When report production completes, the system shall retain the category balance report file for review.

REQ-F-150: [Unwanted] If report production fails, then the system shall delete the category balance report file.


### Non-Functional Requirements

REQ-N-006: [Unwanted] If report production fails before completion, then the system shall not leave a partial category balance report file available for review, so that the report is produced completely or not at all.


### Open Questions

OQ-022: The legacy report step is described as filtering by a parameter date and sorting by card number. However, it applies no filter and sorts by account id, transaction type code and transaction category code. Should the modernized report filter by a parameter date or sort by card number, or should it keep the implemented behavior? — Owner: business reporting owner

OQ-023: The edit mask TTTTTTTTT.TT does not state how a negative category balance is shown, or whether leading zeros are suppressed. What display rule should apply to negative and small balances? — Owner: business reporting owner


---


## 13. Transaction History Backup
As a batch operations team, I want every transaction record copied into a new backup version each time the backup runs, so that a point-in-time copy of the transaction history is available and a failed run never leaves a partial backup.

**Restart/Recovery:** The job has a single copy operation. It produces either a complete new backup version or none, so it can be rerun after a failure.

### Requirements

REQ-F-151: [Event-driven] When the transaction history backup executes, the system shall copy every record of the transaction master data store (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) into a new version of the transaction backup file (AWS.M2.CARDDEMO.TRANSACT.BKUP).

REQ-F-152: [Ubiquitous] The system shall perform the transaction history copy according to the copy instructions held in the repro control file (AWS.M2.CARDDEMO.CNTL(REPROCT)).

REQ-F-153: [Event-driven] When the transaction history copy ends normally, the system shall retain and register the new transaction backup file version so that it holds a point-in-time copy of the transaction master data store.

REQ-F-154: [Unwanted] If the transaction history copy fails, the system shall delete the new transaction backup file version so that no partial backup survives.


### Non-Functional Requirements

REQ-N-007: [Ubiquitous] The system shall read the transaction master data store in shared mode during the backup, so that other readers are not locked out while the copy runs.

REQ-N-008: [Ubiquitous] The system shall treat creation of each transaction backup file version as all-or-nothing, so that a backup version is available only when every record of the transaction master data store has been copied.


### Open Questions

OQ-024: The legacy transaction backup file is written as fixed-length 350-byte records. Must the modernized backup keep this record layout, for example for downstream restore processes, or may it use a platform-native format? — Owner: data architecture team

OQ-025: No rule states how many transaction backup file versions are retained or when older versions are removed. What retention policy should the modernized backup apply? — Owner: batch operations team

OQ-026: If the target platform provides managed backups of the transaction master data store, should this job be replaced by that capability rather than migrated? — Owner: platform engineering team


---


## 14. Daily Transaction Extraction
As a batch operations team, I want one day's transactions extracted from the transaction backup and ordered by card number so that a daily transaction extract is available for downstream daily processing.

**Restart/Recovery:** The extraction produces a new version of the daily transaction extract file on each run. If the run fails, that new version is discarded, so a rerun starts with no partial extract present.

### Requirements

REQ-F-155: [Ubiquitous] The system shall read the most recent version of the transaction backup file (AWS.M2.CARDDEMO.TRANSACT.BKUP) and select only those transactions whose processing date, located at position 305 of the transaction record, equals the run date, which is set to '2022-06-02'.

REQ-F-156: [Ubiquitous] The system shall order the selected transactions by card number in ascending order, where the card number is a 16-digit numeric value located at position 263 of the transaction record and the processing date is a 10-character value located at position 305 of the transaction record.

REQ-F-157: [Ubiquitous] The system shall write the selected and ordered transactions to a new version of the daily transaction extract file (AWS.M2.CARDDEMO.TRANSACT.DALY) using the same record layout as the transaction backup file.

REQ-F-158: [Event-driven] When the extraction completes successfully, the system shall retain the new version of the daily transaction extract file and make it available for downstream daily processing.


### Non-Functional Requirements

REQ-N-009: [Unwanted] If the extraction fails, the system shall delete the new version of the daily transaction extract file so that no partial extract survives the failed run.

REQ-N-010: [Ubiquitous] The system shall read the transaction backup file in shared mode, without requiring exclusive access.


### Open Questions

OQ-027: The run date used for selection is fixed at '2022-06-02' rather than derived from the actual processing date. Should the modernized extraction take the run date as a runtime parameter or from the business calendar? — Owner: batch operations team

OQ-028: The ordering is stated only by card number ascending. The required relative order of transactions that share the same card number is not stated. Should the original input order be preserved for such transactions? — Owner: business analyst, transaction reporting


---


## 15. Daily Transaction Detail Report Generation
As a batch operations team, I want processed transactions backed up, narrowed to the reporting period, ordered by card, and printed as a formatted detail report with account, page and grand totals, so that transaction activity for the period can be reviewed and reconciled.

**Restart/Recovery:** Each of the three outputs (transaction backup, daily transaction extract, transaction report) is kept only when its producing phase completes. It is discarded if that phase fails, so a rerun starts from complete inputs.

### Requirements

REQ-F-159: [Event-driven] When the daily transaction report job executes, the system shall copy the records of the transaction master data store (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) into a new transaction backup file (AWS.M2.CARDDEMO.TRANSACT.BKUP).

REQ-F-160: [Event-driven] When the new transaction backup file has been produced, the system shall keep only transactions whose processing date is on or after '2022-01-01' and on or before '2022-07-06', order them by card number ascending, and write them to a new daily transaction extract file (AWS.M2.CARDDEMO.TRANSACT.DALY) in the transaction backup file's record format.

REQ-F-161: [Event-driven] When the period-filtered, card-ordered daily transaction extract file has been produced, the system shall produce a new transaction report file (AWS.M2.CARDDEMO.TRANREPT) from the daily transaction extract file, the card xref data store (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS), the transaction type master file (AWS.M2.CARDDEMO.TRANTYPE.VSAM.KSDS), the transaction category master file (AWS.M2.CARDDEMO.TRANCATG.VSAM.KSDS) and the date parameter file (AWS.M2.CARDDEMO.DATEPARM).

REQ-F-162: [State-driven] While the end-of-input indicator is not 'Y', the system shall read the report date range from the date parameter file at the start of the report run and then repeatedly read the next transaction and produce its report entry while the indicator is 'N'.

REQ-F-163: [Event-driven] When a transaction is read for the report, the system shall compare the first 10 characters of its processing timestamp with the report start date and end date, and shall continue processing the transaction when that date is on or between the start and end dates.

REQ-F-164: [Unwanted] If a transaction's processing date (first 10 characters of the processing timestamp) is not on or between the report start date and end date, then the system shall leave the transaction processing loop, and the loop shall process no further transactions.

REQ-F-165: [Event-driven] When the first transaction is reported (first-time indicator = 'Y'), the system shall set the first-time indicator to 'N', copy the report start date and end date into the report header's date range, and write the report headers.

REQ-F-166: [Complex] While input remains (end-of-input indicator = 'N'), when the transaction card number differs from the current card number and the first-time indicator is 'N', the system shall write the account total for the previous card.

REQ-F-167: [Complex] While input remains (end-of-input indicator = 'N'), when the transaction card number differs from the current card number, the system shall record the new card number as current and look up the card's account in the card xref data store by card number.

REQ-F-168: [Event-driven] When the card changes after the report has started, the system shall write an 'Account Total' line showing the accumulated account total, reset the account total to 0, write a separator line, and add 2 to the line counter.

REQ-F-169: [Event-driven] When a transaction is ready for reporting, the system shall retrieve the account from the card xref data store by card number, retrieve the type description from the transaction type master file by the transaction type code, and retrieve the category description from the transaction category master file by the transaction type code and category code.

REQ-F-170: [Unwanted] If the card xref record, the transaction type record or the transaction category record for a transaction is not found, then the system shall terminate the run abnormally.

REQ-F-171: [Event-driven] When the line counter is an exact multiple of the page size (initial value 20) before a detail line is written, the system shall write the page totals and then write the report headers again; because the line counter starts at 0, this also applies to the first transaction.

REQ-F-172: [Event-driven] When a page break or the end of the report occurs, the system shall write a 'Page Total' line showing the accumulated page total, add the page total to the grand total, reset the page total to 0, write a separator line, and add 2 to the line counter.

REQ-F-173: [Event-driven] When an in-range transaction is reported, the system shall add the transaction amount to the page total and the account total, then write a detail line containing transaction ID, account ID, type code, type description, category code, category description, source and amount, and add 1 to the line counter.

REQ-F-174: [Event-driven] When the end of the transaction input is reached, the system shall add the transaction amount still held from the last record to the page total and the account total, write the final page totals, and then write the grand totals.

REQ-F-175: [Event-driven] When the end of the transaction input is reached, the system shall write a 'Grand Total' line showing the accumulated grand total, which is the sum of all page totals.


### Non-Functional Requirements

REQ-N-011: [Unwanted] If the backup, period-filtering or report-production step fails, then the system shall discard that step's output (the transaction backup, the period-filtered card-ordered daily transactions, or the transaction report, respectively) so that no partial output survives a failed step, and on successful completion of a step the system shall retain that step's output.

REQ-N-012: [Ubiquitous] The system shall read the transaction master data store in shared mode when copying its records into a new generation of the transaction backup data store.


### Open Questions

OQ-029: The period filter during extract preparation uses fixed dates '2022-01-01' to '2022-07-06', but the report phase reads its date range from the date parameter file. Should the period be parameterized from one source, and which source is authoritative? — Owner: business reporting owner

OQ-030: An out-of-range transaction causes the report loop to exit entirely rather than skip the record. The transactions are ordered by card number, not by date, and the continuation point after the exit is not described. Is skipping the record the intended behavior? — Owner: business reporting owner

OQ-031: At end of input, the held amount of the last record is added to the page and account totals, but no rule describes writing a final 'Account Total' line for the last card. Should the last card's account total be printed? — Owner: business reporting owner

OQ-032: At end of input, the amount from the last record is added to the totals again. It is unclear whether that record was already counted in its detail line, which would double-count it. Confirm the intended accumulation. — Owner: business reporting owner


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
