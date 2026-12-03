# Credit Card Record Management — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Card List Entry, Restart and Exit
As a card operations user, I want the credit card list to start fresh when I arrive from elsewhere and to return me to the main menu when I exit, so that I always see a consistent starting page and can leave the list cleanly.

### Requirements

REQ-F-001: [Event-driven] When any card list interaction begins, the system shall clear its working data and turn off any error message.

REQ-F-002: [Event-driven] When the card list function is invoked with no caller data, the system shall initialize the shared session context and the paging state, set the originating function to the card list, mark the context as a first entry, set the page to the first page (page number 1), and mark the last page as not shown (9).

REQ-F-003: [Event-driven] When the card list function is invoked with caller data, the system shall restore the shared session context and the paging state from the caller's data.

REQ-F-004: [Unwanted] If the restored session context indicates a first entry but the originating function is a different function, then the system shall discard the previous paging state and start the list on the first page with the last page marked as not shown.

REQ-F-005: [Event-driven] When the user presses F3 while the originating function is the card list (COCRDLIC), the system shall transfer control to the main menu (COMEN01C) with the navigation data and end the card list interaction.

REQ-F-006: [Complex] While no input error was found, when F3 is pressed with an originating function other than the card list, or the context is a re-entry from a different originating function, the system shall reinitialize the shared session context and paging state, set the originating function to the card list, mark the context as a first entry, set the first page with the last page marked as not shown, and read the card list forward from the first card number and display it.


### Open Questions

OQ-001: No rule describes what happens after a single valid 'S' (view) or 'U' (update) row selection passes validation; the intended destination and the data passed to it must be confirmed. — Owner: card operations business analyst


---


## 2. Filter and Row Selection Validation
As a card operations user, I want my account filter, card number filter and row action codes validated, so that the list is searched only with acceptable criteria and I am told exactly what to correct.

### Requirements

REQ-F-007: [Event-driven] When the operator submits the account filter as empty, spaces or zero, the system shall treat the account filter as not supplied and clear the context account identifier to 0.

REQ-F-008: [Unwanted] If the submitted account filter is not numeric, then the system shall mark the input in error, mark the account filter invalid, prevent entry in the selection rows, set the message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER', and clear the context account identifier to 0.

REQ-F-009: [Event-driven] When the submitted account filter is numeric, the system shall make the entered account the context account identifier and mark the account filter valid.

REQ-F-010: [Event-driven] When the operator submits the card filter as empty, spaces or zero, the system shall treat the card filter as not supplied and clear the context card number to 0.

REQ-F-011: [Unwanted] If the submitted card filter is not numeric, then the system shall mark the input in error, mark the card filter invalid, prevent entry in the selection rows, clear the context card number to 0, and set the message 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' only if no earlier error message exists.

REQ-F-012: [Event-driven] When the submitted card filter is numeric, the system shall make the numeric card number the context card number and mark the card filter valid.

REQ-F-013: [State-driven] While a filter error already exists, the system shall skip row selection validation entirely.

REQ-F-014: [Unwanted] If no filter error exists and more than one of the seven row selections holds 'S' or 'U', then the system shall mark the input in error, set the message 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE', and flag each 'S' or 'U' row with '1' and every other row with '0'.

REQ-F-015: [State-driven] While rows 1 to 7 remain to be checked, the system shall record a row holding 'S' or 'U' as the selected row, flagging it in error ('1') when multiple selections were found.

REQ-F-016: [State-driven] While rows 1 to 7 remain to be checked, the system shall ignore a row whose selection is blank.

REQ-F-017: [Unwanted] If a row selection holds any value other than 'S', 'U' or blank, then the system shall mark the input in error, flag the row with '1', and set the message 'INVALID ACTION CODE' if no earlier error message exists.

REQ-F-018: [Event-driven] When input editing reports an error and neither the account filter nor the card filter is invalid, the system shall set the originating function to the card list, re-read the card list forward from the current browse key, and display the list screen with the error.

REQ-F-019: [Unwanted] If input editing reports an error and the account filter or the card filter is invalid, then the system shall set the originating function to the card list, read no cards, and display the list screen with the error.


### Open Questions

OQ-002: The filter messages state an 11-digit account number and a 16-digit card number, but the stated validation only checks that each entry is numeric; confirm whether digit length must be enforced. — Owner: card operations business analyst


---


## 3. Card Retrieval, Filtering and Paging
As a card operations user, I want to page forward and backward through cards from the card data file, seven at a time and restricted by my filters, so that I can locate the card I need.

### Requirements

REQ-F-020: [Event-driven] When the user presses page down (PF8) and a next page exists ('Y'), the system shall set the browse start key to the last card number saved, increase the page number by one, read the card list forward from that key, and display it.

REQ-F-021: [Event-driven] When the user presses page up (PF7) and the current page number is not 1, the system shall set the browse start key to the first card number currently shown, decrease the page number by one, read the card list backwards from that key, and display it.

REQ-F-022: [Event-driven] When the user presses page up (PF7) on the first page (page number 1) with no input error, the system shall set the browse start key to the first card number currently shown, re-read the list forward from that key, and redisplay it.

REQ-F-023: [Event-driven] When no more specific action applies to the user's request, such as Enter with no row selected or page down when no next page exists, the system shall set the browse start key to the first card number currently shown, read the card list forward from that key, and display it.

REQ-F-024: [Event-driven] When the user's action is anything other than page down (PF8), the system shall reset the last-page indicator to not shown (9), and when the action is page down (PF8) the system shall leave the indicator unchanged.

REQ-F-025: [Event-driven] When a card is read for the list, the system shall include it by default and exclude it when the account filter is valid and the card's account identifier differs from the entered account, or otherwise when the card filter is valid and the card number differs from the entered card number. Blank filters shall not restrict the list.


REQ-F-027: [Complex] While the forward read is filling the page, when the first row (row count 1) is loaded and the page number is 0, the system shall set the page number to 1.

REQ-F-028: [Complex] While the forward read is filling the page, when the screen row count reaches the maximum of 7 lines, the system shall stop filling the page and read one card record ahead, and if that look-ahead read succeeds (a duplicate-key return counts as success) mark that a next page exists ('Y').

REQ-F-029: [Unwanted] If the page is full and the look-ahead read reaches the end of the card records, then the system shall mark that no next page exists and, when no error message is already set, set the message 'NO MORE RECORDS TO SHOW'.

REQ-F-030: [Unwanted] If the forward read reaches the end of the card data before the page is full, then the system shall stop reading, mark that no next page exists, and set the message 'NO MORE RECORDS TO SHOW' when no other error message is already set.

REQ-F-031: [Unwanted] If the forward read reaches the end of the card data while the page number is 1 and no rows were loaded, then the system shall set the message 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.'

REQ-F-032: [Event-driven] When the operator requests the previous page while not on the first page, the system shall clear all seven display rows, position the card data file at the current page's first card key, set the row counter to the maximum screen lines (7) plus one, and mark that a next page exists ('Y').

REQ-F-033: [Event-driven] When the backward read has been positioned at the current page's first card key, the system shall read one record backward and, when that read succeeds (normal or duplicate-key result), reduce the row counter by one so that row filling starts at row 7.

REQ-F-034: [Complex] While the backward read loop is active and rows remain to be filled, when a previous card record is read successfully (normal or duplicate-key result), the system shall apply the account and card filters, place each included card's card number, account number and active status into the row given by the row counter, decrement the counter, and end the loop when the counter reaches 0. Cards excluded by the filters shall be skipped without using a row.


### Open Questions

OQ-003: No rule describes the behavior when the backward read reaches the beginning of the card data before all seven rows are filled; the expected page content and message must be confirmed. — Owner: card operations business analyst


OQ-016: [Unverified — no traceable business rule; confirm] While the forward read is retrieving records from the card data file (CARDDAT), when a card record is returned successfully (a duplicate-key return treated as successful) and passes the account and card filters, the system shall increase the screen row count by one and copy the card number, account identifier and active status into that page row, skipping excluded records without using a row.

---


## 4. List Screen Filter Redisplay and Messages
As a card operations user, I want the list screen to show back the filters in effect and the appropriate guidance or error message, so that I understand the search results and what I can do next.

### Requirements

REQ-F-035: [State-driven] While the screen is a first entry, meaning no incoming data or a fresh entry from the main menu (COMEN01C), the system shall place nothing in the account filter and card filter fields.

REQ-F-036: [Complex] While the screen is not a first entry, when the account filter validation flag is valid ('1') or not valid ('0'), the system shall show the operator-entered account filter in the account filter field and retain it so the value is sent back on the next interaction.

REQ-F-037: [Complex] While the screen is not a first entry and the account filter validation flag is blank (' '), when the carried account identifier is 0, the system shall leave the account filter field empty.

REQ-F-038: [Complex] While the screen is not a first entry and the account filter validation flag is blank (' '), when the carried account identifier is not 0, the system shall show the carried account identifier in the account filter field and retain it so the value is sent back on the next interaction.

REQ-F-039: [Complex] While the screen is not a first entry and not a fresh entry from the main menu, when the card filter validation flag is valid ('1') or not valid ('0'), the system shall show the operator-entered card number filter in the card filter field and retain it so the value is sent back on the next interaction.

REQ-F-040: [Complex] While the screen is not a first entry and the card filter validation flag is blank (' '), when the carried card number is 0, the system shall leave the card filter field empty.

REQ-F-041: [Complex] While the screen is not a first entry and the card filter validation flag is blank (' '), when the carried card number is not 0, the system shall show the carried card number in the card filter field and retain it so the value is sent back on the next interaction.

REQ-F-042: [Event-driven] When the list screen is being prepared and the account filter or card filter is invalid, the system shall keep the existing validation message.

REQ-F-043: [Event-driven] When the list screen is being prepared with both filters acceptable and the user pressed page up (PF7) on the first page, the system shall show 'NO PREVIOUS PAGES TO DISPLAY'.

REQ-F-044: [Event-driven] When the list screen is being prepared with both filters acceptable and the user pressed page down (PF8) with no next page and the last page already shown (0), the system shall show 'NO MORE PAGES TO DISPLAY'.

REQ-F-045: [Event-driven] When the list screen is being prepared with both filters acceptable and the user pressed page down (PF8) with no next page and the last page not already shown, the system shall set the guidance 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD'.

REQ-F-046: [Event-driven] When the list screen is being prepared and none of the preceding message conditions apply, the system shall set the guidance 'TYPE S FOR DETAIL, U TO UPDATE ANY RECORD' when no informational message is set or a next page exists, and otherwise set no informational message.

REQ-F-047: [Ubiquitous] The system shall always show the error message on the list screen, and shall show the informational message in neutral colour only when one is set and the error message is not 'NO RECORDS FOUND FOR THIS SEARCH CONDITION.'


---


## 5. Credit Card Detail Unexpected Entry Handling
As a card operations operator, I want a credit card detail request that matches no recognised scenario to be rejected with a clear message so that I know the request could not be processed.

### Requirements

REQ-F-048: [Unwanted] If the key pressed is not PF3 and the program context is neither first entry (0) nor re-entry (1), then the system shall set the return message to 'UNEXPECTED DATA SCENARIO', display it to the operator and end the interaction.

REQ-F-049: [Event-driven] When the 'UNEXPECTED DATA SCENARIO' message is displayed, the system shall present it as plain text on a cleared screen.

REQ-F-050: [Ubiquitous] The system shall map the key pressed by the operator to a normalised key code, folding PF13 through PF24 onto PF1 through PF12, before routing the credit card detail request.

REQ-F-051: [Ubiquitous] The system shall allow only Enter and PF3 when routing a credit card detail request, and shall treat any other key as Enter.


### Open Questions

OQ-004: The routing decision depends on whether caller context was passed or must be reset, but the conditions under which the context is reset, and what value it is reset to, are not stated. How should a missing caller context be handled in the modernized system? — Owner: business analyst, Credit Card Record Management

OQ-005: The rule states that the interaction ends after the 'UNEXPECTED DATA SCENARIO' message is displayed, but does not state whether the operator is returned to a prior function, signed off, or left on the cleared message. What is the required post-message behavior? — Owner: product owner, Credit Card Record Management

OQ-006: The rule covers program context values other than first entry (0) and re-entry (1), but does not state how such values can arise. Should the modernized system treat this condition as an error to be logged or monitored, in addition to displaying the message? — Owner: application architecture team


---


## 6. Credit Card Detail Inquiry
As a card operations operator, I want to view the details of a credit card, either selected from the card list or found by entering an account and card number, so that I can see the card's embossed name, expiry and active status.

### Requirements

REQ-F-052: [Complex] While function key 3 was not pressed, when the card detail screen is entered for the first time from the card list function, the system shall use the account and card number passed from the card list as the search criteria, look up the card, and display the card detail screen.

REQ-F-053: [Complex] While function key 3 was not pressed and the caller is not the card list function, when the card detail screen is entered for the first time, the system shall display the card detail screen without looking up a card so that the operator can enter the account and card number.

REQ-F-054: [Complex] While function key 3 was not pressed, when the operator submits the card detail screen on a re-entry, the system shall validate the entered criteria and, when validation passes, look up the card and display its details on the card detail screen.

REQ-F-055: [Unwanted] If validation of the operator-entered criteria fails on a re-entry, then the system shall redisplay the card detail screen with the validation messages and shall not look up the card.

REQ-F-056: [Unwanted] If an input error remains unhandled after the decision on how to proceed, then the system shall display the card detail screen with the error message.

REQ-F-057: [Event-driven] When the operator presses function key 3, the system shall transfer control to the destination function named in the shared session context, passing the shared session context along, and end the card detail inquiry.

REQ-F-058: [Event-driven] When the operator enters an account number or card number of '*' or blank, the system shall treat that criterion as not supplied, and otherwise stage the entered value for validation, with input validity starting as OK.

REQ-F-059: [Event-driven] When both the account filter and the card filter are blank, the system shall set the return message to 'No input received'.

REQ-F-060: [Unwanted] If the account number is empty, spaces or all zeros, then the system shall flag an input error, flag the account filter as blank, set the message 'Account number not provided' when no other message is set, set the account in session context to zero, and end the account edit.

REQ-F-061: [Unwanted] If the supplied account number is not numeric, then the system shall flag an input error, flag the account filter as invalid, set the message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER' when no other message is set, set the account in session context to zero, and end the account edit.

REQ-F-062: [Event-driven] When the supplied account number is numeric, the system shall store it as the account in session context and mark the account filter valid.

REQ-F-063: [Unwanted] If the card number is empty, spaces or all zeros, then the system shall flag an input error, flag the card filter as blank, set the message 'Card number not provided' when no other message is set, set the card in session context to zero, and end the card edit.

REQ-F-064: [Unwanted] If the supplied card number is not numeric, then the system shall flag an input error, flag the card filter as invalid, set the message 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' when no other message is set, set the card in session context to zero, and end the card edit.

REQ-F-065: [Event-driven] When the supplied card number is numeric, the system shall store it as the card in session context and mark the card filter valid.

REQ-F-066: [Event-driven] When a card lookup is requested, the system shall read the card record from the card data file (CARDDAT) using only the card number as the key and, when the record is found, mark the details as found, set the information message to '   Displaying requested details', and make the card's embossed name, expiry and active status available for display.

REQ-F-067: [Unwanted] If no card record in the card data file matches the requested card number, then the system shall mark both the account filter and the card filter invalid and set the return message to 'Did not find cards for this search condition' when no other message is set.

REQ-F-068: [Unwanted] If no caller data exists when the card detail screen content is prepared, then the system shall set the information message to 'Please enter Account and Card Number'.

REQ-F-069: [Event-driven] When the card detail screen content is prepared and caller data exists, the system shall show the account number blank when the account in session context is 0 and as the entered account otherwise, and show the card number blank when the card in session context is 0 and as the entered card otherwise.

REQ-F-070: [Event-driven] When the card detail screen content is prepared and the card was found, the system shall show the card's embossed name, the expiry month and expiry year taken from the card expiration date, and the card's active status.

REQ-F-071: [Unwanted] If no information message is set (spaces or low-values) when the screen messages are prepared, then the system shall use the information message 'Please enter Account and Card Number'.

REQ-F-072: [Event-driven] When the screen messages are prepared, the system shall show the return or error message in the error message area and the information message in the information message area of the card detail screen.


### Open Questions

OQ-007: The card lookup uses only the card number as the key; the account-based key is disabled in the legacy logic, so a card is displayed even if the entered account does not own it. Should the modernized system verify that the card belongs to the entered account? — Owner: card operations business owner

OQ-008: No rule describes the outcome when reading the card data file fails for reasons other than "not found". What message and behavior are required for data store read errors? — Owner: application architecture team


---


## 7. Credit Card Detail Update
As a card operations operator, I want to look up a credit card by account and card number, edit its cardholder name, active status and expiry month and year, and save the changes after an explicit confirmation, so that card records stay accurate and changes made by someone else are not overwritten.

### Requirements

REQ-F-073: [Event-driven] When the card update screen is entered for the first time from the card list, or PF12 is pressed after arriving from the card list, the system shall mark the session as re-entry, treat both search filters as valid, retrieve the card by the account and card number passed by the card list, set the update state to details shown ('S'), display the screen and end the interaction.

REQ-F-074: [Event-driven] When the card update screen is entered fresh with no card details fetched, or is entered from the main menu without re-entry, the system shall clear the screen state, display the search screen so the operator can enter the account and card number, and end the interaction.

REQ-F-075: [Event-driven] When the previous update was committed ('C') or failed ('L' or 'F') and the operator did not arrive from the card list, the system shall clear the screen state, the validation flags, the selected account and the selected card number, reset the context to first entry, and display the search screen for a new search.

REQ-F-076: [Event-driven] When none of the navigation, fresh-entry or post-update situations apply, the system shall first capture and validate the operator's screen input, then decide the next update action from the current change state and the pressed key, and finally redisplay the card update screen with the result.

REQ-F-077: [Event-driven] When the operator submits the card update screen and the account number entry is an asterisk ('*') or blank, the system shall clear the account identifier and the updated account identifier so the account is treated as not supplied; otherwise the system shall stage the entered account number into both.

REQ-F-078: [Event-driven] When the operator submits the card update screen and the card number entry is an asterisk ('*') or blank, the system shall clear the card number and the updated card number so the card is treated as not supplied; otherwise the system shall stage the entered card number into both, for use as the key for the card lookup and the update.

REQ-F-079: [Event-driven] When the operator submits the card update screen and the cardholder name entry is an asterisk ('*') or blank, the system shall clear the updated cardholder name; otherwise the system shall stage the entered name as the updated cardholder name.

REQ-F-080: [Event-driven] When the operator submits the card update screen and the card active status entry is an asterisk ('*') or blank, the system shall clear the updated card active status; otherwise the system shall stage the entered status as the updated card active status.

REQ-F-081: [Event-driven] When the operator submits the card update screen, the system shall stage the entered expiry day as the updated expiration day exactly as entered, without applying the asterisk or blank convention.

REQ-F-082: [Event-driven] When the operator submits the card update screen and the expiry month entry is an asterisk ('*') or blank, the system shall clear the updated expiration month; otherwise the system shall stage the entered month as the updated expiration month.

REQ-F-083: [Event-driven] When the operator submits the card update screen and the expiry year entry is an asterisk ('*') or blank, the system shall clear the updated expiration year; otherwise the system shall stage the entered year as the updated expiration year.

REQ-F-084: [Event-driven] When input validation starts and the card details are not yet fetched, the system shall start with the input marked as passed, validate the account and card search keys, clear the new card data, and skip the remaining edits.

REQ-F-085: [Unwanted] If the card details are not yet fetched and both the account filter and the card filter are blank, then the system shall set the message 'No input received'.

REQ-F-086: [Unwanted] If the account number is empty, spaces or zero, then the system shall flag the input in error, mark the account filter blank, and set the message 'Account number not provided' when no message is pending.

REQ-F-087: [Unwanted] If the account number is not numeric, then the system shall flag the input in error, mark the account filter invalid, and set the message 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'; otherwise the system shall mark the account filter valid.

REQ-F-088: [Unwanted] If the card number is empty, spaces or zero, then the system shall flag the input in error, mark the card filter blank, set the message 'Card number not provided' when no message is pending, and zero the card number.

REQ-F-089: [Unwanted] If the card number is not numeric, then the system shall flag the input in error, mark the card filter invalid, set the message 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER', and clear the new card id; otherwise the system shall stage the card number and mark the card filter valid.

REQ-F-090: [Event-driven] When card details are not yet fetched or PF12 is pressed, and both the account filter and the card filter are valid, the system shall retrieve the card details and set the update state to details shown ('S') if the card is found, otherwise leave the update state unchanged.

REQ-F-091: [Event-driven] When the card is looked up, the system shall read the card master data store (CARDDAT) keyed by the card number, and shall mark the card as found when the read succeeds.

REQ-F-092: [Unwanted] If the card is not found in the card data file, then the system shall mark both search filters invalid and set the message 'Did not find cards for this search condition'.

REQ-F-093: [Unwanted] If the card read fails for any reason other than not found, then the system shall mark the account filter invalid when no message is pending and place in the return message a file error message built with the operation 'READ', the file name and the response codes.

REQ-F-094: [Event-driven] When the card is found, the system shall store as the original details the upper-cased embossed name, the expiry year from positions 1 through 4 of the stored expiration date, the expiry month from positions 6 through 7, the expiry day from positions 9 through 10, and the active status.

REQ-F-095: [Event-driven] When the card details have already been fetched and input is validated, the system shall treat the search keys as valid and the card as found, and compare the new card data with the original card data ignoring letter case.

REQ-F-096: [Unwanted] If the new card data equals the original card data ignoring letter case, then the system shall set the message 'No change detected with respect to values fetched.'.

REQ-F-097: [State-driven] While no change was detected, or the update state is awaiting confirmation ('N') or committed ('C'), the system shall mark all detail fields valid and skip the detailed edits.

REQ-F-098: [Event-driven] When the operator has changed the card data, the system shall set the update state to edit errors ('E'), validate the cardholder name, card active status, expiry month and expiry year, and set the update state to validated but not confirmed ('N') if no validation flagged an error, otherwise keep it at 'E'.

REQ-F-099: [Unwanted] If the cardholder name is empty, spaces or zeros, then the system shall flag the input in error, mark the name blank, and set the message 'Card name not provided'.

REQ-F-100: [Unwanted] If the cardholder name contains any character other than letters of the alphabet and spaces, then the system shall flag the input in error with the message 'Card name can only contain alphabets and spaces'; otherwise the system shall mark the name valid.

REQ-F-101: [Unwanted] If the card active status is empty, spaces or zero, or is any value other than 'Y' or 'N', then the system shall flag the input in error with the message 'Card Active Status must be Y or N' (marking the status blank when it is empty, spaces or zero); otherwise the system shall mark the status valid.

REQ-F-102: [Unwanted] If the expiry month is empty, spaces or zero, or is outside 1 through 12, then the system shall flag the input in error with the message 'Card expiry month must be between 1 and 12' (marking the month blank when it is empty, spaces or zero); otherwise the system shall mark the month valid.

REQ-F-103: [Unwanted] If the expiry year is empty, spaces or zero, or is outside 1950 through 2099, then the system shall flag the input in error with the message 'Invalid card expiry year' (marking the year blank when it is empty, spaces or zero); otherwise the system shall mark the year valid.

REQ-F-104: [Complex] While card details are shown ('S'), when the operator submits the screen, the system shall move the update state to awaiting confirmation ('N') if the input has no error and a change was detected, otherwise leave the update state as is.

REQ-F-105: [Complex] While the update state is changes not OK ('E'), when the operator submits the screen, the system shall make no further update decision.

REQ-F-106: [Complex] While changes are awaiting confirmation ('N'), when the operator presses PF5, the system shall save the changes to the card data file.

REQ-F-107: [Complex] While changes are awaiting confirmation ('N'), when the save completes, the system shall set the update state to lock error ('L') if the result is 'Could not lock record for update', update failed ('F') if the result is 'Update of record failed', details shown ('S') if the result is 'Record changed by some one else. Please review', and changes done ('C') in all other cases.

REQ-F-108: [Complex] While changes are awaiting confirmation ('N'), when the operator presses any key other than PF5, the system shall keep the update state unchanged and show the details again.

REQ-F-109: [State-driven] While the update state is committed ('C'), the system shall return the update state to details shown ('S') when deciding the next update action.

REQ-F-110: [Unwanted] If the update state is not any recognised update state, then the system shall end processing abnormally.

REQ-F-111: [Event-driven] When the save begins, the system shall read the card from the card data file for update, keyed by the entered card number.

REQ-F-112: [Unwanted] If the card record cannot be read and locked for update, then the system shall set the message 'Could not lock record for update' when no message is set yet and end the save without updating.

REQ-F-113: [Event-driven] When the card record has been locked, the system shall upper-case the stored embossed name and compare the stored CVV, name, expiry year (positions 1 through 4 of the stored expiration date), expiry month (positions 6 through 7), expiry day (positions 9 through 10) and active status with the originally fetched values.

REQ-F-114: [Unwanted] If any of the compared stored values differs from the originally fetched values, then the system shall set the message 'Record changed by some one else. Please review', refresh the original details from the stored record, and skip the update.

REQ-F-115: [Event-driven] When the locked card record has not been changed by anyone else, the system shall build the updated card record from the new card number, the account, the CVV converted to numeric, the new cardholder name, the new active status and an expiration date formatted as year '-' month '-' day from the new expiry fields, and rewrite it to the card data file.

REQ-F-116: [Unwanted] If the rewrite of the card record fails, then the system shall set the message 'Update of record failed'.

REQ-F-117: [Complex] While the screen is being prepared on re-entry, when the update state is details not fetched (low-values or spaces), the system shall clear the cardholder name, active status, expiry day, expiry month and expiry year shown on the screen so only the search keys are shown.

REQ-F-118: [Complex] While the screen is being prepared on re-entry, when the update state is details shown ('S'), the system shall display the original cardholder name, active status, expiry day, expiry month and expiry year as read from the card record.

REQ-F-119: [Complex] While the screen is being prepared on re-entry, when the update state is 'E', 'N', 'C', 'L' or 'F', the system shall display the user-entered cardholder name, active status, expiry month and expiry year, and display the original expiry day.

REQ-F-120: [Complex] While the screen is being prepared on re-entry, when the update state is not low-values, spaces, 'S', 'E', 'N', 'C', 'L' or 'F', the system shall display the original cardholder name, active status, expiry day, expiry month and expiry year.

REQ-F-121: [Event-driven] When the program context indicates a first entry into the card update function, the system shall set the information message to 'Please enter Account and Card Number', regardless of the update state.

REQ-F-122: [Complex] While the program context is not a first entry, when the update state shows the card details have not been retrieved (low-values or spaces), the system shall set the information message to 'Please enter Account and Card Number'.

REQ-F-123: [Event-driven] When the update state is details shown ('S') on a re-entry, the system shall set the information message to 'Details of selected card shown above'.

REQ-F-124: [Event-driven] When the update state is changes failed validation ('E') on a re-entry, the system shall set the information message to 'Update card details presented above.'.

REQ-F-125: [Event-driven] When the update state is validated but not confirmed ('N') on a re-entry, the system shall set the information message to 'Changes validated.Press F5 to save'.

REQ-F-126: [Event-driven] When the update state is changes confirmed and saved ('C') on a re-entry, the system shall set the information message to 'Changes committed to database'.

REQ-F-127: [Event-driven] When the update state is lock error ('L') or update failed ('F') on a re-entry, the system shall set the information message to 'Changes unsuccessful. Please try again'.

REQ-F-128: [Event-driven] When no earlier information message case applies and the information message is empty (spaces or low-values), the system shall set the information message to 'Please enter Account and Card Number'.

REQ-F-129: [Ubiquitous] The system shall show the selected information message in the screen's information message line and any pending error or return message in the screen's error message line.


### Non-Functional Requirements

REQ-N-001: [State-driven] While a confirmed card change is being saved, the system shall hold a lock on the card record in the card data file and apply the update only if the stored CVV, name, expiry year, month, day and active status still match the originally fetched values, so that changes made by someone else are not overwritten.


### Open Questions

OQ-009: The entered expiry day is staged as the updated expiration day and written into the saved expiration date, yet on redisplay after changes the original expiry day is shown because the day is described as not user-changeable; should the modernized system allow the expiry day to be edited? — Owner: card operations business owner

OQ-010: An unrecognised update state causes the legacy processing to end abnormally; what operator-facing behavior and recovery should the modernized system provide in this case? — Owner: application architecture team

OQ-011: When a concurrent change is detected the update state returns to details shown ('S') with refreshed original details, but the redisplayed values and message precedence for this case are not stated; should the operator see the refreshed stored values or their own entries? — Owner: card operations business owner


---


## 8. Credit Card Update Input Validation and Error Notification
As a card operations operator, I want my card changes captured, validated field by field and reported back with errors or a confirmation prompt, so that only correct cardholder name, status and expiry values proceed toward a confirmed save.

### Requirements

REQ-F-130: [Event-driven] When a card update request is received that is not a PF3 exit, not a return from or to the card list, and not a first entry, and the update state is neither completed ('C') nor failed ('L', 'F'), the system shall process the operator's screen inputs and then decide the next action based on the resulting update state.

REQ-F-131: [Event-driven] When the operator's screen inputs are processed, the system shall clear the new card details and rebuild them from the operator's entries for cardholder name, card status, expiry month, expiry year and expiry day.

REQ-F-132: [Event-driven] When the operator enters '*' or blank for the cardholder name, card status, expiry month or expiry year, the system shall mark that attribute as not supplied; otherwise the system shall stage the entered value as the new value for that attribute.

REQ-F-133: [Ubiquitous] The system shall copy the expiry day to the new card details exactly as entered, without applying the '*' or blank not-supplied convention.

REQ-F-134: [Ubiquitous] The system shall begin editing of the operator's card changes by assuming the input is valid.

REQ-F-135: [State-driven] While the card details have not yet been fetched, the system shall end editing immediately without further validation.

REQ-F-136: [Event-driven] When the new card data equals the originally fetched card data, ignoring letter case, the system shall set the message 'No change detected with respect to values fetched.' and end editing without further validation.

REQ-F-137: [State-driven] While the update state is changes validated but not confirmed ('N') or changes done ('C'), the system shall end editing without further validation.

REQ-F-138: [Event-driven] When the operator has changed the card data, the system shall first set the update state to edit errors ('E') and then validate the cardholder name, card status, expiry month and expiry year.

REQ-F-139: [Unwanted] If any of the cardholder name, card status, expiry month or expiry year validations flags an input error, then the system shall leave the update state as edit errors ('E').

REQ-F-140: [Event-driven] When none of the cardholder name, card status, expiry month or expiry year validations flags an input error, the system shall set the update state to changes validated but not confirmed ('N') so the operator can confirm the save.

REQ-F-141: [Unwanted] If the new cardholder name is not supplied (low-values, spaces or zeros), then the system shall flag an input error.

REQ-F-142: [Unwanted] If the new cardholder name contains any character other than letters (A-Z, a-z) and spaces, then the system shall flag an input error; a name consisting only of letters and spaces shall be accepted.

REQ-F-143: [Unwanted] If the new card status is not supplied (low-values, spaces or zeros), then the system shall flag an input error.

REQ-F-144: [Unwanted] If the new card status is a value other than 'Y' or 'N', then the system shall flag an input error.

REQ-F-145: [Unwanted] If the new expiry month is not supplied (low-values, spaces or zeros), then the system shall flag an input error.

REQ-F-146: [Unwanted] If the new expiry month, checked numerically, is not within 1 through 12, then the system shall flag an input error.

REQ-F-147: [Unwanted] If the new expiry year is not supplied (low-values, spaces or zeros), then the system shall flag an input error.

REQ-F-148: [Unwanted] If the new expiry year, checked numerically, is not within 1950 through 2099, then the system shall flag an input error.

REQ-F-149: [State-driven] While the update state is edit errors ('E') after input processing, the system shall take no update action so that the card details are shown again with the errors.

REQ-F-150: [State-driven] While the update state is changes validated but not confirmed ('N') and the operator has not pressed PF5, the system shall take no update action so that the card details are shown again.


### Open Questions

OQ-012: The cardholder name, card status, expiry month and expiry year are treated as not supplied when they contain zeros as well as low-values or spaces; should a value of zeros in the cardholder name continue to be treated as missing in the modernized system? — Owner: card operations business analyst

OQ-013: The expiry day is copied as entered and no rule describes any validation of it; should the modernized system validate the expiry day, or is it intentionally carried through unedited? — Owner: card operations business analyst

OQ-014: The routing condition excludes "a return from or to the card list"; the precise entry conditions that constitute this case (e.g., which keys or originating functions) are not stated and need confirmation. — Owner: application architecture team

OQ-015: No rule describes the system response when the card update flow meets an update state it does not recognise (the error notification this data path is named for); the required diagnostic content and handling need to be defined. — Owner: application architecture team


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
