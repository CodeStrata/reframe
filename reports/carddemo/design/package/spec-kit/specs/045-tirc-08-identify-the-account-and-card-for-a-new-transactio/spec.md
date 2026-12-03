# Feature specification: Identify the account and card for a new transaction

**Feature:** TIRC-C08 · Transaction Inquiry Reporting and Consolidation · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TIRC-C08)

As a signed-on user adding a transaction, I want to enter either the account ID or the card number and have the other filled in, so that the new transaction is linked to a valid account and card.

When adding a transaction, the user enters either the account ID or the card number, and the system fills in the other from the card-to-account link. A new transaction must never be recorded against an account or card that is missing, non-numeric or not linked.

**Acceptance scenarios:**

1. **Given** Account ID: (blank); Card number: (blank), **when** the Transaction Add screen processes these inputs, **then** 'Account or Card Number must be entered...' is shown and nothing is added (TIRC-C08-AC-01)
2. **Given** Account ID: 12AB5, **when** the Transaction Add screen processes these inputs, **then** Message 'Account ID must be Numeric...' shown, cursor on Account ID, no transaction written (TIRC-C08-AC-02)
3. **Given** Account ID: 00000000011, **when** the Transaction Add screen processes these inputs, **then** Account ID accepted and its card number looked up from the cross-reference (TIRC-C08-AC-03)
4. **Given** Account ID: (blank); Card number: 4111ABCD00000011, **when** the Transaction Add screen processes these inputs, **then** 'Card Number must be Numeric...' is shown and nothing is added (TIRC-C08-AC-04)
5. **Given** Account ID: 99999999999; Cross-reference: no entry for this account, **when** the transaction add screen processes these inputs, **then** Message 'Account ID NOT found...' is shown; nothing is added. (TIRC-C08-AC-05)
6. **Given** Account ID: (blank); Card Number: 4999999999999999; Cross-reference: no entry for this card, **when** the transaction add screen processes these inputs, **then** Message 'Card Number NOT found...' is shown; nothing is added. (TIRC-C08-AC-06)
7. **Given** Account ID: 00000000011; Account cross-reference read: file unavailable, **when** the transaction add screen processes these inputs, **then** Message 'Unable to lookup Acct in XREF AIX file...' is shown; nothing is added. (TIRC-C08-AC-07)
8. **Given** Card Number: 4111000000000011; Card cross-reference read: file unavailable, **when** the transaction add screen processes these inputs, **then** Message 'Unable to lookup Card # in XREF file...' is shown; nothing is added. (TIRC-C08-AC-08)
9. **Given** account 12345 is linked to card 4111111111111111, and the user enters Account ID 12345 and Card Number 4000000000000002, **when** the user presses Enter on the Transaction Add screen, **then** the account is looked up as 00000012345 and the Card Number field is filled with 4111111111111111, replacing the typed card (TIRC-C08-AC-09)
10. **Given** card 4111111111111111 is linked to account 00000012345, and the Account ID is blank, **when** the user enters Card Number 4111111111111111 and presses Enter, **then** the Account ID field is filled with 00000012345 (TIRC-C08-AC-10)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C08-N-01**: The system shall require an account ID or a card number for a new transaction, replying 'Account or Card Number must be entered...' when both are blank. (restates TIRC-REQ-F-089)
- **TIRC-C08-N-02**: The system shall reject a non-numeric account ID with 'Account ID must be Numeric...' and a non-numeric card number with 'Card Number must be Numeric...'. (restates TIRC-REQ-F-090, TIRC-REQ-F-091)
- **TIRC-C08-N-03**: The system shall fill in the card linked to an entered account, replacing any card typed, or the account linked to an entered card, so every new transaction carries a matching account and card. (restates TIRC-REQ-F-092, TIRC-REQ-F-093)
- **TIRC-C08-N-04**: The system shall refuse to add a transaction whose account or card is not linked, replying 'Account ID NOT found...' or 'Card Number NOT found...'. When the link cannot be looked up it shall reply 'Unable to lookup Acct in XREF AIX file...' or 'Unable to lookup Card # in XREF file...' and record the failure. (restates TIRC-REQ-F-094, TIRC-REQ-F-095, TIRC-REQ-F-096)

## Requirements

### Functional requirements

- **TIRC-REQ-F-089** (business rule): The system shall require an account ID or a card number for a new transaction, replying 'Account or Card Number must be entered...' when both are blank. *As built today:* If both the account ID and the card number are blank, then the system shall reject the entry with 'Account or Card Number must be entered...' and place the cursor on the account ID. Rules: TIRC-BR-088.
- **TIRC-REQ-F-090** (business rule): The system shall reject a non-numeric account ID with 'Account ID must be Numeric...' and a non-numeric card number with 'Card Number must be Numeric...'. *As built today:* If an account ID is entered on the Transaction Add screen and it is not numeric, then the system shall reject the entry with 'Account ID must be Numeric...', place the cursor on the account ID field and add nothing, without checking the card number. Rules: TIRC-BR-089.
- **TIRC-REQ-F-091** (business rule): The system shall reject a non-numeric account ID with 'Account ID must be Numeric...' and a non-numeric card number with 'Card Number must be Numeric...'. *As built today:* If no account ID is entered and the card number entered is not numeric, then the system shall reject the entry with 'Card Number must be Numeric...' and place the cursor on the card number. Rules: TIRC-BR-090.
- **TIRC-REQ-F-092** (business rule): The system shall fill in the card linked to an entered account, replacing any card typed, or the account linked to an entered card, so every new transaction carries a matching account and card. *As built today:* When the operator presses Enter on the Transaction Add screen and an Account ID is entered, the system shall convert it to an 11-digit number, find the account's card in the account-to-card cross-reference (CXACAIX) and fill in the Card Number field with that card, replacing any card number typed. Rules: TIRC-BR-091.
- **TIRC-REQ-F-093** (business rule): The system shall fill in the card linked to an entered account, replacing any card typed, or the account linked to an entered card, so every new transaction carries a matching account and card. *As built today:* When no Account ID is entered and a Card Number is entered, the system shall convert the card number to a number, find the card in the card cross-reference (CCXREF) and fill in the Account ID field with the account linked to that card. Rules: TIRC-BR-092.
- **TIRC-REQ-F-094** (business rule): The system shall refuse to add a transaction whose account or card is not linked, replying 'Account ID NOT found...' or 'Card Number NOT found...'. When the link cannot be looked up it shall reply 'Unable to lookup Acct in XREF AIX file...' or 'Unable to lookup Card # in XREF file...' and record the failure. *As built today:* If the entered Account ID has no entry in the account-to-card cross-reference, then the system shall show 'Account ID NOT found...' with the cursor on Account ID and shall not add the transaction. Rules: TIRC-BR-093.
- **TIRC-REQ-F-095** (business rule): The system shall refuse to add a transaction whose account or card is not linked, replying 'Account ID NOT found...' or 'Card Number NOT found...'. When the link cannot be looked up it shall reply 'Unable to lookup Acct in XREF AIX file...' or 'Unable to lookup Card # in XREF file...' and record the failure. *As built today:* If the entered Card Number (with no Account ID) has no entry in the card cross-reference, then the system shall show 'Card Number NOT found...' with the cursor on Card Number and shall not add the transaction. Rules: TIRC-BR-094.
- **TIRC-REQ-F-096** (error handling): The system shall refuse to add a transaction whose account or card is not linked, replying 'Account ID NOT found...' or 'Card Number NOT found...'. When the link cannot be looked up it shall reply 'Unable to lookup Acct in XREF AIX file...' or 'Unable to lookup Card # in XREF file...' and record the failure. *As built today:* If reading a cross-reference fails for any reason other than not found, then the system shall log the response codes, show 'Unable to lookup Acct in XREF AIX file...' for an account lookup or 'Unable to lookup Card # in XREF file...' for a card lookup, and shall not add the transaction. Rules: TIRC-BR-095.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TIRC-BR-088 | Require account or card number | business rule | WHEN both the account ID and the card number are blank, THE Transaction Add screen SHALL reject the entry with 'Account or Card Number must be entered...' and place the cursor on the account ID. | medium | app/cbl/COTRN02C.cbl:224-230 |
| TIRC-BR-089 | Reject non-numeric account ID | business rule | WHEN an account ID is entered on the Transaction Add screen and it is not numeric, THE Transaction Add screen SHALL reject the entry with 'Account ID must be Numeric...', place the cursor on the account ID field and add nothing; the card number is not checked when an account ID is entered. | medium | app/cbl/COTRN02C.cbl:193-209, app/cbl/COTRN02C.cbl:516-534 |
| TIRC-BR-090 | Reject non-numeric card number | business rule | WHEN no account ID is entered and the card number entered is not numeric, THE Transaction Add screen SHALL reject the entry with 'Card Number must be Numeric...' and place the cursor on the card number. | medium | app/cbl/COTRN02C.cbl:195-217 |
| TIRC-BR-091 | Resolve card from account ID | business rule | WHEN the operator presses Enter on the add-transaction screen and an Account ID is entered, THE transaction add screen SHALL use the account, convert it to an 11-digit number, find the account's card in the account-to-card cross-reference (CXACAIX) and fill in the Card Number field with that card, replacing any card number typed. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:41-42 |
| TIRC-BR-092 | Resolve account from card number | business rule | WHEN no Account ID is entered and a Card Number is entered, THE transaction add screen SHALL convert the card number to a number, find the card in the card cross-reference (CCXREF) and fill in the Account ID field with the account linked to that card. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:41-42 |
| TIRC-BR-093 | Look up card by account | business rule | WHEN the entered Account ID has no entry in the account-to-card cross-reference, THE transaction add screen SHALL show 'Account ID NOT found...' with the cursor on Account ID and SHALL not add the transaction. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:41-42 |
| TIRC-BR-094 | Look up account by card | business rule | WHEN the entered Card Number (with no Account ID) has no entry in the card cross-reference, THE transaction add screen SHALL show 'Card Number NOT found...' with the cursor on Card Number and SHALL not add the transaction. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:41-42 |
| TIRC-BR-095 | Look up card by account | error handling | WHEN reading a cross-reference fails for any reason other than not found, THE transaction add screen SHALL log the response codes and show 'Unable to lookup Acct in XREF AIX file...' for an account lookup or 'Unable to lookup Card # in XREF file...' for a card lookup, and SHALL not add the transaction. | high | app/cbl/COTRN02C.cbl:193-230, app/cbl/COTRN02C.cbl:576-604, app/cbl/COTRN02C.cbl:609-637, app/cbl/COTRN02C.cbl:41-42 |

### Key entities

- CVACT03Y (file record)
- CVTRA05Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CVACT01Y (working storage)

### Needs clarification

None.

### Decision table gaps

None.
