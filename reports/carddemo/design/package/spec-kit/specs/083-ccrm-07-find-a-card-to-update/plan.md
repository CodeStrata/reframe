# Implementation plan: Find a card to update (CCRM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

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

## Data model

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

## Design notes

- CCRM-BR-078: Normalise the card number input: '*' or blank becomes 'not supplied'. Otherwise the entered value is both the lookup key and the card number written on save. The card number is not editable as such, so it is effectively the record's key.
- CCRM-BR-079: Normalise the account number input: '*' or blank becomes 'not supplied' before validation.
- CCRM-BR-080: Any other account number entered is kept as both the search account and the account number written to the card on save. Hold it in the edit session.
- CCRM-BR-082: The edit workflow has a 'not yet fetched' state. In that state, validate only the search keys and drop any card field values in the request.
- CCRM-BR-088: On fetch, keep a snapshot of the card as found in the edit session, for optimistic concurrency at save: name (upper case), expiry year, month and day split from the stored date, active status and CVV. A version column or timestamp can replace the field-by-field comparison as long as it catches the same changes.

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

