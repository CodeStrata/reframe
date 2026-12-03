# Requirements: Record authorization in pending summary and detail (CADFM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk high

## Introduction

Adds every authorization for a known card to its account's pending-authorization totals and keeps a pending authorization record holding the request and the answer sent. It serves the card issuer's view of what is pending against each account, and must never lose a totals update or record silently: if the totals cannot be saved, processing stops.

**User story:** As a card issuer, I want each authorization for a known card added to the account's pending authorization summary and stored as a pending authorization detail, so that pending approved and declined totals and the authorization history are kept up to date.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C03-N-01**: The system shall open pending-authorization totals for an account the first time one of its cards is authorized, starting from zero and carrying the account and customer numbers. (restates CADFM-REQ-F-014)
- **CADFM-C03-N-02**: The system shall keep one set of pending-authorization totals per account, updated with every authorization for its cards. (restates CADFM-REQ-F-015)
- **CADFM-C03-N-03**: The system shall stop processing and log critical error 'I003' 'IMS UPDATE SUMRY FAILED' with the card number when an account's pending totals cannot be saved. (restates CADFM-REQ-F-016)
- **CADFM-C03-N-04**: The system shall refresh the pending totals' credit limit and cash limit from the account on every authorization, approved or declined. (restates CADFM-REQ-F-017)
- **CADFM-C03-N-05**: The system shall count each approved authorization in the account's approved count, add its approved amount to the approved total and the credit balance, and set the cash balance to $0.00. (restates CADFM-REQ-F-018)
- **CADFM-C03-N-06**: The system shall count each declined authorization in the account's declined count and declined total. (restates CADFM-REQ-F-019)
- **CADFM-C03-N-07**: The system shall keep, for every authorization of a known card, a pending authorization record of the request (date and time, card, type, expiry, message type and source, processing code, amount, merchant details, transaction ID) and of the response code, reason code and approved amount sent, with the request's authorization time as its authorization ID code. (restates CADFM-REQ-F-020, CADFM-REQ-F-021)
- **CADFM-C03-N-08**: The system shall present each account's pending authorizations newest first. (restates CADFM-REQ-F-022)

## Requirements

### Requirement 1: CADFM-REQ-F-014 (business rule)

**Business need (CADFM-C03-N-01):** The system shall open pending-authorization totals for an account the first time one of its cards is authorized, starting from zero and carrying the account and customer numbers.

**As built today:** When no pending authorization summary exists yet for the card's account, the system shall start a new summary with every count, amount, limit and balance at zero, keyed by the account number from the card cross-reference and carrying its customer number, and add it as a new record.

#### Acceptance criteria

1. When no pending authorization summary exists yet for the card's account, the system shall start a new summary with every count, amount, limit and balance at zero, keyed by the account number from the card cross-reference and carrying its customer number, and add it as a new record. (rules CADFM-BR-012, CADFM-BR-013)
2. GIVEN Account: 00000000042 (no summary on file); Decision: approved, $150.00 WHEN the authorization processor processes these inputs THEN A new summary is inserted for account 00000000042 with approved count 1, approved amount $150.00 and credit balance $150.00 (CADFM-C03-AC-01; CADFM-BR-012)
3. GIVEN pending summary for account: none; decision: approved 45.00 WHEN the authorization processor processes these inputs THEN New summary inserted with approved count 1 and approved amount 45.00 (CADFM-C03-AC-02; CADFM-BR-013)

### Requirement 2: CADFM-REQ-F-015 (design note)

**Business need (CADFM-C03-N-02):** The system shall keep one set of pending-authorization totals per account, updated with every authorization for its cards.

**As built today:** When a pending authorization summary already exists for the account, the system shall replace the stored account summary with the updated totals.

#### Acceptance criteria

1. When a pending authorization summary already exists for the account, the system shall replace the stored account summary with the updated totals. (rules CADFM-BR-014)
2. GIVEN pending summary for account: exists; decision: approved 45.00 WHEN the authorization processor processes these inputs THEN Existing summary is replaced with approved count +1 and credit balance +45.00 (CADFM-C03-AC-03; CADFM-BR-014)

### Requirement 3: CADFM-REQ-F-016 (error handling)

**Business need (CADFM-C03-N-03):** The system shall stop processing and log critical error 'I003' 'IMS UPDATE SUMRY FAILED' with the card number when an account's pending totals cannot be saved.

**As built today:** If the summary cannot be saved, whether replaced because it existed or inserted because it was new, then the system shall log critical error 'I003' 'IMS UPDATE SUMRY FAILED' with the card number and end processing.

#### Acceptance criteria

1. If the summary cannot be saved, whether replaced because it existed or inserted because it was new, then the system shall log critical error 'I003' 'IMS UPDATE SUMRY FAILED' with the card number and end processing. (rules CADFM-BR-015, CADFM-BR-014, CADFM-BR-013)
2. GIVEN Summary save status: not OK WHEN the authorization processor processes these inputs THEN Error 'I003' 'IMS UPDATE SUMRY FAILED' is logged and the run ends (CADFM-C03-AC-04; CADFM-BR-015)

### Requirement 4: CADFM-REQ-F-017 (business rule)

**Business need (CADFM-C03-N-04):** The system shall refresh the pending totals' credit limit and cash limit from the account on every authorization, approved or declined.

**As built today:** When a known card's authorization is processed, the system shall overwrite the summary's credit limit with the account's credit limit and its cash limit with the account's cash credit limit, whether the request was approved or declined.

#### Acceptance criteria

1. When a known card's authorization is processed, the system shall overwrite the summary's credit limit with the account's credit limit and its cash limit with the account's cash credit limit, whether the request was approved or declined. (rules CADFM-BR-016)
2. GIVEN Summary credit limit: $4,000.00; Account credit limit: $5,000.00; Account cash credit limit: $1,000.00 WHEN the authorization processor processes these inputs THEN Summary credit limit becomes $5,000.00 and cash limit $1,000.00 (CADFM-C03-AC-05; CADFM-BR-016)

### Requirement 5: CADFM-REQ-F-018 (business rule)

**Business need (CADFM-C03-N-05):** The system shall count each approved authorization in the account's approved count, add its approved amount to the approved total and the credit balance, and set the cash balance to $0.00.

**As built today:** When the authorization is approved, the system shall add 1 to the summary's approved count, add the approved amount to the approved total and to the credit balance, and set the cash balance to $0.00.

#### Acceptance criteria

1. When the authorization is approved, the system shall add 1 to the summary's approved count, add the approved amount to the approved total and to the credit balance, and set the cash balance to $0.00. (rules CADFM-BR-017)
2. GIVEN Approved count / amount: 3 / $900.00; Credit balance: $4,000.00; Cash balance: $200.00; Approved amount: $150.00 WHEN the authorization processor processes these inputs THEN Approved count 4, approved amount $1,050.00, credit balance $4,150.00, cash balance $0.00 (CADFM-C03-AC-06; CADFM-BR-017)

### Requirement 6: CADFM-REQ-F-019 (business rule)

**Business need (CADFM-C03-N-06):** The system shall count each declined authorization in the account's declined count and declined total.

**As built today:** When the authorization is declined, the system shall add 1 to the summary's declined count and add to the declined total the transaction amount still held from the authorization detail last recorded in the same run, not the current request's amount.

#### Acceptance criteria

1. When the authorization is declined, the system shall add 1 to the summary's declined count and add to the declined total the transaction amount still held from the authorization detail last recorded in the same run, not the current request's amount. (rules CADFM-BR-018)
2. GIVEN Previous request in the run: $80.00, recorded; Current request: $500.00, declined; Declined count / amount: 1 / $300.00 WHEN the authorization processor processes these inputs THEN Declined count 2, declined amount $380.00 (not $800.00) (CADFM-C03-AC-07; CADFM-BR-018)

### Requirement 7: CADFM-REQ-F-020 (business rule)

**Business need (CADFM-C03-N-07):** The system shall keep, for every authorization of a known card, a pending authorization record of the request (date and time, card, type, expiry, message type and source, processing code, amount, merchant details, transaction ID) and of the response code, reason code and approved amount sent, with the request's authorization time as its authorization ID code.

**As built today:** When a request's card is found in the card cross-reference, the system shall, after updating the account summary, store a pending authorization detail under that account's summary holding the request data (original date and time, card, type, expiry, message type and source, processing code, amount, merchant details, transaction ID) and the response sent.

#### Acceptance criteria

1. When a request's card is found in the card cross-reference, the system shall, after updating the account summary, store a pending authorization detail under that account's summary holding the request data (original date and time, card, type, expiry, message type and source, processing code, amount, merchant details, transaction ID) and the response sent. (rules CADFM-BR-019)
2. GIVEN card in cross-reference: not found WHEN the authorization processor processes these inputs THEN No pending authorization detail is stored (CADFM-C03-AC-08; CADFM-BR-019)

### Requirement 8: CADFM-REQ-F-021 (business rule)

**Business need (CADFM-C03-N-07):** The system shall keep, for every authorization of a known card, a pending authorization record of the request (date and time, card, type, expiry, message type and source, processing code, amount, merchant details, transaction ID) and of the response code, reason code and approved amount sent, with the request's authorization time as its authorization ID code.

**As built today:** The system shall record in the stored pending authorization detail the response code, reason code and approved amount it sent, and the request's authorization time as the authorization ID code.

#### Acceptance criteria

1. The system shall record in the stored pending authorization detail the response code, reason code and approved amount it sent, and the request's authorization time as the authorization ID code. (rules CADFM-BR-020)
2. GIVEN request authorization time: 143015; response code: '00'; approved amount: 45.00 WHEN the authorization processor processes these inputs THEN Detail stores authorization ID code 143015, response code '00', reason '0000' and approved amount 45.00 (CADFM-C03-AC-09; CADFM-BR-020)

### Requirement 9: CADFM-REQ-F-022 (design note)

**Business need (CADFM-C03-N-08):** The system shall present each account's pending authorizations newest first.

**As built today:** The system shall key each pending authorization detail by an inverted date (99999 minus the current YYDDD date) and an inverted time (999999999 minus the current HHMMSS time times 1000 plus milliseconds), so that the newest authorizations sort first.

#### Acceptance criteria

1. The system shall key each pending authorization detail by an inverted date (99999 minus the current YYDDD date) and an inverted time (999999999 minus the current HHMMSS time times 1000 plus milliseconds), so that the newest authorizations sort first. (rules CADFM-BR-021)
2. GIVEN current date YYDDD: 26335; current time: 14:30:15.250 WHEN the authorization processor processes these inputs THEN Date key 73664; time key 856984749 (CADFM-C03-AC-10; CADFM-BR-021)
