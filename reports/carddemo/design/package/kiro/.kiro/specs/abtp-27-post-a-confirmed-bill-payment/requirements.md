# Requirements: Post a confirmed bill payment (ABTP-C27)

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
