# Feature specification: View a card's details

**Feature:** CCRM-C06 · Credit Card Record Management · Credit Card Record Management

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CCRM-C06)

As a card operations user, I want to look up a credit card by its account and card number, or open one selected from the card list, so that I can see the card's details.

Card operations users see a card's details, either opened directly from the card list or looked up by account and card number. The screen must tell the user clearly when nothing was entered, when no card matches, or when the card store could not be read. It must return the user to where they came from, or to the main menu.

**Acceptance scenarios:**

1. **Given** Coming from: card list 'COCRDLIC'; Selected account: 00000012345; Selected card: 4111111111111111, **when** the Card Detail Inquiry processes these inputs, **then** The card is looked up and its details are shown; the account and card fields cannot be changed. (CCRM-C06-AC-01)
2. **Given** Coming from: main menu 'COMEN01C', **when** the Card Detail Inquiry processes these inputs, **then** Empty search screen with 'Please enter Account and Card Number'. (CCRM-C06-AC-02)
3. **Given** Key pressed: PF7, **when** the Card Detail Inquiry processes these inputs, **then** The screen is processed as if Enter had been pressed. (CCRM-C06-AC-03)
4. **Given** Account number: (blank); Card number: *, **when** the card detail screen processes these inputs, **then** No lookup; both fields show '*' in red; message 'No input received'. (CCRM-C06-AC-04)
5. **Given** Account number: 00000000000; Card number: (blank), **when** the card detail screen processes these inputs, **then** Zero counts as blank: message 'No input received'. (CCRM-C06-AC-05)
6. **Given** Card number: 4111111111111111 (on file), **when** the card detail screen processes these inputs, **then** Card details are shown with 'Displaying requested details'. (CCRM-C06-AC-06)
7. **Given** Account number: 00000000001; Card number: 4999999999999999 (not on file), **when** the card detail screen processes these inputs, **then** Both fields red; message 'Did not find cards for this search condition'. (CCRM-C06-AC-07)
8. **Given** Screen displayed: card details, **when** the Card Detail Inquiry processes these inputs, **then** The next key the operator presses starts transaction 'CCDL' and is treated as a re-entry. (CCRM-C06-AC-08)
9. **Given** Key pressed: PF3, **when** the Card Detail Inquiry processes these inputs, **then** The shared context passed on shows from-program 'COCRDSLC', from-transaction 'CCDL', user type 'U'. (CCRM-C06-AC-09)
10. **Given** The card detail screen has account 00000000001 and card 4111111111111111 entered, and reading the card store for that card fails with a response other than not found, **when** The user presses Enter, **then** No card details are shown, the account field is shown in red, and the error line reads 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>' with the two response codes returned by the read (CCRM-C06-AC-10)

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

### Functional requirements

- **CCRM-REQ-F-056** (business rule): When the user opens a card from the card list, the system shall show that card's details at once, with its account and card numbers fixed on screen. *As built today:* When the card detail screen is first entered from the card list (COCRDLIC) and PF3 was not pressed, the system shall use the account and card number selected in the list, look up the card at once and display its details, with the account and card fields protected and shown in the default colour. Rules: CCRM-BR-061.
- **CCRM-REQ-F-057** (formatting): When the card detail screen is opened from anywhere other than the card list, the system shall show an empty search with the prompt 'Please enter Account and Card Number'. *As built today:* When the card detail screen is first entered from anywhere other than the card list (such as the main menu, or with no session data) and PF3 was not pressed, the system shall display the screen without looking up a card, with the prompt 'Please enter Account and Card Number'. Rules: CCRM-BR-062.
- **CCRM-REQ-F-058** (legacy interaction): The system shall treat each submission on the card detail screen as a continuation of the same inquiry: it validates the account and card number and either shows the error or looks up the card. A submission that belongs to no known inquiry shall be ended with 'UNEXPECTED DATA SCENARIO'. *As built today:* When the operator submits the card detail screen with any key other than PF3, the system shall validate the entered account and card number, redisplay the screen with the error when validation fails, and otherwise look up the card and display its details. Rules: CCRM-BR-063.
- **CCRM-REQ-F-059** (design note): The system shall treat any action on the card detail screen other than exit as a search. *As built today:* When the user presses any key other than Enter, PF3 or PF15 on the card detail screen, the system shall treat it as Enter. Rules: CCRM-BR-064.
- **CCRM-REQ-F-060** (business rule): If neither an account number nor a card number is entered, the system shall not search, shall highlight both fields and shall show 'No input received'. *As built today:* If the user submits the card detail screen with both the account and card fields blank, '*' or zero, then the system shall reject the search without reading the card file, show '*' in red in both fields and give the message 'No input received', replacing any earlier message. Rules: CCRM-BR-065.
- **CCRM-REQ-F-061** (formatting): When the card is found, the system shall show its details with the message 'Displaying requested details'. *As built today:* When the card is found, the system shall show its details on the card detail screen with the message 'Displaying requested details'. Rules: CCRM-BR-066.
- **CCRM-REQ-F-062** (business rule): If no card with the entered number exists, the system shall highlight both fields and show 'Did not find cards for this search condition' unless a message is already set. *As built today:* If no card with the entered number exists, then the system shall reject the search, show both the account and card fields in red and give the message 'Did not find cards for this search condition' unless a message is already set. Rules: CCRM-BR-067.
- **CCRM-REQ-F-063** (error handling): If the card store cannot be read for any reason other than not found, the system shall reject the search, highlight the account field and report 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>' with the codes returned. *As built today:* If the card file read fails for any reason other than not found, then the system shall reject the search, show the account field in red and give the message 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>'. Rules: CCRM-BR-068.
- **CCRM-REQ-F-064** (legacy interaction): The system shall treat each submission on the card detail screen as a continuation of the same inquiry: it validates the account and card number and either shows the error or looks up the card. A submission that belongs to no known inquiry shall be ended with 'UNEXPECTED DATA SCENARIO'. *As built today:* If a key other than PF3 is pressed and the session is neither a first entry nor a re-entry, then the system shall show the plain-text message 'UNEXPECTED DATA SCENARIO' and end the conversation. Rules: CCRM-BR-069.
- **CCRM-REQ-N-002** (design note): The system shall treat each submission on the card detail screen as a continuation of the same inquiry: it validates the account and card number and either shows the error or looks up the card. A submission that belongs to no known inquiry shall be ended with 'UNEXPECTED DATA SCENARIO'. *As built today:* The system shall, every time it displays the card detail screen, mark the session so the next submission is handled as a re-entry and return control to the terminal under transaction 'CCDL'. Rules: CCRM-BR-070.
- **CCRM-REQ-F-065** (legacy interaction): When the user exits the card detail screen, the system shall return to the screen the user came from, or to the main menu when there is none, opened fresh, with the user treated as a regular user. *As built today:* When the user presses PF3 (or PF15) on the card detail screen, the system shall return control to the program that called it, or to the main menu program 'COMEN01C' (transaction 'CM00') when no calling program or transaction is recorded. Rules: CCRM-BR-071.
- **CCRM-REQ-N-003** (design note): When the user exits the card detail screen, the system shall return to the screen the user came from, or to the main menu when there is none, opened fresh, with the user treated as a regular user. *As built today:* When control is returned on PF3, the system shall record the card detail inquiry ('COCRDSLC', transaction 'CCDL', screen 'COCRDSL'/'CCRDSLA') as the previous program, set the user type to 'U' (regular user) and mark the next program as being entered fresh. Rules: CCRM-BR-072.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-061 | Show card selected from card list | business rule | WHEN the card detail screen is first entered from the card list (COCRDLIC) and PF3 was not pressed, THE Card Detail Inquiry SHALL use the account and card number selected in the list, look up the card at once and display its details, with the account and card fields protected and shown in the default colour. | high | app/cbl/COCRDSLC.cbl:268-299, app/cbl/COCRDSLC.cbl:304-381, app/cbl/COCRDSLC.cbl:394-406, app/cbl/COCRDSLC.cbl:457-497 |
| CCRM-BR-062 | Show blank search form on entry | formatting | WHEN the card detail screen is first entered from anywhere other than the card list (such as the main menu, or with no session data) and PF3 was not pressed, THE Card Detail Inquiry SHALL display the screen without looking up a card, with the prompt 'Please enter Account and Card Number'. | high | app/cbl/COCRDSLC.cbl:268-299, app/cbl/COCRDSLC.cbl:304-381, app/cbl/COCRDSLC.cbl:394-406, app/cbl/COCRDSLC.cbl:457-497 |
| CCRM-BR-063 | Process operator search on re-entry | legacy interaction | WHEN the operator submits the card detail screen (any key other than PF3 counts as Enter), THE Card Detail Inquiry SHALL validate the entered account and card number, redisplay the screen with the error when validation fails, and otherwise look up the card and display its details. | high | app/cbl/COCRDSLC.cbl:268-299, app/cbl/COCRDSLC.cbl:304-381, app/cbl/COCRDSLC.cbl:394-406, app/cbl/COCRDSLC.cbl:457-497 |
| CCRM-BR-064 | PF3 exits to the calling program, or to the main menu by default; only Enter and PF3 are honoured | design note | WHEN the user presses any key other than Enter, PF3 or PF15 on the card detail screen, THE Card Detail Inquiry SHALL treat it as Enter. | high | app/cbl/COCRDSLC.cbl:283-299, app/cbl/COCRDSLC.cbl:303-334, app/cbl/COCRDSLC.cbl:163-186, app/cpy/CSSTRPFY.cpy:34-35 |
| CCRM-BR-065 | Detect no search criteria entered | business rule | WHEN the user submits the card detail screen with both the account and card fields blank, '*' or zero, THE card detail screen SHALL reject the search without reading the card file, show '*' in red in both fields and give the message 'No input received', replacing any earlier message. | high | app/cbl/COCRDSLC.cbl:636-640, app/cbl/COCRDSLC.cbl:647-661, app/cbl/COCRDSLC.cbl:691-702, app/cbl/COCRDSLC.cbl:142-143 |
| CCRM-BR-066 | Look up card by card number | formatting | WHEN the card is found, THE card detail screen SHALL show its details with the message 'Displaying requested details'. | high | app/cbl/COCRDSLC.cbl:736-773, app/cbl/COCRDSLC.cbl:97-121, app/cbl/COCRDSLC.cbl:126-130, app/cbl/COCRDSLC.cbl:151-154 |
| CCRM-BR-067 | Report card not found | business rule | WHEN no card with the entered number exists, THE card detail screen SHALL reject the search, show both the account and card fields in red and give the message 'Did not find cards for this search condition' unless a message is already set. | high | app/cbl/COCRDSLC.cbl:736-773, app/cbl/COCRDSLC.cbl:97-121, app/cbl/COCRDSLC.cbl:126-130, app/cbl/COCRDSLC.cbl:151-154 |
| CCRM-BR-068 | Card detail lookup is by card number only; the account number is not checked against the card | error handling | WHEN the card file read fails for any reason other than not found, THE card detail screen SHALL reject the search, show the account field in red and give the message 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>'. | high | app/cbl/COCRDSLC.cbl:736-773, app/cbl/COCRDSLC.cbl:97-121, app/cbl/COCRDSLC.cbl:126-130, app/cbl/COCRDSLC.cbl:151-154 |
| CCRM-BR-069 | Reject unexpected request scenario | legacy interaction | WHEN a key other than PF3 is pressed and the session is neither a first entry nor a re-entry (CDEMO-PGM-CONTEXT not 0 or 1), THE Card Detail Inquiry SHALL show the plain-text message 'UNEXPECTED DATA SCENARIO' and end the conversation. | high | app/cbl/COCRDSLC.cbl:268-299, app/cbl/COCRDSLC.cbl:304-381, app/cbl/COCRDSLC.cbl:394-406, app/cbl/COCRDSLC.cbl:457-497 |
| CCRM-BR-070 | Screen entry mode decides whether to look up immediately or prompt for criteria | design note | THE Card Detail Inquiry SHALL, every time it displays its screen, mark the session so the next submission is handled as a re-entry and return control to the terminal under transaction 'CCDL'. | high | app/cbl/COCRDSLC.cbl:268-299, app/cbl/COCRDSLC.cbl:304-381, app/cbl/COCRDSLC.cbl:394-406, app/cbl/COCRDSLC.cbl:457-497 |
| CCRM-BR-071 | Exit to destination program on function key 3 | legacy interaction | WHEN the user presses PF3 (or PF15), THE Card Detail Inquiry SHALL return control to the program that called it, or to the main menu program 'COMEN01C' (transaction 'CM00') when no calling program or transaction is recorded. | high | app/cbl/COCRDSLC.cbl:283-299, app/cbl/COCRDSLC.cbl:303-334, app/cbl/COCRDSLC.cbl:163-186, app/cpy/CSSTRPFY.cpy:34-35 |
| CCRM-BR-072 | Exit to destination program on function key 3 | design note | WHEN control is returned on PF3, THE Card Detail Inquiry SHALL record itself ('COCRDSLC', transaction 'CCDL', screen 'COCRDSL'/'CCRDSLA') as the previous program, set the user type to 'U' (regular user) and mark the next program as being entered fresh. | high | app/cbl/COCRDSLC.cbl:283-299, app/cbl/COCRDSLC.cbl:303-334, app/cbl/COCRDSLC.cbl:163-186, app/cpy/CSSTRPFY.cpy:34-35 |

### Key entities

- CSMSG02Y (file record)
- CVACT02Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CVCRD01Y (working storage)
- CVCUS01Y (working storage)

### Needs clarification

- SME-103: When the card detail screen is opened without the calling screen's context, should that context be reset? If so, under which conditions and to what values? (Business analyst) On CCRM-BR-069.
- SME-104: After the card detail screen shows 'UNEXPECTED DATA SCENARIO', where should the operator go next: back to the previous function, signed off, or left on the message? (Product owner) On CCRM-BR-069.
- SME-105: Should the 'unexpected data scenario' condition on the card detail screen also be logged or monitored as an error, in addition to showing the message? (Application architecture) On CCRM-BR-069.
- SME-106: Today a card's details are shown when its card number is found, even if the card does not belong to the account number that was entered. Must the system check that the card belongs to the entered account before showing it? (Security and access control) On CCRM-BR-066, CCRM-BR-067, CCRM-BR-068, CCRM-BR-065, CCRM-BR-061, CCRM-BR-062, CCRM-BR-063, CCRM-BR-072.
- SME-107: On the card detail screen, when reading the card data fails for a reason other than 'not found', what message should the operator see and what should happen next? (Application architecture) On CCRM-BR-066, CCRM-BR-067, CCRM-BR-065, CCRM-BR-061, CCRM-BR-062, CCRM-BR-063, CCRM-BR-072.
- SME-108: When the operator leaves the card detail or card update screen, the user type is reset to regular user. Is this intended, or should the signed-on user's type (for example admin) be kept? (Security and access control) On CCRM-BR-072.
- DEF-049: Is this intended? The lookup ignores the account number entered, so a card that belongs to another account is displayed, even though the paragraph name and the 'not found' message treat the search as an account-and-card combination. (Subject-matter expert) On CCRM-BR-066, CCRM-BR-067, CCRM-BR-068.
- DEF-079: Confirm this is deliberate: In the unexpected-context branch the code fills abend fields (code '0001') but never abends or shows them; it only sends the message as plain text and ends the task with no next transaction, leaving the operator on a bare screen. (Subject-matter expert) On CCRM-BR-061, CCRM-BR-062, CCRM-BR-063, CCRM-BR-070, CCRM-BR-069.

### Decision table gaps

- Card detail screen: search outcome: R7 says the entries are validated, but no rule on the card detail screen says what is shown when only one search field is missing or when a field is not in the expected format.
