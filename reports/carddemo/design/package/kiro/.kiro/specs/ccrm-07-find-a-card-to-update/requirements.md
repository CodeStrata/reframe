# Requirements: Find a card to update (CCRM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Credit Card Record Management · Credit Card Record Management · runs as online · risk medium

## Introduction

Card operations users find the card they want to change, either by account and card number or by opening it from the card list, and get its current details ready for editing. The lookup must reject missing or malformed numbers with a clear message, and must report a card that is not on file or a card store that cannot be read. It must capture the card's details exactly as found, so a later save can detect changes made by someone else.

**User story:** As a card operations user, I want to find the card I want to change by its account and card number, or open one selected from the card list, so that its current details are ready for editing.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C07-N-01**: When the card update screen is opened fresh, or after a save has completed or failed, the system shall show an empty search with the message 'Please enter Account and Card Number' and blank card details. (restates CCRM-REQ-F-066, CCRM-REQ-F-067, CCRM-REQ-F-068)
- **CCRM-C07-N-02**: When the user opens a card for update from the card list, the system shall look up that card at once and show its details for editing. (restates CCRM-REQ-F-069)
- **CCRM-C07-N-03**: Until a card has been found, the system shall act only on the account and card number entered, ignoring any name, status or expiry typed. It shall treat '*' or blank as not supplied, and show 'No input received' when both are blank. (restates CCRM-REQ-F-070, CCRM-REQ-F-071, CCRM-REQ-F-072)
- **CCRM-C07-N-04**: The system shall reject the search without looking up the card when the account number is blank, '*' or all zeros ('Account number not provided'), or not 11 digits ('ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'), and shall highlight the account field. (restates CCRM-REQ-F-073, CCRM-REQ-F-074)
- **CCRM-C07-N-05**: The system shall reject the search when the card number is blank, '*' or all zeros, showing 'Card number not provided' if no earlier message was set, and shall highlight the card number field. (restates CCRM-REQ-F-075)
- **CCRM-C07-N-06**: When the search keys are valid, the system shall find the card by card number and show its details, name in upper case, with the message 'Details of selected card shown above'. It shall remember the name, expiry date, active status and CVV as found, so later changes by others can be detected. (restates CCRM-REQ-F-076, CCRM-REQ-F-077)
- **CCRM-C07-N-07**: If the card is not on file, the system shall mark both numbers as invalid, show 'Did not find cards for this search condition' and keep asking for search keys. (restates CCRM-REQ-F-078)
- **CCRM-C07-N-08**: If the card store cannot be read for any other reason, the system shall reject the search and report 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>' with the codes returned. (restates CCRM-REQ-F-079)

## Requirements

### Requirement 1: CCRM-REQ-F-066 (formatting)

**Business need (CCRM-C07-N-01):** When the card update screen is opened fresh, or after a save has completed or failed, the system shall show an empty search with the message 'Please enter Account and Card Number' and blank card details.

**As built today:** When the card update screen is started fresh (directly by transaction 'CCUP' or from the main menu 'COMEN01C' and not on a return), the system shall clear its working state and show an empty search screen with the message 'Please enter Account and Card Number', then wait for input.

#### Acceptance criteria

1. When the card update screen is started fresh (directly by transaction 'CCUP' or from the main menu 'COMEN01C' and not on a return), the system shall clear its working state and show an empty search screen with the message 'Please enter Account and Card Number', then wait for input. (rules CCRM-BR-073)
2. GIVEN coming from: 'COMEN01C'; returning to this screen: no WHEN the Card Update function processes these inputs THEN Empty screen with account and card number open for entry and 'Please enter Account and Card Number' (CCRM-C07-AC-01; CCRM-BR-073) *Legacy interaction: clear, enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: CCRM-REQ-F-067 (formatting)

**Business need (CCRM-C07-N-01):** When the card update screen is opened fresh, or after a save has completed or failed, the system shall show an empty search with the message 'Please enter Account and Card Number' and blank card details.

**As built today:** When the card update screen is shown on a fresh entry (from the menu, or after a completed or failed save resets the search), the system shall show the information message 'Please enter Account and Card Number'.

#### Acceptance criteria

1. When the card update screen is shown on a fresh entry (from the menu, or after a completed or failed save resets the search), the system shall show the information message 'Please enter Account and Card Number'. (rules CCRM-BR-074)
2. GIVEN Arrived from: Main menu option 5 'Credit Card Update' WHEN the Card Update screen processes these inputs THEN Screen shows 'Please enter Account and Card Number' (CCRM-C07-AC-02; CCRM-BR-074) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Previous result: 'Changes committed to database'; Key pressed: Enter WHEN the Card Update screen processes these inputs THEN Search fields cleared and 'Please enter Account and Card Number' shown (CCRM-C07-AC-03; CCRM-BR-074) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: CCRM-REQ-F-068 (legacy interaction)

**Business need (CCRM-C07-N-01):** When the card update screen is opened fresh, or after a save has completed or failed, the system shall show an empty search with the message 'Please enter Account and Card Number' and blank card details.

**As built today:** While no card has been fetched yet, when the card update screen is redisplayed on re-entry, the system shall show the information message 'Please enter Account and Card Number' and show the cardholder name, active status and expiry day, month and year as blank.

#### Acceptance criteria

1. While no card has been fetched yet, when the card update screen is redisplayed on re-entry, the system shall show the information message 'Please enter Account and Card Number' and show the cardholder name, active status and expiry day, month and year as blank. (rules CCRM-BR-075, CCRM-BR-076)

### Requirement 4: CCRM-REQ-F-069 (business rule)

**Business need (CCRM-C07-N-02):** When the user opens a card for update from the card list, the system shall look up that card at once and show its details for editing.

**As built today:** When the card update screen is first entered from the card list ('COCRDLIC'), or PF12 is pressed after arriving from the card list, the system shall look up the selected card by its card number, show its details for editing and wait for the user's next input.

#### Acceptance criteria

1. When the card update screen is first entered from the card list ('COCRDLIC'), or PF12 is pressed after arriving from the card list, the system shall look up the selected card by its card number, show its details for editing and wait for the user's next input. (rules CCRM-BR-077)
2. GIVEN coming from: 'COCRDLIC'; selected card number: 4111111111111111; first entry: yes WHEN the Card Update function processes these inputs THEN The card 4111111111111111 is read from the card file and its name, status and expiry are shown with 'Details of selected card shown above' (CCRM-C07-AC-04; CCRM-BR-077) *Legacy interaction: PF12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN coming from: 'COCRDLIC'; key pressed: PF12; card details already shown: yes WHEN the Card Update function processes these inputs THEN Any edits are dropped and the card is read again and redisplayed (CCRM-C07-AC-05; CCRM-BR-077) *Legacy interaction: PF12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: CCRM-REQ-F-070 (design note)

**Business need (CCRM-C07-N-03):** Until a card has been found, the system shall act only on the account and card number entered, ignoring any name, status or expiry typed. It shall treat '*' or blank as not supplied, and show 'No input received' when both are blank.

**As built today:** When the user submits the card update screen, the system shall treat an account number or card number entered as '*' or left blank as not supplied, and otherwise use the entered account number as both the search account and the account for the update and the entered card number as both the search card number and the new card number.

#### Acceptance criteria

1. When the user submits the card update screen, the system shall treat an account number or card number entered as '*' or left blank as not supplied, and otherwise use the entered account number as both the search account and the account for the update and the entered card number as both the search card number and the new card number. (rules CCRM-BR-078, CCRM-BR-079, CCRM-BR-080)
2. GIVEN Card number entered: * WHEN the card update processes these inputs THEN Card number treated as not supplied ('Card number not provided' if searching) (CCRM-C07-AC-06; CCRM-BR-078)
3. GIVEN Card number entered: 4000000000000002 WHEN the card update processes these inputs THEN 4000000000000002 used as the search and new card number (CCRM-C07-AC-07; CCRM-BR-078)
4. GIVEN Account number entered: * WHEN the Card Update program processes these inputs THEN Account number treated as not supplied (later 'Account number not provided') (CCRM-C07-AC-08; CCRM-BR-079)

### Requirement 6: CCRM-REQ-F-071 (business rule)

**Business need (CCRM-C07-N-03):** Until a card has been found, the system shall act only on the account and card number entered, ignoring any name, status or expiry typed. It shall treat '*' or blank as not supplied, and show 'No input received' when both are blank.

**As built today:** While card details have not yet been fetched, the system shall validate only the account number and card number, discard any card name, status or expiry values entered, and skip the card detail edits.

#### Acceptance criteria

1. While card details have not yet been fetched, the system shall validate only the account number and card number, discard any card name, status or expiry values entered, and skip the card detail edits. (rules CCRM-BR-081, CCRM-BR-082)
2. GIVEN Account number: 00000000001; Card number: 4111111111111111; Card name entered: ANY WHEN the Card Update input check processes these inputs THEN Only account and card number checked; name ignored (CCRM-C07-AC-09; CCRM-BR-081)
3. GIVEN details fetched: no; account / card number: 00000000001 / 4111111111111111 WHEN the card update screen processes these inputs THEN Only the search keys are checked; card data fields are cleared (CCRM-C07-AC-10; CCRM-BR-082)

### Requirement 7: CCRM-REQ-F-072 (business rule)

**Business need (CCRM-C07-N-03):** Until a card has been found, the system shall act only on the account and card number entered, ignoring any name, status or expiry typed. It shall treat '*' or blank as not supplied, and show 'No input received' when both are blank.

**As built today:** While card details have not yet been fetched, when both the account number and card number are blank, the system shall show the message 'No input received'.

#### Acceptance criteria

1. While card details have not yet been fetched, when both the account number and card number are blank, the system shall show the message 'No input received'. (rules CCRM-BR-083)
2. GIVEN Account number: (blank); Card number: (blank) WHEN the Card Update input check processes these inputs THEN Message 'No input received' (CCRM-C07-AC-11; CCRM-BR-083)

### Requirement 8: CCRM-REQ-F-073 (business rule)

**Business need (CCRM-C07-N-04):** The system shall reject the search without looking up the card when the account number is blank, '*' or all zeros ('Account number not provided'), or not 11 digits ('ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'), and shall highlight the account field.

**As built today:** If the user searches for a card to update and the account number is blank, '*' or all zeros, then the system shall reject the search with 'Account number not provided', show '*' in the account field in red and not read the card.

#### Acceptance criteria

1. If the user searches for a card to update and the account number is blank, '*' or all zeros, then the system shall reject the search with 'Account number not provided', show '*' in the account field in red and not read the card. (rules CCRM-BR-084)
2. GIVEN account number: 00000000000; card number: 4111111111111111 WHEN the card update screen processes these inputs THEN Rejected with 'Account number not provided' (CCRM-C07-AC-12; CCRM-BR-084)

### Requirement 9: CCRM-REQ-F-074 (business rule)

**Business need (CCRM-C07-N-04):** The system shall reject the search without looking up the card when the account number is blank, '*' or all zeros ('Account number not provided'), or not 11 digits ('ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'), and shall highlight the account field.

**As built today:** If the user searches for a card to update and the account number is supplied but is not 11 digits, then the system shall reject the search with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER', highlight the account field in red and not read the card.

#### Acceptance criteria

1. If the user searches for a card to update and the account number is supplied but is not 11 digits, then the system shall reject the search with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER', highlight the account field in red and not read the card. (rules CCRM-BR-085)
2. GIVEN account number: 1234567890A; card number: 4111111111111111 WHEN the card update screen processes these inputs THEN Rejected with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'; account field red; no card read (CCRM-C07-AC-13; CCRM-BR-085)

### Requirement 10: CCRM-REQ-F-075 (business rule)

**Business need (CCRM-C07-N-05):** The system shall reject the search when the card number is blank, '*' or all zeros, showing 'Card number not provided' if no earlier message was set, and shall highlight the card number field.

**As built today:** If the user searches for a card to update and the card number is blank, '*' or all zeros, then the system shall reject the search, showing 'Card number not provided' if no earlier message was set, with '*' in the card number field in red.

#### Acceptance criteria

1. If the user searches for a card to update and the card number is blank, '*' or all zeros, then the system shall reject the search, showing 'Card number not provided' if no earlier message was set, with '*' in the card number field in red. (rules CCRM-BR-086)
2. GIVEN account number: 00000000001; card number: (blank) WHEN the card update screen processes these inputs THEN Rejected with 'Card number not provided' (CCRM-C07-AC-14; CCRM-BR-086)

### Requirement 11: CCRM-REQ-F-076 (business rule)

**Business need (CCRM-C07-N-06):** When the search keys are valid, the system shall find the card by card number and show its details, name in upper case, with the message 'Details of selected card shown above'. It shall remember the name, expiry date, active status and CVV as found, so later changes by others can be detected.

**As built today:** When valid search keys are given, the system shall look up the card on the card master (CARDDAT) by card number only and, if the card is found, show its details with the name in upper case and the message 'Details of selected card shown above'.

#### Acceptance criteria

1. When valid search keys are given, the system shall look up the card on the card master (CARDDAT) by card number only and, if the card is found, show its details with the name in upper case and the message 'Details of selected card shown above'. (rules CCRM-BR-087)
2. GIVEN Account: 00000012345; Card number: 4000000000000002 (on file) WHEN the card update processes these inputs THEN Card details shown; info line 'Details of selected card shown above' (CCRM-C07-AC-15; CCRM-BR-087)

### Requirement 12: CCRM-REQ-F-077 (design note)

**Business need (CCRM-C07-N-06):** When the search keys are valid, the system shall find the card by card number and show its details, name in upper case, with the message 'Details of selected card shown above'. It shall remember the name, expiry date, active status and CVV as found, so later changes by others can be detected.

**As built today:** When the card is found on the card file, the system shall keep as the original details the embossed name converted to upper case, the expiry year (characters 1-4), month (6-7) and day (9-10) of the expiry date, the active status and the CVV code.

#### Acceptance criteria

1. When the card is found on the card file, the system shall keep as the original details the embossed name converted to upper case, the expiry year (characters 1-4), month (6-7) and day (9-10) of the expiry date, the active status and the CVV code. (rules CCRM-BR-088)
2. GIVEN Card 4111111111111111 is stored with embossed name 'john smith', expiry date '2027-09-30', active status 'Y' and CVV '123' WHEN The user searches with a valid account number and card number 4111111111111111 and the card is found THEN The original details kept for the card are name 'JOHN SMITH', expiry year '2027', expiry month '09', expiry day '30', active status 'Y' and CVV '123' (CCRM-C07-AC-17; CCRM-BR-088)

### Requirement 13: CCRM-REQ-F-078 (business rule)

**Business need (CCRM-C07-N-07):** If the card is not on file, the system shall mark both numbers as invalid, show 'Did not find cards for this search condition' and keep asking for search keys.

**As built today:** If the card number is not on file, then the system shall flag an input error, mark both the account and card number fields as invalid, show 'Did not find cards for this search condition' and keep asking for search keys.

#### Acceptance criteria

1. If the card number is not on file, then the system shall flag an input error, mark both the account and card number fields as invalid, show 'Did not find cards for this search condition' and keep asking for search keys. (rules CCRM-BR-089)
2. GIVEN Account: 00000012345; Card number: 4000000000000002 (not on file) WHEN the card update processes these inputs THEN 'Did not find cards for this search condition'; both key fields shown in red; no details shown (CCRM-C07-AC-16; CCRM-BR-089)

### Requirement 14: CCRM-REQ-F-079 (error handling)

**Business need (CCRM-C07-N-08):** If the card store cannot be read for any other reason, the system shall reject the search and report 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>' with the codes returned.

**As built today:** If reading the card file fails for any reason other than not found, then the system shall flag an input error and show 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>'.

#### Acceptance criteria

1. If reading the card file fails for any reason other than not found, then the system shall flag an input error and show 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>'. (rules CCRM-BR-090)
2. GIVEN The card update search has a valid account number and card number 4111111111111111, and reading the card store fails with a response other than not found WHEN The user submits the search THEN The search is flagged as an input error, no card details are shown for editing, and the message 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>' shows the response codes returned by the read (CCRM-C07-AC-18; CCRM-BR-090)
