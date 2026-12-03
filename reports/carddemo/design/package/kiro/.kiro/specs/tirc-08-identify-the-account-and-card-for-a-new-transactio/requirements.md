# Requirements: Identify the account and card for a new transaction (TIRC-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Transaction Inquiry Reporting and Consolidation · runs as online · risk medium

## Introduction

When adding a transaction, the user enters either the account ID or the card number, and the system fills in the other from the card-to-account link. A new transaction must never be recorded against an account or card that is missing, non-numeric or not linked.

**User story:** As a signed-on user adding a transaction, I want to enter either the account ID or the card number and have the other filled in, so that the new transaction is linked to a valid account and card.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C08-N-01**: The system shall require an account ID or a card number for a new transaction, replying 'Account or Card Number must be entered...' when both are blank. (restates TIRC-REQ-F-089)
- **TIRC-C08-N-02**: The system shall reject a non-numeric account ID with 'Account ID must be Numeric...' and a non-numeric card number with 'Card Number must be Numeric...'. (restates TIRC-REQ-F-090, TIRC-REQ-F-091)
- **TIRC-C08-N-03**: The system shall fill in the card linked to an entered account, replacing any card typed, or the account linked to an entered card, so every new transaction carries a matching account and card. (restates TIRC-REQ-F-092, TIRC-REQ-F-093)
- **TIRC-C08-N-04**: The system shall refuse to add a transaction whose account or card is not linked, replying 'Account ID NOT found...' or 'Card Number NOT found...'. When the link cannot be looked up it shall reply 'Unable to lookup Acct in XREF AIX file...' or 'Unable to lookup Card # in XREF file...' and record the failure. (restates TIRC-REQ-F-094, TIRC-REQ-F-095, TIRC-REQ-F-096)

## Requirements

### Requirement 1: TIRC-REQ-F-089 (business rule)

**Business need (TIRC-C08-N-01):** The system shall require an account ID or a card number for a new transaction, replying 'Account or Card Number must be entered...' when both are blank.

**As built today:** If both the account ID and the card number are blank, then the system shall reject the entry with 'Account or Card Number must be entered...' and place the cursor on the account ID.

#### Acceptance criteria

1. If both the account ID and the card number are blank, then the system shall reject the entry with 'Account or Card Number must be entered...' and place the cursor on the account ID. (rules TIRC-BR-088)
2. GIVEN Account ID: (blank); Card number: (blank) WHEN the Transaction Add screen processes these inputs THEN 'Account or Card Number must be entered...' is shown and nothing is added (TIRC-C08-AC-01; TIRC-BR-088) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: TIRC-REQ-F-090 (business rule)

**Business need (TIRC-C08-N-02):** The system shall reject a non-numeric account ID with 'Account ID must be Numeric...' and a non-numeric card number with 'Card Number must be Numeric...'.

**As built today:** If an account ID is entered on the Transaction Add screen and it is not numeric, then the system shall reject the entry with 'Account ID must be Numeric...', place the cursor on the account ID field and add nothing, without checking the card number.

#### Acceptance criteria

1. If an account ID is entered on the Transaction Add screen and it is not numeric, then the system shall reject the entry with 'Account ID must be Numeric...', place the cursor on the account ID field and add nothing, without checking the card number. (rules TIRC-BR-089)
2. GIVEN Account ID: 12AB5 WHEN the Transaction Add screen processes these inputs THEN Message 'Account ID must be Numeric...' shown, cursor on Account ID, no transaction written (TIRC-C08-AC-02; TIRC-BR-089) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account ID: 00000000011 WHEN the Transaction Add screen processes these inputs THEN Account ID accepted and its card number looked up from the cross-reference (TIRC-C08-AC-03; TIRC-BR-089) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TIRC-REQ-F-091 (business rule)

**Business need (TIRC-C08-N-02):** The system shall reject a non-numeric account ID with 'Account ID must be Numeric...' and a non-numeric card number with 'Card Number must be Numeric...'.

**As built today:** If no account ID is entered and the card number entered is not numeric, then the system shall reject the entry with 'Card Number must be Numeric...' and place the cursor on the card number.

#### Acceptance criteria

1. If no account ID is entered and the card number entered is not numeric, then the system shall reject the entry with 'Card Number must be Numeric...' and place the cursor on the card number. (rules TIRC-BR-090)
2. GIVEN Account ID: (blank); Card number: 4111ABCD00000011 WHEN the Transaction Add screen processes these inputs THEN 'Card Number must be Numeric...' is shown and nothing is added (TIRC-C08-AC-04; TIRC-BR-090) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: TIRC-REQ-F-092 (business rule)

**Business need (TIRC-C08-N-03):** The system shall fill in the card linked to an entered account, replacing any card typed, or the account linked to an entered card, so every new transaction carries a matching account and card.

**As built today:** When the operator presses Enter on the Transaction Add screen and an Account ID is entered, the system shall convert it to an 11-digit number, find the account's card in the account-to-card cross-reference (CXACAIX) and fill in the Card Number field with that card, replacing any card number typed.

#### Acceptance criteria

1. When the operator presses Enter on the Transaction Add screen and an Account ID is entered, the system shall convert it to an 11-digit number, find the account's card in the account-to-card cross-reference (CXACAIX) and fill in the Card Number field with that card, replacing any card number typed. (rules TIRC-BR-091)
2. GIVEN account 12345 is linked to card 4111111111111111, and the user enters Account ID 12345 and Card Number 4000000000000002 WHEN the user presses Enter on the Transaction Add screen THEN the account is looked up as 00000012345 and the Card Number field is filled with 4111111111111111, replacing the typed card (TIRC-C08-AC-09; TIRC-BR-091)

### Requirement 5: TIRC-REQ-F-093 (business rule)

**Business need (TIRC-C08-N-03):** The system shall fill in the card linked to an entered account, replacing any card typed, or the account linked to an entered card, so every new transaction carries a matching account and card.

**As built today:** When no Account ID is entered and a Card Number is entered, the system shall convert the card number to a number, find the card in the card cross-reference (CCXREF) and fill in the Account ID field with the account linked to that card.

#### Acceptance criteria

1. When no Account ID is entered and a Card Number is entered, the system shall convert the card number to a number, find the card in the card cross-reference (CCXREF) and fill in the Account ID field with the account linked to that card. (rules TIRC-BR-092)
2. GIVEN card 4111111111111111 is linked to account 00000012345, and the Account ID is blank WHEN the user enters Card Number 4111111111111111 and presses Enter THEN the Account ID field is filled with 00000012345 (TIRC-C08-AC-10; TIRC-BR-092)

### Requirement 6: TIRC-REQ-F-094 (business rule)

**Business need (TIRC-C08-N-04):** The system shall refuse to add a transaction whose account or card is not linked, replying 'Account ID NOT found...' or 'Card Number NOT found...'. When the link cannot be looked up it shall reply 'Unable to lookup Acct in XREF AIX file...' or 'Unable to lookup Card # in XREF file...' and record the failure.

**As built today:** If the entered Account ID has no entry in the account-to-card cross-reference, then the system shall show 'Account ID NOT found...' with the cursor on Account ID and shall not add the transaction.

#### Acceptance criteria

1. If the entered Account ID has no entry in the account-to-card cross-reference, then the system shall show 'Account ID NOT found...' with the cursor on Account ID and shall not add the transaction. (rules TIRC-BR-093)
2. GIVEN Account ID: 99999999999; Cross-reference: no entry for this account WHEN the transaction add screen processes these inputs THEN Message 'Account ID NOT found...' is shown; nothing is added. (TIRC-C08-AC-05; TIRC-BR-093) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: TIRC-REQ-F-095 (business rule)

**Business need (TIRC-C08-N-04):** The system shall refuse to add a transaction whose account or card is not linked, replying 'Account ID NOT found...' or 'Card Number NOT found...'. When the link cannot be looked up it shall reply 'Unable to lookup Acct in XREF AIX file...' or 'Unable to lookup Card # in XREF file...' and record the failure.

**As built today:** If the entered Card Number (with no Account ID) has no entry in the card cross-reference, then the system shall show 'Card Number NOT found...' with the cursor on Card Number and shall not add the transaction.

#### Acceptance criteria

1. If the entered Card Number (with no Account ID) has no entry in the card cross-reference, then the system shall show 'Card Number NOT found...' with the cursor on Card Number and shall not add the transaction. (rules TIRC-BR-094)
2. GIVEN Account ID: (blank); Card Number: 4999999999999999; Cross-reference: no entry for this card WHEN the transaction add screen processes these inputs THEN Message 'Card Number NOT found...' is shown; nothing is added. (TIRC-C08-AC-06; TIRC-BR-094) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: TIRC-REQ-F-096 (error handling)

**Business need (TIRC-C08-N-04):** The system shall refuse to add a transaction whose account or card is not linked, replying 'Account ID NOT found...' or 'Card Number NOT found...'. When the link cannot be looked up it shall reply 'Unable to lookup Acct in XREF AIX file...' or 'Unable to lookup Card # in XREF file...' and record the failure.

**As built today:** If reading a cross-reference fails for any reason other than not found, then the system shall log the response codes, show 'Unable to lookup Acct in XREF AIX file...' for an account lookup or 'Unable to lookup Card # in XREF file...' for a card lookup, and shall not add the transaction.

#### Acceptance criteria

1. If reading a cross-reference fails for any reason other than not found, then the system shall log the response codes, show 'Unable to lookup Acct in XREF AIX file...' for an account lookup or 'Unable to lookup Card # in XREF file...' for a card lookup, and shall not add the transaction. (rules TIRC-BR-095)
2. GIVEN Account ID: 00000000011; Account cross-reference read: file unavailable WHEN the transaction add screen processes these inputs THEN Message 'Unable to lookup Acct in XREF AIX file...' is shown; nothing is added. (TIRC-C08-AC-07; TIRC-BR-095)
3. GIVEN Card Number: 4111000000000011; Card cross-reference read: file unavailable WHEN the transaction add screen processes these inputs THEN Message 'Unable to lookup Card # in XREF file...' is shown; nothing is added. (TIRC-C08-AC-08; TIRC-BR-095)
