# Application Menu and Signon — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Administrator Menu Display and Option Selection
As an administrator, I want to see a numbered list of administrator functions and select one by its option number so that I can reach the security and transaction type maintenance functions, and be told clearly when my key or option cannot be acted on.

The administrator option catalogue is:

| Option | Description | Target function |
|---|---|---|
| 1 | User List (Security) | COUSR00C |
| 2 | User Add (Security) | COUSR01C |
| 3 | User Update (Security) | COUSR02C |
| 4 | User Delete (Security) | COUSR03C |
| 5 | Transaction Type List/Update (Db2) | COTRTLIC |
| 6 | Transaction Type Maintenance (Db2) | COTRTUPC |

### Requirements

REQ-F-001: [State-driven] While the current option position has not passed the configured administrator option count of 6, the system shall clear that option's display text and compose it as the option's sequence number, followed by '. ', followed by the option description, and place the composed line in the screen slot for that option's position.

REQ-F-002: [Ubiquitous] The system shall compose the administrator option lines from this catalogue: 1 'User List (Security)'; 2 'User Add (Security)'; 3 'User Update (Security)'; 4 'User Delete (Security)'; 5 'Transaction Type List/Update (Db2)'; 6 'Transaction Type Maintenance (Db2)'.

REQ-F-003: [Unwanted] If the administrator presses a key other than Enter or PF3 on the re-entered menu, then the system shall reject the request and redisplay the menu with the message 'Invalid key pressed. Please see below...'.

REQ-F-004: [Event-driven] When the administrator submits a menu option with Enter, the system shall locate the last non-blank character of the 2-character entered option, right-justify the significant part, replace any blanks with '0', and convert the result to a two-digit option number.

REQ-F-005: [Event-driven] When the administrator submits a menu option with Enter, the system shall echo the normalized two-digit option number back into the option field on the screen.

REQ-F-006: [Unwanted] If the normalized option number is not numeric, is greater than the administrator option count of 6, or is zero, then the system shall mark the selection in error ('Y') and redisplay the menu with the message 'Please enter a valid option number...'.

REQ-F-007: [Event-driven] When the selected option is valid (error indicator not 'Y') and the first five characters of the function name listed for that option are not 'DUMMY', the system shall pass control together with the application context to the function listed for the selected option and end the administrator menu.

REQ-F-008: [Event-driven] When a valid option is selected whose listed function name begins with 'DUMMY', the system shall treat the option as not installed, clear the message, and redisplay the menu with the message 'This option is not installed ...' shown in green.

REQ-F-009: [Unwanted] If the function for the selected menu option cannot be found, then the system shall clear the message and redisplay the menu with the message 'This option is not installed ...' shown in green.


### Open Questions

OQ-001: The rules name PF3 as an accepted key on the re-entered menu but do not state what PF3 does (for example, return to a prior screen or sign off). What is the required PF3 outcome? — Owner: business analyst / application owner

OQ-002: After the entered option is right-justified and blanks are replaced by '0', it is unclear which inputs can still fail the "not numeric" check (for example, non-digit characters). Should non-digit input be explicitly rejected with the same 'Please enter a valid option number...' message? — Owner: business analyst

OQ-003: The 'DUMMY' function-name prefix is a placeholder mechanism for not-installed options. Should the modernized system keep a configurable "installed/not installed" indicator per option instead of a name-prefix convention? — Owner: application architect


---


## 2. Regular User Main Menu Display and Option Selection
As a regular user, I want the main menu to list the available options and act on my selection so that I can reach the function I need, or be told clearly why I cannot.

| Option | Function | Legacy program |
|---|---|---|
| 1 | Account View | COACTVWC |
| 2 | Account Update | COACTUPC |
| 3 | Credit Card List | COCRDLIC |
| 4 | Credit Card View | COCRDSLC |
| 5 | Credit Card Update | COCRDUPC |
| 6 | Transaction List | COTRN00C |
| 7 | Transaction View | COTRN01C |
| 8 | Transaction Add | COTRN02C |
| 9 | Transaction Reports | CORPT00C |
| 10 | Bill Payment | COBIL00C |
| 11 | Pending Authorization View | COPAUS0C |

### Requirements

REQ-F-010: [State-driven] While the position index has not exceeded the menu option count of 11, the system shall compose, for each menu option catalogue entry starting at the first, a cleared display line made of the option number, the separator '. ' and the option name, for the entries 1 'Account View'; 2 'Account Update'; 3 'Credit Card List'; 4 'Credit Card View'; 5 'Credit Card Update'; 6 'Transaction List'; 7 'Transaction View'; 8 'Transaction Add'; 9 'Transaction Reports'; 10 'Bill Payment'; 11 'Pending Authorization View', and place each composed line in the menu slot for its position.

REQ-F-011: [Unwanted] If the user presses a key other than Enter or PF3 on the re-entered menu, then the system shall reject the request and redisplay the main menu with the message 'Invalid key pressed. Please see below...'.

REQ-F-012: [Event-driven] When the user submits a menu option with Enter, the system shall locate the last non-blank character of the entered option (stopping at position 1 if every character is blank), right-justify the significant part, replace any leading or embedded blanks with '0', convert the result to the numeric option number, and echo that option number back to the option field on the screen.

REQ-F-013: [Unwanted] If the option number is non-numeric, greater than the menu option count of 11, or zero, then the system shall flag an error and redisplay the menu with the message 'Please enter a valid option number...'.

REQ-F-014: [Unwanted] If a regular user (user type 'U') selects an option whose user type is admin-only ('A'), then the system shall deny access, flag an error, and redisplay the menu with the message 'No access - Admin Only option... '.

REQ-F-015: [Complex] While no error is flagged for the selection, when the selected option's program is the Pending Authorization View (COPAUS0C), the system shall check whether that function is installed and, if the check is successful, transfer control to the Pending Authorization View passing the application context and end menu processing.

REQ-F-016: [Unwanted] If the installation check for the Pending Authorization View (COPAUS0C) is unsuccessful, then the system shall redisplay the menu with a red message composed of 'This option ' followed by the option name up to the first double space, followed by ' is not installed...'.

REQ-F-017: [Event-driven] When the selected option is not the Pending Authorization View and its configured program name begins with the placeholder prefix 'DUMMY', the system shall redisplay the menu with a green message composed of 'This option ' followed by the option name up to the first space, followed by 'is coming soon ...'.

REQ-F-018: [Event-driven] When a valid selection's configured program is neither the Pending Authorization View (COPAUS0C) nor prefixed 'DUMMY', the system shall transfer control to the option's configured function (options 1 through 10 in the table above), passing the application context, and end menu processing.


### Open Questions

OQ-004: The coming-soon message is composed as 'This option ' + option name (up to the first space) + 'is coming soon ...' with no separating space before 'is', and truncation at the first space shows only the first word of multi-word names; is this the intended wording or a legacy defect to correct? — Owner: business analyst

OQ-005: The not-installed message truncates the option name at the first double space while the coming-soon message truncates at the first single space; should both messages use the same truncation rule? — Owner: business analyst

OQ-006: The rules state that the application context is passed on transfer but do not enumerate its contents; which data entities (e.g., user identity, user type) must be carried to the selected function? — Owner: solution architect


---


## 3. Application Sign-Off
As an application user, I want to exit the sign-on interaction with the exit key so that my session ends with a thank-you message.

### Requirements

REQ-F-019: [Complex] While the user is returning to the sign-on transaction (caller data was passed in, so the caller data length is not 0), when the user presses the exit key PF3, the system shall set the message to the CardDemo thank-you text ('Thank you for using CardDemo application...'), send that message to the user, and end processing by returning control.


### Open Questions

OQ-007: The rule covers only PF3 on a returning interaction. Behavior on first entry (caller data length of 0), on the Enter key, and on any other key is handled outside this rule. Confirm where those outcomes are specified for the sign-off flow. — Owner: application product owner

OQ-008: The rule states only that control is returned when processing ends. Confirm whether the modernized system must also end the user session or clear any session state on sign-off. — Owner: security team


---


## 4. User Signon Authentication and Error Display
As an application user, I want to sign on with my user ID and password and receive a specific message when my entry cannot be accepted, so that I can correct my input and gain access to the application.

### Requirements

REQ-F-020: [Event-driven] When the sign-on function starts with no caller data passed in (first entry), the system shall set the sign-on error indicator to no error ('N'), clear the message text and the screen error message, blank the sign-on screen, place input focus on the user ID field, and display the empty sign-on screen for the user to enter credentials.

REQ-F-021: [Event-driven] When caller data is present and the user presses the Enter key on the sign-on screen, the system shall start sign-on credential processing.

REQ-F-022: [Unwanted] If caller data is present and the user presses a key other than Enter or PF3, then the system shall treat the request as invalid and redisplay the sign-on screen with the message 'Invalid key pressed. Please see below...'.

REQ-F-023: [Unwanted] If the entered user ID is blank or empty, then the system shall set the sign-on error indicator to 'Y', set the message 'Please enter User ID ...', place input focus on the user ID field, and redisplay the sign-on screen.

REQ-F-024: [Unwanted] If a user ID was entered but the entered password is blank or empty (spaces or low-values), then the system shall set the sign-on error indicator to 'Y', set the message 'Please enter Password ...', place input focus on the password field, and redisplay the sign-on screen.

REQ-F-025: [Unwanted] If a sign-on error has been flagged (error indicator 'Y') during the presence checks, then the system shall skip the credential lookup against the user security data store.

REQ-F-026: [Event-driven] When the presence checks complete, the system shall convert the entered user ID to upper case and store it as both the sign-on user ID and the session user ID, and shall convert the entered password to upper case as the sign-on password.

REQ-F-027: [State-driven] While no sign-on error is flagged, the system shall verify the user's credentials by looking up the user security record in the user security data store (USRSEC) by the upper-cased user ID.

REQ-F-028: [Unwanted] If the user security record is found but its stored password does not match the entered upper-cased password, then the system shall set the message 'Wrong Password. Try again ...', place input focus on the password field, and redisplay the sign-on screen.

REQ-F-029: [Unwanted] If no user security record exists in the user security data store for the entered user ID, then the system shall set the message 'User not found. Try again ...', place input focus on the user ID field, and redisplay the sign-on screen.


### Open Questions

OQ-009: The PF3 key is recognised on the sign-on screen but its handling is outside the provided rules; what business outcome should PF3 produce (e.g., exit the application)? — Owner: business analyst, Application Menu and Signon

OQ-010: The outcome when the stored password matches the entered password (successful sign-on, including where the user is routed and what session data is carried forward) is not described by the provided rules; it must be specified to complete this flow. — Owner: business analyst, Application Menu and Signon

OQ-011: The function description mentions redisplaying the screen when the user "cannot be verified" (lookup outcomes other than found or not found), but no rule states the condition or message; what message and behavior apply to such lookup failures? — Owner: business analyst, Application Menu and Signon

OQ-012: Both the user ID and password are upper-cased before comparison against the stored password, making password matching case-insensitive and implying passwords are stored in comparable form; should the modernized system preserve this behavior or adopt case-sensitive, hashed credential verification? — Owner: security team


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
