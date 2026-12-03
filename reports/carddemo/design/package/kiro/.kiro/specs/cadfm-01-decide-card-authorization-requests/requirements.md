# Requirements: Decide card authorization requests (CADFM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk high

## Introduction

Approves or declines every incoming card authorization request against the card's account and the credit still available on it, for the card issuer and the merchants waiting on an answer. It must never approve an amount above the available credit, and must never approve a card it cannot find; such requests are declined with reason '3100' and are not recorded.

**User story:** As a card issuer, I want each incoming card authorization request approved or declined against the card's account and available credit, so that purchases are only authorized within the credit available.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C01-N-01**: The system shall answer every authorization request, approving it by default and recording it only when the card is known to the issuer. (restates CADFM-REQ-F-001)
- **CADFM-C01-N-02**: The system shall decline a request with response '05' and reason '4100' (insufficient funds) when its amount exceeds the available credit, taken as the pending credit limit minus the pending credit balance when pending authorizations exist, otherwise as the account credit limit minus its current balance, and shall approve an amount equal to the available credit. (restates CADFM-REQ-F-002, CADFM-REQ-F-003)
- **CADFM-C01-N-03**: The system shall decline with response '05' and reason '3100', whatever the amount, any request whose card or account cannot be found. (restates CADFM-REQ-F-004, CADFM-REQ-F-007)
- **CADFM-C01-N-04**: The system shall answer an approval with response code '00' and the full requested amount approved, and a decline with response code '05' and an approved amount of 0. (restates CADFM-REQ-F-005)
- **CADFM-C01-N-05**: The system shall log warning 'A001' 'CARD NOT FOUND IN XREF' with the card number when a request names an unknown card, still reply to it, and leave the account's pending authorizations untouched. (restates CADFM-REQ-F-006, CADFM-REQ-F-007)

## Requirements

### Requirement 1: CADFM-REQ-F-001 (business rule)

**Business need (CADFM-C01-N-01):** The system shall answer every authorization request, approving it by default and recording it only when the card is known to the issuer.

**As built today:** When an authorization request has been parsed, the system shall start from an approve decision, look up the card, read the account, customer and pending authorization summary only when the card is found, make the decision, send the response, and record the authorization only when the card is found.

#### Acceptance criteria

1. When an authorization request has been parsed, the system shall start from an approve decision, look up the card, read the account, customer and pending authorization summary only when the card is found, make the decision, send the response, and record the authorization only when the card is found. (rules CADFM-BR-001)
2. GIVEN card in cross-reference: not found WHEN the authorization processor processes these inputs THEN Response sent ('05', reason '3100' on the first request of a task); nothing recorded in the pending authorization store (CADFM-C01-AC-01; CADFM-BR-001)
3. GIVEN card in cross-reference: found WHEN the authorization processor processes these inputs THEN Account, customer and summary read; response sent; summary updated and detail stored (CADFM-C01-AC-02; CADFM-BR-001)

### Requirement 2: CADFM-REQ-F-002 (business rule)

**Business need (CADFM-C01-N-02):** The system shall decline a request with response '05' and reason '4100' (insufficient funds) when its amount exceeds the available credit, taken as the pending credit limit minus the pending credit balance when pending authorizations exist, otherwise as the account credit limit minus its current balance, and shall approve an amount equal to the available credit.

**As built today:** When a pending authorization summary exists for the account, the system shall compute available credit as the summary credit limit minus the summary credit balance and decline the request with response '05' and reason '4100' (insufficient funds) when the amount exceeds it, approving an amount equal to available credit.

#### Acceptance criteria

1. When a pending authorization summary exists for the account, the system shall compute available credit as the summary credit limit minus the summary credit balance and decline the request with response '05' and reason '4100' (insufficient funds) when the amount exceeds it, approving an amount equal to available credit. (rules CADFM-BR-002)
2. GIVEN Summary credit limit: $5,000.00; Summary credit balance: $4,800.00; Amount: $250.00 WHEN the authorization processor processes these inputs THEN Declined '05', reason '4100' (CADFM-C01-AC-03; CADFM-BR-002)
3. GIVEN Summary credit limit: $5,000.00; Summary credit balance: $4,800.00; Amount: $200.00 WHEN the authorization processor processes these inputs THEN Approved '00' for $200.00 (CADFM-C01-AC-04; CADFM-BR-002)

### Requirement 3: CADFM-REQ-F-003 (business rule)

**Business need (CADFM-C01-N-02):** The system shall decline a request with response '05' and reason '4100' (insufficient funds) when its amount exceeds the available credit, taken as the pending credit limit minus the pending credit balance when pending authorizations exist, otherwise as the account credit limit minus its current balance, and shall approve an amount equal to the available credit.

**As built today:** When no pending authorization summary exists but the account record was found, the system shall compute available credit as the account credit limit minus the account current balance and decline the request with response '05' and reason '4100' when the amount exceeds it.

#### Acceptance criteria

1. When no pending authorization summary exists but the account record was found, the system shall compute available credit as the account credit limit minus the account current balance and decline the request with response '05' and reason '4100' when the amount exceeds it. (rules CADFM-BR-003)
2. GIVEN Summary: none; Account credit limit: $3,000.00; Account current balance: $2,900.00; Amount: $150.00 WHEN the authorization processor processes these inputs THEN Declined '05', reason '4100' (CADFM-C01-AC-05; CADFM-BR-003)

### Requirement 4: CADFM-REQ-F-004 (business rule)

**Business need (CADFM-C01-N-03):** The system shall decline with response '05' and reason '3100', whatever the amount, any request whose card or account cannot be found.

**As built today:** When neither a pending authorization summary nor the account record was found, the system shall decline the request with response '05' and reason '3100', regardless of amount.

#### Acceptance criteria

1. When neither a pending authorization summary nor the account record was found, the system shall decline the request with response '05' and reason '3100', regardless of amount. (rules CADFM-BR-004)
2. GIVEN Summary: none; Account: not found; Amount: $10.00 WHEN the authorization processor processes these inputs THEN Declined '05', reason '3100' (CADFM-C01-AC-06; CADFM-BR-004)

### Requirement 5: CADFM-REQ-F-005 (business rule)

**Business need (CADFM-C01-N-04):** The system shall answer an approval with response code '00' and the full requested amount approved, and a decline with response code '05' and an approved amount of 0.

**As built today:** When the authorization decision is decline, the system shall set response code '05' with approved amount 0, and when it is approve, the system shall set response code '00' with the full requested amount as the approved amount.

#### Acceptance criteria

1. When the authorization decision is decline, the system shall set response code '05' with approved amount 0, and when it is approve, the system shall set response code '00' with the full requested amount as the approved amount. (rules CADFM-BR-005)
2. GIVEN Requested transaction amount: 250.00; Available credit (limit minus balance): 1000.00 WHEN the Authorization Response Coding processes these inputs THEN Approved: response code '00', approved amount 250.00 (CADFM-C01-AC-07; CADFM-BR-005)
3. GIVEN Requested transaction amount: 1200.00; Available credit (limit minus balance): 1000.00 WHEN the Authorization Response Coding processes these inputs THEN Declined: response code '05', approved amount 0 (CADFM-C01-AC-08; CADFM-BR-005)
4. GIVEN Card number: not in card cross-reference; Requested transaction amount: 50.00 WHEN the Authorization Response Coding processes these inputs THEN Declined: response code '05', approved amount 0 (CADFM-C01-AC-09; CADFM-BR-005)

### Requirement 6: CADFM-REQ-F-006 (business rule)

**Business need (CADFM-C01-N-05):** The system shall log warning 'A001' 'CARD NOT FOUND IN XREF' with the card number when a request names an unknown card, still reply to it, and leave the account's pending authorizations untouched.

**As built today:** When the card number is not in the card cross-reference, the system shall log warning 'A001' 'CARD NOT FOUND IN XREF' with the card number, treat card and account as not found, skip the account, customer and summary reads, and continue to the decision.

#### Acceptance criteria

1. When the card number is not in the card cross-reference, the system shall log warning 'A001' 'CARD NOT FOUND IN XREF' with the card number, treat card and account as not found, skip the account, customer and summary reads, and continue to the decision. (rules CADFM-BR-006)
2. GIVEN Card: 4111111111111111 (not in cross-reference) WHEN the authorization processor processes these inputs THEN Warning 'A001' 'CARD NOT FOUND IN XREF' is logged and processing continues (CADFM-C01-AC-10; CADFM-BR-006)

### Requirement 7: CADFM-REQ-F-007 (business rule)

**Business need (CADFM-C01-N-03, CADFM-C01-N-05):** The system shall decline with response '05' and reason '3100', whatever the amount, any request whose card or account cannot be found. The system shall log warning 'A001' 'CARD NOT FOUND IN XREF' with the card number when a request names an unknown card, still reply to it, and leave the account's pending authorizations untouched.

**As built today:** When the card is not in the card cross-reference, the system shall still send a reply, normally declined '05' with reason '3100', without updating the pending authorization summary or recording an authorization detail.

#### Acceptance criteria

1. When the card is not in the card cross-reference, the system shall still send a reply, normally declined '05' with reason '3100', without updating the pending authorization summary or recording an authorization detail. (rules CADFM-BR-007)
2. GIVEN Card: 4111111111111111 (not in cross-reference); Earlier request in run: none WHEN the authorization processor processes these inputs THEN Reply '05' reason '3100'; no summary or detail written (CADFM-C01-AC-11; CADFM-BR-007)
