# Find a card to update (CCRM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Credit Card Record Management · Credit Card Record Management · runs as online · risk medium

## Introduction

Card operations users look up a card to update by its account number and card number. The search must accept only a non-zero 11-digit account number and a non-zero 16-digit card number. It must say when the card number is malformed or nothing was entered.

**User story:** As a card operations user, I want to look up a card by its account number and card number, so that I can see its current details and edit them.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C10-N-01**: The system shall reject a card number that is not 16 digits with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' if no earlier message was set, highlighting the card number. (restates CCRM-REQ-F-100)
- **CCRM-C10-N-02**: If neither an account number nor a card number is entered, the system shall show 'No input received'. (restates CCRM-REQ-F-101)
- **CCRM-C10-N-03**: When the account number (11 digits, not zero) and card number (16 digits, not zero) are both valid, the system shall look up the card. The same applies when the user asks to re-fetch after details are shown. If the card is found for that account, the system shall show its details for editing. (restates CCRM-REQ-F-102, CCRM-REQ-F-103)

## Requirements

### Requirement 1: CCRM-REQ-F-100 (business rule)

**Business need (CCRM-C10-N-01):** The system shall reject a card number that is not 16 digits with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' if no earlier message was set, highlighting the card number.

**As built today:** If the user searches for a card to update and the card number is supplied but is not 16 digits, then the system shall reject the search, show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' if no earlier message was set, and highlight the card number in red.

#### Acceptance criteria

1. If the user searches for a card to update and the card number is supplied but is not 16 digits, then the system shall reject the search, show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' if no earlier message was set, and highlight the card number in red. (rules CCRM-BR-121)
2. GIVEN account number: 00000000001; card number: 41111111X1111111 WHEN the card update screen processes these inputs THEN Rejected with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' (CCRM-C10-AC-01; CCRM-BR-121)

### Requirement 2: CCRM-REQ-F-101 (business rule)

**Business need (CCRM-C10-N-02):** If neither an account number nor a card number is entered, the system shall show 'No input received'.

**As built today:** If both the account number and the card number are left blank on the search, then the system shall show 'No input received'.

#### Acceptance criteria

1. If both the account number and the card number are left blank on the search, then the system shall show 'No input received'. (rules CCRM-BR-122)
2. GIVEN account number: (blank); card number: (blank) WHEN the card update screen processes these inputs THEN 'No input received' (CCRM-C10-AC-02; CCRM-BR-122)

### Requirement 3: CCRM-REQ-F-102 (business rule)

**Business need (CCRM-C10-N-03):** When the account number (11 digits, not zero) and card number (16 digits, not zero) are both valid, the system shall look up the card. The same applies when the user asks to re-fetch after details are shown. If the card is found for that account, the system shall show its details for editing.

**As built today:** When both the account number (11 digits, not zero) and the card number (16 digits, not zero) pass their checks, the system shall look up that card for update.

#### Acceptance criteria

1. When both the account number (11 digits, not zero) and the card number (16 digits, not zero) pass their checks, the system shall look up that card for update. (rules CCRM-BR-123)
2. GIVEN account number: 00000000001; card number: 4111111111111111 WHEN the card update screen processes these inputs THEN The card is read and its details shown for editing (CCRM-C10-AC-03; CCRM-BR-123)

### Requirement 4: CCRM-REQ-F-103 (business rule)

**Business need (CCRM-C10-N-03):** When the account number (11 digits, not zero) and card number (16 digits, not zero) are both valid, the system shall look up the card. The same applies when the user asks to re-fetch after details are shown. If the card is found for that account, the system shall show its details for editing.

**As built today:** When no card has been fetched yet, or the user presses PF12 after details are shown, and the account and card numbers entered are valid, the system shall read the card and, if it is found for that account, show its details for editing (state 'S').

#### Acceptance criteria

1. When no card has been fetched yet, or the user presses PF12 after details are shown, and the account and card numbers entered are valid, the system shall read the card and, if it is found for that account, show its details for editing (state 'S'). (rules CCRM-BR-124)
2. GIVEN No card has been fetched on the card update screen, and card 4111111111111111 exists for account 00000000001 WHEN The user enters account 00000000001 and card 4111111111111111 and submits THEN The card's details are shown for editing and the update state is 'S' (CCRM-C10-AC-04; CCRM-BR-124)
3. GIVEN Card 4111111111111111 for account 00000000001 is shown for editing on the card update screen WHEN The user presses PF12 THEN The card is read again, its details are shown for editing and the update state is 'S' (CCRM-C10-AC-05; CCRM-BR-124)

## Screens and components

### Update card (S-CARD-UPDATE)

Change a card's name on card, status or expiry month/year and save it safely: find the card (or arrive with it from the list or details), edit, review the checked changes, then save; a change by someone else since loading is caught. Tab order: account number, card number, Find card, name, status, expiry month, expiry year, Review changes, Save changes, Discard changes.

Prototype: `ui-reference/index.html#/S-CARD-UPDATE`. Replaces the legacy screens CCRDUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Find a card | form | Account number and card number submitted together; once the card is loaded both show read-only with a Change card action. Before a card is loaded only these two numbers are checked and any card values typed are ignored. |  |  | CCRM-REQ-F-102 |
| Card number | text | Card number, 16 digits | Required. Blank, '*' or all zeros: 'Card number not provided'. Not a 16-digit number: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'. The field is marked invalid; the summary shows the first failing message, account first; enter the 16-digit card number. |  | CCRM-REQ-F-100 |
| Find card | button | Looks the card up by card number and shows its details for editing, the name in upper case, with 'Details of selected card shown above' | Both blank: 'No input received'; enter the account number and card number. Card not on file: 'Did not find cards for this search condition', both fields marked invalid; check both numbers. Read failure: 'File Error: READ on CARDDAT returned RESP <code>,RESP2 <code>'. |  | CCRM-REQ-F-101, CCRM-REQ-F-103 |
| Discard changes | button | Throws away unsaved edits and reloads the card as stored (legacy F12 Cancel) |  |  | CCRM-REQ-F-103 |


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
| CCRM-BR-121 | Validate card number search key | business rule | WHEN the user searches for a card to update and the card number is supplied but is not 16 digits, THE card update screen SHALL reject the search, showing 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' if no earlier message was set, and highlight the card number in red. | high | app/cbl/COCRDUPC.cbl:177-186, app/cbl/COCRDUPC.cbl:589-605, app/cbl/COCRDUPC.cbl:645-661, app/cbl/COCRDUPC.cbl:721-800 |
| CCRM-BR-122 | Validate account number search key | business rule | WHEN both the account number and the card number are left blank on the search, THE card update screen SHALL show 'No input received'. | high | app/cbl/COCRDUPC.cbl:177-186, app/cbl/COCRDUPC.cbl:589-605, app/cbl/COCRDUPC.cbl:645-661, app/cbl/COCRDUPC.cbl:721-800 |
| CCRM-BR-123 | Validate account number search key | business rule | WHEN both the account number (11 digits, not zero) and the card number (16 digits, not zero) pass their checks, THE card update screen SHALL look up that card for update. | high | app/cbl/COCRDUPC.cbl:177-186, app/cbl/COCRDUPC.cbl:589-605, app/cbl/COCRDUPC.cbl:645-661, app/cbl/COCRDUPC.cbl:721-800 |
| CCRM-BR-124 | Fetch card details for valid search keys | business rule | WHEN no card has been fetched yet, or the user presses PF12 after details are shown, and the account and card numbers entered are valid, THE Card Update screen SHALL read the card and, if it is found for that account, show its details for editing (state 'S'). | high | app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:413-419, app/cbl/COCRDUPC.cbl:434-475, app/cbl/COCRDUPC.cbl:517-528 |

### Worked examples

- CCRM-BR-121: account number = 00000000001; card number = 41111111X1111111 → Rejected with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'
- CCRM-BR-122: account number = (blank); card number = (blank) → 'No input received'
- CCRM-BR-123: account number = 00000000001; card number = 4111111111111111 → The card is read and its details shown for editing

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


## Design notes

None.

## Open questions

- SME-109: On the card update screen, should the operator be allowed to change the card's expiry day? (Card operations business owner) On CCRM-BR-123, CCRM-BR-124.
- SME-110: When the card update process reaches a state it does not recognise, what should the operator see, what diagnostic details should be recorded, and how should the system recover? (Application architecture) On CCRM-BR-123, CCRM-BR-124.
- SME-111: When a card update finds that someone else changed the card in the meantime, should the screen show the newly stored values or the operator's own entries? Which message should take priority? (Card operations business owner) On CCRM-BR-123, CCRM-BR-124.
- DEF-052: Is this intended? An all-zero account number is reported as 'Account number not provided' instead of the defined but never-used message 'Account number must be a non zero 11 digit number', and the defined 'Card number if supplied must be a 16 digit number' message is also never used. (Subject-matter expert) On CCRM-BR-123.
- DEF-080: Is this intended? The decision paragraph has a branch for the committed state ('C') that resets the screen to show details and clears the account and card when there is no calling transaction, but it can never run: the main routine always handles 'C' (and 'L'/'F') before the decision paragraph is performed. (Subject-matter expert) On CCRM-BR-124.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (5 in all).
