# User Security Profile Management — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. User Security List Review
As a security administrator, I want to browse user security records ten at a time, search from a chosen user ID, and select a user row for update or delete so that I can review user security profiles and route a chosen user to the requested maintenance action.

### Requirements

REQ-F-001: [Event-driven] When the user list function is entered with caller data, the system shall reset its state by setting the error indicator to no error ('N'), setting the end-of-list indicator to more records ('N'), setting the screen-erase mode to erase ('Y'), blanking the message and the screen error message, and restoring the caller data into the application context.

REQ-F-002: [Event-driven] When the user list function is entered with caller data and is not yet in re-entry mode, the system shall mark the function as re-entered, clear the screen, build the first page of users through Enter processing, and display the user list.

REQ-F-003: [Event-driven] When the operator responds on the user list while in re-entry mode, the system shall capture the operator's response and run selection and search processing for Enter, backward paging for PF7, and forward paging for PF8.

REQ-F-004: [Unwanted] If the operator presses any key other than Enter, PF3, PF7 or PF8, then the system shall not process the request and shall redisplay the user list with the message 'Invalid key pressed. Please see below...' and the cursor on the user ID search field.

REQ-F-005: [Event-driven] When the user list is submitted and the row-1 selection mark is neither spaces nor low-values, the system shall record the row-1 selection mark as the requested selection action and the row-1 user ID as the selected user, and shall check no later row.

REQ-F-006: [Complex] While rows 1 through N-1 of the user list carry no selection mark, when the selection mark of row N (where N is any row from 2 to 10) is neither spaces nor low-values, the system shall record the row-N selection mark as the requested selection action and the row-N user ID as the selected user, and shall check no later row.

REQ-F-007: [Event-driven] When none of the ten user list rows carries a selection mark (every mark is spaces or low-values), the system shall clear the requested selection action and the selected user to spaces so that no transfer to an update or delete function occurs.

REQ-F-008: [Event-driven] When both a requested selection action and a selected user are present and the action is 'U' or 'u', the system shall transfer control to the destination function with the application context carrying the selected user, and processing of the list shall end.

REQ-F-009: [Event-driven] When both a requested selection action and a selected user are present and the action is 'D' or 'd', the system shall transfer control to the destination function with the application context carrying the selected user, and processing of the list shall end.

REQ-F-010: [Unwanted] If a selected row carries an action code other than 'U', 'u', 'D' or 'd', then the system shall reject the selection, stage the message 'Invalid selection. Valid values are U and D', place the cursor on the user ID search field, and continue with the list refresh.

REQ-F-011: [Event-driven] When Enter processing reaches the list refresh, the system shall set the list starting position to the operator's entered search user ID, or to the lowest possible value when the search user ID is blank or empty, place the cursor on the search field, reset the page number to 0, and build the next page forward.

REQ-F-012: [Event-driven] When the Enter list refresh completes with no error, the system shall clear the user ID search field on the screen.

REQ-F-013: [Event-driven] When the operator presses PF7, the system shall set the starting position to the first user shown on the current page (or to the lowest possible value when that first user is blank), set the next-page indicator to 'Y', and place the cursor on the search field.

REQ-F-014: [Event-driven] When the operator presses PF7 and the current page number is greater than 1, the system shall build the previous page backward from the first user of the current page.

REQ-F-015: [Unwanted] If the operator presses PF7 while the current page number is 1 or less, then the system shall perform no paging and shall redisplay the list without erasing, showing the message 'You are already at the top of the page...'.

REQ-F-016: [Event-driven] When the operator presses PF8, the system shall set the starting position to the last user shown on the current page (or to the highest possible value when that last user is blank) and place the cursor on the search field.

REQ-F-017: [Event-driven] When the operator presses PF8 and the next-page indicator is 'Y', the system shall build the next page forward from the last user of the current page.

REQ-F-018: [Unwanted] If the operator presses PF8 while no next page is available, then the system shall perform no paging and shall redisplay the list without erasing, showing the message 'You are already at the bottom of the page...'.

REQ-F-019: [Event-driven] When a forward page of users is requested, the system shall position the user security records at the positioning user ID and, if positioning sets the error indicator, shall perform no further page building.

REQ-F-020: [Event-driven] When forward positioning succeeds and the pressed key is not Enter, PF7 or PF3, the system shall read and discard one user security record before filling the page so that the previous page's last user is not repeated.

REQ-F-021: [State-driven] While fewer than ten rows are filled, user security records remain, and no error has occurred, the system shall read the next user security record forward and place its user ID, first name, last name and user type in the next list row starting at row 1, advancing one row for each user shown; a read that reaches the end of the records or fails shall not fill a row.

REQ-F-022: [Event-driven] When the forward page fill has finished with user security records still remaining and no error, the system shall increase the page number by 1 and read one further record ahead to determine whether more users exist beyond the page.

REQ-F-023: [Event-driven] When the forward page fill has finished because the end of the user security records was reached or an error occurred, the system shall increase the page number by 1 only if at least one user was placed on the page, and otherwise leave the page number unchanged.

REQ-F-024: [State-driven] While fewer than ten rows have been filled, earlier user security records remain, and no error has occurred, the system shall read the preceding user security record backward and place it into the current row, starting at row 10 and moving up one row per record until row 1 is filled, so that the previous page shows the up-to-ten users immediately before the current first user in ascending order from top to bottom.

REQ-F-025: [Complex] While the previous page was filled without reaching the start of the user security records and without error, when a further backward look-ahead read is done and the next-page indicator is 'Y', the system shall reduce the page number by 1 if the look-ahead found a record, no error occurred, and the page number is greater than 1, and otherwise set the page number to 1.

REQ-F-026: [Unwanted] If backward page filling ended at the start of the user security records or on an error, then the system shall leave the page number unchanged.

REQ-F-027: [Event-driven] When a retrieved user security record is placed at row 1, the system shall show the user's ID, first name, last name and user type in the first row and record that user ID as the first user on the current page, to serve as the anchor for a later backward page request.

REQ-F-028: [Event-driven] When a retrieved user security record is placed at row 10, the system shall show the user's ID, first name, last name and user type in the tenth row and record that user ID as the last user on the current page, to serve as the anchor for a later forward page request.


### Open Questions

OQ-001: The behaviour of the user list function when it is entered without caller data is not described; what should the modernized system do in that case? — Owner: business analyst, user security

OQ-002: PF3 is recognized as a valid key but its handling is not described; what outcome should PF3 produce on the user list? — Owner: business analyst, user security

OQ-003: The destination function for 'U'/'u' and 'D'/'d' selections is referenced only as the destination program in the application context; which function is invoked for each action, and how is it determined? — Owner: application architect

OQ-004: When PF8 is pressed and the last user on the current page is blank, positioning falls back to the highest possible value; is this intended to yield an empty forward page, and what should the operator see? — Owner: business analyst, user security

OQ-005: For the backward page-number recalculation, the outcome when the next-page indicator is not 'Y' after the look-ahead read is not stated; should the page number be left unchanged in that case? — Owner: business analyst, user security


---


## 2. New User Security Account Creation
As a security administrator, I want to register a new user with first name, last name, user ID, password and user type so that the user is added to the user security data store with a unique user ID.

### Requirements

REQ-F-029: [Unwanted] If the first name is blank or empty when a new user is submitted, then the system shall set the validation error indicator to 'Y', not create the user, and redisplay the screen with the message 'First Name can NOT be empty...'.

REQ-F-030: [Unwanted] If the first name is present and the last name is blank or empty when a new user is submitted, then the system shall set the validation error indicator to 'Y' and redisplay the screen with the message 'Last Name can NOT be empty...'.

REQ-F-031: [Unwanted] If the first name and last name are present and the user ID is blank or empty when a new user is submitted, then the system shall set the validation error indicator to 'Y' and redisplay the screen with the message 'User ID can NOT be empty...'.

REQ-F-032: [Unwanted] If the first name, last name and user ID are present and the password is blank or empty when a new user is submitted, then the system shall set the validation error indicator to 'Y' and redisplay the screen with the message 'Password can NOT be empty...'.

REQ-F-033: [Unwanted] If the first name, last name, user ID and password are present and the user type is blank or empty when a new user is submitted, then the system shall set the validation error indicator to 'Y' and redisplay the screen with the message 'User Type can NOT be empty...'.

REQ-F-034: [Unwanted] If all fields checked before the user type are present and the user type is blank or empty when a new user's details are submitted on the add-user screen, then the system shall flag a validation error and display the add-user screen again with the message 'User Type can NOT be empty...'.

REQ-F-035: [Event-driven] When all five required fields (user ID, first name, last name, password, user type) are filled and no validation error has been flagged, the system shall build a new user security record containing the entered user ID, first name, last name, password and user type and submit it for storage.

REQ-F-036: [Event-driven] When a validated new user record is submitted, the system shall write the record to the user security data store (USRSEC) keyed by user ID.

REQ-F-037: [Event-driven] When the new user record is written successfully to the user security data store, the system shall clear the screen fields and redisplay the screen with the message 'User <user ID> has been added ...', where <user ID> is the entered user ID.

REQ-F-038: [Unwanted] If the user security data store reports that a user with the entered user ID already exists, whether as a duplicate-key or a duplicate-record outcome, then the system shall not add the user and shall redisplay the screen with the message 'User ID already exist...'.


### Non-Functional Requirements

REQ-N-001: [Ubiquitous] The system shall enforce user ID uniqueness at the point of writing to the user security data store, so that when two submissions carry the same user ID only one record is stored and the other receives the 'User ID already exist...' outcome.


### Open Questions

OQ-006: No rule specifies the behavior when the write to the user security data store fails for a reason other than a duplicate user ID; the expected message and recovery behavior must be defined. — Owner: security team

OQ-007: No rule defines permitted values for user type, or format and length constraints for user ID and password beyond being non-blank; should the modernized system validate these? — Owner: security team

OQ-008: The success message is shown in green in the legacy screen; should this visual distinction from error messages be preserved? — Owner: UX team


---


## 3. User Security Profile Update
As an operator, I want to look up an existing user by user ID, view the stored first name, last name, password and user type, and save changes back to the user security data store so that user security profiles stay current and only changed profiles are rewritten.

### Requirements

REQ-F-039: [Event-driven] When the user update function starts, the system shall clear the error indicator (set to 'N'), the change indicator (set to 'N') and the message text.

REQ-F-040: [Complex] While caller data is present and the function is not being re-entered, when the user update function is first entered, the system shall start from a blank user update screen with input focus on the user ID field.

REQ-F-041: [Complex] While caller data is present and the function is not being re-entered, when the caller supplied a preselected user ID that is neither spaces nor low-values, the system shall copy that ID into the user ID field and perform the user lookup.

REQ-F-042: [Complex] While caller data is present and the function is not being re-entered, when the first-entry preparation completes, the system shall display the user update screen whether or not a user was preselected.

REQ-F-043: [Complex] While the user update function is being re-entered, when the operator presses Enter, the system shall collect the operator's entries from the screen and perform the user lookup for the entered user ID.

REQ-F-044: [Complex] While the user update function is being re-entered, when the operator presses PF3, the system shall collect the operator's entries, save the user updates and then return to the previous screen, ending this function.

REQ-F-045: [Complex] While the user update function is being re-entered, when the operator presses PF4, the system shall clear the user update screen.

REQ-F-046: [Complex] While the user update function is being re-entered, when the operator presses PF5, the system shall collect the operator's entries, save the user updates and remain on the user update screen.

REQ-F-047: [Unwanted] If a user lookup is requested and the user ID is spaces or low-values, then the system shall set the error indicator to 'Y', show the message 'User ID can NOT be empty...', place input focus on the user ID field, redisplay the screen and not look up the user.

REQ-F-048: [Event-driven] When a user lookup passes the user ID check (error indicator not 'Y'), the system shall place input focus on the user ID field, clear the first name, last name, password and user type fields, and retrieve the user security record from the user security data store (USRSEC) keyed by the entered user ID.

REQ-F-049: [Event-driven] When the user security record is retrieved for a lookup without an error being flagged, the system shall copy the stored first name, last name, password and user type into the screen fields and display the screen.

REQ-F-050: [Event-driven] When a user security record is successfully retrieved by user ID, the system shall display the screen with the message 'Press PF5 key to save your updates ...' in neutral colour.

REQ-F-051: [Unwanted] If the user security record requested by user ID is not found, then the system shall set the error indicator to 'Y' and show the message 'User ID NOT found...' with input focus on the user ID field.

REQ-F-052: [Unwanted] If retrieval of the user security record by user ID fails for any reason other than not found, then the system shall set the error indicator to 'Y' and show the message 'Unable to lookup User...' with input focus on the first name field.

REQ-F-053: [Unwanted] If the operator requests a save (PF5 or PF3) while the user ID is spaces or low-values, then the system shall set the error indicator to 'Y', show the message 'User ID can NOT be empty...', place input focus on the user ID field, redisplay the user update screen and neither look up nor save the profile.

REQ-F-054: [Unwanted] If the operator requests a save with a user ID entered but a first name that is spaces or low-values, then the system shall set the error indicator to 'Y', show the message 'First Name can NOT be empty...', place input focus on the first name field, redisplay the user update screen and not proceed with the save.

REQ-F-055: [Unwanted] If the operator requests a save with the user ID and first name entered but a last name that is spaces or low-values, then the system shall set the error indicator to 'Y', show the message 'Last Name can NOT be empty...', place input focus on the last name field, redisplay the user update screen and not proceed with the save.

REQ-F-056: [Unwanted] If the operator requests a save with the user ID, first name and last name entered but a password that is spaces or low-values, then the system shall set the error indicator to 'Y', show the message 'Password can NOT be empty...', place input focus on the password field, redisplay the user update screen and not proceed with the save.

REQ-F-057: [Unwanted] If the operator requests a save with the user ID, first name, last name and password entered but a user type that is spaces or low-values, then the system shall set the error indicator to 'Y', show the message 'User Type can NOT be empty...', place input focus on the user type field, redisplay the user update screen and not proceed with the save.

REQ-F-058: [Event-driven] When the operator requests a save and the user ID, first name, last name, password and user type are all entered, the system shall raise no error, place input focus on the first name field and continue to the profile retrieval and change comparison.

REQ-F-059: [Event-driven] When a user save passes the mandatory field checks (error indicator not 'Y'), the system shall retrieve the current user security record for update from the user security data store keyed by the entered user ID.

REQ-F-060: [Event-driven] When the current user security record has been retrieved for a save, the system shall compare the entered first name, last name, password and user type with the stored first name, last name, password and user type, replace each stored value that differs with the entered value, and set the change indicator to 'Y' when any value differs.

REQ-F-061: [Event-driven] When the change comparison finishes with the change indicator set to 'Y', the system shall save the updated user security record.

REQ-F-062: [Event-driven] When the change comparison finishes with the change indicator set to 'N', the system shall not save the user security record and shall show the message 'Please modify to update ...' in red.

REQ-F-063: [Event-driven] When the modified user security record is successfully rewritten to the user security data store, the system shall show the message 'User ' followed by the user ID and ' has been updated ...' in green.

REQ-F-064: [Unwanted] If the rewrite of the modified user security record finds the user not found, then the system shall show the message 'User ID NOT found...' with input focus on the user ID field.

REQ-F-065: [Unwanted] If the rewrite of the modified user security record fails for any reason other than not found, then the system shall show the message 'Unable to Update User...' with input focus on the first name field.


### Non-Functional Requirements

REQ-N-002: [Ubiquitous] The system shall retrieve the user security record for update before comparing and rewriting it, so that the rewrite of the modified record applies to the same record instance that was retrieved and compared.


### Open Questions

OQ-009: The behavior when the user update function starts with no caller data present is not described; what should the modernized function do in that case? — Owner: business analyst

OQ-010: PF12 is recognised during re-entry, but its handling is not described; what outcome is expected for PF12? — Owner: business analyst

OQ-011: For PF3 (save and return), it is not stated whether the return to the previous screen still occurs when a mandatory field check fails, the user is not found, no change was made, or the rewrite fails. — Owner: business analyst

OQ-012: The lookup triggered by Enter retrieves the record for update; should a modernized lookup hold any lock on the record between display and the subsequent save, or should conflict detection be applied at save time instead? — Owner: architecture team

OQ-013: The stored password is retrieved and displayed on the user update screen; should the modernized system continue to display the password in this way? — Owner: security team

OQ-014: The function keys Enter, PF3, PF4 and PF5 drive the actions; what are the modern UI equivalents for these actions? — Owner: UX team


---


## 4. User Security Record Deletion
As an operator, I want to look up a user by user ID, review the user's first name, last name and user type, and confirm deletion of that user from the user security data store, so that user accounts that are no longer needed can be removed.

### Requirements

REQ-F-066: [Complex] While caller data is present and the user deletion function is not being re-entered, when the user deletion function is opened from a previous screen, the system shall start with no error flagged ('N') and a blank message, reset the user deletion screen, and display the user deletion screen.

REQ-F-067: [Complex] While caller data is present and the user deletion function is not being re-entered, when the user selected on a previous screen is neither blank nor low-values, the system shall prefill the user ID input with that selected user ID and look it up as if Enter had been pressed before displaying the user deletion screen.

REQ-F-068: [Complex] While the user deletion function is being re-entered, when the operator presses Enter, the system shall look up and display the user identified by the entered user ID.

REQ-F-069: [Complex] While the user deletion function is being re-entered, when the operator presses PF4, the system shall clear the current user deletion screen.

REQ-F-070: [Complex] While the user deletion function is being re-entered, when the operator presses PF5, the system shall delete the displayed user.

REQ-F-071: [Complex] While the user deletion function is being re-entered, when the operator presses PF3 or PF12, the system shall recognise the key and route the request outside this capability.

REQ-F-072: [Unwanted] If the operator presses a key other than Enter, PF3, PF4, PF5 or PF12, then the system shall not process the request and shall redisplay the user deletion screen with the message 'Invalid key pressed. Please see below...'.

REQ-F-073: [Unwanted] If a lookup (Enter) or delete (PF5) is requested and the user ID is blank or low-values, then the system shall set the error flag to 'Y', redisplay the screen with the message 'User ID can NOT be empty...', and stop further processing of the request.

REQ-F-074: [Event-driven] When the operator requests a lookup with a non-empty user ID and no error is flagged, the system shall clear the first name, last name and user type, retrieve the user record from the user security data store (USRSEC) using the entered user ID as the key, and, if no error is flagged by the retrieval, display the record's first name, last name and user type.

REQ-F-075: [Event-driven] When the requested user record is found during lookup, the system shall display the user deletion screen with the message 'Press PF5 key to delete this user ...' in neutral colour.

REQ-F-076: [Unwanted] If no user record exists in the user security data store for the entered user ID during lookup, then the system shall set the error flag to 'Y', show the message 'User ID NOT found...', and redisplay the screen without user details.

REQ-F-077: [Event-driven] When the operator presses PF5 with a non-empty user ID that passes validation, the system shall retrieve the user record for update from the user security data store using the entered user ID as the key and delete that record from the user security data store.

REQ-F-078: [Event-driven] When the user record is successfully deleted, the system shall clear all screen fields and show, in green, the message 'User ' followed by the user ID (up to the first space) and ' has been deleted ...'.

REQ-F-079: [Unwanted] If the user record to be deleted is not found in the user security data store, then the system shall redisplay the user deletion screen with the message 'User ID NOT found...'.


### Open Questions

OQ-015: The legacy delete step follows the retrieve-for-update step without re-checking the retrieval outcome; should the modernized system explicitly block the delete when the retrieval fails, and what message applies to retrieval or delete failures other than "not found" (the capability summary mentions lookup or update failure messages, but no rule states them)? — Owner: security team

OQ-016: The behavior when the user deletion function is opened with no caller data is not described; what should happen in that case? — Owner: security team

OQ-017: The lookup (Enter) retrieves the user record for update; should the modernized lookup hold any lock or reservation on the record between the lookup and a subsequent PF5 delete, or should the delete re-validate the record independently? — Owner: security team

OQ-018: PF3 and PF12 are recognised but handled outside this capability; which destination or behavior should each key produce? — Owner: security team


---


## 5. User Security Data Loading
As a batch operations team, I want the application's user security credentials built from a fixed list of ten users and loaded into the keyed user security store so that the application users' credentials are available to the application for sign-on use.

**Category:** setup
**Purpose:** Builds a staging set of ten user security records (five administrators and five regular users) and loads them into the user security data store.
**Migration relevance:** Defines the initial user security data state for the application.
**Restart/Recovery:** The staging file is deleted if the staging phase fails, so no partial staging file survives a failed run. No condition is stated that stops the load phase from running after a failed staging phase.

### Requirements

REQ-F-080: [Ubiquitous] The system shall create a new sequential staging file of user security records, the user security source file (AWS.M2.CARDDEMO.USRSEC.PS), in which each record carries a user ID, first name, last name and password.

REQ-F-081: [Ubiquitous] The system shall populate the user security source file with five administrator users, `ADMIN001`-`ADMIN005` (MARGARET GOLD; RUSSELL RUSSELL; RAYMOND WHITMORE; EMMANUEL CASGRAIN; GRANVILLE LACHAPELLE), each with password `PASSWORDA`.

REQ-F-082: [Ubiquitous] The system shall populate the user security source file with five regular users, `USER0001`-`USER0005` (LAWRENCE THOMAS; AJITH KUMAR; LAURITZ ALME; AVERARDO MAZZI; LEE TING), each with password `PASSWORDU`.

REQ-F-083: [Event-driven] When the staging of the user security source file ends, the system shall retain the user security source file for subsequent use.

REQ-F-084: [Event-driven] When the user security source file has been built, the system shall copy all user security records from the user security source file into the existing user security data store (AWS.M2.CARDDEMO.USRSEC.VSAM.KSDS), making the users' credentials available to the application.


### Non-Functional Requirements

REQ-N-003: [Unwanted] If the staging of the user security source file fails, then the system shall delete the user security source file so that no partial staging file survives a failed run.

REQ-N-004: [Ubiquitous] The system shall open both the sequential staging file of user security records and the keyed user security file for shared use while copying the user security records from the staging file into the keyed user security file.


### Open Questions

OQ-019: No condition is stated on the load phase, so the copy into the user security data store may be attempted even if building the user security source file failed; should the modernized load be gated on successful staging? — Owner: batch operations team

OQ-020: The load copies into an existing user security data store; the behavior when a user ID being loaded already exists in that store (replace, skip, or fail) is not stated. — Owner: security team

OQ-021: The loaded store is described as holding the users' credentials and roles, but the staging records are stated to carry only user ID, first name, last name and password; how the administrator versus regular user role is represented is not stated. — Owner: security team

OQ-022: The supplied passwords (`PASSWORDA`, `PASSWORDU`) are fixed values in the load data; should the modernized system retain these initial credentials, and in what protected form should they be stored? — Owner: security team


---


## 6. User Security Data Population
As a security administration team, I want the user security file populated with a fixed set of seed administrator and regular user credentials so that the application has sign-on credentials available.

**Category:** setup
**Purpose:** Builds a staging data store of ten seed user security records supplied with the job, then copies every staged record into the user security file used for sign-on.
**Migration relevance:** Defines the initial user security data state: five administrators and five regular users, each with an initial password.

### Requirements

REQ-F-085: [Ubiquitous] The system shall create a new Esdsrrds ps data store (user security staging file) holding exactly ten seed user records, each consisting of a user ID, first name, last name and password.

REQ-F-086: [Ubiquitous] The system shall include in the Esdsrrds ps data store the administrator users `ADMIN001` (MARGARET GOLD); `ADMIN002` (RUSSELL RUSSELL); `ADMIN003` (RAYMOND WHITMORE); `ADMIN004` (EMMANUEL CASGRAIN); `ADMIN005` (GRANVILLE LACHAPELLE), each with password `PASSWORDA`.

REQ-F-087: [Ubiquitous] The system shall include in the Esdsrrds ps data store the regular users `USER0001` (LAWRENCE THOMAS); `USER0002` (AJITH KUMAR); `USER0003` (LAURITZ ALME); `USER0004` (AVERARDO MAZZI); `USER0005` (LEE TING), each with password `PASSWORDU`.

REQ-F-088: [Ubiquitous] The system shall write the seed user records to the Esdsrrds ps data store exactly as supplied, without selection, reformatting or other transformation.

REQ-F-089: [Event-driven] When the Esdsrrds ps data store creation ends successfully, the system shall retain the Esdsrrds ps data store so that it is available to the subsequent load.

REQ-F-090: [Unwanted] If creation of the Esdsrrds ps data store fails, then the system shall delete the Esdsrrds ps data store so that no partial staging data survives.

REQ-F-091: [Event-driven] When the Esdsrrds ps data store has been created, the system shall copy all user security records from the Esdsrrds ps data store into the user security file, leaving the user security file populated with the seed user IDs, names and passwords for sign-on use.

REQ-F-092: [Unwanted] If an earlier part of the job ended abnormally, then the system shall bypass the copy of staged records into the user security file.


### Non-Functional Requirements

REQ-N-005: [Ubiquitous] The system shall retain the user security staging file holding the ten seed users when the creation step ends, and shall delete the user security staging file if the step fails, so that no partial staging file survives.

REQ-N-006: [State-driven] While the staged records are being copied into the user security file, the system shall hold both the Esdsrrds ps data store and the user security file for shared access rather than exclusive access.


### Open Questions

OQ-023: The rules disagree on the load target: one names the User security RRDS file (`AWS.M2.CARDDEMO.USRSEC.VSAM.RRDS`), another names the User security ESDS file (`AWS.M2.CARDDEMO.USRSEC.VSAM.ESDS`), and a description refers to a keyed-sequence user security store. Which store is the authoritative sign-on target in the modernized system? — Owner: security team / data architecture

OQ-024: The rules do not state whether records already present in the user security file are replaced, retained or cause a conflict when the seed records are copied in. What is the intended behavior on re-run or when the target already holds data? — Owner: security team

OQ-025: Seed passwords `PASSWORDA` and `PASSWORDU` are supplied as initial values in the seed data. Should the modernized load retain these exact initial values and storage form? — Owner: security team


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
