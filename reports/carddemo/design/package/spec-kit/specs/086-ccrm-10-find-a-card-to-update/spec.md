# Feature specification: Find a card to update

**Feature:** CCRM-C10 · Credit Card Record Management · Credit Card Record Management

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CCRM-C10)

As a card operations user, I want to look up a card by its account number and card number, so that I can see its current details and edit them.

Card operations users look up a card to update by its account number and card number. The search must accept only a non-zero 11-digit account number and a non-zero 16-digit card number. It must say when the card number is malformed or nothing was entered.

**Acceptance scenarios:**

1. **Given** account number: 00000000001; card number: 41111111X1111111, **when** the card update screen processes these inputs, **then** Rejected with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' (CCRM-C10-AC-01)
2. **Given** account number: (blank); card number: (blank), **when** the card update screen processes these inputs, **then** 'No input received' (CCRM-C10-AC-02)
3. **Given** account number: 00000000001; card number: 4111111111111111, **when** the card update screen processes these inputs, **then** The card is read and its details shown for editing (CCRM-C10-AC-03)
4. **Given** No card has been fetched on the card update screen, and card 4111111111111111 exists for account 00000000001, **when** The user enters account 00000000001 and card 4111111111111111 and submits, **then** The card's details are shown for editing and the update state is 'S' (CCRM-C10-AC-04)
5. **Given** Card 4111111111111111 for account 00000000001 is shown for editing on the card update screen, **when** The user presses PF12, **then** The card is read again, its details are shown for editing and the update state is 'S' (CCRM-C10-AC-05)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C10-N-01**: The system shall reject a card number that is not 16 digits with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' if no earlier message was set, highlighting the card number. (restates CCRM-REQ-F-100)
- **CCRM-C10-N-02**: If neither an account number nor a card number is entered, the system shall show 'No input received'. (restates CCRM-REQ-F-101)
- **CCRM-C10-N-03**: When the account number (11 digits, not zero) and card number (16 digits, not zero) are both valid, the system shall look up the card. The same applies when the user asks to re-fetch after details are shown. If the card is found for that account, the system shall show its details for editing. (restates CCRM-REQ-F-102, CCRM-REQ-F-103)

## Requirements

### Functional requirements

- **CCRM-REQ-F-100** (business rule): The system shall reject a card number that is not 16 digits with 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' if no earlier message was set, highlighting the card number. *As built today:* If the user searches for a card to update and the card number is supplied but is not 16 digits, then the system shall reject the search, show 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' if no earlier message was set, and highlight the card number in red. Rules: CCRM-BR-121.
- **CCRM-REQ-F-101** (business rule): If neither an account number nor a card number is entered, the system shall show 'No input received'. *As built today:* If both the account number and the card number are left blank on the search, then the system shall show 'No input received'. Rules: CCRM-BR-122.
- **CCRM-REQ-F-102** (business rule): When the account number (11 digits, not zero) and card number (16 digits, not zero) are both valid, the system shall look up the card. The same applies when the user asks to re-fetch after details are shown. If the card is found for that account, the system shall show its details for editing. *As built today:* When both the account number (11 digits, not zero) and the card number (16 digits, not zero) pass their checks, the system shall look up that card for update. Rules: CCRM-BR-123.
- **CCRM-REQ-F-103** (business rule): When the account number (11 digits, not zero) and card number (16 digits, not zero) are both valid, the system shall look up the card. The same applies when the user asks to re-fetch after details are shown. If the card is found for that account, the system shall show its details for editing. *As built today:* When no card has been fetched yet, or the user presses PF12 after details are shown, and the account and card numbers entered are valid, the system shall read the card and, if it is found for that account, show its details for editing (state 'S'). Rules: CCRM-BR-124.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-121 | Validate card number search key | business rule | WHEN the user searches for a card to update and the card number is supplied but is not 16 digits, THE card update screen SHALL reject the search, showing 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER' if no earlier message was set, and highlight the card number in red. | high | app/cbl/COCRDUPC.cbl:177-186, app/cbl/COCRDUPC.cbl:589-605, app/cbl/COCRDUPC.cbl:645-661, app/cbl/COCRDUPC.cbl:721-800 |
| CCRM-BR-122 | Validate account number search key | business rule | WHEN both the account number and the card number are left blank on the search, THE card update screen SHALL show 'No input received'. | high | app/cbl/COCRDUPC.cbl:177-186, app/cbl/COCRDUPC.cbl:589-605, app/cbl/COCRDUPC.cbl:645-661, app/cbl/COCRDUPC.cbl:721-800 |
| CCRM-BR-123 | Validate account number search key | business rule | WHEN both the account number (11 digits, not zero) and the card number (16 digits, not zero) pass their checks, THE card update screen SHALL look up that card for update. | high | app/cbl/COCRDUPC.cbl:177-186, app/cbl/COCRDUPC.cbl:589-605, app/cbl/COCRDUPC.cbl:645-661, app/cbl/COCRDUPC.cbl:721-800 |
| CCRM-BR-124 | Fetch card details for valid search keys | business rule | WHEN no card has been fetched yet, or the user presses PF12 after details are shown, and the account and card numbers entered are valid, THE Card Update screen SHALL read the card and, if it is found for that account, show its details for editing (state 'S'). | high | app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:413-419, app/cbl/COCRDUPC.cbl:434-475, app/cbl/COCRDUPC.cbl:517-528 |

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

- SME-109: On the card update screen, should the operator be allowed to change the card's expiry day? (Card operations business owner) On CCRM-BR-123, CCRM-BR-124.
- SME-110: When the card update process reaches a state it does not recognise, what should the operator see, what diagnostic details should be recorded, and how should the system recover? (Application architecture) On CCRM-BR-123, CCRM-BR-124.
- SME-111: When a card update finds that someone else changed the card in the meantime, should the screen show the newly stored values or the operator's own entries? Which message should take priority? (Card operations business owner) On CCRM-BR-123, CCRM-BR-124.
- DEF-052: Is this intended? An all-zero account number is reported as 'Account number not provided' instead of the defined but never-used message 'Account number must be a non zero 11 digit number', and the defined 'Card number if supplied must be a 16 digit number' message is also never used. (Subject-matter expert) On CCRM-BR-123.
- DEF-080: Is this intended? The decision paragraph has a branch for the committed state ('C') that resets the screen to show details and clears the account and card when there is no calling transaction, but it can never run: the main routine always handles 'C' (and 'L'/'F') before the decision paragraph is performed. (Subject-matter expert) On CCRM-BR-124.

### Decision table gaps

- Card search key checks: No rule says whether a card number alone is enough to search or what message is shown.
- Card search key checks: No rule says whether an account number alone is enough to search or what message is shown.
- Card search key checks: No rule gives the message or handling for an invalid account number.
- Card search key checks: R3 requires the card number not to be zero, but no rule gives the message for an all-zero card number.
