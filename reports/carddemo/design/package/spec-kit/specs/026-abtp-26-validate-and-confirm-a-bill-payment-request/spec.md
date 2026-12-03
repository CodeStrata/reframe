# Feature specification: Validate and confirm a bill payment request

**Feature:** ABTP-C26 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C26)

As a card holder, I want the system to check my account and ask me to confirm before it pays, so that no payment is made by mistake or against an account with nothing owed.

Checks a bill payment request before any money moves. It requires an account ID, finds the account, refuses when nothing is owed, and shows the balance so the card holder can confirm or cancel. It must never post a payment without an explicit 'Y' or 'y' confirmation, and never against an account whose balance is zero or less.

**Acceptance scenarios:**

1. **Given** Account ID (ACTIDINI): blank, **when** the Bill Payment Validation processes these inputs, **then** The payment is not processed and the screen shows 'Acct ID can NOT be empty...' with the cursor on Account ID (ABTP-C26-AC-01)
2. **Given** Account ID (ACTIDINI): 00000000001, **when** the Bill Payment Validation processes these inputs, **then** No error; the account is looked up and the payment process continues (ABTP-C26-AC-02)
3. **Given** Account ID: 00000000001; Confirm: X, **when** the Bill Payment screen processes these inputs, **then** Message 'Invalid value. Valid values are (Y/N)...'; no payment (ABTP-C26-AC-03)
4. **Given** Account ID: 00000000001; Confirm: "", **when** the Bill Payment function processes these inputs, **then** The account is read and its current balance is shown, with the message 'Confirm to make a bill payment...' (ABTP-C26-AC-04)
5. **Given** Account ID: 99999999999; Account on file: no, **when** the Bill Payment function processes these inputs, **then** Message 'Account ID NOT found...' is shown and no payment is made (ABTP-C26-AC-05)
6. **Given** Account ID: 00000000001; Account file read: fails for another reason, **when** the Bill Payment function processes these inputs, **then** Message 'Unable to lookup Account...' is shown (ABTP-C26-AC-06)
7. **Given** Account ID: 00000000001; ACCT-CURR-BAL: 0.00, **when** the Bill Payment Validation processes these inputs, **then** The payment is refused and the screen shows 'You have nothing to pay...' (ABTP-C26-AC-07)
8. **Given** Account ID: 00000000001; ACCT-CURR-BAL: -25.00, **when** the Bill Payment Validation processes these inputs, **then** The payment is refused and the screen shows 'You have nothing to pay...' (ABTP-C26-AC-08)
9. **Given** Account ID: 00000000001; ACCT-CURR-BAL: 150.75, **when** the Bill Payment Validation processes these inputs, **then** No error; the bill payment can go ahead (ABTP-C26-AC-09)
10. **Given** Account ID: 00000000001; Confirm: (blank); Current balance on file: 500.00, **when** the Bill Payment screen processes these inputs, **then** Balance 500.00 is shown with the message 'Confirm to make a bill payment...'; no transaction is written (ABTP-C26-AC-10)
11. **Given** Account ID: 00000000001; Confirm: y; Current balance on file: 500.00, **when** the Bill Payment screen processes these inputs, **then** A payment of 500.00 is posted (ABTP-C26-AC-11)
12. **Given** Account ID: 00000000001; Confirm: N, **when** the Bill Payment function processes these inputs, **then** No payment is made; a blank bill payment screen is shown with the cursor on Account ID (ABTP-C26-AC-12)
13. **Given** Account ID: 00000000001; Confirm: N, **when** the Bill Payment screen processes these inputs, **then** Screen is redisplayed empty; no payment is made (ABTP-C26-AC-13)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C26-N-01**: The system shall require an account ID for every bill payment and reject an empty one with 'Acct ID can NOT be empty...'. (restates ABTP-REQ-F-214)
- **ABTP-C26-N-02**: The system shall look up the entered account and hold it so that its balance cannot change between the check and the payment. It shall show 'Account ID NOT found...' when the account does not exist and 'Unable to lookup Account...' when the lookup fails for any other reason. (restates ABTP-REQ-F-216, ABTP-REQ-F-217)
- **ABTP-C26-N-03**: The system shall refuse a bill payment when the account's current balance is zero or less, showing 'You have nothing to pay...'. (restates ABTP-REQ-F-218)
- **ABTP-C26-N-04**: The system shall pay only after an explicit confirmation. It first shows the current balance and asks 'Confirm to make a bill payment...'. It posts the payment only on 'Y' or 'y'. On 'N' or 'n' it cancels with nothing posted and all fields cleared. Any other value is rejected with 'Invalid value. Valid values are (Y/N)...'. (restates ABTP-REQ-F-215, ABTP-REQ-F-219, ABTP-REQ-F-220, ABTP-REQ-F-221)

## Requirements

### Functional requirements

- **ABTP-REQ-F-214** (business rule): The system shall require an account ID for every bill payment and reject an empty one with 'Acct ID can NOT be empty...'. *As built today:* If the account ID is blank or low-values, then the system shall mark the request in error and redisplay the screen with 'Acct ID can NOT be empty...'. Rules: ABTP-BR-246.
- **ABTP-REQ-F-215** (business rule): The system shall pay only after an explicit confirmation. It first shows the current balance and asks 'Confirm to make a bill payment...'. It posts the payment only on 'Y' or 'y'. On 'N' or 'n' it cancels with nothing posted and all fields cleared. Any other value is rejected with 'Invalid value. Valid values are (Y/N)...'. *As built today:* If the Confirm field holds anything other than 'Y', 'y', 'N', 'n' or blank, then the system shall reject the request and redisplay it with 'Invalid value. Valid values are (Y/N)...' and the cursor on the Confirm field. Rules: ABTP-BR-247.
- **ABTP-REQ-F-216** (design note): The system shall look up the entered account and hold it so that its balance cannot change between the check and the payment. It shall show 'Account ID NOT found...' when the account does not exist and 'Unable to lookup Account...' when the lookup fails for any other reason. *As built today:* When an account ID is entered and the confirmation entry is 'Y', 'y' or blank, the system shall read that account from the account file and lock it for update. Rules: ABTP-BR-248.
- **ABTP-REQ-F-217** (business rule): The system shall look up the entered account and hold it so that its balance cannot change between the check and the payment. It shall show 'Account ID NOT found...' when the account does not exist and 'Unable to lookup Account...' when the lookup fails for any other reason. *As built today:* If the entered account does not exist, then the system shall show 'Account ID NOT found...' and place the cursor on the account ID, and for any other read failure it shall show 'Unable to lookup Account...'. Rules: ABTP-BR-249.
- **ABTP-REQ-F-218** (business rule): The system shall refuse a bill payment when the account's current balance is zero or less, showing 'You have nothing to pay...'. *As built today:* If an account ID was entered and the account's current balance is zero or less, then the system shall mark the request in error and redisplay the screen with 'You have nothing to pay...'. Rules: ABTP-BR-250.
- **ABTP-REQ-F-219** (business rule): The system shall pay only after an explicit confirmation. It first shows the current balance and asks 'Confirm to make a bill payment...'. It posts the payment only on 'Y' or 'y'. On 'N' or 'n' it cancels with nothing posted and all fields cleared. Any other value is rejected with 'Invalid value. Valid values are (Y/N)...'. *As built today:* When the operator presses Enter with an account ID and the Confirm field blank, the system shall read the account, show its current balance and ask 'Confirm to make a bill payment...' with the cursor on the Confirm field, without posting any payment. Rules: ABTP-BR-251.
- **ABTP-REQ-F-220** (business rule): The system shall pay only after an explicit confirmation. It first shows the current balance and asks 'Confirm to make a bill payment...'. It posts the payment only on 'Y' or 'y'. On 'N' or 'n' it cancels with nothing posted and all fields cleared. Any other value is rejected with 'Invalid value. Valid values are (Y/N)...'. *As built today:* When the operator presses Enter with an account ID and Confirm 'Y' or 'y', the system shall treat the payment as confirmed, read the account and post the payment. Rules: ABTP-BR-252.
- **ABTP-REQ-F-221** (business rule): The system shall pay only after an explicit confirmation. It first shows the current balance and asks 'Confirm to make a bill payment...'. It posts the payment only on 'Y' or 'y'. On 'N' or 'n' it cancels with nothing posted and all fields cleared. Any other value is rejected with 'Invalid value. Valid values are (Y/N)...'. *As built today:* When an account ID is entered and the confirmation entry is 'N' or 'n', the system shall make no payment and show the screen again with the account ID, balance, confirmation and message cleared. Rules: ABTP-BR-253, ABTP-BR-254.

### Business rules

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

### Key entities

- CVACT01Y (file record)
- CVACT03Y (file record)
- CVTRA05Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-082: For a bill payment, must the payment record and the reduction of the account balance succeed or fail together? Today the balance can be reduced even if the payment record was not written, and the payment record stays if the balance update fails. (Finance / accounting SME) On ABTP-BR-246, ABTP-BR-250, ABTP-BR-247, ABTP-BR-253, ABTP-BR-249, ABTP-BR-251, ABTP-BR-252.
- SME-083: Must the new system guarantee that two bill payments made at the same time never get the same transaction ID? Today the ID is the last ID plus one. (Architecture team) On ABTP-BR-246, ABTP-BR-250, ABTP-BR-247, ABTP-BR-253, ABTP-BR-249, ABTP-BR-251, ABTP-BR-252.
- SME-084: What type and length must a generated bill payment transaction ID have? (Data architecture team) On ABTP-BR-246, ABTP-BR-250, ABTP-BR-247, ABTP-BR-253, ABTP-BR-249, ABTP-BR-251, ABTP-BR-252.
- SME-085: If the bill payment record is written but saving the account balance then fails, what message should the operator see? (Business analyst) On ABTP-BR-246, ABTP-BR-250, ABTP-BR-247, ABTP-BR-253, ABTP-BR-249, ABTP-BR-251, ABTP-BR-252.
- SME-086: What should the bill payment screen do when it is opened without any data from the screen that called it? What should it do when the operator returns to it in a way the current rules do not cover? (Business analyst) On ABTP-BR-246, ABTP-BR-250, ABTP-BR-247, ABTP-BR-253, ABTP-BR-249, ABTP-BR-251, ABTP-BR-252.
- SME-087: Which data store holds bill payment transactions? (Data architecture team) On ABTP-BR-246, ABTP-BR-250, ABTP-BR-247, ABTP-BR-253, ABTP-BR-249, ABTP-BR-251, ABTP-BR-252.

### Decision table gaps

- Bill payment request handling on Enter: Both R1 and R3 apply; the rules do not say which check wins and which message is shown.
- Bill payment request handling on Enter: R1 gives an error while R21 clears all fields; the rules do not settle which happens when no account ID is entered.
- Bill payment request handling on Enter: R7 shows 'Unable to lookup Account...'; whether the cursor is placed on the account ID is not stated.
