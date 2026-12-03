# Requirements: Decide and answer card authorization requests (CADFM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk high

## Introduction

Sends the approve or decline answer back to whoever asked for the authorization, with a reason code that explains a decline. It serves the merchant-side requester waiting on the answer, and must never answer without the correct reason ('0000' approved, '3100' unknown card, account or customer, '4100' insufficient funds) nor let the answer be held back by later failures.

**User story:** As a card authorization requester, I want each authorization request answered with an approve or decline decision and a reason code, so that the card transaction can proceed or be refused promptly.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C09-N-01**: The system shall give every authorization answer a reason code: '0000' when approved, '3100' when declined because the card, account or customer was not found, and '4100' when declined for insufficient available credit otherwise. (restates CADFM-REQ-F-063, CADFM-REQ-F-064, CADFM-REQ-F-065)
- **CADFM-C09-N-02**: The system shall reserve decline reason codes '4200' card not active, '4300' account closed, '5100' card fraud, '5200' merchant fraud and '9000' any other decline. (restates CADFM-REQ-F-066)
- **CADFM-C09-N-03**: The system shall answer each authorization with the card number, transaction id, authorization id code (the request's authorization time), response code ('00' or '05'), reason code and approved amount. (restates CADFM-REQ-F-067)
- **CADFM-C09-N-04**: The system shall send each authorization answer to the reply destination named in the request, matched by the request's correlation id, regardless of later record-keeping failures, and let it lapse if not collected within 5 seconds. (restates CADFM-REQ-F-068, CADFM-REQ-N-001)
- **CADFM-C09-N-05**: The system shall log critical error 'M004' 'FAILED TO PUT ON REPLY MQ' with the completion and reason codes and stop processing when an answer cannot be sent. (restates CADFM-REQ-F-069)

## Requirements

### Requirement 1: CADFM-REQ-F-063 (business rule)

**Business need (CADFM-C09-N-01):** The system shall give every authorization answer a reason code: '0000' when approved, '3100' when declined because the card, account or customer was not found, and '4100' when declined for insufficient available credit otherwise.

**As built today:** When a request is approved, the system shall return reason code '0000'.

#### Acceptance criteria

1. When a request is approved, the system shall return reason code '0000'. (rules CADFM-BR-061)
2. GIVEN decision: approved WHEN the authorization processor processes these inputs THEN Response code '00', reason '0000' (CADFM-C09-AC-01; CADFM-BR-061)

### Requirement 2: CADFM-REQ-F-064 (business rule)

**Business need (CADFM-C09-N-01):** The system shall give every authorization answer a reason code: '0000' when approved, '3100' when declined because the card, account or customer was not found, and '4100' when declined for insufficient available credit otherwise.

**As built today:** When a request is declined and the card was not in the cross-reference, the account was not found, or the customer was not found, the system shall return reason code '3100'.

#### Acceptance criteria

1. When a request is declined and the card was not in the cross-reference, the account was not found, or the customer was not found, the system shall return reason code '3100'. (rules CADFM-BR-062)
2. GIVEN card in cross-reference: found; account record: not found; pending summary: none WHEN the account was not found, or the customer was not found, THE authorization processor processes these inputs THEN Declined with response code '05', reason '3100' (CADFM-C09-AC-02; CADFM-BR-062)
3. GIVEN customer record: not found; amount: above available credit WHEN the account was not found, or the customer was not found, THE authorization processor processes these inputs THEN Declined with reason '3100' (not '4100') (CADFM-C09-AC-03; CADFM-BR-062)

### Requirement 3: CADFM-REQ-F-065 (business rule)

**Business need (CADFM-C09-N-01):** The system shall give every authorization answer a reason code: '0000' when approved, '3100' when declined because the card, account or customer was not found, and '4100' when declined for insufficient available credit otherwise.

**As built today:** When a request is declined for insufficient available credit and none of the not-found conditions applies, the system shall return reason code '4100'.

#### Acceptance criteria

1. When a request is declined for insufficient available credit and none of the not-found conditions applies, the system shall return reason code '4100'. (rules CADFM-BR-063)
2. GIVEN available credit: 100.00; amount: 150.00; account and customer: found WHEN the authorization processor processes these inputs THEN Declined with response code '05', reason '4100' (CADFM-C09-AC-04; CADFM-BR-063)

### Requirement 4: CADFM-REQ-F-066 (historical artifact)

**Business need (CADFM-C09-N-02):** The system shall reserve decline reason codes '4200' card not active, '4300' account closed, '5100' card fraud, '5200' merchant fraud and '9000' any other decline.

**As built today:** The system shall map card not active to '4200', account closed to '4300', card fraud to '5100', merchant fraud to '5200' and any other decline to '9000', noting that nothing in the legacy program sets these conditions so these codes are never returned today.

#### Acceptance criteria

1. The system shall map card not active to '4200', account closed to '4300', card fraud to '5100', merchant fraud to '5200' and any other decline to '9000', noting that nothing in the legacy program sets these conditions so these codes are never returned today. (rules CADFM-BR-064)
2. GIVEN declined request: any WHEN the authorization processor processes these inputs THEN Reason is '3100' or '4100'; '4200', '4300', '5100', '5200' and '9000' do not occur (CADFM-C09-AC-05; CADFM-BR-064)

### Requirement 5: CADFM-REQ-F-067 (design note)

**Business need (CADFM-C09-N-03):** The system shall answer each authorization with the card number, transaction id, authorization id code (the request's authorization time), response code ('00' or '05'), reason code and approved amount.

**As built today:** When the approve or decline decision for an authorization request has been made, the system shall build the reply as comma-separated text of card number, transaction id, authorization id code (the request's auth time), response code ('00' or '05'), reason code and approved amount, each followed by a comma.

#### Acceptance criteria

1. When the approve or decline decision for an authorization request has been made, the system shall build the reply as comma-separated text of card number, transaction id, authorization id code (the request's auth time), response code ('00' or '05'), reason code and approved amount, each followed by a comma. (rules CADFM-BR-065)
2. GIVEN decision: declined for insufficient funds WHEN the authorization processor processes these inputs THEN The reply carries response code '05', reason '4100' and approved amount 0.00. (CADFM-C09-AC-06; CADFM-BR-065)

### Requirement 6: CADFM-REQ-F-068 (design note)

**Business need (CADFM-C09-N-04):** The system shall send each authorization answer to the reply destination named in the request, matched by the request's correlation id, regardless of later record-keeping failures, and let it lapse if not collected within 5 seconds.

**As built today:** The system shall put the reply on the reply-to queue named in the request as a reply message carrying the request's correlation id.

#### Acceptance criteria

1. The system shall put the reply on the reply-to queue named in the request as a reply message carrying the request's correlation id. (rules CADFM-BR-066)
2. GIVEN request correlation id: X; request reply-to queue: R WHEN the authorization processor processes these inputs THEN The reply is put on queue R with correlation id X and expires if not read within 5 seconds. (CADFM-C09-AC-07; CADFM-BR-066)

### Requirement 7: CADFM-REQ-N-001 (design note)

**Business need (CADFM-C09-N-04):** The system shall send each authorization answer to the reply destination named in the request, matched by the request's correlation id, regardless of later record-keeping failures, and let it lapse if not collected within 5 seconds.

**As built today:** The system shall send the reply non-persistent, expiring after 50 tenths of a second, and outside the unit of work so it is sent even if later database updates are backed out.

#### Acceptance criteria

1. The system shall send the reply non-persistent, expiring after 50 tenths of a second, and outside the unit of work so it is sent even if later database updates are backed out. (rules CADFM-BR-066)
2. GIVEN request correlation id: X; request reply-to queue: R WHEN the authorization processor processes these inputs THEN The reply is put on queue R with correlation id X and expires if not read within 5 seconds. (CADFM-C09-AC-07; CADFM-BR-066)

### Requirement 8: CADFM-REQ-F-069 (error handling)

**Business need (CADFM-C09-N-05):** The system shall log critical error 'M004' 'FAILED TO PUT ON REPLY MQ' with the completion and reason codes and stop processing when an answer cannot be sent.

**As built today:** If the reply cannot be put on the reply queue, then the system shall write critical error 'M004' 'FAILED TO PUT ON REPLY MQ' with the MQ completion and reason codes to the CSSL log and end the run.

#### Acceptance criteria

1. If the reply cannot be put on the reply queue, then the system shall write critical error 'M004' 'FAILED TO PUT ON REPLY MQ' with the MQ completion and reason codes to the CSSL log and end the run. (rules CADFM-BR-067)
2. GIVEN reply put result: failed WHEN the authorization processor processes these inputs THEN An error record with location 'M004' and message 'FAILED TO PUT ON REPLY MQ' is logged and the processor stops taking further requests. (CADFM-C09-AC-08; CADFM-BR-067)
