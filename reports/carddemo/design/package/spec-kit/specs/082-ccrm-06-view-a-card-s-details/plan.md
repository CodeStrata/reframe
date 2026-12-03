# Implementation plan: View a card's details (CCRM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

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

## Data model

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

## Design notes

- CCRM-BR-064: The detail screen offers only two actions: search (Enter) and exit (PF3/PF15). Map any other key or action the client sends to search rather than rejecting it.
- CCRM-BR-070: Keep a per-session inquiry state that records whether the detail screen has already been shown. Each response marks it 'already shown', so the next request is handled as a re-entry, not a first entry. A request with no such state, and not an exit, ends with 'UNEXPECTED DATA SCENARIO'.
- CCRM-BR-072: On exit, pass a navigation context to the destination screen: the origin is the card detail inquiry, the user type is regular user ('U'), and the destination must treat the request as a fresh entry.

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

