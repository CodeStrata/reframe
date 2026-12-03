# Post a confirmed bill payment (ABTP-C27)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk high

## Introduction

Posts a confirmed bill payment. It records a payment transaction for the account's full current balance, against the account's card, under a new transaction ID. It then brings the balance down to zero and shows the card holder the transaction ID. It must never reduce a balance without a payment transaction on file, and never reuse a transaction ID.

**User story:** As a card holder, I want a confirmed bill payment to be recorded as a transaction and taken off my account balance, so that my full balance is paid and I receive a transaction ID as proof.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C27-N-01**: The system shall pay the account's full current balance on a confirmed bill payment, leaving the current balance at zero. (restates ABTP-REQ-F-229)
- **ABTP-C27-N-02**: The system shall record each bill payment as a transaction against the card linked to the account. The transaction has type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', amount equal to the full balance paid, merchant ID 999999999, merchant name 'BILL PAYMENT', city 'N/A' and ZIP 'N/A'. Its origin and processing times are both the moment of payment. (restates ABTP-REQ-F-222, ABTP-REQ-F-226, ABTP-REQ-F-227, ABTP-REQ-F-228)
- **ABTP-C27-N-03**: The system shall stop the payment when the account has no linked card, showing 'Account ID NOT found...', and shall show 'Unable to lookup XREF AIX file...' when the card lookup fails for any other reason. (restates ABTP-REQ-F-223)
- **ABTP-C27-N-04**: The system shall give each payment transaction a unique ID one higher than the highest existing transaction ID, starting at 1 when there are no transactions. (restates ABTP-REQ-F-224, ABTP-REQ-F-225)
- **ABTP-C27-N-05**: The system shall record the payment transaction before reducing the balance, so that no balance is reduced without a payment on file. It shall report a failure as 'Tran ID already exist...', 'Unable to Add Bill pay Transaction...', 'Account ID NOT found...' or 'Unable to Update Account...', whichever applies. (restates ABTP-REQ-F-230, ABTP-REQ-F-231, ABTP-REQ-F-232, ABTP-REQ-F-233)
- **ABTP-C27-N-06**: The system shall confirm a successful payment to the card holder with 'Payment successful. Your Transaction ID is <id>.' and clear the payment form. (restates ABTP-REQ-F-234)

## Requirements

### Requirement 1: ABTP-REQ-F-222 (business rule)

**Business need (ABTP-C27-N-02):** The system shall record each bill payment as a transaction against the card linked to the account. The transaction has type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', amount equal to the full balance paid, merchant ID 999999999, merchant name 'BILL PAYMENT', city 'N/A' and ZIP 'N/A'. Its origin and processing times are both the moment of payment.

**As built today:** When a confirmed payment is being posted, the system shall find the card linked to the account through the card cross-reference by account and record that card number on the payment transaction.

#### Acceptance criteria

1. When a confirmed payment is being posted, the system shall find the card linked to the account through the card cross-reference by account and record that card number on the payment transaction. (rules ABTP-BR-255, ABTP-BR-256)
2. GIVEN Account ID: 00000000001; Linked card: 4111111111111111; Confirm: Y WHEN the Bill Payment function processes these inputs THEN The payment transaction is written with card number 4111111111111111 (ABTP-C27-AC-01; ABTP-BR-255)

### Requirement 2: ABTP-REQ-F-223 (error handling)

**Business need (ABTP-C27-N-03):** The system shall stop the payment when the account has no linked card, showing 'Account ID NOT found...', and shall show 'Unable to lookup XREF AIX file...' when the card lookup fails for any other reason.

**As built today:** If no card cross-reference exists for the account, then the system shall show 'Account ID NOT found...', and for any other lookup failure it shall show 'Unable to lookup XREF AIX file...'.

#### Acceptance criteria

1. If no card cross-reference exists for the account, then the system shall show 'Account ID NOT found...', and for any other lookup failure it shall show 'Unable to lookup XREF AIX file...'. (rules ABTP-BR-257)
2. GIVEN Account ID: 00000000002; Cross-reference on file: no WHEN the Bill Payment function processes these inputs THEN Message 'Account ID NOT found...' is shown (ABTP-C27-AC-03; ABTP-BR-257)
3. GIVEN Cross-reference read: fails for another reason WHEN the Bill Payment function processes these inputs THEN Message 'Unable to lookup XREF AIX file...' is shown (ABTP-C27-AC-04; ABTP-BR-257)

### Requirement 3: ABTP-REQ-F-224 (business rule)

**Business need (ABTP-C27-N-04):** The system shall give each payment transaction a unique ID one higher than the highest existing transaction ID, starting at 1 when there are no transactions.

**As built today:** When the user has confirmed the payment with 'Y' or 'y' and no earlier check has failed, the system shall give the new payment transaction an ID equal to the highest existing transaction ID plus one.

#### Acceptance criteria

1. When the user has confirmed the payment with 'Y' or 'y' and no earlier check has failed, the system shall give the new payment transaction an ID equal to the highest existing transaction ID plus one. (rules ABTP-BR-256, ABTP-BR-258)
2. GIVEN Confirm: Y; Highest existing transaction ID: 0000000000000457; Account balance: 250.00 WHEN the Bill Payment function processes these inputs THEN The new payment transaction gets ID 0000000000000458 (ABTP-C27-AC-02; ABTP-BR-256)
3. GIVEN Highest transaction ID on file: 0000000000001234 WHEN the Bill Payment Posting processes these inputs THEN New transaction ID is 0000000000001235 (ABTP-C27-AC-05; ABTP-BR-258)

### Requirement 4: ABTP-REQ-F-225 (business rule)

**Business need (ABTP-C27-N-04):** The system shall give each payment transaction a unique ID one higher than the highest existing transaction ID, starting at 1 when there are no transactions.

**As built today:** When no earlier transaction is found while reading back from the end of the transaction file, the system shall treat the last transaction ID as zero, so the new payment gets transaction ID 1.

#### Acceptance criteria

1. When no earlier transaction is found while reading back from the end of the transaction file, the system shall treat the last transaction ID as zero, so the new payment gets transaction ID 1. (rules ABTP-BR-259, ABTP-BR-258)
2. GIVEN Transactions on file: none; Confirm: Y WHEN the Bill Payment function processes these inputs THEN The payment is written with transaction ID 0000000000000001 (ABTP-C27-AC-06; ABTP-BR-259)

### Requirement 5: ABTP-REQ-F-226 (business rule)

**Business need (ABTP-C27-N-02):** The system shall record each bill payment as a transaction against the card linked to the account. The transaction has type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', amount equal to the full balance paid, merchant ID 999999999, merchant name 'BILL PAYMENT', city 'N/A' and ZIP 'N/A'. Its origin and processing times are both the moment of payment.

**As built today:** When a confirmed bill payment is posted, the system shall write a transaction with type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', amount equal to the full current balance, and the card number from the account's card cross-reference.

#### Acceptance criteria

1. When a confirmed bill payment is posted, the system shall write a transaction with type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', amount equal to the full current balance, and the card number from the account's card cross-reference. (rules ABTP-BR-260)
2. GIVEN Current balance: 1250.00; Card on cross-reference: 4111111111111111 WHEN the Bill Payment Posting processes these inputs THEN Transaction type '02', category 2, 'POS TERM', 'BILL PAYMENT - ONLINE', amount 1250.00, card 4111111111111111 (ABTP-C27-AC-07; ABTP-BR-260)

### Requirement 6: ABTP-REQ-F-227 (business rule)

**Business need (ABTP-C27-N-02):** The system shall record each bill payment as a transaction against the card linked to the account. The transaction has type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', amount equal to the full balance paid, merchant ID 999999999, merchant name 'BILL PAYMENT', city 'N/A' and ZIP 'N/A'. Its origin and processing times are both the moment of payment.

**As built today:** The system shall fill the payment transaction's merchant fields with merchant ID 999999999, name 'BILL PAYMENT', city 'N/A' and ZIP 'N/A'.

#### Acceptance criteria

1. The system shall fill the payment transaction's merchant fields with merchant ID 999999999, name 'BILL PAYMENT', city 'N/A' and ZIP 'N/A'. (rules ABTP-BR-261)
2. GIVEN Confirm: Y WHEN the Bill Payment Posting processes these inputs THEN Merchant 999999999 'BILL PAYMENT', city 'N/A', ZIP 'N/A' (ABTP-C27-AC-08; ABTP-BR-261)

### Requirement 7: ABTP-REQ-F-228 (design note)

**Business need (ABTP-C27-N-02):** The system shall record each bill payment as a transaction against the card linked to the account. The transaction has type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', amount equal to the full balance paid, merchant ID 999999999, merchant name 'BILL PAYMENT', city 'N/A' and ZIP 'N/A'. Its origin and processing times are both the moment of payment.

**As built today:** The system shall stamp both the origin and processing timestamps of the payment transaction with the current date and time as 'YYYY-MM-DD HH:MM:SS' with the fraction of a second set to zeros.

#### Acceptance criteria

1. The system shall stamp both the origin and processing timestamps of the payment transaction with the current date and time as 'YYYY-MM-DD HH:MM:SS' with the fraction of a second set to zeros. (rules ABTP-BR-262)
2. GIVEN A confirmed bill payment is posted when the system clock reads 2026-03-14 09:26:53.871 WHEN The payment transaction is written THEN Both the origin timestamp and the processing timestamp read '2026-03-14 09:26:53' with the fraction of a second set to zeros (ABTP-C27-AC-14; ABTP-BR-262)

### Requirement 8: ABTP-REQ-F-229 (business rule)

**Business need (ABTP-C27-N-01):** The system shall pay the account's full current balance on a confirmed bill payment, leaving the current balance at zero.

**As built today:** When a bill payment is confirmed, the system shall pay the account's full current balance, reduce the current balance by that amount to zero and save the account.

#### Acceptance criteria

1. When a bill payment is confirmed, the system shall pay the account's full current balance, reduce the current balance by that amount to zero and save the account. (rules ABTP-BR-263)
2. GIVEN Current balance: 1250.00; Confirm: Y WHEN the Bill Payment Posting processes these inputs THEN Payment transaction of 1250.00 is written and the account balance becomes 0.00 (ABTP-C27-AC-09; ABTP-BR-263)

### Requirement 9: ABTP-REQ-F-230 (error handling)

**Business need (ABTP-C27-N-05):** The system shall record the payment transaction before reducing the balance, so that no balance is reduced without a payment on file. It shall report a failure as 'Tran ID already exist...', 'Unable to Add Bill pay Transaction...', 'Account ID NOT found...' or 'Unable to Update Account...', whichever applies.

**As built today:** When a bill payment is posted, the system shall write the payment transaction before updating the account balance, so that a failed account update leaves the transaction on file.

#### Acceptance criteria

1. When a bill payment is posted, the system shall write the payment transaction before updating the account balance, so that a failed account update leaves the transaction on file. (rules ABTP-BR-264)
2. GIVEN Transaction write: succeeds; Account update: fails WHEN the Bill Payment Posting processes these inputs THEN Transaction stays on file and the screen shows 'Unable to Update Account...' (ABTP-C27-AC-10; ABTP-BR-264)

### Requirement 10: ABTP-REQ-F-231 (error handling)

**Business need (ABTP-C27-N-05):** The system shall record the payment transaction before reducing the balance, so that no balance is reduced without a payment on file. It shall report a failure as 'Tran ID already exist...', 'Unable to Add Bill pay Transaction...', 'Account ID NOT found...' or 'Unable to Update Account...', whichever applies.

**As built today:** If the new payment transaction cannot be written because its transaction ID already exists, then the system shall show 'Tran ID already exist...' with the cursor on the account ID.

#### Acceptance criteria

1. If the new payment transaction cannot be written because its transaction ID already exists, then the system shall show 'Tran ID already exist...' with the cursor on the account ID. (rules ABTP-BR-265)
2. GIVEN New transaction ID: 0000000000000458; ID already on file: yes WHEN the Bill Payment function processes these inputs THEN Message 'Tran ID already exist...' is shown (ABTP-C27-AC-11; ABTP-BR-265) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 11: ABTP-REQ-F-232 (error handling)

**Business need (ABTP-C27-N-05):** The system shall record the payment transaction before reducing the balance, so that no balance is reduced without a payment on file. It shall report a failure as 'Tran ID already exist...', 'Unable to Add Bill pay Transaction...', 'Account ID NOT found...' or 'Unable to Update Account...', whichever applies.

**As built today:** If the payment transaction cannot be written for any other reason, then the system shall show 'Unable to Add Bill pay Transaction...'.

#### Acceptance criteria

1. If the payment transaction cannot be written for any other reason, then the system shall show 'Unable to Add Bill pay Transaction...'. (rules ABTP-BR-266)
2. GIVEN Transaction file write: fails (not a duplicate) WHEN the Bill Payment function processes these inputs THEN Message 'Unable to Add Bill pay Transaction...' is shown (ABTP-C27-AC-12; ABTP-BR-266)

### Requirement 12: ABTP-REQ-F-233 (error handling)

**Business need (ABTP-C27-N-05):** The system shall record the payment transaction before reducing the balance, so that no balance is reduced without a payment on file. It shall report a failure as 'Tran ID already exist...', 'Unable to Add Bill pay Transaction...', 'Account ID NOT found...' or 'Unable to Update Account...', whichever applies.

**As built today:** If saving the updated account fails, then the system shall show 'Account ID NOT found...' if the account no longer exists, otherwise 'Unable to Update Account...', with the cursor on the account ID.

#### Acceptance criteria

1. If saving the updated account fails, then the system shall show 'Account ID NOT found...' if the account no longer exists, otherwise 'Unable to Update Account...', with the cursor on the account ID. (rules ABTP-BR-267)
2. GIVEN Account update result: I/O error WHEN the Bill Payment Posting processes these inputs THEN Message 'Unable to Update Account...' (ABTP-C27-AC-13; ABTP-BR-267) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 13: ABTP-REQ-F-234 (formatting)

**Business need (ABTP-C27-N-06):** The system shall confirm a successful payment to the card holder with 'Payment successful. Your Transaction ID is <id>.' and clear the payment form.

**As built today:** When the payment transaction is written successfully, the system shall clear the account ID, balance and Confirm fields and show 'Payment successful. Your Transaction ID is <id>.' in green.

#### Acceptance criteria

1. When the payment transaction is written successfully, the system shall clear the account ID, balance and Confirm fields and show 'Payment successful. Your Transaction ID is <id>.' in green. (rules ABTP-BR-268)
2. GIVEN An account with current balance 250.00, Confirm 'Y', and the payment transaction is written successfully with ID 0000000000000458 WHEN The bill payment screen is redisplayed THEN The account ID, balance and Confirm fields are blank, and the message 'Payment successful. Your Transaction ID is 0000000000000458.' is shown in green (ABTP-C27-AC-15; ABTP-BR-268)

## Screens and components

### Pay bill (S-BILL-PAY)

Look up an account's current balance and pay it in full, confirmed in a dialog, with the resulting payment transaction shown and linked.

Prototype: `ui-reference/index.html#/S-BILL-PAY`. Replaces the legacy screens COBIL0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Payment result | message | Success (green, with icon and text): 'Payment successful. Your Transaction ID is <id>.' Failure: 'Account ID NOT found...', 'Unable to lookup Account...', 'Unable to lookup XREF AIX file...', 'Tran ID already exist...', 'Unable to Add Bill pay Transaction...' or 'Unable to Update Account...' |  |  | ABTP-REQ-F-223, ABTP-REQ-F-231, ABTP-REQ-F-232 |
| Pay <amount> | button | Records a bill-payment transaction for the full balance on the account's card, then sets the balance to zero |  |  | ABTP-REQ-F-222, ABTP-REQ-F-224 |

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
| ABTP-BR-255 | Retrieve card cross-reference for account | business rule | WHEN a confirmed payment is being posted, THE Bill Payment function SHALL find the card linked to the account through the card cross-reference by account (CXACAIX) and record that card number on the payment transaction. | medium | app/cbl/COBIL00C.cbl:210-211, app/cbl/COBIL00C.cbl:225, app/cbl/COBIL00C.cbl:408-436 |
| ABTP-BR-256 | Generate next payment transaction ID | business rule | WHEN the user has confirmed the payment with 'Y' or 'y' and no earlier check has failed, THE Bill Payment function SHALL look up the card linked to the account and give the new payment transaction an ID equal to the highest existing transaction ID plus one. | medium | app/cbl/COBIL00C.cbl:173-177, app/cbl/COBIL00C.cbl:208-219, app/cbl/COBIL00C.cbl:472-496 |
| ABTP-BR-257 | Retrieve card cross-reference for account | error handling | WHEN no card cross-reference exists for the account, THE Bill Payment function SHALL show 'Account ID NOT found...'; for any other lookup failure it SHALL show 'Unable to lookup XREF AIX file...'. | medium | app/cbl/COBIL00C.cbl:210-211, app/cbl/COBIL00C.cbl:225, app/cbl/COBIL00C.cbl:408-436 |
| ABTP-BR-258 | Bill payment transaction record attributes | design note | THE Bill Payment Posting SHALL number the payment transaction one higher than the highest transaction ID on the transaction file (1 if the file is empty). | high | app/cbl/COBIL00C.cbl:211-233, app/cbl/COBIL00C.cbl:249-267, app/cbl/COBIL00C.cbl:484-488 |
| ABTP-BR-259 | Start numbering from zero when empty | business rule | WHEN no earlier transaction is found while reading back from the end of the transaction file, THE Bill Payment function SHALL treat the last transaction ID as zero, so the new payment gets transaction ID 1. | medium | app/cbl/COBIL00C.cbl:484-488, app/cbl/COBIL00C.cbl:216-219 |
| ABTP-BR-260 | Record bill payment transaction | business rule | WHEN a confirmed bill payment is posted, THE Bill Payment Posting SHALL write a transaction with type '02', category 2, source 'POS TERM', description 'BILL PAYMENT - ONLINE', amount equal to the full current balance, and the card number from the account's card cross-reference. | high | app/cbl/COBIL00C.cbl:211-233, app/cbl/COBIL00C.cbl:249-267, app/cbl/COBIL00C.cbl:484-488 |
| ABTP-BR-261 | Record bill payment transaction | business rule | THE Bill Payment Posting SHALL fill the payment transaction's merchant fields with merchant ID 999999999, name 'BILL PAYMENT', city 'N/A' and ZIP 'N/A'. | high | app/cbl/COBIL00C.cbl:211-233, app/cbl/COBIL00C.cbl:249-267, app/cbl/COBIL00C.cbl:484-488 |
| ABTP-BR-262 | Record bill payment transaction | design note | THE Bill Payment Posting SHALL stamp both the origin and processing timestamps of the payment transaction with the current date and time as 'YYYY-MM-DD HH:MM:SS' with the fraction of a second set to zeros. | high | app/cbl/COBIL00C.cbl:211-233, app/cbl/COBIL00C.cbl:249-267, app/cbl/COBIL00C.cbl:484-488 |
| ABTP-BR-263 | Deduct payment from account balance | business rule | WHEN a bill payment is confirmed, THE Bill Payment Posting SHALL pay the account's full current balance and then reduce the current balance by that amount (to zero) and save the account. | high | app/cbl/COBIL00C.cbl:208-235 |
| ABTP-BR-264 | Payment posting order: transaction written before balance update | error handling | WHEN a bill payment is posted, THE Bill Payment Posting SHALL write the payment transaction before updating the account balance, so a failed account update leaves the transaction on file. | high | app/cbl/COBIL00C.cbl:233-235, app/cbl/COBIL00C.cbl:377-403, app/cbl/COBIL00C.cbl:146-149 |
| ABTP-BR-265 | Reject duplicate transaction ID | error handling | WHEN the new payment transaction cannot be written because its transaction ID already exists, THE Bill Payment function SHALL show 'Tran ID already exist...' with the cursor on the account ID. | medium | app/cbl/COBIL00C.cbl:510-547 |
| ABTP-BR-266 | Reject duplicate transaction ID | error handling | WHEN the payment transaction cannot be written for any other reason, THE Bill Payment function SHALL show 'Unable to Add Bill pay Transaction...'. | medium | app/cbl/COBIL00C.cbl:510-547 |
| ABTP-BR-267 | Save updated account balance | error handling | WHEN saving the updated account fails, THE Bill Payment Posting SHALL show 'Account ID NOT found...' if the account no longer exists, otherwise 'Unable to Update Account...', with the cursor on the account ID. | high | app/cbl/COBIL00C.cbl:233-235, app/cbl/COBIL00C.cbl:377-403, app/cbl/COBIL00C.cbl:146-149 |
| ABTP-BR-268 | Confirm successful payment to operator | formatting | WHEN the payment transaction is written successfully, THE Bill Payment screen SHALL clear the account ID, balance and Confirm fields and show 'Payment successful. Your Transaction ID is <id>.' in green. | high | app/cbl/COBIL00C.cbl:154-244, app/cbl/COBIL00C.cbl:510-532, app/cbl/COBIL00C.cbl:552-566 |

### Worked examples

- ABTP-BR-255: Account ID = 00000000001; Linked card = 4111111111111111; Confirm = Y → The payment transaction is written with card number 4111111111111111
- ABTP-BR-256: Confirm = Y; Highest existing transaction ID = 0000000000000457; Account balance = 250.00 → The new payment transaction gets ID 0000000000000458
- ABTP-BR-257: Account ID = 00000000002; Cross-reference on file = no → Message 'Account ID NOT found...' is shown
- ABTP-BR-257: Cross-reference read = fails for another reason → Message 'Unable to lookup XREF AIX file...' is shown
- ABTP-BR-258: Highest transaction ID on file = 0000000000001234 → New transaction ID is 0000000000001235
- ABTP-BR-259: Transactions on file = none; Confirm = Y → The payment is written with transaction ID 0000000000000001
- ABTP-BR-260: Current balance = 1250.00; Card on cross-reference = 4111111111111111 → Transaction type '02', category 2, 'POS TERM', 'BILL PAYMENT - ONLINE', amount 1250.00, card 4111111111111111
- ABTP-BR-261: Confirm = Y → Merchant 999999999 'BILL PAYMENT', city 'N/A', ZIP 'N/A'
- ABTP-BR-263: Current balance = 1250.00; Confirm = Y → Payment transaction of 1250.00 is written and the account balance becomes 0.00
- ABTP-BR-264: Transaction write = succeeds; Account update = fails → Transaction stays on file and the screen shows 'Unable to Update Account...'
- ABTP-BR-265: New transaction ID = 0000000000000458; ID already on file = yes → Message 'Tran ID already exist...' is shown
- ABTP-BR-266: Transaction file write = fails (not a duplicate) → Message 'Unable to Add Bill pay Transaction...' is shown
- ABTP-BR-267: Account update result = I/O error → Message 'Unable to Update Account...'

## Decision tables

#### Outcome of writing the payment transaction

| Payment transaction write result | Result shown to the operator | Rule |
|---|---|---|
| written successfully | Fields cleared; 'Payment successful. Your Transaction ID is <id>.' in green | ABTP-BR-268 |
| transaction ID already exists | 'Tran ID already exist...', cursor on account ID | ABTP-BR-265 |
| any other failure | 'Unable to Add Bill pay Transaction...' | ABTP-BR-266 |
| written successfully, then account update fails | **Gap:** R27 keeps the transaction on file and R28 shows an update error, but the rules do not say whether the success message with the transaction ID is also shown or how the posted transaction is reconciled with the unchanged balance. | |


## Design notes

- ABTP-BR-258: Take the new transaction ID as the highest existing transaction ID plus one, or 1 when there are none. Do this inside the same unit of work that inserts the transaction, for example with a sequence or a max-key read under a lock. The transaction ID's uniqueness constraint still rejects a collision.
- ABTP-BR-262: Read the current date and time once from the server clock and use it for both the origin and processing timestamps. Format both as 'YYYY-MM-DD HH:MM:SS' with the fractional seconds stored as zeros.

## Open questions

- SME-082: For a bill payment, must the payment record and the reduction of the account balance succeed or fail together? Today the balance can be reduced even if the payment record was not written, and the payment record stays if the balance update fails. (Finance / accounting SME) On ABTP-BR-256, ABTP-BR-259, ABTP-BR-266, ABTP-BR-257, ABTP-BR-263, ABTP-BR-268, ABTP-BR-262, ABTP-BR-267.
- SME-083: Must the new system guarantee that two bill payments made at the same time never get the same transaction ID? Today the ID is the last ID plus one. (Architecture team) On ABTP-BR-256, ABTP-BR-259, ABTP-BR-266, ABTP-BR-257, ABTP-BR-263, ABTP-BR-268, ABTP-BR-262, ABTP-BR-267.
- SME-084: What type and length must a generated bill payment transaction ID have? (Data architecture team) On ABTP-BR-256, ABTP-BR-259, ABTP-BR-266, ABTP-BR-257, ABTP-BR-263, ABTP-BR-268, ABTP-BR-262, ABTP-BR-267.
- SME-085: If the bill payment record is written but saving the account balance then fails, what message should the operator see? (Business analyst) On ABTP-BR-256, ABTP-BR-259, ABTP-BR-266, ABTP-BR-257, ABTP-BR-263, ABTP-BR-268, ABTP-BR-262, ABTP-BR-267.
- SME-086: What should the bill payment screen do when it is opened without any data from the screen that called it? What should it do when the operator returns to it in a way the current rules do not cover? (Business analyst) On ABTP-BR-256, ABTP-BR-259, ABTP-BR-266, ABTP-BR-257, ABTP-BR-263, ABTP-BR-268, ABTP-BR-262, ABTP-BR-267.
- SME-087: Which data store holds bill payment transactions? (Data architecture team) On ABTP-BR-256, ABTP-BR-259, ABTP-BR-266, ABTP-BR-257, ABTP-BR-263, ABTP-BR-268, ABTP-BR-262, ABTP-BR-267.
- SME-088: Should a bill payment be stored as a positive amount with transaction type '02' marking it as a credit? Do the downstream batch postings rely on type 02 and category 2 to treat it as a payment? (Finance / accounting SME) On ABTP-BR-262.
- DEF-007: Is this intended? The confirmed path does not check for errors between steps: if the card cross-reference lookup or the transaction write fails, the balance is still reduced and the account rewritten, so the balance can drop to zero with no payment transaction on file. (Subject-matter expert) On ABTP-BR-263.
- DEF-095: Is this intended? No rollback is done when the account update fails after the transaction is written (and the balance is updated even when the transaction write failed), so the transaction file and account balance can disagree. (Subject-matter expert) On ABTP-BR-267.
- DEF-104: Is this intended? The error flag is not checked again after the card cross-reference lookup or the transaction-file browse. If either fails, the program shows the error but still writes the payment transaction and lowers the account balance. When the cross-reference fails, the transaction is written with a missing or stale card number. (Subject-matter expert) On ABTP-BR-256.
- DEF-106: Is this intended? When the transaction write fails (duplicate ID or another error), the program does not check the error flag. It still subtracts the payment from the account balance and rewrites the account, so the balance drops with no payment transaction on file. (Subject-matter expert) On ABTP-BR-266.
- DEF-107: Is this intended? A failed cross-reference lookup shows the error, but posting goes on. The transaction is written and the balance is reduced without a valid card number. (Subject-matter expert) On ABTP-BR-257.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (15 in all).
