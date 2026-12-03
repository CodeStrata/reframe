# Validate and confirm a bill payment request (ABTP-C26)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk high

## Introduction

Checks a bill payment request before any money moves. It requires an account ID, finds the account, refuses when nothing is owed, and shows the balance so the card holder can confirm or cancel. It must never post a payment without an explicit 'Y' or 'y' confirmation, and never against an account whose balance is zero or less.

**User story:** As a card holder, I want the system to check my account and ask me to confirm before it pays, so that no payment is made by mistake or against an account with nothing owed.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C26-N-01**: The system shall require an account ID for every bill payment and reject an empty one with 'Acct ID can NOT be empty...'. (restates ABTP-REQ-F-214)
- **ABTP-C26-N-02**: The system shall look up the entered account and hold it so that its balance cannot change between the check and the payment. It shall show 'Account ID NOT found...' when the account does not exist and 'Unable to lookup Account...' when the lookup fails for any other reason. (restates ABTP-REQ-F-216, ABTP-REQ-F-217)
- **ABTP-C26-N-03**: The system shall refuse a bill payment when the account's current balance is zero or less, showing 'You have nothing to pay...'. (restates ABTP-REQ-F-218)
- **ABTP-C26-N-04**: The system shall pay only after an explicit confirmation. It first shows the current balance and asks 'Confirm to make a bill payment...'. It posts the payment only on 'Y' or 'y'. On 'N' or 'n' it cancels with nothing posted and all fields cleared. Any other value is rejected with 'Invalid value. Valid values are (Y/N)...'. (restates ABTP-REQ-F-215, ABTP-REQ-F-219, ABTP-REQ-F-220, ABTP-REQ-F-221)

## Requirements

### Requirement 1: ABTP-REQ-F-214 (business rule)

**Business need (ABTP-C26-N-01):** The system shall require an account ID for every bill payment and reject an empty one with 'Acct ID can NOT be empty...'.

**As built today:** If the account ID is blank or low-values, then the system shall mark the request in error and redisplay the screen with 'Acct ID can NOT be empty...'.

#### Acceptance criteria

1. If the account ID is blank or low-values, then the system shall mark the request in error and redisplay the screen with 'Acct ID can NOT be empty...'. (rules ABTP-BR-246)
2. GIVEN Account ID (ACTIDINI): blank WHEN the Bill Payment Validation processes these inputs THEN The payment is not processed and the screen shows 'Acct ID can NOT be empty...' with the cursor on Account ID (ABTP-C26-AC-01; ABTP-BR-246)
3. GIVEN Account ID (ACTIDINI): 00000000001 WHEN the Bill Payment Validation processes these inputs THEN No error; the account is looked up and the payment process continues (ABTP-C26-AC-02; ABTP-BR-246)

### Requirement 2: ABTP-REQ-F-215 (business rule)

**Business need (ABTP-C26-N-04):** The system shall pay only after an explicit confirmation. It first shows the current balance and asks 'Confirm to make a bill payment...'. It posts the payment only on 'Y' or 'y'. On 'N' or 'n' it cancels with nothing posted and all fields cleared. Any other value is rejected with 'Invalid value. Valid values are (Y/N)...'.

**As built today:** If the Confirm field holds anything other than 'Y', 'y', 'N', 'n' or blank, then the system shall reject the request and redisplay it with 'Invalid value. Valid values are (Y/N)...' and the cursor on the Confirm field.

#### Acceptance criteria

1. If the Confirm field holds anything other than 'Y', 'y', 'N', 'n' or blank, then the system shall reject the request and redisplay it with 'Invalid value. Valid values are (Y/N)...' and the cursor on the Confirm field. (rules ABTP-BR-247)
2. GIVEN Account ID: 00000000001; Confirm: X WHEN the Bill Payment screen processes these inputs THEN Message 'Invalid value. Valid values are (Y/N)...'; no payment (ABTP-C26-AC-03; ABTP-BR-247) *Legacy interaction: (Y/N), cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: ABTP-REQ-F-216 (design note)

**Business need (ABTP-C26-N-02):** The system shall look up the entered account and hold it so that its balance cannot change between the check and the payment. It shall show 'Account ID NOT found...' when the account does not exist and 'Unable to lookup Account...' when the lookup fails for any other reason.

**As built today:** When an account ID is entered and the confirmation entry is 'Y', 'y' or blank, the system shall read that account from the account file and lock it for update.

#### Acceptance criteria

1. When an account ID is entered and the confirmation entry is 'Y', 'y' or blank, the system shall read that account from the account file and lock it for update. (rules ABTP-BR-248)
2. GIVEN Account ID: 00000000001; Confirm: "" WHEN the Bill Payment function processes these inputs THEN The account is read and its current balance is shown, with the message 'Confirm to make a bill payment...' (ABTP-C26-AC-04; ABTP-BR-248)

### Requirement 4: ABTP-REQ-F-217 (business rule)

**Business need (ABTP-C26-N-02):** The system shall look up the entered account and hold it so that its balance cannot change between the check and the payment. It shall show 'Account ID NOT found...' when the account does not exist and 'Unable to lookup Account...' when the lookup fails for any other reason.

**As built today:** If the entered account does not exist, then the system shall show 'Account ID NOT found...' and place the cursor on the account ID, and for any other read failure it shall show 'Unable to lookup Account...'.

#### Acceptance criteria

1. If the entered account does not exist, then the system shall show 'Account ID NOT found...' and place the cursor on the account ID, and for any other read failure it shall show 'Unable to lookup Account...'. (rules ABTP-BR-249)
2. GIVEN Account ID: 99999999999; Account on file: no WHEN the Bill Payment function processes these inputs THEN Message 'Account ID NOT found...' is shown and no payment is made (ABTP-C26-AC-05; ABTP-BR-249) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account ID: 00000000001; Account file read: fails for another reason WHEN the Bill Payment function processes these inputs THEN Message 'Unable to lookup Account...' is shown (ABTP-C26-AC-06; ABTP-BR-249) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: ABTP-REQ-F-218 (business rule)

**Business need (ABTP-C26-N-03):** The system shall refuse a bill payment when the account's current balance is zero or less, showing 'You have nothing to pay...'.

**As built today:** If an account ID was entered and the account's current balance is zero or less, then the system shall mark the request in error and redisplay the screen with 'You have nothing to pay...'.

#### Acceptance criteria

1. If an account ID was entered and the account's current balance is zero or less, then the system shall mark the request in error and redisplay the screen with 'You have nothing to pay...'. (rules ABTP-BR-250)
2. GIVEN Account ID: 00000000001; ACCT-CURR-BAL: 0.00 WHEN the Bill Payment Validation processes these inputs THEN The payment is refused and the screen shows 'You have nothing to pay...' (ABTP-C26-AC-07; ABTP-BR-250)
3. GIVEN Account ID: 00000000001; ACCT-CURR-BAL: -25.00 WHEN the Bill Payment Validation processes these inputs THEN The payment is refused and the screen shows 'You have nothing to pay...' (ABTP-C26-AC-08; ABTP-BR-250)
4. GIVEN Account ID: 00000000001; ACCT-CURR-BAL: 150.75 WHEN the Bill Payment Validation processes these inputs THEN No error; the bill payment can go ahead (ABTP-C26-AC-09; ABTP-BR-250)

### Requirement 6: ABTP-REQ-F-219 (business rule)

**Business need (ABTP-C26-N-04):** The system shall pay only after an explicit confirmation. It first shows the current balance and asks 'Confirm to make a bill payment...'. It posts the payment only on 'Y' or 'y'. On 'N' or 'n' it cancels with nothing posted and all fields cleared. Any other value is rejected with 'Invalid value. Valid values are (Y/N)...'.

**As built today:** When the operator presses Enter with an account ID and the Confirm field blank, the system shall read the account, show its current balance and ask 'Confirm to make a bill payment...' with the cursor on the Confirm field, without posting any payment.

#### Acceptance criteria

1. When the operator presses Enter with an account ID and the Confirm field blank, the system shall read the account, show its current balance and ask 'Confirm to make a bill payment...' with the cursor on the Confirm field, without posting any payment. (rules ABTP-BR-251)
2. GIVEN Account ID: 00000000001; Confirm: (blank); Current balance on file: 500.00 WHEN the Bill Payment screen processes these inputs THEN Balance 500.00 is shown with the message 'Confirm to make a bill payment...'; no transaction is written (ABTP-C26-AC-10; ABTP-BR-251) *Legacy interaction: Enter, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: ABTP-REQ-F-220 (business rule)

**Business need (ABTP-C26-N-04):** The system shall pay only after an explicit confirmation. It first shows the current balance and asks 'Confirm to make a bill payment...'. It posts the payment only on 'Y' or 'y'. On 'N' or 'n' it cancels with nothing posted and all fields cleared. Any other value is rejected with 'Invalid value. Valid values are (Y/N)...'.

**As built today:** When the operator presses Enter with an account ID and Confirm 'Y' or 'y', the system shall treat the payment as confirmed, read the account and post the payment.

#### Acceptance criteria

1. When the operator presses Enter with an account ID and Confirm 'Y' or 'y', the system shall treat the payment as confirmed, read the account and post the payment. (rules ABTP-BR-252)
2. GIVEN Account ID: 00000000001; Confirm: y; Current balance on file: 500.00 WHEN the Bill Payment screen processes these inputs THEN A payment of 500.00 is posted (ABTP-C26-AC-11; ABTP-BR-252) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: ABTP-REQ-F-221 (business rule)

**Business need (ABTP-C26-N-04):** The system shall pay only after an explicit confirmation. It first shows the current balance and asks 'Confirm to make a bill payment...'. It posts the payment only on 'Y' or 'y'. On 'N' or 'n' it cancels with nothing posted and all fields cleared. Any other value is rejected with 'Invalid value. Valid values are (Y/N)...'.

**As built today:** When an account ID is entered and the confirmation entry is 'N' or 'n', the system shall make no payment and show the screen again with the account ID, balance, confirmation and message cleared.

#### Acceptance criteria

1. When an account ID is entered and the confirmation entry is 'N' or 'n', the system shall make no payment and show the screen again with the account ID, balance, confirmation and message cleared. (rules ABTP-BR-253, ABTP-BR-254)
2. GIVEN Account ID: 00000000001; Confirm: N WHEN the Bill Payment function processes these inputs THEN No payment is made; a blank bill payment screen is shown with the cursor on Account ID (ABTP-C26-AC-12; ABTP-BR-253)
3. GIVEN Account ID: 00000000001; Confirm: N WHEN the Bill Payment screen processes these inputs THEN Screen is redisplayed empty; no payment is made (ABTP-C26-AC-13; ABTP-BR-254) *Legacy interaction: Enter, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### Pay bill (S-BILL-PAY)

Look up an account's current balance and pay it in full, confirmed in a dialog, with the resulting payment transaction shown and linked.

Prototype: `ui-reference/index.html#/S-BILL-PAY`. Replaces the legacy screens COBIL0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account ID | text | 11-digit account ID (prefilled when opened from Account view, and the balance is then shown at once) | Required: 'Acct ID can NOT be empty...' Must exist: 'Account ID NOT found...' |  | ABTP-REQ-F-214 |
| Show balance | button | Reads the account and shows its current balance |  |  | ABTP-REQ-F-216, ABTP-REQ-F-219 |
| Current balance | display | Current balance to pay, in currency | Payment allowed only when the balance is more than zero: 'You have nothing to pay...' |  | ABTP-REQ-F-218 |
| Pay the full balance now? | dialog | Account ID and amount to pay. 'Pay <amount>' (Enter) or 'Cancel' (Esc); Cancel clears the screen and pays nothing. Replaces typing Y or N, so 'Invalid value. Valid values are (Y/N)...' cannot occur. |  |  | ABTP-REQ-F-215, ABTP-REQ-F-221 |
| Pay <amount> | button | Records a bill-payment transaction for the full balance on the account's card, then sets the balance to zero |  |  | ABTP-REQ-F-220 |

Also in its journeys, with nothing of this capability: Transaction (S-TRANSACTION-VIEW).

## Data models

#### CVACT01Y

File record of COBIL00C. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character |  |  |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters |  |  |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters |  |  |  |
| FILLER |  | X(178) | text, 178 characters |  |  |  |

#### CVACT03Y

File record of COBIL00C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVTRA05Y

File record of COBIL00C. Source: `app/cpy/CVTRA05Y.cpy`.

Record `TRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-ID |  | X(16) | text, 16 characters |  |  |  |
| TRAN-TYPE-CD |  | X(02) | text, 2 characters |  |  |  |
| TRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) |  |  |  |
| TRAN-SOURCE |  | X(10) | text, 10 characters |  |  |  |
| TRAN-DESC |  | X(100) | text, 100 characters |  |  |  |
| TRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) |  |  |  |
| TRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| TRAN-MERCHANT-NAME |  | X(50) | text, 50 characters |  |  |  |
| TRAN-MERCHANT-CITY |  | X(50) | text, 50 characters |  |  |  |
| TRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters |  |  |  |
| TRAN-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| TRAN-ORIG-TS |  | X(26) | text, 26 characters |  |  |  |
| TRAN-PROC-TS |  | X(26) | text, 26 characters |  |  |  |
| FILLER |  | X(20) | text, 20 characters |  |  |  |

- COCOM01Y (working storage of COBIL00C): see data-contracts.md.
- COTTL01Y (working storage of COBIL00C): see data-contracts.md.
- CSDAT01Y (working storage of COBIL00C): see data-contracts.md.
- CSMSG01Y (working storage of COBIL00C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-246 | Require account ID for payment | business rule | IF the account ID (`ACTIDINI`) is blank or low-values, THEN THE Bill Payment Validation SHALL mark the request in error and redisplay the screen with 'Acct ID can NOT be empty...' | medium | app/cbl/COBIL00C.cbl:154,156,158-167, app/cbl/COBIL00C.cbl:158-167 |
| ABTP-BR-247 | Reject invalid confirmation value | business rule | WHEN the Confirm field holds anything other than 'Y', 'y', 'N', 'n' or blank, THE Bill Payment screen SHALL reject the request and redisplay it with 'Invalid value. Valid values are (Y/N)...' and the cursor on the Confirm field. | medium | app/cbl/COBIL00C.cbl:173-191 |
| ABTP-BR-248 | Retrieve account for payment | design note | WHEN an account ID is entered and the confirmation entry is 'Y', 'y' or blank, THE Bill Payment function SHALL read that account from the account file (ACCTDAT) and lock it for update. | medium | app/cbl/COBIL00C.cbl:173-184, app/cbl/COBIL00C.cbl:343-372 |
| ABTP-BR-249 | Retrieve account for payment | business rule | WHEN the entered account does not exist, THE Bill Payment function SHALL show 'Account ID NOT found...' and place the cursor on the account ID; for any other read failure it SHALL show 'Unable to lookup Account...'. | medium | app/cbl/COBIL00C.cbl:173-184, app/cbl/COBIL00C.cbl:343-372 |
| ABTP-BR-250 | Reject payment when nothing owed | business rule | IF the account's current balance (`ACCT-CURR-BAL`) is zero or less and an account ID was entered, THEN THE Bill Payment Validation SHALL mark the request in error and redisplay the screen with 'You have nothing to pay...' | medium | app/cbl/COBIL00C.cbl:197-206, app/cbl/COBIL00C.cbl:197-206 |
| ABTP-BR-251 | Look up account without confirmation | business rule | WHEN the operator presses Enter with an account ID and the Confirm field blank, THE Bill Payment screen SHALL read the account, show its current balance, and ask 'Confirm to make a bill payment...' with the cursor on the Confirm field, without posting any payment. | high | app/cbl/COBIL00C.cbl:154-244, app/cbl/COBIL00C.cbl:510-532, app/cbl/COBIL00C.cbl:552-566 |
| ABTP-BR-252 | Accept payment confirmation and show balance | business rule | WHEN the operator presses Enter with an account ID and Confirm 'Y' or 'y', THE Bill Payment screen SHALL treat the payment as confirmed, read the account and post the payment. | high | app/cbl/COBIL00C.cbl:154-244, app/cbl/COBIL00C.cbl:510-532, app/cbl/COBIL00C.cbl:552-566 |
| ABTP-BR-253 | Cancel payment on declined confirmation | business rule | WHEN an account ID is entered and the confirmation entry is 'N' or 'n', THE Bill Payment function SHALL make no payment and SHALL show the screen again with the account ID, balance, confirmation and message cleared. | medium | app/cbl/COBIL00C.cbl:173-181, app/cbl/COBIL00C.cbl:552-566 |
| ABTP-BR-254 | Bill payment requires explicit Y/N confirmation (two-step flow) | business rule | WHEN the operator presses Enter with Confirm 'N' or 'n', THE Bill Payment screen SHALL clear all fields and post nothing. | high | app/cbl/COBIL00C.cbl:154-244, app/cbl/COBIL00C.cbl:510-532, app/cbl/COBIL00C.cbl:552-566 |

### Worked examples

- ABTP-BR-246: Account ID (ACTIDINI) = blank → The payment is not processed and the screen shows 'Acct ID can NOT be empty...' with the cursor on Account ID
- ABTP-BR-246: Account ID (ACTIDINI) = 00000000001 → No error; the account is looked up and the payment process continues
- ABTP-BR-247: Account ID = 00000000001; Confirm = X → Message 'Invalid value. Valid values are (Y/N)...'; no payment
- ABTP-BR-248: Account ID = 00000000001; Confirm = → The account is read and its current balance is shown, with the message 'Confirm to make a bill payment...'
- ABTP-BR-249: Account ID = 99999999999; Account on file = no → Message 'Account ID NOT found...' is shown and no payment is made
- ABTP-BR-249: Account ID = 00000000001; Account file read = fails for another reason → Message 'Unable to lookup Account...' is shown
- ABTP-BR-250: Account ID = 00000000001; ACCT-CURR-BAL = 0.00 → The payment is refused and the screen shows 'You have nothing to pay...'
- ABTP-BR-250: Account ID = 00000000001; ACCT-CURR-BAL = -25.00 → The payment is refused and the screen shows 'You have nothing to pay...'
- ABTP-BR-250: Account ID = 00000000001; ACCT-CURR-BAL = 150.75 → No error; the bill payment can go ahead
- ABTP-BR-251: Account ID = 00000000001; Confirm = (blank); Current balance on file = 500.00 → Balance 500.00 is shown with the message 'Confirm to make a bill payment...'; no transaction is written
- ABTP-BR-252: Account ID = 00000000001; Confirm = y; Current balance on file = 500.00 → A payment of 500.00 is posted
- ABTP-BR-253: Account ID = 00000000001; Confirm = N → No payment is made; a blank bill payment screen is shown with the cursor on Account ID
- ABTP-BR-254: Account ID = 00000000001; Confirm = N → Screen is redisplayed empty; no payment is made

## Decision tables

#### Bill payment request handling on Enter

| Account ID | Confirm value | Account found | Current balance | Result shown to the operator | Rule |
|---|---|---|---|---|---|
| blank or low-values | any | - | - | Error 'Acct ID can NOT be empty...' | ABTP-BR-246 |
| any | other than Y, y, N, n or blank | - | - | Reject with 'Invalid value. Valid values are (Y/N)...', cursor on Confirm | ABTP-BR-247 |
| entered | N or n | - | - | No payment; account ID, balance, confirmation and message cleared | ABTP-BR-253 |
| any | N or n | - | - | All fields cleared, nothing posted | ABTP-BR-254 |
| entered | Y, y or blank | no | - | 'Account ID NOT found...', cursor on account ID | ABTP-BR-249 |
| entered | Y, y or blank | yes | zero or less | Error 'You have nothing to pay...' | ABTP-BR-250 |
| entered | blank | yes | greater than zero | Show balance and ask 'Confirm to make a bill payment...' | ABTP-BR-251 |
| entered | Y or y | yes | greater than zero | Payment confirmed and posted | ABTP-BR-252 |
| blank or low-values | other than Y, y, N, n or blank | - | - | **Gap:** Both R1 and R3 apply; the rules do not say which check wins and which message is shown. | |
| blank or low-values | N or n | - | - | **Gap:** R1 gives an error while R21 clears all fields; the rules do not settle which happens when no account ID is entered. | |
| entered | Y, y or blank | read fails for another reason | - | **Gap:** R7 shows 'Unable to lookup Account...'; whether the cursor is placed on the account ID is not stated. | |


## Design notes

- ABTP-BR-248: Look up the account by its account ID with a lock held for the update, either a row lock or an optimistic version check. The lock must last from the balance check through posting the payment, so that a concurrent change cannot alter the amount being paid.

## Open questions

- SME-082: For a bill payment, must the payment record and the reduction of the account balance succeed or fail together? Today the balance can be reduced even if the payment record was not written, and the payment record stays if the balance update fails. (Finance / accounting SME) On ABTP-BR-246, ABTP-BR-250, ABTP-BR-247, ABTP-BR-253, ABTP-BR-249, ABTP-BR-251, ABTP-BR-252.
- SME-083: Must the new system guarantee that two bill payments made at the same time never get the same transaction ID? Today the ID is the last ID plus one. (Architecture team) On ABTP-BR-246, ABTP-BR-250, ABTP-BR-247, ABTP-BR-253, ABTP-BR-249, ABTP-BR-251, ABTP-BR-252.
- SME-084: What type and length must a generated bill payment transaction ID have? (Data architecture team) On ABTP-BR-246, ABTP-BR-250, ABTP-BR-247, ABTP-BR-253, ABTP-BR-249, ABTP-BR-251, ABTP-BR-252.
- SME-085: If the bill payment record is written but saving the account balance then fails, what message should the operator see? (Business analyst) On ABTP-BR-246, ABTP-BR-250, ABTP-BR-247, ABTP-BR-253, ABTP-BR-249, ABTP-BR-251, ABTP-BR-252.
- SME-086: What should the bill payment screen do when it is opened without any data from the screen that called it? What should it do when the operator returns to it in a way the current rules do not cover? (Business analyst) On ABTP-BR-246, ABTP-BR-250, ABTP-BR-247, ABTP-BR-253, ABTP-BR-249, ABTP-BR-251, ABTP-BR-252.
- SME-087: Which data store holds bill payment transactions? (Data architecture team) On ABTP-BR-246, ABTP-BR-250, ABTP-BR-247, ABTP-BR-253, ABTP-BR-249, ABTP-BR-251, ABTP-BR-252.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (13 in all).
