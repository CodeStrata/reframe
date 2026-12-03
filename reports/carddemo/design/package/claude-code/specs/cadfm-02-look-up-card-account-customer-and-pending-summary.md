# Look up card, account, customer and pending summary (CADFM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk high

## Introduction

Gathers the card, account, customer and pending-authorization totals an authorization decision depends on. A record that simply does not exist is logged as a warning and the decision carries on; any other failure to read is a critical error that stops processing, so a decision is never made on data that could not be read reliably.

**User story:** As a card issuer, I want the authorization process to read the card cross-reference, account, customer and pending authorization summary and stop on unexpected read failures, so that decisions are made only on reliably read data.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C02-N-01**: The system shall stop authorization processing and log critical error 'C001' 'FAILED TO READ XREF FILE' with the card number when the card lookup fails for any reason other than the card not existing. (restates CADFM-REQ-F-008)
- **CADFM-C02-N-02**: The system shall treat a card's account as found when it exists, and otherwise as not found with warning 'A002' 'ACCT NOT FOUND IN XREF' logged, so the decision can proceed. (restates CADFM-REQ-F-009)
- **CADFM-C02-N-03**: The system shall stop authorization processing and log critical error 'C002' 'FAILED TO READ ACCT FILE' when the account cannot be read for any reason other than not existing. (restates CADFM-REQ-F-010)
- **CADFM-C02-N-04**: The system shall treat a card's customer as found when it exists, and otherwise as not found with warning 'A003' 'CUST NOT FOUND IN XREF' logged, so the decision can proceed. (restates CADFM-REQ-F-011)
- **CADFM-C02-N-05**: The system shall stop authorization processing and log critical error 'C003' 'FAILED TO READ CUST FILE' when the customer cannot be read for any reason other than not existing. (restates CADFM-REQ-F-012)
- **CADFM-C02-N-06**: The system shall use the account's pending-authorization totals when they exist, treat the account as having none when they do not, and stop with critical error 'I002' 'IMS GET SUMMARY FAILED' when they cannot be read. (restates CADFM-REQ-F-013)

## Requirements

### Requirement 1: CADFM-REQ-F-008 (error handling)

**Business need (CADFM-C02-N-01):** The system shall stop authorization processing and log critical error 'C001' 'FAILED TO READ XREF FILE' with the card number when the card lookup fails for any reason other than the card not existing.

**As built today:** If the card cross-reference read fails for any reason other than not found, then the system shall log critical error 'C001' 'FAILED TO READ XREF FILE' with the card number and end processing.

#### Acceptance criteria

1. If the card cross-reference read fails for any reason other than not found, then the system shall log critical error 'C001' 'FAILED TO READ XREF FILE' with the card number and end processing. (rules CADFM-BR-008)
2. GIVEN Cross-reference read: I/O error WHEN the authorization processor processes these inputs THEN Error 'C001' 'FAILED TO READ XREF FILE' is logged and the run ends (CADFM-C02-AC-01; CADFM-BR-008)

### Requirement 2: CADFM-REQ-F-009 (error handling)

**Business need (CADFM-C02-N-02):** The system shall treat a card's account as found when it exists, and otherwise as not found with warning 'A002' 'ACCT NOT FOUND IN XREF' logged, so the decision can proceed.

**As built today:** When a found card's account is read from the account master, the system shall mark the account found on success, and mark it not found and log warning 'A002' 'ACCT NOT FOUND IN XREF' when it is not found.

#### Acceptance criteria

1. When a found card's account is read from the account master, the system shall mark the account found on success, and mark it not found and log warning 'A002' 'ACCT NOT FOUND IN XREF' when it is not found. (rules CADFM-BR-009)
2. GIVEN account read result: not found WHEN the authorization processor processes these inputs THEN Warning 'A002' logged; processing continues with account not found (CADFM-C02-AC-02; CADFM-BR-009)

### Requirement 3: CADFM-REQ-F-010 (error handling)

**Business need (CADFM-C02-N-03):** The system shall stop authorization processing and log critical error 'C002' 'FAILED TO READ ACCT FILE' when the account cannot be read for any reason other than not existing.

**As built today:** If reading the account master fails for any reason other than not found, then the system shall log critical error 'C002' 'FAILED TO READ ACCT FILE' and end the task.

#### Acceptance criteria

1. If reading the account master fails for any reason other than not found, then the system shall log critical error 'C002' 'FAILED TO READ ACCT FILE' and end the task. (rules CADFM-BR-009)
2. GIVEN account read result: I/O error WHEN the authorization processor processes these inputs THEN Critical 'C002' logged and the task ends (CADFM-C02-AC-03; CADFM-BR-009)

### Requirement 4: CADFM-REQ-F-011 (error handling)

**Business need (CADFM-C02-N-04):** The system shall treat a card's customer as found when it exists, and otherwise as not found with warning 'A003' 'CUST NOT FOUND IN XREF' logged, so the decision can proceed.

**As built today:** When a found card's customer is read from the customer master, the system shall mark the customer found on success, and mark it not found and log warning 'A003' 'CUST NOT FOUND IN XREF' when it is not found.

#### Acceptance criteria

1. When a found card's customer is read from the customer master, the system shall mark the customer found on success, and mark it not found and log warning 'A003' 'CUST NOT FOUND IN XREF' when it is not found. (rules CADFM-BR-010)
2. GIVEN customer read result: not found WHEN the authorization processor processes these inputs THEN Warning 'A003' logged; processing continues (CADFM-C02-AC-04; CADFM-BR-010)

### Requirement 5: CADFM-REQ-F-012 (error handling)

**Business need (CADFM-C02-N-05):** The system shall stop authorization processing and log critical error 'C003' 'FAILED TO READ CUST FILE' when the customer cannot be read for any reason other than not existing.

**As built today:** If reading the customer master fails for any reason other than not found, then the system shall log critical error 'C003' 'FAILED TO READ CUST FILE' and end the task.

#### Acceptance criteria

1. If reading the customer master fails for any reason other than not found, then the system shall log critical error 'C003' 'FAILED TO READ CUST FILE' and end the task. (rules CADFM-BR-010)
2. GIVEN customer read result: I/O error WHEN the authorization processor processes these inputs THEN Critical 'C003' logged and the task ends (CADFM-C02-AC-05; CADFM-BR-010)

### Requirement 6: CADFM-REQ-F-013 (error handling)

**Business need (CADFM-C02-N-06):** The system shall use the account's pending-authorization totals when they exist, treat the account as having none when they do not, and stop with critical error 'I002' 'IMS GET SUMMARY FAILED' when they cannot be read.

**As built today:** When a found card's pending authorization summary is read by account ID, the system shall mark it found on an OK status (blank or 'FW'), mark it not found on 'GE', and otherwise log critical error 'I002' 'IMS GET SUMMARY FAILED' and end the task.

#### Acceptance criteria

1. When a found card's pending authorization summary is read by account ID, the system shall mark it found on an OK status (blank or 'FW'), mark it not found on 'GE', and otherwise log critical error 'I002' 'IMS GET SUMMARY FAILED' and end the task. (rules CADFM-BR-011)
2. GIVEN summary read status: 'GE' WHEN the authorization processor processes these inputs THEN Summary marked not found; decision uses account master limits (CADFM-C02-AC-06; CADFM-BR-011)
3. GIVEN summary read status: 'BA' WHEN the authorization processor processes these inputs THEN Critical 'I002' logged and the task ends (CADFM-C02-AC-07; CADFM-BR-011)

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
| CADFM-BR-008 | Look up card in cross-reference | error handling | WHEN the cross-reference read fails for any reason other than not found, THE authorization processor SHALL log critical error 'C001' 'FAILED TO READ XREF FILE' with the card number and end processing. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:445-465, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:472-513, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:680-704, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1000-1020 |
| CADFM-BR-009 | Look up account master record | error handling | WHEN a found card's account is read from the account master (ACCTDAT), THE authorization processor SHALL mark the account found on success; when not found, mark it not found and log warning 'A002' 'ACCT NOT FOUND IN XREF'; on any other failure log critical error 'C002' 'FAILED TO READ ACCT FILE' and end the task. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:520-561, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1023 |
| CADFM-BR-010 | Look up customer master record | error handling | WHEN a found card's customer is read from the customer master (CUSTDAT), THE authorization processor SHALL mark the customer found on success; when not found, mark it not found and log warning 'A003' 'CUST NOT FOUND IN XREF'; on any other failure log critical error 'C003' 'FAILED TO READ CUST FILE' and end the task. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:568-609, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1023 |
| CADFM-BR-011 | Retrieve pending authorization summary | error handling | WHEN a found card's pending authorization summary is read by account ID, THE authorization processor SHALL mark it found on an OK status (blank or 'FW'), mark it not found on 'GE', and otherwise log critical error 'I002' 'IMS GET SUMMARY FAILED' and end the task. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:616-640, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:85-87 |

### Worked examples

- CADFM-BR-008: Cross-reference read = I/O error → Error 'C001' 'FAILED TO READ XREF FILE' is logged and the run ends
- CADFM-BR-009: account read result = not found → Warning 'A002' logged; processing continues with account not found
- CADFM-BR-009: account read result = I/O error → Critical 'C002' logged and the task ends
- CADFM-BR-010: customer read result = not found → Warning 'A003' logged; processing continues
- CADFM-BR-010: customer read result = I/O error → Critical 'C003' logged and the task ends
- CADFM-BR-011: summary read status = 'GE' → Summary marked not found; decision uses account master limits
- CADFM-BR-011: summary read status = 'BA' → Critical 'I002' logged and the task ends

## Decision tables

None.

## Design notes

None.

## Open questions

- SME-127: When an authorization is recorded, the account summary is updated and then the authorization detail is written as a separate step. If writing the detail fails, the run ends and the summary update is not reversed. Should the new system treat the summary update and the detail write as one all-or-nothing step? (Authorization domain architect) On CADFM-BR-009, CADFM-BR-011, CADFM-BR-010, CADFM-BR-008.
- SME-128: The approve/decline reply is sent to the requester before the authorization is recorded. If recording then fails, the requester has a reply but no matching recorded authorization exists. Is that acceptable, or must the authorization be recorded before the reply is sent? (Authorization business owner) On CADFM-BR-009, CADFM-BR-011, CADFM-BR-010, CADFM-BR-008.
- SME-129: On every approval, the account's pending cash balance is reset to zero instead of being added to. Is that intended or a legacy defect? And should the declined amount recorded on a decline be the amount of the current request? (Authorization business owner) On CADFM-BR-009, CADFM-BR-011, CADFM-BR-010, CADFM-BR-008.
- SME-130: An authorization is recorded whenever the card is found, even if its account record is missing, and the account summary's limits are refreshed from the account each time. What credit and cash limits should be used when the account record cannot be found? (Authorization domain architect) On CADFM-BR-009, CADFM-BR-011, CADFM-BR-010, CADFM-BR-008.
- SME-131: The warnings for a missing account and a missing customer read 'ACCT NOT FOUND IN XREF' and 'CUST NOT FOUND IN XREF', although the lookups are against the account and customer files, not the cross-reference. Should these messages be kept word for word or corrected? (Operations support) On CADFM-BR-009, CADFM-BR-011, CADFM-BR-010, CADFM-BR-008.
- SME-132: The decline reasons 4200 (card not active), 4300 (account closed), 5100 (card fraud) and 5200 (merchant fraud) exist, but nothing in the current authorization process ever triggers them because the card status, account status and fraud checks are not implemented. What conditions should trigger each of these declines, and should the new system implement those checks? (Card authorization policy owner / Fraud management team) On CADFM-BR-009, CADFM-BR-011, CADFM-BR-010, CADFM-BR-008.
- SME-133: What format and length should the date and time parts of the authorization detail key (stored in reverse order so the newest come first) have in the new data store? (Data architect) On CADFM-BR-009, CADFM-BR-011, CADFM-BR-010, CADFM-BR-008.
- DEF-027: Is this intended? An unknown card is only declined if no earlier request in the same run left the summary-found flag set; otherwise the previous account's summary is used for the credit check and the unknown card can be approved '00'. (Subject-matter expert) On CADFM-BR-008.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).
