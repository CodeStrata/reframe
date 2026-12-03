# Find a card to update (CCRM-C07)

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

## Screens and components

### Update card (S-CARD-UPDATE)

Change a card's name on card, status or expiry month/year and save it safely: find the card (or arrive with it from the list or details), edit, review the checked changes, then save; a change by someone else since loading is caught. Tab order: account number, card number, Find card, name, status, expiry month, expiry year, Review changes, Save changes, Discard changes.

Prototype: `ui-reference/index.html#/S-CARD-UPDATE`. Replaces the legacy screens CCRDUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Update card | page | Opened from the card list or card details it loads that card at once; opened from the navigation it shows an empty search and the prompt 'Please enter Account and Card Number' |  |  | CCRM-REQ-F-066, CCRM-REQ-F-067, CCRM-REQ-F-068, CCRM-REQ-F-069 |
| Find a card | form | Account number and card number submitted together; once the card is loaded both show read-only with a Change card action. Before a card is loaded only these two numbers are checked and any card values typed are ignored. |  |  | CCRM-REQ-F-070, CCRM-REQ-F-071 |
| Account number | text | Account number, 11 digits; focused when the screen opens empty | Required. Blank, '*' or all zeros: 'Account number not provided'. Not an 11-digit number: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. The field is marked invalid and focused; enter the 11-digit account number. |  | CCRM-REQ-F-073, CCRM-REQ-F-074 |
| Card number | text | Card number, 16 digits | Required. Blank, '*' or all zeros: 'Card number not provided'. Not a 16-digit number: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. The field is marked invalid; the summary shows the first failing message, account first; enter the 16-digit card number. |  | CCRM-REQ-F-075 |
| Find card | button | Looks the card up by card number and shows its details for editing, the name in upper case, with 'Details of selected card shown above' | Both blank: 'No input received'; enter the account number and card number. Card not on file: 'Did not find cards for this search condition', both fields marked invalid; check both numbers. Read failure: 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>'. |  | CCRM-REQ-F-072, CCRM-REQ-F-076, CCRM-REQ-F-077, CCRM-REQ-F-078, CCRM-REQ-F-079 |
| Card details | form | Editable once a card is loaded. Shows the stored values after a fetch and the user's entered values after a review or save attempt; the expiry day is kept unchanged and not shown. |  |  |  |
| Discard changes | button | Throws away unsaved edits and reloads the card as stored (legacy F12 Cancel) |  |  | CCRM-REQ-F-069 |
| Status message | message | One message region (status / alert) replacing the information and error lines: the message for the current step ('Please enter Account and Card Number', 'Details of selected card shown above', 'Update card details presented above.', 'Changes validated', 'Changes committed to database', 'Changes unsuccessful. Please try again') and any error; an unexpected state shows 'UNEXPECTED DATA SCENARIO' and offers to start again instead of ending the session. |  |  | CCRM-REQ-F-067, CCRM-REQ-F-068 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Update a card | link |  |  | S-CARD-UPDATE | CCRM-REQ-F-066 |

Also in its journeys, with nothing of this capability: Credit cards (S-CARD-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-075 Blank card details before fetch: session plumbing.
- CCRM-BR-076 Prompt for search keys before details retrieved: session plumbing.

## Data models

#### CSMSG02Y

File record of COCRDUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters |  |  |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters |  |  |  |
| ABEND-REASON |  | X(50) | text, 50 characters |  |  |  |
| ABEND-MSG |  | X(72) | text, 72 characters |  |  |  |

#### CVACT02Y

File record of COCRDUPC. Source: `app/cpy/CVACT02Y.cpy`.

Record `CARD-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| CARD-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| CARD-CVV-CD |  | 9(03) | unsigned integer, 3 digits (zoned decimal) |  |  |  |
| CARD-EMBOSSED-NAME |  | X(50) | text, 50 characters |  |  |  |
| CARD-EXPIRAION-DATE |  | X(10) | text, 10 characters |  |  |  |
| CARD-ACTIVE-STATUS |  | X(01) | text, 1 character |  |  |  |
| FILLER |  | X(59) | text, 59 characters |  |  |  |

- COCOM01Y (working storage of COCRDUPC): see data-contracts.md.
- COTTL01Y (working storage of COCRDUPC): see data-contracts.md.
- CSDAT01Y (working storage of COCRDUPC): see data-contracts.md.
- CSMSG01Y (working storage of COCRDUPC): see data-contracts.md.
- CSSTRPFY (working storage of COCRDUPC): see data-contracts.md.
- CSUSR01Y (working storage of COCRDUPC): see data-contracts.md.
- CVCRD01Y (working storage of COCRDUPC): see data-contracts.md.
- CVCUS01Y (working storage of COCRDUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-073 | Show empty search screen on fresh entry | formatting | WHEN the card update screen is started fresh (directly by transaction 'CCUP' or from the main menu 'COMEN01C' and not on a return), THE Card Update function SHALL clear its working state and show an empty search screen with the message 'Please enter Account and Card Number', then wait for input. | medium | app/cbl/COCRDUPC.cbl:388-394, app/cbl/COCRDUPC.cbl:502-511, app/cbl/COCRDUPC.cbl:1141-1142, app/cbl/COCRDUPC.cbl:162-163 |
| CCRM-BR-074 | Prompt for search keys on first entry | formatting | WHEN the card update screen is shown on a fresh entry (from the menu, or after a completed or failed save resets the search), THE Card Update screen SHALL show the information message 'Please enter Account and Card Number'. | medium | app/cbl/COCRDUPC.cbl:1140-1142, app/cbl/COCRDUPC.cbl:162-163, app/cbl/COCRDUPC.cbl:388-394, app/cbl/COCRDUPC.cbl:502-511 |
| CCRM-BR-075 | Blank card details before fetch | legacy interaction | WHEN the screen is redisplayed on re-entry and no card has been fetched yet, THE Card Update screen SHALL show the cardholder name, active status and expiry day, month and year as blank. | medium | app/cbl/COCRDUPC.cbl:1082-1106, app/cbl/COCRDUPC.cbl:278-280 |
| CCRM-BR-076 | Prompt for search keys before details retrieved | legacy interaction | WHEN the screen is redisplayed on re-entry and no card has been fetched yet, THE Card Update screen SHALL show the information message 'Please enter Account and Card Number'. | medium | app/cbl/COCRDUPC.cbl:1140-1144, app/cbl/COCRDUPC.cbl:162-163 |
| CCRM-BR-077 | Show card details when coming from card list | business rule | WHEN the card update screen is first entered from the card list ('COCRDLIC'), or PF12 is pressed after arriving from the card list, THE Card Update function SHALL look up the selected card by its card number, show its details for editing and wait for the user's next input. | medium | app/cbl/COCRDUPC.cbl:482-497, app/cbl/COCRDUPC.cbl:413-424, app/cbl/COCRDUPC.cbl:1343-1394, app/cbl/COCRDUPC.cbl:1376-1390 |
| CCRM-BR-078 | Interpret entered card number | design note | WHEN the user submits the card update screen, THE card update SHALL treat a card number entered as '*' or left blank as not supplied, and otherwise take the entered card number as both the search card number and the new card number. | medium | app/cbl/COCRDUPC.cbl:598-605, app/cbl/COCRDUPC.cbl:768-779 |
| CCRM-BR-079 | Interpret entered account number | design note | WHEN the operator submits the card update screen with the account number entered as '*' or left blank, THE Card Update program SHALL treat the account number as not supplied. | medium | app/cbl/COCRDUPC.cbl:589-596, app/cbl/COCRDUPC.cbl:721-735 |
| CCRM-BR-080 | Interpret entered account number | design note | WHEN the operator submits the card update screen with any other account number, THE Card Update program SHALL use the entered value as both the search account and the account for the update. | medium | app/cbl/COCRDUPC.cbl:589-596, app/cbl/COCRDUPC.cbl:721-735 |
| CCRM-BR-081 | Validate search keys before fetch | business rule | WHEN card details have not yet been fetched, THE Card Update input check SHALL validate only the account number and card number, discard any card detail values entered, and skip the card detail edits. | medium | app/cbl/COCRDUPC.cbl:641-665, app/cbl/COCRDUPC.cbl:185-186 |
| CCRM-BR-082 | Skip editing when nothing changed | design note | WHEN the card details have not yet been fetched, THE card update screen SHALL check only the account and card number search keys and ignore any card name, status or expiry entered. | high | app/cbl/COCRDUPC.cbl:187-188, app/cbl/COCRDUPC.cbl:641-693, app/cbl/COCRDUPC.cbl:971-977, app/cbl/COCRDUPC.cbl:1170-1197 |
| CCRM-BR-083 | Validate search keys before fetch | business rule | WHEN card details have not yet been fetched and both the account number and card number are blank, THE Card Update input check SHALL show the message 'No input received'. | medium | app/cbl/COCRDUPC.cbl:641-665, app/cbl/COCRDUPC.cbl:185-186 |
| CCRM-BR-084 | Validate account number search key | business rule | WHEN the user searches for a card to update and the account number is blank, '*' or all zeros, THE card update screen SHALL reject the search with 'Account number not provided', show '*' in the account field in red and not read the card. | high | app/cbl/COCRDUPC.cbl:177-186, app/cbl/COCRDUPC.cbl:589-605, app/cbl/COCRDUPC.cbl:645-661, app/cbl/COCRDUPC.cbl:721-800 |
| CCRM-BR-085 | Validate account number search key | business rule | WHEN the user searches for a card to update and the account number is supplied but is not 11 digits, THE card update screen SHALL reject the search with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER', highlight the account field in red and not read the card. | high | app/cbl/COCRDUPC.cbl:177-186, app/cbl/COCRDUPC.cbl:589-605, app/cbl/COCRDUPC.cbl:645-661, app/cbl/COCRDUPC.cbl:721-800 |
| CCRM-BR-086 | Validate card number search key | business rule | WHEN the user searches for a card to update and the card number is blank, '*' or all zeros, THE card update screen SHALL reject the search, showing 'Card number not provided' if no earlier message was set, with '*' in the card number field in red. | high | app/cbl/COCRDUPC.cbl:177-186, app/cbl/COCRDUPC.cbl:589-605, app/cbl/COCRDUPC.cbl:645-661, app/cbl/COCRDUPC.cbl:721-800 |
| CCRM-BR-087 | Look up card by card number | business rule | WHEN valid search keys are given, THE card update SHALL look up the card on the card master (CARDDAT) by card number only and, if the card is found, show its details with the name in upper case and the message 'Details of selected card shown above'. | high | app/cbl/COCRDUPC.cbl:1376-1412, app/cbl/COCRDUPC.cbl:1342-1366, app/cbl/COCRDUPC.cbl:133-150, app/cbl/COCRDUPC.cbl:953-965 |
| CCRM-BR-088 | Capture original card details | design note | WHEN the card is found on the card file, THE Card Update program SHALL keep as the original details the embossed name converted to upper case, the expiry year (characters 1-4), month (6-7) and day (9-10) of the expiry date, the active status and the CVV code. | medium | app/cbl/COCRDUPC.cbl:1343-1369 |
| CCRM-BR-089 | Look up card by card number | business rule | WHEN the card number is not on file, THE card update SHALL flag an input error, mark both the account and card number fields as invalid, show 'Did not find cards for this search condition' and keep asking for search keys. | high | app/cbl/COCRDUPC.cbl:1376-1412, app/cbl/COCRDUPC.cbl:1342-1366, app/cbl/COCRDUPC.cbl:133-150, app/cbl/COCRDUPC.cbl:953-965 |
| CCRM-BR-090 | Look up card by card number | error handling | WHEN reading the card file fails for any other reason, THE card update SHALL flag an input error and show 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>'. | high | app/cbl/COCRDUPC.cbl:1376-1412, app/cbl/COCRDUPC.cbl:1342-1366, app/cbl/COCRDUPC.cbl:133-150, app/cbl/COCRDUPC.cbl:953-965 |

### Worked examples

- CCRM-BR-073: coming from = 'COMEN01C'; returning to this screen = no → Empty screen with account and card number open for entry and 'Please enter Account and Card Number'
- CCRM-BR-074: Arrived from = Main menu option 5 'Credit Card Update' → Screen shows 'Please enter Account and Card Number'
- CCRM-BR-074: Previous result = 'Changes committed to database'; Key pressed = Enter → Search fields cleared and 'Please enter Account and Card Number' shown
- CCRM-BR-075: first entry = no; card fetched = no; account entered = 00000000001 → Account number shown, card name, status and expiry fields shown blank
- CCRM-BR-076: first entry = no; card fetched = no; account entered = abc → Information line reads 'Please enter Account and Card Number' alongside the account error
- CCRM-BR-077: coming from = 'COCRDLIC'; selected card number = 4111111111111111; first entry = yes → The card 4111111111111111 is read from the card file and its name, status and expiry are shown with 'Details of selected card shown above'
- CCRM-BR-077: coming from = 'COCRDLIC'; key pressed = PF12; card details already shown = yes → Any edits are dropped and the card is read again and redisplayed
- CCRM-BR-078: Card number entered = * → Card number treated as not supplied ('Card number not provided' if searching)
- CCRM-BR-078: Card number entered = 4000000000000002 → 4000000000000002 used as the search and new card number
- CCRM-BR-079: Account number entered = * → Account number treated as not supplied (later 'Account number not provided')
- CCRM-BR-081: Account number = 00000000001; Card number = 4111111111111111; Card name entered = ANY → Only account and card number checked; name ignored
- CCRM-BR-082: details fetched = no; account / card number = 00000000001 / 4111111111111111 → Only the search keys are checked; card data fields are cleared
- CCRM-BR-083: Account number = (blank); Card number = (blank) → Message 'No input received'
- CCRM-BR-084: account number = 00000000000; card number = 4111111111111111 → Rejected with 'Account number not provided'
- CCRM-BR-085: account number = 1234567890A; card number = 4111111111111111 → Rejected with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'; account field red; no card read
- CCRM-BR-086: account number = 00000000001; card number = (blank) → Rejected with 'Card number not provided'
- CCRM-BR-087: Account = 00000012345; Card number = 4000000000000002 (on file) → Card details shown; info line 'Details of selected card shown above'
- CCRM-BR-089: Account = 00000012345; Card number = 4000000000000002 (not on file) → 'Did not find cards for this search condition'; both key fields shown in red; no details shown

## Decision tables

#### Card update search: validation and lookup

| Account number | Card number | Card file read result | Search result | Rule |
|---|---|---|---|---|
| blank | blank | not read | 'No input received' | CCRM-BR-083 |
| blank, '*' or all zeros | any | not read | Reject with 'Account number not provided'; '*' in account field in red | CCRM-BR-084 |
| supplied, not 11 digits | any | not read | Reject with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'; account field red | CCRM-BR-085 |
| any | blank, '*' or all zeros | not read | Reject; 'Card number not provided' if no earlier message; '*' in card number field in red | CCRM-BR-086 |
| valid | valid | card found | Show details with name in upper case and 'Details of selected card shown above' | CCRM-BR-087 |
| valid | valid | not found | Input error; both fields invalid; 'Did not find cards for this search condition' | CCRM-BR-089 |
| valid | valid | other read failure | Input error; 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>' | CCRM-BR-090 |
| valid | supplied but not numeric or not the expected length | not read | **Gap:** No rule says how a supplied card number in the wrong format is checked or what message is shown. | |
| valid | valid | card found under a different account | **Gap:** The lookup is by card number only; no rule says whether a card whose account does not match the entered account number should be rejected. | |


## Design notes

- CCRM-BR-078: Normalise the card number input: '*' or blank becomes 'not supplied'. Otherwise the entered value is both the lookup key and the card number written on save. The card number is not editable as such, so it is effectively the record's key.
- CCRM-BR-079: Normalise the account number input: '*' or blank becomes 'not supplied' before validation.
- CCRM-BR-080: Any other account number entered is kept as both the search account and the account number written to the card on save. Hold it in the edit session.
- CCRM-BR-082: The edit workflow has a 'not yet fetched' state. In that state, validate only the search keys and drop any card field values in the request.
- CCRM-BR-088: On fetch, keep a snapshot of the card as found in the edit session, for optimistic concurrency at save: name (upper case), expiry year, month and day split from the stored date, active status and CVV. A version column or timestamp can replace the field-by-field comparison as long as it catches the same changes.

## Open questions

- SME-109: On the card update screen, should the operator be allowed to change the card's expiry day? (Card operations business owner) On CCRM-BR-078, CCRM-BR-074, CCRM-BR-088, CCRM-BR-080, CCRM-BR-083, CCRM-BR-077, CCRM-BR-075, CCRM-BR-073, CCRM-BR-076, CCRM-BR-090, CCRM-BR-085, CCRM-BR-086.
- SME-110: When the card update process reaches a state it does not recognise, what should the operator see, what diagnostic details should be recorded, and how should the system recover? (Application architecture) On CCRM-BR-078, CCRM-BR-074, CCRM-BR-088, CCRM-BR-080, CCRM-BR-083, CCRM-BR-077, CCRM-BR-075, CCRM-BR-073, CCRM-BR-076, CCRM-BR-090, CCRM-BR-082, CCRM-BR-085, CCRM-BR-086.
- SME-111: When a card update finds that someone else changed the card in the meantime, should the screen show the newly stored values or the operator's own entries? Which message should take priority? (Card operations business owner) On CCRM-BR-078, CCRM-BR-074, CCRM-BR-088, CCRM-BR-080, CCRM-BR-083, CCRM-BR-077, CCRM-BR-075, CCRM-BR-073, CCRM-BR-076, CCRM-BR-090, CCRM-BR-085, CCRM-BR-086.
- SME-112: On the card update screen, a cardholder name made up only of zeros is treated as 'not entered'. Should it still be treated that way? (Card operations business analyst) On CCRM-BR-082.
- SME-113: Should the expiry day entered on the card update screen be validated, or is it meant to be carried through without any checks? (Card operations business analyst) On CCRM-BR-082.
- SME-114: On the card update screen, exactly which situations count as 'returning from or going to the card list' (which keys or originating screens)? (Application architecture) On CCRM-BR-082.
- DEF-050: Is this intended? The account number does not take part in the lookup (the line that would add it to the key is commented out), so a card that belongs to a different account is still found and shown for update. (Subject-matter expert) On CCRM-BR-089, CCRM-BR-090.
- DEF-051: Confirm this is deliberate: Because the comparison ignores case, a change that only alters the case of the embossed name (e.g. 'John Smith' to 'JOHN SMITH') is reported as no change and cannot be saved. (Subject-matter expert) On CCRM-BR-082.
- DEF-052: Is this intended? An all-zero account number is reported as 'Account number not provided' instead of the defined but never-used message 'Account number must be a non zero 11 digit number', and the defined 'Card number if supplied must be a 16 digit number' message is also never used. (Subject-matter expert) On CCRM-BR-085, CCRM-BR-086.
- DEF-144: Is this intended? The program sets the 'details shown' state whether or not the card was found, so a card number that is not on file still gets the message 'Details of selected card shown above' along with the not-found error. The account from the list is not used in the lookup. (Subject-matter expert) On CCRM-BR-077.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (18 in all).
