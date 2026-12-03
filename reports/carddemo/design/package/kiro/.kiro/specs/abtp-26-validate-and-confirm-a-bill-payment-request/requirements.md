# Requirements: Validate and confirm a bill payment request (ABTP-C26)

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
