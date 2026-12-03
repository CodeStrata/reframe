# Process authorization request messages from the queue (CADFM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk medium

## Introduction

Takes authorization requests off the incoming request channel, reads their fields and hands each one to the decision, committing one request at a time. It serves the operations team, and must never let a run go unbounded or lose a request half-processed: each request is committed on its own, and work beyond the per-run limit stays waiting for the next run.

**User story:** As an operations team, I want authorization request messages read from the queue, parsed and committed one at a time within a per-run limit, so that requests are processed reliably and the processor does not run unbounded.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C04-N-01**: The system shall accept authorization requests carrying, in order, date, time, card, auth type, expiry, message type, source, processing code, amount, merchant category, country, POS entry mode, merchant ID, name, city, state, ZIP and transaction ID, with the amount read as a number. (restates CADFM-REQ-F-023)
- **CADFM-C04-N-02**: The system shall process authorization requests one at a time, each completed and committed on its own, handling at most 501 per run and leaving the rest waiting for the next run. (restates CADFM-REQ-F-024)
- **CADFM-C04-N-03**: The system shall end a processing run when no request has arrived for 5 seconds. (restates CADFM-REQ-F-025)

## Requirements

### Requirement 1: CADFM-REQ-F-023 (design note)

**Business need (CADFM-C04-N-01):** The system shall accept authorization requests carrying, in order, date, time, card, auth type, expiry, message type, source, processing code, amount, merchant category, country, POS entry mode, merchant ID, name, city, state, ZIP and transaction ID, with the amount read as a number.

**As built today:** When a request message is received, the system shall split the comma-delimited message into its 18 request fields in fixed order (date, time, card, auth type, expiry, message type, source, processing code, amount, merchant category, country, POS entry mode, merchant ID, name, city, state, ZIP, transaction ID) and convert the amount text to a number.

#### Acceptance criteria

1. When a request message is received, the system shall split the comma-delimited message into its 18 request fields in fixed order (date, time, card, auth type, expiry, message type, source, processing code, amount, merchant category, country, POS entry mode, merchant ID, name, city, state, ZIP, transaction ID) and convert the amount text to a number. (rules CADFM-BR-022)
2. GIVEN amount text in message: 45.00 WHEN the authorization processor processes these inputs THEN Transaction amount 45.00 is used for the decision (CADFM-C04-AC-01; CADFM-BR-022)

### Requirement 2: CADFM-REQ-F-024 (design note)

**Business need (CADFM-C04-N-02):** The system shall process authorization requests one at a time, each completed and committed on its own, handling at most 501 per run and leaving the rest waiting for the next run.

**As built today:** When the authorization processor is started by a queue trigger, the system shall process request messages one at a time, committing after each one, and stop reading once it has processed more than 500 messages (that is, after 501), leaving any further messages on the request queue.

#### Acceptance criteria

1. When the authorization processor is started by a queue trigger, the system shall process request messages one at a time, committing after each one, and stop reading once it has processed more than 500 messages (that is, after 501), leaving any further messages on the request queue. (rules CADFM-BR-023)
2. GIVEN messages waiting on request queue: 600 WHEN the authorization processor processes these inputs THEN 501 messages are processed, each committed on its own; 99 stay on the queue and the program ends (CADFM-C04-AC-02; CADFM-BR-023)
3. GIVEN messages waiting on request queue: 120 WHEN the authorization processor processes these inputs THEN All 120 are processed and committed; the program ends when no further message arrives within the 5-second wait (CADFM-C04-AC-03; CADFM-BR-023)

### Requirement 3: CADFM-REQ-F-025 (design note)

**Business need (CADFM-C04-N-03):** The system shall end a processing run when no request has arrived for 5 seconds.

**As built today:** When no request message arrives on the queue within 5 seconds, the system shall stop processing and end, whatever the number of messages processed so far.

#### Acceptance criteria

1. When no request message arrives on the queue within 5 seconds, the system shall stop processing and end, whatever the number of messages processed so far. (rules CADFM-BR-024)
2. GIVEN messages processed so far: 37; next message arrives within 5 seconds: no WHEN the authorization processor processes these inputs THEN The loop ends and the program returns to CICS after 37 messages (CADFM-C04-AC-04; CADFM-BR-024)

## Screens and components

No screens: it runs as online.

## Data models

#### CCPAUERY

File record of COPAUA0C. Source: `app/app-authorization-ims-db2-mq/cpy/CCPAUERY.cpy`.

Record `ERROR-LOG-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ERR-DATE |  | X(06) | text, 6 characters |  |  |  |
| ERR-TIME |  | X(06) | text, 6 characters |  |  |  |
| ERR-APPLICATION |  | X(08) | text, 8 characters |  |  |  |
| ERR-PROGRAM |  | X(08) | text, 8 characters |  |  |  |
| ERR-LOCATION |  | X(04) | text, 4 characters |  |  |  |
| ERR-LEVEL |  | X(01) | text, 1 character |  |  | ERR-LOG = L; ERR-INFO = I; ERR-WARNING = W; ERR-CRITICAL = C |
| ERR-SUBSYSTEM |  | X(01) | text, 1 character |  |  | ERR-APP = A; ERR-CICS = C; ERR-IMS = I; ERR-DB2 = D; ERR-MQ = M; ERR-FILE = F |
| ERR-CODE-1 |  | X(09) | text, 9 characters |  |  |  |
| ERR-CODE-2 |  | X(09) | text, 9 characters |  |  |  |
| ERR-MESSAGE |  | X(50) | text, 50 characters |  |  |  |
| ERR-EVENT-KEY |  | X(20) | text, 20 characters |  |  |  |

#### CCPAURQY

File record of COPAUA0C. Source: `app/app-authorization-ims-db2-mq/cpy/CCPAURQY.cpy`.

Record `PA-RQ-AUTH-DATE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-AUTH-DATE |  | X(06) | text, 6 characters |  |  |  |

Record `PA-RQ-AUTH-TIME`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-AUTH-TIME |  | X(06) | text, 6 characters |  |  |  |

Record `PA-RQ-CARD-NUM`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |

Record `PA-RQ-AUTH-TYPE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-AUTH-TYPE |  | X(04) | text, 4 characters |  |  |  |

Record `PA-RQ-CARD-EXPIRY-DATE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-CARD-EXPIRY-DATE |  | X(04) | text, 4 characters |  |  |  |

Record `PA-RQ-MESSAGE-TYPE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MESSAGE-TYPE |  | X(06) | text, 6 characters |  |  |  |

Record `PA-RQ-MESSAGE-SOURCE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MESSAGE-SOURCE |  | X(06) | text, 6 characters |  |  |  |

Record `PA-RQ-PROCESSING-CODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-PROCESSING-CODE |  | 9(06) | unsigned integer, 6 digits (zoned decimal) |  |  |  |

Record `PA-RQ-TRANSACTION-AMT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-TRANSACTION-AMT |  | +9(10).99 | formatted text, 14 characters (a number shown with 12 digits) |  |  |  |

Record `PA-RQ-MERCHANT-CATAGORY-CODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MERCHANT-CATAGORY-CODE |  | X(04) | text, 4 characters |  |  |  |

Record `PA-RQ-ACQR-COUNTRY-CODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-ACQR-COUNTRY-CODE |  | X(03) | text, 3 characters |  |  |  |

Record `PA-RQ-POS-ENTRY-MODE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-POS-ENTRY-MODE |  | 9(02) | unsigned integer, 2 digits (zoned decimal) |  |  |  |

Record `PA-RQ-MERCHANT-ID`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MERCHANT-ID |  | X(15) | text, 15 characters |  |  |  |

Record `PA-RQ-MERCHANT-NAME`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MERCHANT-NAME |  | X(22) | text, 22 characters |  |  |  |

Record `PA-RQ-MERCHANT-CITY`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MERCHANT-CITY |  | X(13) | text, 13 characters |  |  |  |

Record `PA-RQ-MERCHANT-STATE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MERCHANT-STATE |  | X(02) | text, 2 characters |  |  |  |

Record `PA-RQ-MERCHANT-ZIP`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-MERCHANT-ZIP |  | X(09) | text, 9 characters |  |  |  |

Record `PA-RQ-TRANSACTION-ID`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-RQ-TRANSACTION-ID |  | X(15) | text, 15 characters |  |  |  |

#### CVACT01Y

File record of COPAUA0C. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character |  |  |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters |  |  |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters |  |  |  |
| FILLER |  | X(178) | text, 178 characters |  |  |  |

#### CVACT03Y

File record of COPAUA0C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVCUS01Y

File record of COPAUA0C. Source: `app/cpy/CVCUS01Y.cpy`.

Record `CUSTOMER-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| CUST-FIRST-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-MIDDLE-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-LAST-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-ADDR-LINE-1 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-LINE-2 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-LINE-3 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-STATE-CD |  | X(02) | text, 2 characters |  |  |  |
| CUST-ADDR-COUNTRY-CD |  | X(03) | text, 3 characters |  |  |  |
| CUST-ADDR-ZIP |  | X(10) | text, 10 characters |  |  |  |
| CUST-PHONE-NUM-1 |  | X(15) | text, 15 characters |  |  |  |
| CUST-PHONE-NUM-2 |  | X(15) | text, 15 characters |  |  |  |
| CUST-SSN |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| CUST-GOVT-ISSUED-ID |  | X(20) | text, 20 characters |  |  |  |
| CUST-DOB-YYYY-MM-DD |  | X(10) | text, 10 characters |  |  |  |
| CUST-EFT-ACCOUNT-ID |  | X(10) | text, 10 characters |  |  |  |
| CUST-PRI-CARD-HOLDER-IND |  | X(01) | text, 1 character |  |  |  |
| CUST-FICO-CREDIT-SCORE |  | 9(03) | unsigned integer, 3 digits (zoned decimal) |  |  |  |
| FILLER |  | X(168) | text, 168 characters |  |  |  |

- CCPAURLY (working storage of COPAUA0C): see data-contracts.md.
- CIPAUDTY (working storage of COPAUA0C): see data-contracts.md.
- CIPAUSMY (working storage of COPAUA0C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CADFM-BR-022 | Parse comma-separated authorization request | design note | WHEN a request message is received, THE authorization processor SHALL split the comma-delimited message into its 18 request fields in fixed order (date, time, card, auth type, expiry, message type, source, processing code, amount, merchant category, country, POS entry mode, merchant ID, name, city, state, ZIP, transaction ID) and convert the amount text to a number. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:351-380 |
| CADFM-BR-023 | Per-invocation message processing limit | design note | WHEN the authorization processor (transaction CP00) is started by a queue trigger, THE authorization processor SHALL process request messages one at a time, committing (syncpoint) after each one, and SHALL stop reading once it has processed more than 500 messages (that is, after 501), leaving any further messages on the request queue. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:40-42, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:323-344, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:242-246, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:386-418 |
| CADFM-BR-024 | Per-invocation message processing limit | design note | WHEN no request message arrives on the queue within 5 seconds, THE authorization processor SHALL stop processing and end, whatever the number of messages processed so far. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:40-42, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:323-344, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:242-246, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:386-418 |

### Worked examples

- CADFM-BR-022: amount text in message = 45.00 → Transaction amount 45.00 is used for the decision
- CADFM-BR-023: messages waiting on request queue = 600 → 501 messages are processed, each committed on its own; 99 stay on the queue and the program ends
- CADFM-BR-023: messages waiting on request queue = 120 → All 120 are processed and committed; the program ends when no further message arrives within the 5-second wait
- CADFM-BR-024: messages processed so far = 37; next message arrives within 5 seconds = no → The loop ends and the program returns to CICS after 37 messages

## Decision tables

None.

## Design notes

- CADFM-BR-022: Define the authorization request as a message contract with the 18 named fields in fixed order and a numeric amount; parse and validate it at the channel adapter before the decision.
- CADFM-BR-023: A message consumer that takes one request per transaction and acknowledges it after commit, with a configurable per-invocation cap (501 today) so remaining messages stay on the request queue.
- CADFM-BR-024: The consumer polls with a 5-second receive timeout and ends its run when the timeout expires with no message.

## Open questions

- SME-127: When an authorization is recorded, the account summary is updated and then the authorization detail is written as a separate step. If writing the detail fails, the run ends and the summary update is not reversed. Should the new system treat the summary update and the detail write as one all-or-nothing step? (Authorization domain architect) On CADFM-BR-022.
- SME-128: The approve/decline reply is sent to the requester before the authorization is recorded. If recording then fails, the requester has a reply but no matching recorded authorization exists. Is that acceptable, or must the authorization be recorded before the reply is sent? (Authorization business owner) On CADFM-BR-022.
- SME-129: On every approval, the account's pending cash balance is reset to zero instead of being added to. Is that intended or a legacy defect? And should the declined amount recorded on a decline be the amount of the current request? (Authorization business owner) On CADFM-BR-022.
- SME-130: An authorization is recorded whenever the card is found, even if its account record is missing, and the account summary's limits are refreshed from the account each time. What credit and cash limits should be used when the account record cannot be found? (Authorization domain architect) On CADFM-BR-022.
- SME-131: The warnings for a missing account and a missing customer read 'ACCT NOT FOUND IN XREF' and 'CUST NOT FOUND IN XREF', although the lookups are against the account and customer files, not the cross-reference. Should these messages be kept word for word or corrected? (Operations support) On CADFM-BR-022.
- SME-132: The decline reasons 4200 (card not active), 4300 (account closed), 5100 (card fraud) and 5200 (merchant fraud) exist, but nothing in the current authorization process ever triggers them because the card status, account status and fraud checks are not implemented. What conditions should trigger each of these declines, and should the new system implement those checks? (Card authorization policy owner / Fraud management team) On CADFM-BR-022.
- SME-133: What format and length should the date and time parts of the authorization detail key (stored in reverse order so the newest come first) have in the new data store? (Data architect) On CADFM-BR-022.
- DEF-194: Is this intended? The limit is 500, but the check is 'greater than' and comes after the count is incremented, so each run processes 501 messages, one more than the limit. (Subject-matter expert) On CADFM-BR-024.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).
