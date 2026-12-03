# Feature specification: Look up card, account, customer and pending summary

**Feature:** CADFM-C02 · Card Authorization Decision and Fraud Management · Card Authorization Control

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CADFM-C02)

As a card issuer, I want the authorization process to read the card cross-reference, account, customer and pending authorization summary and stop on unexpected read failures, so that decisions are made only on reliably read data.

Gathers the card, account, customer and pending-authorization totals an authorization decision depends on. A record that simply does not exist is logged as a warning and the decision carries on; any other failure to read is a critical error that stops processing, so a decision is never made on data that could not be read reliably.

**Acceptance scenarios:**

1. **Given** Cross-reference read: I/O error, **when** the authorization processor processes these inputs, **then** Error 'C001' 'FAILED TO READ XREF FILE' is logged and the run ends (CADFM-C02-AC-01)
2. **Given** account read result: not found, **when** the authorization processor processes these inputs, **then** Warning 'A002' logged; processing continues with account not found (CADFM-C02-AC-02)
3. **Given** account read result: I/O error, **when** the authorization processor processes these inputs, **then** Critical 'C002' logged and the task ends (CADFM-C02-AC-03)
4. **Given** customer read result: not found, **when** the authorization processor processes these inputs, **then** Warning 'A003' logged; processing continues (CADFM-C02-AC-04)
5. **Given** customer read result: I/O error, **when** the authorization processor processes these inputs, **then** Critical 'C003' logged and the task ends (CADFM-C02-AC-05)
6. **Given** summary read status: 'GE', **when** the authorization processor processes these inputs, **then** Summary marked not found; decision uses account master limits (CADFM-C02-AC-06)
7. **Given** summary read status: 'BA', **when** the authorization processor processes these inputs, **then** Critical 'I002' logged and the task ends (CADFM-C02-AC-07)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C02-N-01**: The system shall stop authorization processing and log critical error 'C001' 'FAILED TO READ XREF FILE' with the card number when the card lookup fails for any reason other than the card not existing. (restates CADFM-REQ-F-008)
- **CADFM-C02-N-02**: The system shall treat a card's account as found when it exists, and otherwise as not found with warning 'A002' 'ACCT NOT FOUND IN XREF' logged, so the decision can proceed. (restates CADFM-REQ-F-009)
- **CADFM-C02-N-03**: The system shall stop authorization processing and log critical error 'C002' 'FAILED TO READ ACCT FILE' when the account cannot be read for any reason other than not existing. (restates CADFM-REQ-F-010)
- **CADFM-C02-N-04**: The system shall treat a card's customer as found when it exists, and otherwise as not found with warning 'A003' 'CUST NOT FOUND IN XREF' logged, so the decision can proceed. (restates CADFM-REQ-F-011)
- **CADFM-C02-N-05**: The system shall stop authorization processing and log critical error 'C003' 'FAILED TO READ CUST FILE' when the customer cannot be read for any reason other than not existing. (restates CADFM-REQ-F-012)
- **CADFM-C02-N-06**: The system shall use the account's pending-authorization totals when they exist, treat the account as having none when they do not, and stop with critical error 'I002' 'IMS GET SUMMARY FAILED' when they cannot be read. (restates CADFM-REQ-F-013)

## Requirements

### Functional requirements

- **CADFM-REQ-F-008** (error handling): The system shall stop authorization processing and log critical error 'C001' 'FAILED TO READ XREF FILE' with the card number when the card lookup fails for any reason other than the card not existing. *As built today:* If the card cross-reference read fails for any reason other than not found, then the system shall log critical error 'C001' 'FAILED TO READ XREF FILE' with the card number and end processing. Rules: CADFM-BR-008.
- **CADFM-REQ-F-009** (error handling): The system shall treat a card's account as found when it exists, and otherwise as not found with warning 'A002' 'ACCT NOT FOUND IN XREF' logged, so the decision can proceed. *As built today:* When a found card's account is read from the account master, the system shall mark the account found on success, and mark it not found and log warning 'A002' 'ACCT NOT FOUND IN XREF' when it is not found. Rules: CADFM-BR-009.
- **CADFM-REQ-F-010** (error handling): The system shall stop authorization processing and log critical error 'C002' 'FAILED TO READ ACCT FILE' when the account cannot be read for any reason other than not existing. *As built today:* If reading the account master fails for any reason other than not found, then the system shall log critical error 'C002' 'FAILED TO READ ACCT FILE' and end the task. Rules: CADFM-BR-009.
- **CADFM-REQ-F-011** (error handling): The system shall treat a card's customer as found when it exists, and otherwise as not found with warning 'A003' 'CUST NOT FOUND IN XREF' logged, so the decision can proceed. *As built today:* When a found card's customer is read from the customer master, the system shall mark the customer found on success, and mark it not found and log warning 'A003' 'CUST NOT FOUND IN XREF' when it is not found. Rules: CADFM-BR-010.
- **CADFM-REQ-F-012** (error handling): The system shall stop authorization processing and log critical error 'C003' 'FAILED TO READ CUST FILE' when the customer cannot be read for any reason other than not existing. *As built today:* If reading the customer master fails for any reason other than not found, then the system shall log critical error 'C003' 'FAILED TO READ CUST FILE' and end the task. Rules: CADFM-BR-010.
- **CADFM-REQ-F-013** (error handling): The system shall use the account's pending-authorization totals when they exist, treat the account as having none when they do not, and stop with critical error 'I002' 'IMS GET SUMMARY FAILED' when they cannot be read. *As built today:* When a found card's pending authorization summary is read by account ID, the system shall mark it found on an OK status (blank or 'FW'), mark it not found on 'GE', and otherwise log critical error 'I002' 'IMS GET SUMMARY FAILED' and end the task. Rules: CADFM-BR-011.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CADFM-BR-008 | Look up card in cross-reference | error handling | WHEN the cross-reference read fails for any reason other than not found, THE authorization processor SHALL log critical error 'C001' 'FAILED TO READ XREF FILE' with the card number and end processing. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:445-465, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:472-513, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:680-704, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1000-1020 |
| CADFM-BR-009 | Look up account master record | error handling | WHEN a found card's account is read from the account master (ACCTDAT), THE authorization processor SHALL mark the account found on success; when not found, mark it not found and log warning 'A002' 'ACCT NOT FOUND IN XREF'; on any other failure log critical error 'C002' 'FAILED TO READ ACCT FILE' and end the task. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:520-561, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1023 |
| CADFM-BR-010 | Look up customer master record | error handling | WHEN a found card's customer is read from the customer master (CUSTDAT), THE authorization processor SHALL mark the customer found on success; when not found, mark it not found and log warning 'A003' 'CUST NOT FOUND IN XREF'; on any other failure log critical error 'C003' 'FAILED TO READ CUST FILE' and end the task. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:568-609, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1023 |
| CADFM-BR-011 | Retrieve pending authorization summary | error handling | WHEN a found card's pending authorization summary is read by account ID, THE authorization processor SHALL mark it found on an OK status (blank or 'FW'), mark it not found on 'GE', and otherwise log critical error 'I002' 'IMS GET SUMMARY FAILED' and end the task. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:616-640, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:85-87 |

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

- SME-127: When an authorization is recorded, the account summary is updated and then the authorization detail is written as a separate step. If writing the detail fails, the run ends and the summary update is not reversed. Should the new system treat the summary update and the detail write as one all-or-nothing step? (Authorization domain architect) On CADFM-BR-009, CADFM-BR-011, CADFM-BR-010, CADFM-BR-008.
- SME-128: The approve/decline reply is sent to the requester before the authorization is recorded. If recording then fails, the requester has a reply but no matching recorded authorization exists. Is that acceptable, or must the authorization be recorded before the reply is sent? (Authorization business owner) On CADFM-BR-009, CADFM-BR-011, CADFM-BR-010, CADFM-BR-008.
- SME-129: On every approval, the account's pending cash balance is reset to zero instead of being added to. Is that intended or a legacy defect? And should the declined amount recorded on a decline be the amount of the current request? (Authorization business owner) On CADFM-BR-009, CADFM-BR-011, CADFM-BR-010, CADFM-BR-008.
- SME-130: An authorization is recorded whenever the card is found, even if its account record is missing, and the account summary's limits are refreshed from the account each time. What credit and cash limits should be used when the account record cannot be found? (Authorization domain architect) On CADFM-BR-009, CADFM-BR-011, CADFM-BR-010, CADFM-BR-008.
- SME-131: The warnings for a missing account and a missing customer read 'ACCT NOT FOUND IN XREF' and 'CUST NOT FOUND IN XREF', although the lookups are against the account and customer files, not the cross-reference. Should these messages be kept word for word or corrected? (Operations support) On CADFM-BR-009, CADFM-BR-011, CADFM-BR-010, CADFM-BR-008.
- SME-132: The decline reasons 4200 (card not active), 4300 (account closed), 5100 (card fraud) and 5200 (merchant fraud) exist, but nothing in the current authorization process ever triggers them because the card status, account status and fraud checks are not implemented. What conditions should trigger each of these declines, and should the new system implement those checks? (Card authorization policy owner / Fraud management team) On CADFM-BR-009, CADFM-BR-011, CADFM-BR-010, CADFM-BR-008.
- SME-133: What format and length should the date and time parts of the authorization detail key (stored in reverse order so the newest come first) have in the new data store? (Data architect) On CADFM-BR-009, CADFM-BR-011, CADFM-BR-010, CADFM-BR-008.
- DEF-027: Is this intended? An unknown card is only declined if no earlier request in the same run left the summary-found flag set; otherwise the previous account's summary is used for the credit check and the unknown card can be approved '00'. (Subject-matter expert) On CADFM-BR-008.

### Decision table gaps

None.
