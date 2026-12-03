# Feature specification: Process authorization request messages from the queue

**Feature:** CADFM-C04 · Card Authorization Decision and Fraud Management · Card Authorization Control

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CADFM-C04)

As an operations team, I want authorization request messages read from the queue, parsed and committed one at a time within a per-run limit, so that requests are processed reliably and the processor does not run unbounded.

Takes authorization requests off the incoming request channel, reads their fields and hands each one to the decision, committing one request at a time. It serves the operations team, and must never let a run go unbounded or lose a request half-processed: each request is committed on its own, and work beyond the per-run limit stays waiting for the next run.

**Acceptance scenarios:**

1. **Given** amount text in message: 45.00, **when** the authorization processor processes these inputs, **then** Transaction amount 45.00 is used for the decision (CADFM-C04-AC-01)
2. **Given** messages waiting on request queue: 600, **when** the authorization processor processes these inputs, **then** 501 messages are processed, each committed on its own; 99 stay on the queue and the program ends (CADFM-C04-AC-02)
3. **Given** messages waiting on request queue: 120, **when** the authorization processor processes these inputs, **then** All 120 are processed and committed; the program ends when no further message arrives within the 5-second wait (CADFM-C04-AC-03)
4. **Given** messages processed so far: 37; next message arrives within 5 seconds: no, **when** the authorization processor processes these inputs, **then** The loop ends and the program returns to CICS after 37 messages (CADFM-C04-AC-04)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C04-N-01**: The system shall accept authorization requests carrying, in order, date, time, card, auth type, expiry, message type, source, processing code, amount, merchant category, country, POS entry mode, merchant ID, name, city, state, ZIP and transaction ID, with the amount read as a number. (restates CADFM-REQ-F-023)
- **CADFM-C04-N-02**: The system shall process authorization requests one at a time, each completed and committed on its own, handling at most 501 per run and leaving the rest waiting for the next run. (restates CADFM-REQ-F-024)
- **CADFM-C04-N-03**: The system shall end a processing run when no request has arrived for 5 seconds. (restates CADFM-REQ-F-025)

## Requirements

### Functional requirements

- **CADFM-REQ-F-023** (design note): The system shall accept authorization requests carrying, in order, date, time, card, auth type, expiry, message type, source, processing code, amount, merchant category, country, POS entry mode, merchant ID, name, city, state, ZIP and transaction ID, with the amount read as a number. *As built today:* When a request message is received, the system shall split the comma-delimited message into its 18 request fields in fixed order (date, time, card, auth type, expiry, message type, source, processing code, amount, merchant category, country, POS entry mode, merchant ID, name, city, state, ZIP, transaction ID) and convert the amount text to a number. Rules: CADFM-BR-022.
- **CADFM-REQ-F-024** (design note): The system shall process authorization requests one at a time, each completed and committed on its own, handling at most 501 per run and leaving the rest waiting for the next run. *As built today:* When the authorization processor is started by a queue trigger, the system shall process request messages one at a time, committing after each one, and stop reading once it has processed more than 500 messages (that is, after 501), leaving any further messages on the request queue. Rules: CADFM-BR-023.
- **CADFM-REQ-F-025** (design note): The system shall end a processing run when no request has arrived for 5 seconds. *As built today:* When no request message arrives on the queue within 5 seconds, the system shall stop processing and end, whatever the number of messages processed so far. Rules: CADFM-BR-024.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CADFM-BR-022 | Parse comma-separated authorization request | design note | WHEN a request message is received, THE authorization processor SHALL split the comma-delimited message into its 18 request fields in fixed order (date, time, card, auth type, expiry, message type, source, processing code, amount, merchant category, country, POS entry mode, merchant ID, name, city, state, ZIP, transaction ID) and convert the amount text to a number. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:351-380 |
| CADFM-BR-023 | Per-invocation message processing limit | design note | WHEN the authorization processor (transaction CP00) is started by a queue trigger, THE authorization processor SHALL process request messages one at a time, committing (syncpoint) after each one, and SHALL stop reading once it has processed more than 500 messages (that is, after 501), leaving any further messages on the request queue. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:40-42, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:323-344, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:242-246, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:386-418 |
| CADFM-BR-024 | Per-invocation message processing limit | design note | WHEN no request message arrives on the queue within 5 seconds, THE authorization processor SHALL stop processing and end, whatever the number of messages processed so far. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:40-42, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:323-344, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:242-246, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:386-418 |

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

- SME-127: When an authorization is recorded, the account summary is updated and then the authorization detail is written as a separate step. If writing the detail fails, the run ends and the summary update is not reversed. Should the new system treat the summary update and the detail write as one all-or-nothing step? (Authorization domain architect) On CADFM-BR-022.
- SME-128: The approve/decline reply is sent to the requester before the authorization is recorded. If recording then fails, the requester has a reply but no matching recorded authorization exists. Is that acceptable, or must the authorization be recorded before the reply is sent? (Authorization business owner) On CADFM-BR-022.
- SME-129: On every approval, the account's pending cash balance is reset to zero instead of being added to. Is that intended or a legacy defect? And should the declined amount recorded on a decline be the amount of the current request? (Authorization business owner) On CADFM-BR-022.
- SME-130: An authorization is recorded whenever the card is found, even if its account record is missing, and the account summary's limits are refreshed from the account each time. What credit and cash limits should be used when the account record cannot be found? (Authorization domain architect) On CADFM-BR-022.
- SME-131: The warnings for a missing account and a missing customer read 'ACCT NOT FOUND IN XREF' and 'CUST NOT FOUND IN XREF', although the lookups are against the account and customer files, not the cross-reference. Should these messages be kept word for word or corrected? (Operations support) On CADFM-BR-022.
- SME-132: The decline reasons 4200 (card not active), 4300 (account closed), 5100 (card fraud) and 5200 (merchant fraud) exist, but nothing in the current authorization process ever triggers them because the card status, account status and fraud checks are not implemented. What conditions should trigger each of these declines, and should the new system implement those checks? (Card authorization policy owner / Fraud management team) On CADFM-BR-022.
- SME-133: What format and length should the date and time parts of the authorization detail key (stored in reverse order so the newest come first) have in the new data store? (Data architect) On CADFM-BR-022.
- DEF-194: Is this intended? The limit is 500, but the check is 'greater than' and comes after the count is incremented, so each run processes 501 messages, one more than the limit. (Subject-matter expert) On CADFM-BR-024.

### Decision table gaps

None.
