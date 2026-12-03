# Feature specification: Decide and answer card authorization requests

**Feature:** CADFM-C09 · Card Authorization Decision and Fraud Management · Card Authorization Control

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CADFM-C09)

As a card authorization requester, I want each authorization request answered with an approve or decline decision and a reason code, so that the card transaction can proceed or be refused promptly.

Sends the approve or decline answer back to whoever asked for the authorization, with a reason code that explains a decline. It serves the merchant-side requester waiting on the answer, and must never answer without the correct reason ('0000' approved, '3100' unknown card, account or customer, '4100' insufficient funds) nor let the answer be held back by later failures.

**Acceptance scenarios:**

1. **Given** decision: approved, **when** the authorization processor processes these inputs, **then** Response code '00', reason '0000' (CADFM-C09-AC-01)
2. **Given** card in cross-reference: found; account record: not found; pending summary: none, **when** the account was not found, or the customer was not found, THE authorization processor processes these inputs, **then** Declined with response code '05', reason '3100' (CADFM-C09-AC-02)
3. **Given** customer record: not found; amount: above available credit, **when** the account was not found, or the customer was not found, THE authorization processor processes these inputs, **then** Declined with reason '3100' (not '4100') (CADFM-C09-AC-03)
4. **Given** available credit: 100.00; amount: 150.00; account and customer: found, **when** the authorization processor processes these inputs, **then** Declined with response code '05', reason '4100' (CADFM-C09-AC-04)
5. **Given** declined request: any, **when** the authorization processor processes these inputs, **then** Reason is '3100' or '4100'; '4200', '4300', '5100', '5200' and '9000' do not occur (CADFM-C09-AC-05)
6. **Given** decision: declined for insufficient funds, **when** the authorization processor processes these inputs, **then** The reply carries response code '05', reason '4100' and approved amount 0.00. (CADFM-C09-AC-06)
7. **Given** request correlation id: X; request reply-to queue: R, **when** the authorization processor processes these inputs, **then** The reply is put on queue R with correlation id X and expires if not read within 5 seconds. (CADFM-C09-AC-07)
8. **Given** reply put result: failed, **when** the authorization processor processes these inputs, **then** An error record with location 'M004' and message 'FAILED TO PUT ON REPLY MQ' is logged and the processor stops taking further requests. (CADFM-C09-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C09-N-01**: The system shall give every authorization answer a reason code: '0000' when approved, '3100' when declined because the card, account or customer was not found, and '4100' when declined for insufficient available credit otherwise. (restates CADFM-REQ-F-063, CADFM-REQ-F-064, CADFM-REQ-F-065)
- **CADFM-C09-N-02**: The system shall reserve decline reason codes '4200' card not active, '4300' account closed, '5100' card fraud, '5200' merchant fraud and '9000' any other decline. (restates CADFM-REQ-F-066)
- **CADFM-C09-N-03**: The system shall answer each authorization with the card number, transaction id, authorization id code (the request's authorization time), response code ('00' or '05'), reason code and approved amount. (restates CADFM-REQ-F-067)
- **CADFM-C09-N-04**: The system shall send each authorization answer to the reply destination named in the request, matched by the request's correlation id, regardless of later record-keeping failures, and let it lapse if not collected within 5 seconds. (restates CADFM-REQ-F-068, CADFM-REQ-N-001)
- **CADFM-C09-N-05**: The system shall log critical error 'M004' 'FAILED TO PUT ON REPLY MQ' with the completion and reason codes and stop processing when an answer cannot be sent. (restates CADFM-REQ-F-069)

## Requirements

### Functional requirements

- **CADFM-REQ-F-063** (business rule): The system shall give every authorization answer a reason code: '0000' when approved, '3100' when declined because the card, account or customer was not found, and '4100' when declined for insufficient available credit otherwise. *As built today:* When a request is approved, the system shall return reason code '0000'. Rules: CADFM-BR-061.
- **CADFM-REQ-F-064** (business rule): The system shall give every authorization answer a reason code: '0000' when approved, '3100' when declined because the card, account or customer was not found, and '4100' when declined for insufficient available credit otherwise. *As built today:* When a request is declined and the card was not in the cross-reference, the account was not found, or the customer was not found, the system shall return reason code '3100'. Rules: CADFM-BR-062.
- **CADFM-REQ-F-065** (business rule): The system shall give every authorization answer a reason code: '0000' when approved, '3100' when declined because the card, account or customer was not found, and '4100' when declined for insufficient available credit otherwise. *As built today:* When a request is declined for insufficient available credit and none of the not-found conditions applies, the system shall return reason code '4100'. Rules: CADFM-BR-063.
- **CADFM-REQ-F-066** (historical artifact): The system shall reserve decline reason codes '4200' card not active, '4300' account closed, '5100' card fraud, '5200' merchant fraud and '9000' any other decline. *As built today:* The system shall map card not active to '4200', account closed to '4300', card fraud to '5100', merchant fraud to '5200' and any other decline to '9000', noting that nothing in the legacy program sets these conditions so these codes are never returned today. Rules: CADFM-BR-064.
- **CADFM-REQ-F-067** (design note): The system shall answer each authorization with the card number, transaction id, authorization id code (the request's authorization time), response code ('00' or '05'), reason code and approved amount. *As built today:* When the approve or decline decision for an authorization request has been made, the system shall build the reply as comma-separated text of card number, transaction id, authorization id code (the request's auth time), response code ('00' or '05'), reason code and approved amount, each followed by a comma. Rules: CADFM-BR-065.
- **CADFM-REQ-F-068** (design note): The system shall send each authorization answer to the reply destination named in the request, matched by the request's correlation id, regardless of later record-keeping failures, and let it lapse if not collected within 5 seconds. *As built today:* The system shall put the reply on the reply-to queue named in the request as a reply message carrying the request's correlation id. Rules: CADFM-BR-066.
- **CADFM-REQ-N-001** (design note): The system shall send each authorization answer to the reply destination named in the request, matched by the request's correlation id, regardless of later record-keeping failures, and let it lapse if not collected within 5 seconds. *As built today:* The system shall send the reply non-persistent, expiring after 50 tenths of a second, and outside the unit of work so it is sent even if later database updates are backed out. Rules: CADFM-BR-066.
- **CADFM-REQ-F-069** (error handling): The system shall log critical error 'M004' 'FAILED TO PUT ON REPLY MQ' with the completion and reason codes and stop processing when an answer cannot be sent. *As built today:* If the reply cannot be put on the reply queue, then the system shall write critical error 'M004' 'FAILED TO PUT ON REPLY MQ' with the MQ completion and reason codes to the CSSL log and end the run. Rules: CADFM-BR-067.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CADFM-BR-061 | Assign decline reason code | business rule | WHEN a request is approved, THE authorization processor SHALL return reason code '0000'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:664-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:137-145, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:647-651 |
| CADFM-BR-062 | Assign decline reason code | business rule | WHEN a request is declined and the card was not in the cross-reference, the account was not found, or the customer was not found, THE authorization processor SHALL return reason code '3100'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:664-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:137-145, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:647-651 |
| CADFM-BR-063 | Assign decline reason code | business rule | WHEN a request is declined for insufficient available credit and none of the not-found conditions applies, THE authorization processor SHALL return reason code '4100'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:664-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:137-145, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:647-651 |
| CADFM-BR-064 | Assign decline reason code | historical artifact | THE authorization processor SHALL map card not active to '4200', account closed to '4300', card fraud to '5100', merchant fraud to '5200' and any other decline to '9000', but nothing in the program sets these conditions, so these codes are never returned today. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:664-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:137-145, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:647-651 |
| CADFM-BR-065 | Format comma-separated authorization response | design note | WHEN the approve or decline decision for an authorization request has been made, THE authorization processor SHALL build the reply as comma-separated text of card number, transaction id, authorization id code (the request's auth time), response code ('00' or '05'), reason code and approved amount, each followed by a comma. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:660-662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:685-698, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:720-731, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:738-779 |
| CADFM-BR-066 | Send authorization response to requester | design note | THE authorization processor SHALL put the reply on the reply-to queue named in the request, as a reply message carrying the request's correlation id, non-persistent, expiring after 50 tenths of a second, and outside the unit of work so it is sent even if later database updates are backed out. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:660-662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:685-698, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:720-731, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:738-779 |
| CADFM-BR-067 | Send authorization response to requester | error handling | WHEN the reply cannot be put on the reply queue, THE authorization processor SHALL write a critical error 'M004' 'FAILED TO PUT ON REPLY MQ' with the MQ completion and reason codes to the CSSL log and end the run. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:660-662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:685-698, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:720-731, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:738-779 |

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

- SME-127: When an authorization is recorded, the account summary is updated and then the authorization detail is written as a separate step. If writing the detail fails, the run ends and the summary update is not reversed. Should the new system treat the summary update and the detail write as one all-or-nothing step? (Authorization domain architect) On CADFM-BR-064, CADFM-BR-065, CADFM-BR-067.
- SME-128: The approve/decline reply is sent to the requester before the authorization is recorded. If recording then fails, the requester has a reply but no matching recorded authorization exists. Is that acceptable, or must the authorization be recorded before the reply is sent? (Authorization business owner) On CADFM-BR-064, CADFM-BR-065, CADFM-BR-066, CADFM-BR-067.
- SME-129: On every approval, the account's pending cash balance is reset to zero instead of being added to. Is that intended or a legacy defect? And should the declined amount recorded on a decline be the amount of the current request? (Authorization business owner) On CADFM-BR-064, CADFM-BR-065, CADFM-BR-067.
- SME-130: An authorization is recorded whenever the card is found, even if its account record is missing, and the account summary's limits are refreshed from the account each time. What credit and cash limits should be used when the account record cannot be found? (Authorization domain architect) On CADFM-BR-064, CADFM-BR-065, CADFM-BR-067.
- SME-131: The warnings for a missing account and a missing customer read 'ACCT NOT FOUND IN XREF' and 'CUST NOT FOUND IN XREF', although the lookups are against the account and customer files, not the cross-reference. Should these messages be kept word for word or corrected? (Operations support) On CADFM-BR-064, CADFM-BR-065, CADFM-BR-067.
- SME-132: The decline reasons 4200 (card not active), 4300 (account closed), 5100 (card fraud) and 5200 (merchant fraud) exist, but nothing in the current authorization process ever triggers them because the card status, account status and fraud checks are not implemented. What conditions should trigger each of these declines, and should the new system implement those checks? (Card authorization policy owner / Fraud management team) On CADFM-BR-062, CADFM-BR-064, CADFM-BR-065, CADFM-BR-067.
- SME-133: What format and length should the date and time parts of the authorization detail key (stored in reverse order so the newest come first) have in the new data store? (Data architect) On CADFM-BR-064, CADFM-BR-065, CADFM-BR-067.
- DEF-086: Is this intended? A customer-not-found condition takes precedence over insufficient funds, so a decline for lack of credit is reported as '3100' when the customer record is missing; the reasons 4200-5200 can never be returned because their conditions are never set (the profile step that might set them is an empty stub). (Subject-matter expert) On CADFM-BR-062, CADFM-BR-064.
- DEF-100: Is this intended? The STRING pointer (WS-RESP-LENGTH) starts at 1 and is never reset between messages, so the reply length sent includes one extra byte, and for the second and later requests in the same run the new reply is appended after the previous one in the 200-byte buffer, sending earlier replies' text and eventually overflowing. (Subject-matter expert) On CADFM-BR-065, CADFM-BR-066, CADFM-BR-067.

### Decision table gaps

- Authorization reason code: No rule says whether a request can be approved when the card, account or customer is not found.
- Authorization reason code: No rule says whether a request can be approved with insufficient available credit.
- Authorization reason code: Codes 4200-5200 are mapped but no rule sets these conditions; confirm whether they should be implemented and how they rank against 3100 and 4100.
