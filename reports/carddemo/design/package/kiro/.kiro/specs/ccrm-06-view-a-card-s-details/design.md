# Design: View a card's details (CCRM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Card operations users see a card's details, either opened directly from the card list or looked up by account and card number. The screen must tell the user clearly when nothing was entered, when no card matches, or when the card store could not be read. It must return the user to where they came from, or to the main menu.

Runs as online. Journeys: J10, J11.

## Screens and components

### Card details (S-CARD-DETAIL)

Look up a card by account and card number, or open it from the card list, and see its name on card, expiry date and status, with a new direct way to edit it. Tab order: account number, card number, Find card, details, Edit this card, Back to card list.

Prototype: `ui-reference/index.html#/S-CARD-DETAIL`. Replaces the legacy screens CCRDSLA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Card details | page | Opened from a card list row it looks the card up at once; opened from the navigation it shows the empty search and the prompt 'Please enter Account and Card Number' |  |  | CCRM-REQ-F-056, CCRM-REQ-F-057 |
| Find a card | form | Account number and card number submitted together; the searched values stay in the fields (a zero value shows blank); '*' or blank counts as not supplied |  |  | CCRM-REQ-F-058 |
| Find card | button | Checks both numbers, then looks the card up by its card number (the account number is not checked against the card) | Both blank, '*' or zero: 'No input received' and no lookup; enter the account number and card number. Card not on file: 'Did not find cards for this search condition', both fields marked invalid; check both numbers. |  | CCRM-REQ-F-060, CCRM-REQ-F-062, CCRM-REQ-F-063 |
| Status message | message | One message region (status for information, alert for errors) replacing the information and error lines: 'Please enter Account and Card Number' before a search, 'Displaying requested details' when found, the validation error otherwise; a read failure shows 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>' with Try again; an unexpected session state shows 'UNEXPECTED DATA SCENARIO' and offers to start again. |  |  | CCRM-REQ-F-061, CCRM-REQ-F-064 |
| Back to card list | link | Returns to the card list with its filters and page as they were; after a direct lookup the navigation is the way out |  | S-CARD-LIST | CCRM-REQ-F-065, CCRM-REQ-N-003 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Look up a card | link |  |  | S-CARD-DETAIL | CCRM-REQ-F-057 |

Also in its journeys, with nothing of this capability: Credit cards (S-CARD-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-063 Process operator search on re-entry: an unsupported key, session plumbing.
- CCRM-BR-069 Reject unexpected request scenario: an unsupported key, session plumbing.
- CCRM-BR-071 Exit to destination program on function key 3: an exit key, session plumbing.

## Data models

#### CSMSG02Y

File record of COCRDSLC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters |  |  |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters |  |  |  |
| ABEND-REASON |  | X(50) | text, 50 characters |  |  |  |
| ABEND-MSG |  | X(72) | text, 72 characters |  |  |  |

#### CVACT02Y

File record of COCRDSLC. Source: `app/cpy/CVACT02Y.cpy`.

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

- COCOM01Y (working storage of COCRDSLC): see data-contracts.md.
- COTTL01Y (working storage of COCRDSLC): see data-contracts.md.
- CSDAT01Y (working storage of COCRDSLC): see data-contracts.md.
- CSMSG01Y (working storage of COCRDSLC): see data-contracts.md.
- CSSTRPFY (working storage of COCRDSLC): see data-contracts.md.
- CSUSR01Y (working storage of COCRDSLC): see data-contracts.md.
- CVCRD01Y (working storage of COCRDSLC): see data-contracts.md.
- CVCUS01Y (working storage of COCRDSLC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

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

### Worked examples

- CCRM-BR-061: Coming from = card list 'COCRDLIC'; Selected account = 00000012345; Selected card = 4111111111111111 → The card is looked up and its details are shown; the account and card fields cannot be changed.
- CCRM-BR-062: Coming from = main menu 'COMEN01C' → Empty search screen with 'Please enter Account and Card Number'.
- CCRM-BR-063: Account number entered = 1234ABC; Key = Enter → Screen redisplayed with 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'; no lookup.
- CCRM-BR-063: Account number entered = 00000012345; Card number entered = 4111111111111111; Key = PF5 → Treated as Enter: the card is looked up and its details shown.
- CCRM-BR-064: Key pressed = PF7 → The screen is processed as if Enter had been pressed.
- CCRM-BR-065: Account number = (blank); Card number = * → No lookup; both fields show '*' in red; message 'No input received'.
- CCRM-BR-065: Account number = 00000000000; Card number = (blank) → Zero counts as blank: message 'No input received'.
- CCRM-BR-066: Card number = 4111111111111111 (on file) → Card details are shown with 'Displaying requested details'.
- CCRM-BR-067: Account number = 00000000001; Card number = 4999999999999999 (not on file) → Both fields red; message 'Did not find cards for this search condition'.
- CCRM-BR-069: Session context = 5; Key = Enter → Plain text 'UNEXPECTED DATA SCENARIO' is shown and the transaction ends without a next transaction.
- CCRM-BR-070: Screen displayed = card details → The next key the operator presses starts transaction 'CCDL' and is treated as a re-entry.
- CCRM-BR-071: Key pressed = PF3; Calling program = COCRDLIC; Calling transaction = CCLI → Control passes to the card list program COCRDLIC under transaction CCLI.
- CCRM-BR-071: Key pressed = PF3; Calling program = blank → Control passes to the main menu COMEN01C under transaction CM00.
- CCRM-BR-072: Key pressed = PF3 → The shared context passed on shows from-program 'COCRDSLC', from-transaction 'CCDL', user type 'U'.

## Decision tables

#### Card detail screen: how a request is handled

| Key pressed | Session context | Entered from | Card detail screen action | Rule |
|---|---|---|---|---|
| PF3 or PF15 | any | any | Return to the calling program, or to the main menu 'COMEN01C' when none is recorded | CCRM-BR-071 |
| not PF3 | first entry | card list (COCRDLIC) | Look up the selected card at once and display its details with account and card fields protected | CCRM-BR-061 |
| not PF3 | first entry | anywhere other than the card list | Display the screen without a lookup, prompting 'Please enter Account and Card Number' | CCRM-BR-062 |
| not PF3 | re-entry | any | Validate the entered account and card number, then look up and display the card or redisplay with the error | CCRM-BR-063 |
| not PF3 | neither first entry nor re-entry | any | Show 'UNEXPECTED DATA SCENARIO' and end the conversation | CCRM-BR-069 |

#### Card detail screen: search outcome

| Account and card fields | Card file read result | Search result shown | Rule |
|---|---|---|---|
| both blank, '*' or zero | not read | Reject; '*' in red in both fields; 'No input received' | CCRM-BR-065 |
| entered | card found | Show details with 'Displaying requested details' | CCRM-BR-066 |
| entered | not found | Reject; both fields red; 'Did not find cards for this search condition' unless a message is already set | CCRM-BR-067 |
| entered | other read failure | Reject; account field red; 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>' | CCRM-BR-068 |
| only one of account or card blank, '*' or zero | not read | **Gap:** R7 says the entries are validated, but no rule on the card detail screen says what is shown when only one search field is missing or when a field is not in the expected format. | |


## Design notes

- CCRM-BR-064: The detail screen offers only two actions: search (Enter) and exit (PF3/PF15). Map any other key or action the client sends to search rather than rejecting it.
- CCRM-BR-070: Keep a per-session inquiry state that records whether the detail screen has already been shown. Each response marks it 'already shown', so the next request is handled as a re-entry, not a first entry. A request with no such state, and not an exit, ends with 'UNEXPECTED DATA SCENARIO'.
- CCRM-BR-072: On exit, pass a navigation context to the destination screen: the origin is the card detail inquiry, the user type is regular user ('U'), and the destination must treat the request as a fresh entry.

## Open questions

- SME-103: When the card detail screen is opened without the calling screen's context, should that context be reset? If so, under which conditions and to what values? (Business analyst) On CCRM-BR-069.
- SME-104: After the card detail screen shows 'UNEXPECTED DATA SCENARIO', where should the operator go next: back to the previous function, signed off, or left on the message? (Product owner) On CCRM-BR-069.
- SME-105: Should the 'unexpected data scenario' condition on the card detail screen also be logged or monitored as an error, in addition to showing the message? (Application architecture) On CCRM-BR-069.
- SME-106: Today a card's details are shown when its card number is found, even if the card does not belong to the account number that was entered. Must the system check that the card belongs to the entered account before showing it? (Security and access control) On CCRM-BR-066, CCRM-BR-067, CCRM-BR-068, CCRM-BR-065, CCRM-BR-061, CCRM-BR-062, CCRM-BR-063, CCRM-BR-072.
- SME-107: On the card detail screen, when reading the card data fails for a reason other than 'not found', what message should the operator see and what should happen next? (Application architecture) On CCRM-BR-066, CCRM-BR-067, CCRM-BR-065, CCRM-BR-061, CCRM-BR-062, CCRM-BR-063, CCRM-BR-072.
- SME-108: When the operator leaves the card detail or card update screen, the user type is reset to regular user. Is this intended, or should the signed-on user's type (for example admin) be kept? (Security and access control) On CCRM-BR-072.
- DEF-049: Is this intended? The lookup ignores the account number entered, so a card that belongs to another account is displayed, even though the paragraph name and the 'not found' message treat the search as an account-and-card combination. (Subject-matter expert) On CCRM-BR-066, CCRM-BR-067, CCRM-BR-068.
- DEF-079: Confirm this is deliberate: In the unexpected-context branch the code fills abend fields (code '0001') but never abends or shows them; it only sends the message as plain text and ends the task with no next transaction, leaving the operator on a bare screen. (Subject-matter expert) On CCRM-BR-061, CCRM-BR-062, CCRM-BR-063, CCRM-BR-070, CCRM-BR-069.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (10 in all).