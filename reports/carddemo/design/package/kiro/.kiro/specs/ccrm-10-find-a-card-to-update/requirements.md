# Requirements: Find a card to update (CCRM-C10)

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
