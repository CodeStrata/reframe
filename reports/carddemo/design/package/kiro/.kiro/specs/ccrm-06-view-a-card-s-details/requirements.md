# Requirements: View a card's details (CCRM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Credit Card Record Management · Credit Card Record Management · runs as online · risk medium

## Introduction

Card operations users see a card's details, either opened directly from the card list or looked up by account and card number. The screen must tell the user clearly when nothing was entered, when no card matches, or when the card store could not be read. It must return the user to where they came from, or to the main menu.

**User story:** As a card operations user, I want to look up a credit card by its account and card number, or open one selected from the card list, so that I can see the card's details.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C06-N-01**: When the user opens a card from the card list, the system shall show that card's details at once, with its account and card numbers fixed on screen. (restates CCRM-REQ-F-056)
- **CCRM-C06-N-02**: When the card detail screen is opened from anywhere other than the card list, the system shall show an empty search with the prompt 'Please enter Account and Card Number'. (restates CCRM-REQ-F-057)
- **CCRM-C06-N-03**: The system shall treat each submission on the card detail screen as a continuation of the same inquiry: it validates the account and card number and either shows the error or looks up the card. A submission that belongs to no known inquiry shall be ended with 'UNEXPECTED DATA SCENARIO'. (restates CCRM-REQ-F-058, CCRM-REQ-F-064, CCRM-REQ-N-002)
- **CCRM-C06-N-04**: The system shall treat any action on the card detail screen other than exit as a search. (restates CCRM-REQ-F-059)
- **CCRM-C06-N-05**: If neither an account number nor a card number is entered, the system shall not search, shall highlight both fields and shall show 'No input received'. (restates CCRM-REQ-F-060)
- **CCRM-C06-N-06**: When the card is found, the system shall show its details with the message 'Displaying requested details'. (restates CCRM-REQ-F-061)
- **CCRM-C06-N-07**: If no card with the entered number exists, the system shall highlight both fields and show 'Did not find cards for this search condition' unless a message is already set. (restates CCRM-REQ-F-062)
- **CCRM-C06-N-08**: If the card store cannot be read for any reason other than not found, the system shall reject the search, highlight the account field and report 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>' with the codes returned. (restates CCRM-REQ-F-063)
- **CCRM-C06-N-09**: When the user exits the card detail screen, the system shall return to the screen the user came from, or to the main menu when there is none, opened fresh, with the user treated as a regular user. (restates CCRM-REQ-F-065, CCRM-REQ-N-003)

## Requirements

### Requirement 1: CCRM-REQ-F-056 (business rule)

**Business need (CCRM-C06-N-01):** When the user opens a card from the card list, the system shall show that card's details at once, with its account and card numbers fixed on screen.

**As built today:** When the card detail screen is first entered from the card list (COCRDLIC) and PF3 was not pressed, the system shall use the account and card number selected in the list, look up the card at once and display its details, with the account and card fields protected and shown in the default colour.

#### Acceptance criteria

1. When the card detail screen is first entered from the card list (COCRDLIC) and PF3 was not pressed, the system shall use the account and card number selected in the list, look up the card at once and display its details, with the account and card fields protected and shown in the default colour. (rules CCRM-BR-061)
2. GIVEN Coming from: card list 'COCRDLIC'; Selected account: 00000012345; Selected card: 4111111111111111 WHEN the Card Detail Inquiry processes these inputs THEN The card is looked up and its details are shown; the account and card fields cannot be changed. (CCRM-C06-AC-01; CCRM-BR-061) *Legacy interaction: PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: CCRM-REQ-F-057 (formatting)

**Business need (CCRM-C06-N-02):** When the card detail screen is opened from anywhere other than the card list, the system shall show an empty search with the prompt 'Please enter Account and Card Number'.

**As built today:** When the card detail screen is first entered from anywhere other than the card list (such as the main menu, or with no session data) and PF3 was not pressed, the system shall display the screen without looking up a card, with the prompt 'Please enter Account and Card Number'.

#### Acceptance criteria

1. When the card detail screen is first entered from anywhere other than the card list (such as the main menu, or with no session data) and PF3 was not pressed, the system shall display the screen without looking up a card, with the prompt 'Please enter Account and Card Number'. (rules CCRM-BR-062)
2. GIVEN Coming from: main menu 'COMEN01C' WHEN the Card Detail Inquiry processes these inputs THEN Empty search screen with 'Please enter Account and Card Number'. (CCRM-C06-AC-02; CCRM-BR-062) *Legacy interaction: PF3, enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: CCRM-REQ-F-058 (legacy interaction)

**Business need (CCRM-C06-N-03):** The system shall treat each submission on the card detail screen as a continuation of the same inquiry: it validates the account and card number and either shows the error or looks up the card. A submission that belongs to no known inquiry shall be ended with 'UNEXPECTED DATA SCENARIO'.

**As built today:** When the operator submits the card detail screen with any key other than PF3, the system shall validate the entered account and card number, redisplay the screen with the error when validation fails, and otherwise look up the card and display its details.

#### Acceptance criteria

1. When the operator submits the card detail screen with any key other than PF3, the system shall validate the entered account and card number, redisplay the screen with the error when validation fails, and otherwise look up the card and display its details. (rules CCRM-BR-063)

### Requirement 4: CCRM-REQ-F-059 (design note)

**Business need (CCRM-C06-N-04):** The system shall treat any action on the card detail screen other than exit as a search.

**As built today:** When the user presses any key other than Enter, PF3 or PF15 on the card detail screen, the system shall treat it as Enter.

#### Acceptance criteria

1. When the user presses any key other than Enter, PF3 or PF15 on the card detail screen, the system shall treat it as Enter. (rules CCRM-BR-064)
2. GIVEN Key pressed: PF7 WHEN the Card Detail Inquiry processes these inputs THEN The screen is processed as if Enter had been pressed. (CCRM-C06-AC-03; CCRM-BR-064) *Legacy interaction: Enter, PF3, PF15. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: CCRM-REQ-F-060 (business rule)

**Business need (CCRM-C06-N-05):** If neither an account number nor a card number is entered, the system shall not search, shall highlight both fields and shall show 'No input received'.

**As built today:** If the user submits the card detail screen with both the account and card fields blank, '*' or zero, then the system shall reject the search without reading the card file, show '*' in red in both fields and give the message 'No input received', replacing any earlier message.

#### Acceptance criteria

1. If the user submits the card detail screen with both the account and card fields blank, '*' or zero, then the system shall reject the search without reading the card file, show '*' in red in both fields and give the message 'No input received', replacing any earlier message. (rules CCRM-BR-065)
2. GIVEN Account number: (blank); Card number: * WHEN the card detail screen processes these inputs THEN No lookup; both fields show '*' in red; message 'No input received'. (CCRM-C06-AC-04; CCRM-BR-065)
3. GIVEN Account number: 00000000000; Card number: (blank) WHEN the card detail screen processes these inputs THEN Zero counts as blank: message 'No input received'. (CCRM-C06-AC-05; CCRM-BR-065)

### Requirement 6: CCRM-REQ-F-061 (formatting)

**Business need (CCRM-C06-N-06):** When the card is found, the system shall show its details with the message 'Displaying requested details'.

**As built today:** When the card is found, the system shall show its details on the card detail screen with the message 'Displaying requested details'.

#### Acceptance criteria

1. When the card is found, the system shall show its details on the card detail screen with the message 'Displaying requested details'. (rules CCRM-BR-066)
2. GIVEN Card number: 4111111111111111 (on file) WHEN the card detail screen processes these inputs THEN Card details are shown with 'Displaying requested details'. (CCRM-C06-AC-06; CCRM-BR-066)

### Requirement 7: CCRM-REQ-F-062 (business rule)

**Business need (CCRM-C06-N-07):** If no card with the entered number exists, the system shall highlight both fields and show 'Did not find cards for this search condition' unless a message is already set.

**As built today:** If no card with the entered number exists, then the system shall reject the search, show both the account and card fields in red and give the message 'Did not find cards for this search condition' unless a message is already set.

#### Acceptance criteria

1. If no card with the entered number exists, then the system shall reject the search, show both the account and card fields in red and give the message 'Did not find cards for this search condition' unless a message is already set. (rules CCRM-BR-067)
2. GIVEN Account number: 00000000001; Card number: 4999999999999999 (not on file) WHEN the card detail screen processes these inputs THEN Both fields red; message 'Did not find cards for this search condition'. (CCRM-C06-AC-07; CCRM-BR-067)

### Requirement 8: CCRM-REQ-F-063 (error handling)

**Business need (CCRM-C06-N-08):** If the card store cannot be read for any reason other than not found, the system shall reject the search, highlight the account field and report 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>' with the codes returned.

**As built today:** If the card file read fails for any reason other than not found, then the system shall reject the search, show the account field in red and give the message 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>'.

#### Acceptance criteria

1. If the card file read fails for any reason other than not found, then the system shall reject the search, show the account field in red and give the message 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>'. (rules CCRM-BR-068)
2. GIVEN The card detail screen has account 00000000001 and card 4111111111111111 entered, and reading the card store for that card fails with a response other than not found WHEN The user presses Enter THEN No card details are shown, the account field is shown in red, and the error line reads 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>' with the two response codes returned by the read (CCRM-C06-AC-10; CCRM-BR-068)

### Requirement 9: CCRM-REQ-F-064 (legacy interaction)

**Business need (CCRM-C06-N-03):** The system shall treat each submission on the card detail screen as a continuation of the same inquiry: it validates the account and card number and either shows the error or looks up the card. A submission that belongs to no known inquiry shall be ended with 'UNEXPECTED DATA SCENARIO'.

**As built today:** If a key other than PF3 is pressed and the session is neither a first entry nor a re-entry, then the system shall show the plain-text message 'UNEXPECTED DATA SCENARIO' and end the conversation.

#### Acceptance criteria

1. If a key other than PF3 is pressed and the session is neither a first entry nor a re-entry, then the system shall show the plain-text message 'UNEXPECTED DATA SCENARIO' and end the conversation. (rules CCRM-BR-069)

### Requirement 10: CCRM-REQ-N-002 (design note)

**Business need (CCRM-C06-N-03):** The system shall treat each submission on the card detail screen as a continuation of the same inquiry: it validates the account and card number and either shows the error or looks up the card. A submission that belongs to no known inquiry shall be ended with 'UNEXPECTED DATA SCENARIO'.

**As built today:** The system shall, every time it displays the card detail screen, mark the session so the next submission is handled as a re-entry and return control to the terminal under transaction 'CCDL'.

#### Acceptance criteria

1. The system shall, every time it displays the card detail screen, mark the session so the next submission is handled as a re-entry and return control to the terminal under transaction 'CCDL'. (rules CCRM-BR-070)
2. GIVEN Screen displayed: card details WHEN the Card Detail Inquiry processes these inputs THEN The next key the operator presses starts transaction 'CCDL' and is treated as a re-entry. (CCRM-C06-AC-08; CCRM-BR-070)

### Requirement 11: CCRM-REQ-F-065 (legacy interaction)

**Business need (CCRM-C06-N-09):** When the user exits the card detail screen, the system shall return to the screen the user came from, or to the main menu when there is none, opened fresh, with the user treated as a regular user.

**As built today:** When the user presses PF3 (or PF15) on the card detail screen, the system shall return control to the program that called it, or to the main menu program 'COMEN01C' (transaction 'CM00') when no calling program or transaction is recorded.

#### Acceptance criteria

1. When the user presses PF3 (or PF15) on the card detail screen, the system shall return control to the program that called it, or to the main menu program 'COMEN01C' (transaction 'CM00') when no calling program or transaction is recorded. (rules CCRM-BR-071)

### Requirement 12: CCRM-REQ-N-003 (design note)

**Business need (CCRM-C06-N-09):** When the user exits the card detail screen, the system shall return to the screen the user came from, or to the main menu when there is none, opened fresh, with the user treated as a regular user.

**As built today:** When control is returned on PF3, the system shall record the card detail inquiry ('COCRDSLC', transaction 'CCDL', screen 'COCRDSL'/'CCRDSLA') as the previous program, set the user type to 'U' (regular user) and mark the next program as being entered fresh.

#### Acceptance criteria

1. When control is returned on PF3, the system shall record the card detail inquiry ('COCRDSLC', transaction 'CCDL', screen 'COCRDSL'/'CCRDSLA') as the previous program, set the user type to 'U' (regular user) and mark the next program as being entered fresh. (rules CCRM-BR-072)
2. GIVEN Key pressed: PF3 WHEN the Card Detail Inquiry processes these inputs THEN The shared context passed on shows from-program 'COCRDSLC', from-transaction 'CCDL', user type 'U'. (CCRM-C06-AC-09; CCRM-BR-072) *Legacy interaction: PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
