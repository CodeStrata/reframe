# Requirements: Look up an account to view (ABTP-C23)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk medium

## Introduction

Validates the account number a customer service user enters and resolves it, through the card cross-reference, to the account and its customer. It serves customer service users answering account enquiries. It must never show the wrong account and must always say clearly why an account could not be shown.

**User story:** As a customer service user, I want to enter an account number and have it validated and resolved to its account and customer, so that I see the right account or a clear reason why it could not be shown.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C23-N-01**: The system shall reject a blank or '*' account number with 'No input received', mark the account field in red and clear the account in context. (restates ABTP-REQ-F-188, ABTP-REQ-F-189)
- **ABTP-C23-N-02**: The system shall accept only a non-zero 11-digit account number, rejecting others with 'Account Filter must be a non-zero 11 digit number', marking the field in red and clearing the account in context. (restates ABTP-REQ-F-190, ABTP-REQ-F-191)
- **ABTP-C23-N-03**: The system shall find the account's customer and card through the card cross-reference, then show the account and that customer. (restates ABTP-REQ-F-192, ABTP-REQ-F-193)
- **ABTP-C23-N-04**: The system shall tell the user when the account is not in the cross-reference ('Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>', without looking further), not in the account master ('Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>') or its customer is not in the customer master ('CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>'). (restates ABTP-REQ-F-194, ABTP-REQ-F-195, ABTP-REQ-F-196)
- **ABTP-C23-N-05**: The system shall report any other lookup failure as 'File Error: READ on <file> returned RESP <code>,RESP2 <code>', naming the cross-reference, account or customer store, in place of any earlier message. (restates ABTP-REQ-F-197)
- **ABTP-C23-N-06**: The system shall show only the first not-found or validation message raised in a request. (restates ABTP-REQ-F-198)

## Requirements

### Requirement 1: ABTP-REQ-F-188 (business rule)

**Business need (ABTP-C23-N-01):** The system shall reject a blank or '*' account number with 'No input received', mark the account field in red and clear the account in context.

**As built today:** If the account number entered on the Account View screen is blank or '*', then the system shall reject it with the message 'No input received', show '*' in red in the account field, and reset the account in context to 0.

#### Acceptance criteria

1. If the account number entered on the Account View screen is blank or '*', then the system shall reject it with the message 'No input received', show '*' in red in the account field, and reset the account in context to 0. (rules ABTP-BR-214, ABTP-BR-215, ABTP-BR-216)
2. GIVEN Account number entered: (blank) WHEN the Account View processes these inputs THEN Screen redisplays with 'No input received', the account field shows '*' in red, account in context is 0 (ABTP-C23-AC-01; ABTP-BR-214)
3. GIVEN Account number entered: * WHEN the Account View processes these inputs THEN Screen redisplays with 'No input received', the account field shows '*' in red (ABTP-C23-AC-02; ABTP-BR-214)
4. GIVEN account number entered: (blank) WHEN the Account View Screen processes these inputs THEN Field redisplayed as '*' in red with message 'No input received' (ABTP-C23-AC-03; ABTP-BR-215)
5. GIVEN account number: (blank) WHEN the Account View program processes these inputs THEN Message 'No input received' (ABTP-C23-AC-04; ABTP-BR-216)

### Requirement 2: ABTP-REQ-F-189 (historical artifact)

**Business need (ABTP-C23-N-01):** The system shall reject a blank or '*' account number with 'No input received', mark the account field in red and clear the account in context.

**As built today:** If the account number is blank or '*', then the system shall set 'Account number not provided' only as an interim message that is always replaced by 'No input received' before the screen is sent.

#### Acceptance criteria

1. If the account number is blank or '*', then the system shall set 'Account number not provided' only as an interim message that is always replaced by 'No input received' before the screen is sent. (rules ABTP-BR-217)
2. GIVEN Account number entered: (blank) WHEN the Account View processes these inputs THEN The user sees 'No input received', never 'Account number not provided' (ABTP-C23-AC-05; ABTP-BR-217)

### Requirement 3: ABTP-REQ-F-190 (business rule)

**Business need (ABTP-C23-N-02):** The system shall accept only a non-zero 11-digit account number, rejecting others with 'Account Filter must be a non-zero 11 digit number', marking the field in red and clearing the account in context.

**As built today:** If the account number entered is not 11 digits or is all zeros, then the system shall reject it with 'Account Filter must be a non-zero 11 digit number', show the account field in red, and reset the account in context to 0.

#### Acceptance criteria

1. If the account number entered is not 11 digits or is all zeros, then the system shall reject it with 'Account Filter must be a non-zero 11 digit number', show the account field in red, and reset the account in context to 0. (rules ABTP-BR-218)
2. GIVEN Account number entered: 12345 WHEN the Account View processes these inputs THEN Rejected with 'Account Filter must be a non-zero 11 digit number', field in red (ABTP-C23-AC-06; ABTP-BR-218)
3. GIVEN Account number entered: 00000000000 WHEN the Account View processes these inputs THEN Rejected with 'Account Filter must be a non-zero 11 digit number', account in context is 0 (ABTP-C23-AC-07; ABTP-BR-218)

### Requirement 4: ABTP-REQ-F-191 (business rule)

**Business need (ABTP-C23-N-02):** The system shall accept only a non-zero 11-digit account number, rejecting others with 'Account Filter must be a non-zero 11 digit number', marking the field in red and clearing the account in context.

**As built today:** When the account number entered is 11 digits and not all zeros, the system shall accept it as the account in context and go on to look the account up.

#### Acceptance criteria

1. When the account number entered is 11 digits and not all zeros, the system shall accept it as the account in context and go on to look the account up. (rules ABTP-BR-219)
2. GIVEN Account number entered: 00000012345 WHEN the Account View processes these inputs THEN Accepted; account 00000012345 becomes the account in context and is looked up (ABTP-C23-AC-08; ABTP-BR-219)

### Requirement 5: ABTP-REQ-F-192 (business rule)

**Business need (ABTP-C23-N-03):** The system shall find the account's customer and card through the card cross-reference, then show the account and that customer.

**As built today:** When the user submits a valid account number, the system shall look up the card cross-reference by account number (CXACAIX), then the account master (ACCTDAT) by account number, then the customer master (CUSTDAT) by the customer id taken from the cross-reference, and show what it found.

#### Acceptance criteria

1. When the user submits a valid account number, the system shall look up the card cross-reference by account number (CXACAIX), then the account master (ACCTDAT) by account number, then the customer master (CUSTDAT) by the customer id taken from the cross-reference, and show what it found. (rules ABTP-BR-220)
2. GIVEN Account 00000012345 is in the card cross-reference with customer id 000000123, in the account master, and customer 000000123 is in the customer master WHEN The user submits account number 00000012345 on the Account View screen THEN The cross-reference is read by account number, then the account master by account number, then the customer master by customer id 000000123, and the screen shows the account and customer details (ABTP-C23-AC-10; ABTP-BR-220)

### Requirement 6: ABTP-REQ-F-193 (design note)

**Business need (ABTP-C23-N-03):** The system shall find the account's customer and card through the card cross-reference, then show the account and that customer.

**As built today:** When the cross-reference record for the account is found, the system shall take the customer id and card number for the account from it.

#### Acceptance criteria

1. When the cross-reference record for the account is found, the system shall take the customer id and card number for the account from it. (rules ABTP-BR-221)
2. GIVEN Account number: 00000012345; Cross-reference: customer 000000042, card 4111111111111111 WHEN the account view processes these inputs THEN Customer 000000042 is the one read from the customer master; card 4111111111111111 is kept for the session. (ABTP-C23-AC-09; ABTP-BR-221)

### Requirement 7: ABTP-REQ-F-194 (business rule)

**Business need (ABTP-C23-N-04):** The system shall tell the user when the account is not in the cross-reference ('Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>', without looking further), not in the account master ('Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>') or its customer is not in the customer master ('CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>').

**As built today:** If the account number is not in the card cross-reference, then the system shall mark the account entry in error, show 'Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>' and stop without reading the account or customer master.

#### Acceptance criteria

1. If the account number is not in the card cross-reference, then the system shall mark the account entry in error, show 'Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>' and stop without reading the account or customer master. (rules ABTP-BR-222)
2. GIVEN Account 00000099999 is not in the card cross-reference WHEN The user submits account number 00000099999 THEN The account entry is in error, 'Account:00000099999 not found in Cross ref file. Resp:<code> Reas:<code>' is shown with the returned codes, and neither the account master nor the customer master is read (ABTP-C23-AC-11; ABTP-BR-222)

### Requirement 8: ABTP-REQ-F-195 (business rule)

**Business need (ABTP-C23-N-04):** The system shall tell the user when the account is not in the cross-reference ('Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>', without looking further), not in the account master ('Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>') or its customer is not in the customer master ('CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>').

**As built today:** If the account number is not in the account master, then the system shall mark the account entry in error and show 'Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>'.

#### Acceptance criteria

1. If the account number is not in the account master, then the system shall mark the account entry in error and show 'Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>'. (rules ABTP-BR-223)
2. GIVEN Account 00000012345 is in the card cross-reference but not in the account master WHEN The user submits account number 00000012345 THEN The account entry is in error and 'Account:00000012345 not found in Acct Master file.Resp:<code> Reas:<code>' is shown with the returned codes (ABTP-C23-AC-12; ABTP-BR-223)

### Requirement 9: ABTP-REQ-F-196 (business rule)

**Business need (ABTP-C23-N-04):** The system shall tell the user when the account is not in the cross-reference ('Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>', without looking further), not in the account master ('Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>') or its customer is not in the customer master ('CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>').

**As built today:** If the customer id from the cross-reference is not in the customer master and no earlier message has been set, then the system shall show 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>'.

#### Acceptance criteria

1. If the customer id from the cross-reference is not in the customer master and no earlier message has been set, then the system shall show 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>'. (rules ABTP-BR-224)
2. GIVEN Account 00000012345 is in the cross-reference with customer id 000000123 and in the account master, customer 000000123 is not in the customer master, and no earlier message is set WHEN The user submits account number 00000012345 THEN 'CustId:000000123 not found in customer master.Resp: <code> REAS:<code>' is shown with the returned codes (ABTP-C23-AC-13; ABTP-BR-224)

### Requirement 10: ABTP-REQ-F-197 (error handling)

**Business need (ABTP-C23-N-05):** The system shall report any other lookup failure as 'File Error: READ on <file> returned RESP <code>,RESP2 <code>', naming the cross-reference, account or customer store, in place of any earlier message.

**As built today:** If a read of the cross-reference, account master or customer master fails for any reason other than record not found, then the system shall mark the entry in error and show 'File Error: READ on <file> returned RESP <code>,RESP2 <code>' naming CXACAIX, ACCTDAT or CUSTDAT, replacing any earlier message.

#### Acceptance criteria

1. If a read of the cross-reference, account master or customer master fails for any reason other than record not found, then the system shall mark the entry in error and show 'File Error: READ on <file> returned RESP <code>,RESP2 <code>' naming CXACAIX, ACCTDAT or CUSTDAT, replacing any earlier message. (rules ABTP-BR-225, ABTP-BR-226)
2. GIVEN Reading the account master for a valid account fails with a response other than record not found, after an earlier message was set WHEN The user submits the account number THEN The entry is in error and 'File Error: READ on ACCTDAT returned RESP <code>,RESP2 <code>' is shown with the returned codes, replacing the earlier message (ABTP-C23-AC-14; ABTP-BR-225, ABTP-BR-226)

### Requirement 11: ABTP-REQ-F-198 (error handling)

**Business need (ABTP-C23-N-06):** The system shall show only the first not-found or validation message raised in a request.

**As built today:** If a not-found or validation check fails after another check in the same request has already set an error message, then the system shall keep the earlier message and not show the later one.

#### Acceptance criteria

1. If a not-found or validation check fails after another check in the same request has already set an error message, then the system shall keep the earlier message and not show the later one. (rules ABTP-BR-227)
2. GIVEN Account 00000012345 is in the cross-reference but not in the account master, and its customer is not in the customer master WHEN The user submits account number 00000012345 THEN Only 'Account:00000012345 not found in Acct Master file.Resp:<code> Reas:<code>' is shown; the customer-not-found message is not (ABTP-C23-AC-15; ABTP-BR-227)
