# Feature specification: Decide card authorization requests

**Feature:** CADFM-C01 · Card Authorization Decision and Fraud Management · Card Authorization Control

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CADFM-C01)

As a card issuer, I want each incoming card authorization request approved or declined against the card's account and available credit, so that purchases are only authorized within the credit available.

Approves or declines every incoming card authorization request against the card's account and the credit still available on it, for the card issuer and the merchants waiting on an answer. It must never approve an amount above the available credit, and must never approve a card it cannot find; such requests are declined with reason '3100' and are not recorded.

**Acceptance scenarios:**

1. **Given** card in cross-reference: not found, **when** the authorization processor processes these inputs, **then** Response sent ('05', reason '3100' on the first request of a task); nothing recorded in the pending authorization store (CADFM-C01-AC-01)
2. **Given** card in cross-reference: found, **when** the authorization processor processes these inputs, **then** Account, customer and summary read; response sent; summary updated and detail stored (CADFM-C01-AC-02)
3. **Given** Summary credit limit: $5,000.00; Summary credit balance: $4,800.00; Amount: $250.00, **when** the authorization processor processes these inputs, **then** Declined '05', reason '4100' (CADFM-C01-AC-03)
4. **Given** Summary credit limit: $5,000.00; Summary credit balance: $4,800.00; Amount: $200.00, **when** the authorization processor processes these inputs, **then** Approved '00' for $200.00 (CADFM-C01-AC-04)
5. **Given** Summary: none; Account credit limit: $3,000.00; Account current balance: $2,900.00; Amount: $150.00, **when** the authorization processor processes these inputs, **then** Declined '05', reason '4100' (CADFM-C01-AC-05)
6. **Given** Summary: none; Account: not found; Amount: $10.00, **when** the authorization processor processes these inputs, **then** Declined '05', reason '3100' (CADFM-C01-AC-06)
7. **Given** Requested transaction amount: 250.00; Available credit (limit minus balance): 1000.00, **when** the Authorization Response Coding processes these inputs, **then** Approved: response code '00', approved amount 250.00 (CADFM-C01-AC-07)
8. **Given** Requested transaction amount: 1200.00; Available credit (limit minus balance): 1000.00, **when** the Authorization Response Coding processes these inputs, **then** Declined: response code '05', approved amount 0 (CADFM-C01-AC-08)
9. **Given** Card number: not in card cross-reference; Requested transaction amount: 50.00, **when** the Authorization Response Coding processes these inputs, **then** Declined: response code '05', approved amount 0 (CADFM-C01-AC-09)
10. **Given** Card: 4111111111111111 (not in cross-reference), **when** the authorization processor processes these inputs, **then** Warning 'A001' 'CARD NOT FOUND IN XREF' is logged and processing continues (CADFM-C01-AC-10)
11. **Given** Card: 4111111111111111 (not in cross-reference); Earlier request in run: none, **when** the authorization processor processes these inputs, **then** Reply '05' reason '3100'; no summary or detail written (CADFM-C01-AC-11)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C01-N-01**: The system shall answer every authorization request, approving it by default and recording it only when the card is known to the issuer. (restates CADFM-REQ-F-001)
- **CADFM-C01-N-02**: The system shall decline a request with response '05' and reason '4100' (insufficient funds) when its amount exceeds the available credit, taken as the pending credit limit minus the pending credit balance when pending authorizations exist, otherwise as the account credit limit minus its current balance, and shall approve an amount equal to the available credit. (restates CADFM-REQ-F-002, CADFM-REQ-F-003)
- **CADFM-C01-N-03**: The system shall decline with response '05' and reason '3100', whatever the amount, any request whose card or account cannot be found. (restates CADFM-REQ-F-004, CADFM-REQ-F-007)
- **CADFM-C01-N-04**: The system shall answer an approval with response code '00' and the full requested amount approved, and a decline with response code '05' and an approved amount of 0. (restates CADFM-REQ-F-005)
- **CADFM-C01-N-05**: The system shall log warning 'A001' 'CARD NOT FOUND IN XREF' with the card number when a request names an unknown card, still reply to it, and leave the account's pending authorizations untouched. (restates CADFM-REQ-F-006, CADFM-REQ-F-007)

## Requirements

### Functional requirements

- **CADFM-REQ-F-001** (business rule): The system shall answer every authorization request, approving it by default and recording it only when the card is known to the issuer. *As built today:* When an authorization request has been parsed, the system shall start from an approve decision, look up the card, read the account, customer and pending authorization summary only when the card is found, make the decision, send the response, and record the authorization only when the card is found. Rules: CADFM-BR-001.
- **CADFM-REQ-F-002** (business rule): The system shall decline a request with response '05' and reason '4100' (insufficient funds) when its amount exceeds the available credit, taken as the pending credit limit minus the pending credit balance when pending authorizations exist, otherwise as the account credit limit minus its current balance, and shall approve an amount equal to the available credit. *As built today:* When a pending authorization summary exists for the account, the system shall compute available credit as the summary credit limit minus the summary credit balance and decline the request with response '05' and reason '4100' (insufficient funds) when the amount exceeds it, approving an amount equal to available credit. Rules: CADFM-BR-002.
- **CADFM-REQ-F-003** (business rule): The system shall decline a request with response '05' and reason '4100' (insufficient funds) when its amount exceeds the available credit, taken as the pending credit limit minus the pending credit balance when pending authorizations exist, otherwise as the account credit limit minus its current balance, and shall approve an amount equal to the available credit. *As built today:* When no pending authorization summary exists but the account record was found, the system shall compute available credit as the account credit limit minus the account current balance and decline the request with response '05' and reason '4100' when the amount exceeds it. Rules: CADFM-BR-003.
- **CADFM-REQ-F-004** (business rule): The system shall decline with response '05' and reason '3100', whatever the amount, any request whose card or account cannot be found. *As built today:* When neither a pending authorization summary nor the account record was found, the system shall decline the request with response '05' and reason '3100', regardless of amount. Rules: CADFM-BR-004.
- **CADFM-REQ-F-005** (business rule): The system shall answer an approval with response code '00' and the full requested amount approved, and a decline with response code '05' and an approved amount of 0. *As built today:* When the authorization decision is decline, the system shall set response code '05' with approved amount 0, and when it is approve, the system shall set response code '00' with the full requested amount as the approved amount. Rules: CADFM-BR-005.
- **CADFM-REQ-F-006** (business rule): The system shall log warning 'A001' 'CARD NOT FOUND IN XREF' with the card number when a request names an unknown card, still reply to it, and leave the account's pending authorizations untouched. *As built today:* When the card number is not in the card cross-reference, the system shall log warning 'A001' 'CARD NOT FOUND IN XREF' with the card number, treat card and account as not found, skip the account, customer and summary reads, and continue to the decision. Rules: CADFM-BR-006.
- **CADFM-REQ-F-007** (business rule): The system shall decline with response '05' and reason '3100', whatever the amount, any request whose card or account cannot be found. The system shall log warning 'A001' 'CARD NOT FOUND IN XREF' with the card number when a request names an unknown card, still reply to it, and leave the account's pending authorizations untouched. *As built today:* When the card is not in the card cross-reference, the system shall still send a reply, normally declined '05' with reason '3100', without updating the pending authorization summary or recording an authorization detail. Rules: CADFM-BR-007.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CADFM-BR-001 | Orchestrate single authorization processing | business rule | WHEN an authorization request has been parsed, THE authorization processor SHALL start from approve, look up the card, read the account, customer and pending summary only when the card is found, make the decision, send the response, and record the authorization only when the card is found. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:438-465 |
| CADFM-BR-002 | Decide credit availability for authorization | business rule | WHEN a pending-authorization summary exists for the account, THE authorization processor SHALL compute available credit as the summary credit limit minus the summary credit balance and decline the request with response '05' and reason '4100' (insufficient funds) when the amount exceeds it; an amount equal to available credit is approved. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:664-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:535-547 |
| CADFM-BR-003 | Decide credit availability for authorization | business rule | WHEN no summary exists but the account record was found, THE authorization processor SHALL compute available credit as the account credit limit minus the account current balance and decline with '05' and reason '4100' when the amount exceeds it. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:664-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:535-547 |
| CADFM-BR-004 | Decide credit availability for authorization | business rule | WHEN neither a summary nor the account record was found, THE authorization processor SHALL decline the request with response '05' and reason '3100', regardless of amount. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:664-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:535-547 |
| CADFM-BR-005 | Set approval or decline response code | business rule | WHEN the authorization decision is decline or approve, THE Authorization Response Coding SHALL set response code '05' with approved amount 0 for declines, or '00' with the full requested amount for approvals | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:685-686,688-696, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:685-696 |
| CADFM-BR-006 | Look up card in cross-reference | business rule | WHEN the card number is not in the card cross-reference, THE authorization processor SHALL log warning 'A001' 'CARD NOT FOUND IN XREF' with the card number, treat card and account as not found, skip the account, customer and summary reads, and continue to the decision. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:445-465, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:472-513, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:680-704, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1000-1020 |
| CADFM-BR-007 | Unknown card handling (XREF lookup) | business rule | WHEN the card is not in the cross-reference, THE authorization processor SHALL still send a reply, normally declined '05' with reason '3100', and SHALL NOT update the pending-authorization summary or record an authorization detail. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:445-465, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:472-513, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:680-704, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1000-1020 |

### Key entities

- CCPAUERY (file record)
- CCPAURQY (file record)
- CVACT01Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- CCPAURLY (working storage)
- CIPAUDTY (working storage)
- CIPAUSMY (working storage)

### Needs clarification

- SME-127: When an authorization is recorded, the account summary is updated and then the authorization detail is written as a separate step. If writing the detail fails, the run ends and the summary update is not reversed. Should the new system treat the summary update and the detail write as one all-or-nothing step? (Authorization domain architect) On CADFM-BR-005, CADFM-BR-001, CADFM-BR-004, CADFM-BR-006.
- SME-128: The approve/decline reply is sent to the requester before the authorization is recorded. If recording then fails, the requester has a reply but no matching recorded authorization exists. Is that acceptable, or must the authorization be recorded before the reply is sent? (Authorization business owner) On CADFM-BR-005, CADFM-BR-001, CADFM-BR-004, CADFM-BR-006.
- SME-129: On every approval, the account's pending cash balance is reset to zero instead of being added to. Is that intended or a legacy defect? And should the declined amount recorded on a decline be the amount of the current request? (Authorization business owner) On CADFM-BR-005, CADFM-BR-001, CADFM-BR-004, CADFM-BR-006.
- SME-130: An authorization is recorded whenever the card is found, even if its account record is missing, and the account summary's limits are refreshed from the account each time. What credit and cash limits should be used when the account record cannot be found? (Authorization domain architect) On CADFM-BR-005, CADFM-BR-001, CADFM-BR-004, CADFM-BR-006.
- SME-131: The warnings for a missing account and a missing customer read 'ACCT NOT FOUND IN XREF' and 'CUST NOT FOUND IN XREF', although the lookups are against the account and customer files, not the cross-reference. Should these messages be kept word for word or corrected? (Operations support) On CADFM-BR-005, CADFM-BR-001, CADFM-BR-004, CADFM-BR-006.
- SME-132: The decline reasons 4200 (card not active), 4300 (account closed), 5100 (card fraud) and 5200 (merchant fraud) exist, but nothing in the current authorization process ever triggers them because the card status, account status and fraud checks are not implemented. What conditions should trigger each of these declines, and should the new system implement those checks? (Card authorization policy owner / Fraud management team) On CADFM-BR-005, CADFM-BR-001, CADFM-BR-004, CADFM-BR-006.
- SME-133: What format and length should the date and time parts of the authorization detail key (stored in reverse order so the newest come first) have in the new data store? (Data architect) On CADFM-BR-005, CADFM-BR-001, CADFM-BR-004, CADFM-BR-006.
- DEF-001: Is this intended? The summary-found flag is never reset per request and is not set when the card is unknown, so after a request that found a summary, a later request whose card is not in the cross-reference is checked against the previous account's summary limit and balance and can be approved. (Subject-matter expert) On CADFM-BR-003, CADFM-BR-004.
- DEF-027: Is this intended? An unknown card is only declined if no earlier request in the same run left the summary-found flag set; otherwise the previous account's summary is used for the credit check and the unknown card can be approved '00'. (Subject-matter expert) On CADFM-BR-006, CADFM-BR-007.
- DEF-137: Is this intended? The pending-summary-found and customer-found flags are not reset between requests in the same task; for an unknown card the summary read is skipped, so if the previous request found a summary, the decision uses that other account's credit limit and balance and can approve an unknown card. (Subject-matter expert) On CADFM-BR-001.

### Decision table gaps

- Authorization approve/decline decision: The rules say an unknown card is 'normally' declined with '3100'; confirm whether any unknown-card request can be answered otherwise.
- Authorization approve/decline decision: No rule says whether a customer not found in the customer master (warning 'A003') affects the approve/decline decision.
