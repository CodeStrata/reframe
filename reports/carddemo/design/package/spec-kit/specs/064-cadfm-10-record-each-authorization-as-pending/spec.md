# Feature specification: Record each authorization as pending

**Feature:** CADFM-C10 · Card Authorization Decision and Fraud Management · Card Authorization Control

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CADFM-C10)

As a card operations analyst, I want every authorization decision recorded as a pending authorization, so that it can later be matched to posted transactions and reviewed.

Records every authorization decision for a known card as a pending authorization, marked 'P' (awaiting a posted transaction) when approved or 'D' when declined, with no fraud mark yet. It serves card operations analysts who later match and review these, and must never lose a decision silently: a failure to record it stops processing.

**Acceptance scenarios:**

1. **Given** decision: approved, **when** the authorization processor processes these inputs, **then** Detail stored with match status 'P' (CADFM-C10-AC-01)
2. **Given** decision: declined, **when** the authorization processor processes these inputs, **then** Detail stored with match status 'D' (CADFM-C10-AC-02)
3. **Given** decision: approved, **when** the authorization processor processes these inputs, **then** Detail stored with fraud flag ' ' and fraud report date blank (CADFM-C10-AC-03)
4. **Given** current date YYDDD: 26335; current time: 14:30:15.250, **when** the authorization processor processes these inputs, **then** Date key 73664, time key 856984749 (CADFM-C10-AC-04)
5. **Given** detail insert status: not OK, **when** the authorization processor processes these inputs, **then** Error 'I004' 'IMS INSERT DETL FAILED' logged and the task ends (CADFM-C10-AC-05)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C10-N-01**: The system shall record each approved authorization as pending a match with a posted transaction (match status 'P') and each declined one with match status 'D'. (restates CADFM-REQ-F-070, CADFM-REQ-F-071)
- **CADFM-C10-N-02**: The system shall record every new authorization as not reported for fraud, with no fraud report date. (restates CADFM-REQ-F-072)
- **CADFM-C10-N-03**: The system shall present each account's pending authorizations newest first. (restates CADFM-REQ-N-002)
- **CADFM-C10-N-04**: The system shall log critical error 'I004' 'IMS INSERT DETL FAILED' with the card number and stop processing when an authorization cannot be recorded. (restates CADFM-REQ-F-073)

## Requirements

### Functional requirements

- **CADFM-REQ-F-070** (business rule): The system shall record each approved authorization as pending a match with a posted transaction (match status 'P') and each declined one with match status 'D'. *As built today:* When the authorization was approved, the system shall store the detail with match status 'P' (pending match with a posted transaction). Rules: CADFM-BR-068.
- **CADFM-REQ-F-071** (business rule): The system shall record each approved authorization as pending a match with a posted transaction (match status 'P') and each declined one with match status 'D'. *As built today:* When the authorization was declined, the system shall store the detail with match status 'D'. Rules: CADFM-BR-068.
- **CADFM-REQ-F-072** (business rule): The system shall record every new authorization as not reported for fraud, with no fraud report date. *As built today:* The system shall store every new authorization detail with the fraud flag and fraud report date blank. Rules: CADFM-BR-069.
- **CADFM-REQ-N-002** (design note): The system shall present each account's pending authorizations newest first. *As built today:* The system shall key each detail by an inverted date (99999 minus the current YYDDD date) and an inverted time (999999999 minus the current HHMMSS time times 1000 plus milliseconds), so the newest authorizations sort first. Rules: CADFM-BR-070.
- **CADFM-REQ-F-073** (error handling): The system shall log critical error 'I004' 'IMS INSERT DETL FAILED' with the card number and stop processing when an authorization cannot be recorded. *As built today:* If storing the detail fails, then the system shall log critical error 'I004' with message 'IMS INSERT DETL FAILED' and the card number, then end the task. Rules: CADFM-BR-071.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CADFM-BR-068 | Insert pending authorization detail record | business rule | WHEN the authorization was approved, THE authorization processor SHALL store the detail with match status 'P' (pending match with a posted transaction); WHEN it was declined, it SHALL store match status 'D'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:854-932, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1023, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:45-53 |
| CADFM-BR-069 | Pending authorization detail record and initial match status | business rule | THE authorization processor SHALL store every new detail with the fraud flag and fraud report date blank. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:854-932, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1023, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:45-53 |
| CADFM-BR-070 | Insert pending authorization detail record | design note | THE authorization processor SHALL key each detail by an inverted date (99999 minus the current YYDDD date) and an inverted time (999999999 minus the current HHMMSS time times 1000 plus milliseconds), so the newest authorizations sort first. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:854-932, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1023, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:45-53 |
| CADFM-BR-071 | Insert pending authorization detail record | error handling | WHEN storing the detail fails, THE authorization processor SHALL log critical error 'I004' with message 'IMS INSERT DETL FAILED' and the card number, then end the task. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:854-932, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1023, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:45-53 |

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

- SME-127: When an authorization is recorded, the account summary is updated and then the authorization detail is written as a separate step. If writing the detail fails, the run ends and the summary update is not reversed. Should the new system treat the summary update and the detail write as one all-or-nothing step? (Authorization domain architect) On CADFM-BR-071.
- SME-128: The approve/decline reply is sent to the requester before the authorization is recorded. If recording then fails, the requester has a reply but no matching recorded authorization exists. Is that acceptable, or must the authorization be recorded before the reply is sent? (Authorization business owner) On CADFM-BR-071.
- SME-129: On every approval, the account's pending cash balance is reset to zero instead of being added to. Is that intended or a legacy defect? And should the declined amount recorded on a decline be the amount of the current request? (Authorization business owner) On CADFM-BR-071.
- SME-130: An authorization is recorded whenever the card is found, even if its account record is missing, and the account summary's limits are refreshed from the account each time. What credit and cash limits should be used when the account record cannot be found? (Authorization domain architect) On CADFM-BR-071.
- SME-131: The warnings for a missing account and a missing customer read 'ACCT NOT FOUND IN XREF' and 'CUST NOT FOUND IN XREF', although the lookups are against the account and customer files, not the cross-reference. Should these messages be kept word for word or corrected? (Operations support) On CADFM-BR-071.
- SME-132: The decline reasons 4200 (card not active), 4300 (account closed), 5100 (card fraud) and 5200 (merchant fraud) exist, but nothing in the current authorization process ever triggers them because the card status, account status and fraud checks are not implemented. What conditions should trigger each of these declines, and should the new system implement those checks? (Card authorization policy owner / Fraud management team) On CADFM-BR-071.
- SME-133: What format and length should the date and time parts of the authorization detail key (stored in reverse order so the newest come first) have in the new data store? (Data architect) On CADFM-BR-071.

### Decision table gaps

None.
