# Record each authorization as pending (CADFM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk medium

## Introduction

Records every authorization decision for a known card as a pending authorization, marked 'P' (awaiting a posted transaction) when approved or 'D' when declined, with no fraud mark yet. It serves card operations analysts who later match and review these, and must never lose a decision silently: a failure to record it stops processing.

**User story:** As a card operations analyst, I want every authorization decision recorded as a pending authorization, so that it can later be matched to posted transactions and reviewed.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C10-N-01**: The system shall record each approved authorization as pending a match with a posted transaction (match status 'P') and each declined one with match status 'D'. (restates CADFM-REQ-F-070, CADFM-REQ-F-071)
- **CADFM-C10-N-02**: The system shall record every new authorization as not reported for fraud, with no fraud report date. (restates CADFM-REQ-F-072)
- **CADFM-C10-N-03**: The system shall present each account's pending authorizations newest first. (restates CADFM-REQ-N-002)
- **CADFM-C10-N-04**: The system shall log critical error 'I004' 'IMS INSERT DETL FAILED' with the card number and stop processing when an authorization cannot be recorded. (restates CADFM-REQ-F-073)

## Requirements

### Requirement 1: CADFM-REQ-F-070 (business rule)

**Business need (CADFM-C10-N-01):** The system shall record each approved authorization as pending a match with a posted transaction (match status 'P') and each declined one with match status 'D'.

**As built today:** When the authorization was approved, the system shall store the detail with match status 'P' (pending match with a posted transaction).

#### Acceptance criteria

1. When the authorization was approved, the system shall store the detail with match status 'P' (pending match with a posted transaction). (rules CADFM-BR-068)
2. GIVEN decision: approved WHEN the authorization processor processes these inputs THEN Detail stored with match status 'P' (CADFM-C10-AC-01; CADFM-BR-068)

### Requirement 2: CADFM-REQ-F-071 (business rule)

**Business need (CADFM-C10-N-01):** The system shall record each approved authorization as pending a match with a posted transaction (match status 'P') and each declined one with match status 'D'.

**As built today:** When the authorization was declined, the system shall store the detail with match status 'D'.

#### Acceptance criteria

1. When the authorization was declined, the system shall store the detail with match status 'D'. (rules CADFM-BR-068)
2. GIVEN decision: declined WHEN the authorization processor processes these inputs THEN Detail stored with match status 'D' (CADFM-C10-AC-02; CADFM-BR-068)

### Requirement 3: CADFM-REQ-F-072 (business rule)

**Business need (CADFM-C10-N-02):** The system shall record every new authorization as not reported for fraud, with no fraud report date.

**As built today:** The system shall store every new authorization detail with the fraud flag and fraud report date blank.

#### Acceptance criteria

1. The system shall store every new authorization detail with the fraud flag and fraud report date blank. (rules CADFM-BR-069)
2. GIVEN decision: approved WHEN the authorization processor processes these inputs THEN Detail stored with fraud flag ' ' and fraud report date blank (CADFM-C10-AC-03; CADFM-BR-069)

### Requirement 4: CADFM-REQ-N-002 (design note)

**Business need (CADFM-C10-N-03):** The system shall present each account's pending authorizations newest first.

**As built today:** The system shall key each detail by an inverted date (99999 minus the current YYDDD date) and an inverted time (999999999 minus the current HHMMSS time times 1000 plus milliseconds), so the newest authorizations sort first.

#### Acceptance criteria

1. The system shall key each detail by an inverted date (99999 minus the current YYDDD date) and an inverted time (999999999 minus the current HHMMSS time times 1000 plus milliseconds), so the newest authorizations sort first. (rules CADFM-BR-070)
2. GIVEN current date YYDDD: 26335; current time: 14:30:15.250 WHEN the authorization processor processes these inputs THEN Date key 73664, time key 856984749 (CADFM-C10-AC-04; CADFM-BR-070)

### Requirement 5: CADFM-REQ-F-073 (error handling)

**Business need (CADFM-C10-N-04):** The system shall log critical error 'I004' 'IMS INSERT DETL FAILED' with the card number and stop processing when an authorization cannot be recorded.

**As built today:** If storing the detail fails, then the system shall log critical error 'I004' with message 'IMS INSERT DETL FAILED' and the card number, then end the task.

#### Acceptance criteria

1. If storing the detail fails, then the system shall log critical error 'I004' with message 'IMS INSERT DETL FAILED' and the card number, then end the task. (rules CADFM-BR-071)
2. GIVEN detail insert status: not OK WHEN the authorization processor processes these inputs THEN Error 'I004' 'IMS INSERT DETL FAILED' logged and the task ends (CADFM-C10-AC-05; CADFM-BR-071)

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
| CADFM-BR-068 | Insert pending authorization detail record | business rule | WHEN the authorization was approved, THE authorization processor SHALL store the detail with match status 'P' (pending match with a posted transaction); WHEN it was declined, it SHALL store match status 'D'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:854-932, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1023, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:45-53 |
| CADFM-BR-069 | Pending authorization detail record and initial match status | business rule | THE authorization processor SHALL store every new detail with the fraud flag and fraud report date blank. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:854-932, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1023, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:45-53 |
| CADFM-BR-070 | Insert pending authorization detail record | design note | THE authorization processor SHALL key each detail by an inverted date (99999 minus the current YYDDD date) and an inverted time (999999999 minus the current HHMMSS time times 1000 plus milliseconds), so the newest authorizations sort first. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:854-932, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1023, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:45-53 |
| CADFM-BR-071 | Insert pending authorization detail record | error handling | WHEN storing the detail fails, THE authorization processor SHALL log critical error 'I004' with message 'IMS INSERT DETL FAILED' and the card number, then end the task. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:854-932, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1023, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:45-53 |

### Worked examples

- CADFM-BR-068: decision = approved → Detail stored with match status 'P'
- CADFM-BR-068: decision = declined → Detail stored with match status 'D'
- CADFM-BR-069: decision = approved → Detail stored with fraud flag ' ' and fraud report date blank
- CADFM-BR-070: current date YYDDD = 26335; current time = 14:30:15.250 → Date key 73664, time key 856984749
- CADFM-BR-071: detail insert status = not OK → Error 'I004' 'IMS INSERT DETL FAILED' logged and the task ends

## Decision tables

None.

## Design notes

- CADFM-BR-070: Store the authorization timestamp to the millisecond and index pending authorizations by account and timestamp descending; the inverted date/time key need not be reproduced.

## Open questions

- SME-127: When an authorization is recorded, the account summary is updated and then the authorization detail is written as a separate step. If writing the detail fails, the run ends and the summary update is not reversed. Should the new system treat the summary update and the detail write as one all-or-nothing step? (Authorization domain architect) On CADFM-BR-071.
- SME-128: The approve/decline reply is sent to the requester before the authorization is recorded. If recording then fails, the requester has a reply but no matching recorded authorization exists. Is that acceptable, or must the authorization be recorded before the reply is sent? (Authorization business owner) On CADFM-BR-071.
- SME-129: On every approval, the account's pending cash balance is reset to zero instead of being added to. Is that intended or a legacy defect? And should the declined amount recorded on a decline be the amount of the current request? (Authorization business owner) On CADFM-BR-071.
- SME-130: An authorization is recorded whenever the card is found, even if its account record is missing, and the account summary's limits are refreshed from the account each time. What credit and cash limits should be used when the account record cannot be found? (Authorization domain architect) On CADFM-BR-071.
- SME-131: The warnings for a missing account and a missing customer read 'ACCT NOT FOUND IN XREF' and 'CUST NOT FOUND IN XREF', although the lookups are against the account and customer files, not the cross-reference. Should these messages be kept word for word or corrected? (Operations support) On CADFM-BR-071.
- SME-132: The decline reasons 4200 (card not active), 4300 (account closed), 5100 (card fraud) and 5200 (merchant fraud) exist, but nothing in the current authorization process ever triggers them because the card status, account status and fraud checks are not implemented. What conditions should trigger each of these declines, and should the new system implement those checks? (Card authorization policy owner / Fraud management team) On CADFM-BR-071.
- SME-133: What format and length should the date and time parts of the authorization detail key (stored in reverse order so the newest come first) have in the new data store? (Data architect) On CADFM-BR-071.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (5 in all).
