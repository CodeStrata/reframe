# Implementation plan: Find a card to update (CCRM-C10)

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
| Find a card | form | Account number and card number submitted together; once the card is loaded both show read-only with a Change card action. Before a card is loaded only these two numbers are checked and any card values typed are ignored. |  |  | CCRM-REQ-F-102 |
| Card number | text | Card number, 16 digits | Required. Blank, '*' or all zeros: 'Card number not provided'. Not a 16-digit number: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. The field is marked invalid; the summary shows the first failing message, account first; enter the 16-digit card number. |  | CCRM-REQ-F-100 |
| Find card | button | Looks the card up by card number and shows its details for editing, the name in upper case, with 'Details of selected card shown above' | Both blank: 'No input received'; enter the account number and card number. Card not on file: 'Did not find cards for this search condition', both fields marked invalid; check both numbers. Read failure: 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>'. |  | CCRM-REQ-F-101, CCRM-REQ-F-103 |
| Discard changes | button | Throws away unsaved edits and reloads the card as stored (legacy F12 Cancel) |  |  | CCRM-REQ-F-103 |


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

None.

## Decision tables

#### Card search key checks

| Account number | Card number | Search result | Rule |
|---|---|---|---|
| blank | blank | Show 'No input received' | CCRM-BR-122 |
| any | supplied but not 16 digits | Reject search with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' (if no earlier message) and highlight card number in red | CCRM-BR-121 |
| 11 digits, not zero | 16 digits, not zero | Look up that card for update | CCRM-BR-123 |
| blank | 16 digits, not zero | **Gap:** No rule says whether a card number alone is enough to search or what message is shown. | |
| 11 digits, not zero | blank | **Gap:** No rule says whether an account number alone is enough to search or what message is shown. | |
| not 11 digits or zero | 16 digits, not zero | **Gap:** No rule gives the message or handling for an invalid account number. | |
| any | 16 digits but all zeros | **Gap:** R3 requires the card number not to be zero, but no rule gives the message for an all-zero card number. | |

