# Record authorization in pending summary and detail (CADFM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk high

## Introduction

Adds every authorization for a known card to its account's pending-authorization totals and keeps a pending authorization record holding the request and the answer sent. It serves the card issuer's view of what is pending against each account, and must never lose a totals update or record silently: if the totals cannot be saved, processing stops.

**User story:** As a card issuer, I want each authorization for a known card added to the account's pending authorization summary and stored as a pending authorization detail, so that pending approved and declined totals and the authorization history are kept up to date.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C03-N-01**: The system shall open pending-authorization totals for an account the first time one of its cards is authorized, starting from zero and carrying the account and customer numbers. (restates CADFM-REQ-F-014)
- **CADFM-C03-N-02**: The system shall keep one set of pending-authorization totals per account, updated with every authorization for its cards. (restates CADFM-REQ-F-015)
- **CADFM-C03-N-03**: The system shall stop processing and log critical error 'I003' 'IMS UPDATE SUMRY FAILED' with the card number when an account's pending totals cannot be saved. (restates CADFM-REQ-F-016)
- **CADFM-C03-N-04**: The system shall refresh the pending totals' credit limit and cash limit from the account on every authorization, approved or declined. (restates CADFM-REQ-F-017)
- **CADFM-C03-N-05**: The system shall count each approved authorization in the account's approved count, add its approved amount to the approved total and the credit balance, and set the cash balance to $0.00. (restates CADFM-REQ-F-018)
- **CADFM-C03-N-06**: The system shall count each declined authorization in the account's declined count and declined total. (restates CADFM-REQ-F-019)
- **CADFM-C03-N-07**: The system shall keep, for every authorization of a known card, a pending authorization record of the request (date and time, card, type, expiry, message type and source, processing code, amount, merchant details, transaction ID) and of the response code, reason code and approved amount sent, with the request's authorization time as its authorization ID code. (restates CADFM-REQ-F-020, CADFM-REQ-F-021)
- **CADFM-C03-N-08**: The system shall present each account's pending authorizations newest first. (restates CADFM-REQ-F-022)

## Requirements

### Requirement 1: CADFM-REQ-F-014 (business rule)

**Business need (CADFM-C03-N-01):** The system shall open pending-authorization totals for an account the first time one of its cards is authorized, starting from zero and carrying the account and customer numbers.

**As built today:** When no pending authorization summary exists yet for the card's account, the system shall start a new summary with every count, amount, limit and balance at zero, keyed by the account number from the card cross-reference and carrying its customer number, and add it as a new record.

#### Acceptance criteria

1. When no pending authorization summary exists yet for the card's account, the system shall start a new summary with every count, amount, limit and balance at zero, keyed by the account number from the card cross-reference and carrying its customer number, and add it as a new record. (rules CADFM-BR-012, CADFM-BR-013)
2. GIVEN Account: 00000000042 (no summary on file); Decision: approved, $150.00 WHEN the authorization processor processes these inputs THEN A new summary is inserted for account 00000000042 with approved count 1, approved amount $150.00 and credit balance $150.00 (CADFM-C03-AC-01; CADFM-BR-012)
3. GIVEN pending summary for account: none; decision: approved 45.00 WHEN the authorization processor processes these inputs THEN New summary inserted with approved count 1 and approved amount 45.00 (CADFM-C03-AC-02; CADFM-BR-013)

### Requirement 2: CADFM-REQ-F-015 (design note)

**Business need (CADFM-C03-N-02):** The system shall keep one set of pending-authorization totals per account, updated with every authorization for its cards.

**As built today:** When a pending authorization summary already exists for the account, the system shall replace the stored account summary with the updated totals.

#### Acceptance criteria

1. When a pending authorization summary already exists for the account, the system shall replace the stored account summary with the updated totals. (rules CADFM-BR-014)
2. GIVEN pending summary for account: exists; decision: approved 45.00 WHEN the authorization processor processes these inputs THEN Existing summary is replaced with approved count +1 and credit balance +45.00 (CADFM-C03-AC-03; CADFM-BR-014)

### Requirement 3: CADFM-REQ-F-016 (error handling)

**Business need (CADFM-C03-N-03):** The system shall stop processing and log critical error 'I003' 'IMS UPDATE SUMRY FAILED' with the card number when an account's pending totals cannot be saved.

**As built today:** If the summary cannot be saved, whether replaced because it existed or inserted because it was new, then the system shall log critical error 'I003' 'IMS UPDATE SUMRY FAILED' with the card number and end processing.

#### Acceptance criteria

1. If the summary cannot be saved, whether replaced because it existed or inserted because it was new, then the system shall log critical error 'I003' 'IMS UPDATE SUMRY FAILED' with the card number and end processing. (rules CADFM-BR-015, CADFM-BR-014, CADFM-BR-013)
2. GIVEN Summary save status: not OK WHEN the authorization processor processes these inputs THEN Error 'I003' 'IMS UPDATE SUMRY FAILED' is logged and the run ends (CADFM-C03-AC-04; CADFM-BR-015)

### Requirement 4: CADFM-REQ-F-017 (business rule)

**Business need (CADFM-C03-N-04):** The system shall refresh the pending totals' credit limit and cash limit from the account on every authorization, approved or declined.

**As built today:** When a known card's authorization is processed, the system shall overwrite the summary's credit limit with the account's credit limit and its cash limit with the account's cash credit limit, whether the request was approved or declined.

#### Acceptance criteria

1. When a known card's authorization is processed, the system shall overwrite the summary's credit limit with the account's credit limit and its cash limit with the account's cash credit limit, whether the request was approved or declined. (rules CADFM-BR-016)
2. GIVEN Summary credit limit: $4,000.00; Account credit limit: $5,000.00; Account cash credit limit: $1,000.00 WHEN the authorization processor processes these inputs THEN Summary credit limit becomes $5,000.00 and cash limit $1,000.00 (CADFM-C03-AC-05; CADFM-BR-016)

### Requirement 5: CADFM-REQ-F-018 (business rule)

**Business need (CADFM-C03-N-05):** The system shall count each approved authorization in the account's approved count, add its approved amount to the approved total and the credit balance, and set the cash balance to $0.00.

**As built today:** When the authorization is approved, the system shall add 1 to the summary's approved count, add the approved amount to the approved total and to the credit balance, and set the cash balance to $0.00.

#### Acceptance criteria

1. When the authorization is approved, the system shall add 1 to the summary's approved count, add the approved amount to the approved total and to the credit balance, and set the cash balance to $0.00. (rules CADFM-BR-017)
2. GIVEN Approved count / amount: 3 / $900.00; Credit balance: $4,000.00; Cash balance: $200.00; Approved amount: $150.00 WHEN the authorization processor processes these inputs THEN Approved count 4, approved amount $1,050.00, credit balance $4,150.00, cash balance $0.00 (CADFM-C03-AC-06; CADFM-BR-017)

### Requirement 6: CADFM-REQ-F-019 (business rule)

**Business need (CADFM-C03-N-06):** The system shall count each declined authorization in the account's declined count and declined total.

**As built today:** When the authorization is declined, the system shall add 1 to the summary's declined count and add to the declined total the transaction amount still held from the authorization detail last recorded in the same run, not the current request's amount.

#### Acceptance criteria

1. When the authorization is declined, the system shall add 1 to the summary's declined count and add to the declined total the transaction amount still held from the authorization detail last recorded in the same run, not the current request's amount. (rules CADFM-BR-018)
2. GIVEN Previous request in the run: $80.00, recorded; Current request: $500.00, declined; Declined count / amount: 1 / $300.00 WHEN the authorization processor processes these inputs THEN Declined count 2, declined amount $380.00 (not $800.00) (CADFM-C03-AC-07; CADFM-BR-018)

### Requirement 7: CADFM-REQ-F-020 (business rule)

**Business need (CADFM-C03-N-07):** The system shall keep, for every authorization of a known card, a pending authorization record of the request (date and time, card, type, expiry, message type and source, processing code, amount, merchant details, transaction ID) and of the response code, reason code and approved amount sent, with the request's authorization time as its authorization ID code.

**As built today:** When a request's card is found in the card cross-reference, the system shall, after updating the account summary, store a pending authorization detail under that account's summary holding the request data (original date and time, card, type, expiry, message type and source, processing code, amount, merchant details, transaction ID) and the response sent.

#### Acceptance criteria

1. When a request's card is found in the card cross-reference, the system shall, after updating the account summary, store a pending authorization detail under that account's summary holding the request data (original date and time, card, type, expiry, message type and source, processing code, amount, merchant details, transaction ID) and the response sent. (rules CADFM-BR-019)
2. GIVEN card in cross-reference: not found WHEN the authorization processor processes these inputs THEN No pending authorization detail is stored (CADFM-C03-AC-08; CADFM-BR-019)

### Requirement 8: CADFM-REQ-F-021 (business rule)

**Business need (CADFM-C03-N-07):** The system shall keep, for every authorization of a known card, a pending authorization record of the request (date and time, card, type, expiry, message type and source, processing code, amount, merchant details, transaction ID) and of the response code, reason code and approved amount sent, with the request's authorization time as its authorization ID code.

**As built today:** The system shall record in the stored pending authorization detail the response code, reason code and approved amount it sent, and the request's authorization time as the authorization ID code.

#### Acceptance criteria

1. The system shall record in the stored pending authorization detail the response code, reason code and approved amount it sent, and the request's authorization time as the authorization ID code. (rules CADFM-BR-020)
2. GIVEN request authorization time: 143015; response code: '00'; approved amount: 45.00 WHEN the authorization processor processes these inputs THEN Detail stores authorization ID code 143015, response code '00', reason '0000' and approved amount 45.00 (CADFM-C03-AC-09; CADFM-BR-020)

### Requirement 9: CADFM-REQ-F-022 (design note)

**Business need (CADFM-C03-N-08):** The system shall present each account's pending authorizations newest first.

**As built today:** The system shall key each pending authorization detail by an inverted date (99999 minus the current YYDDD date) and an inverted time (999999999 minus the current HHMMSS time times 1000 plus milliseconds), so that the newest authorizations sort first.

#### Acceptance criteria

1. The system shall key each pending authorization detail by an inverted date (99999 minus the current YYDDD date) and an inverted time (999999999 minus the current HHMMSS time times 1000 plus milliseconds), so that the newest authorizations sort first. (rules CADFM-BR-021)
2. GIVEN current date YYDDD: 26335; current time: 14:30:15.250 WHEN the authorization processor processes these inputs THEN Date key 73664; time key 856984749 (CADFM-C03-AC-10; CADFM-BR-021)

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
| CADFM-BR-012 | Start new summary for unseen account | business rule | WHEN no pending-authorization summary exists yet for the card's account, THE authorization processor SHALL start a new summary with every count, amount, limit and balance at zero, keyed by the account number from the card cross-reference and carrying its customer number, and SHALL add it as a new record. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:798-848, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:786-792, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:885, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:34 |
| CADFM-BR-013 | Insert new account summary | design note | WHEN no pending authorization summary existed for the account, THE authorization processor SHALL insert a new summary for the account (keyed by account ID, with the customer ID and zeroed totals before this authorization is added); if the insert fails it SHALL log critical error 'I003' 'IMS UPDATE SUMRY FAILED' and end the task. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:801-808, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:829-847 |
| CADFM-BR-014 | Replace existing account summary | design note | WHEN a pending authorization summary already exists for the account (FOUND-PAUT-SMRY-SEG = 'Y'), THE authorization processor SHALL replace the stored account summary with the updated totals; if the update fails it SHALL log critical error 'I003' 'IMS UPDATE SUMRY FAILED' and end the task. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:824-847 |
| CADFM-BR-015 | Pending-authorization summary running totals | error handling | WHEN the summary cannot be saved (replaced if it existed, inserted if new), THE authorization processor SHALL log critical error 'I003' 'IMS UPDATE SUMRY FAILED' with the card number and end processing. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:798-848, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:786-792, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:885, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:34 |
| CADFM-BR-016 | Refresh summary limits from account | business rule | WHEN a known card's authorization is processed, THE authorization processor SHALL overwrite the summary's credit limit with the account's credit limit and its cash limit with the account's cash credit limit, whether the request was approved or declined. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:798-848, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:786-792, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:885, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:34 |
| CADFM-BR-017 | Accumulate approved authorization into summary | business rule | WHEN the authorization is approved, THE authorization processor SHALL add 1 to the summary's approved count, add the approved amount to the approved total and to the credit balance, and set the cash balance to $0.00. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:798-848, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:786-792, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:885, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:34 |
| CADFM-BR-018 | Accumulate declined authorization into summary | business rule | WHEN the authorization is declined, THE authorization processor SHALL add 1 to the summary's declined count and add to the declined total the transaction amount still held from the authorization detail last recorded in the same run (PA-TRANSACTION-AMT), not the current request's amount. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:798-848, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:786-792, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:885, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:34 |
| CADFM-BR-019 | Insert pending authorization detail record | business rule | WHEN a request's card is found in the card cross-reference, THE authorization processor SHALL, after updating the account summary, store a pending authorization detail under that account's summary holding the request data (original date and time, card, type, expiry, message type and source, processing code, amount, merchant details, transaction ID) and the response sent. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:854-932, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1023, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:45-53 |
| CADFM-BR-020 | Insert pending authorization detail record | business rule | THE authorization processor SHALL record in the stored detail the response code, reason code and approved amount it sent, and the request's authorization time as the authorization ID code (PA-AUTH-ID-CODE). | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:854-932, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1008-1023, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:45-53 |
| CADFM-BR-021 | Descending authorization key from timestamp | design note | THE authorization processor SHALL key each pending authorization detail by an inverted date (99999 minus the current YYDDD date) and an inverted time (999999999 minus the current HHMMSS time times 1000 plus milliseconds), so the newest authorizations sort first. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:857-875 |

### Worked examples

- CADFM-BR-012: Account = 00000000042 (no summary on file); Decision = approved, $150.00 → A new summary is inserted for account 00000000042 with approved count 1, approved amount $150.00 and credit balance $150.00
- CADFM-BR-013: pending summary for account = none; decision = approved 45.00 → New summary inserted with approved count 1 and approved amount 45.00
- CADFM-BR-014: pending summary for account = exists; decision = approved 45.00 → Existing summary is replaced with approved count +1 and credit balance +45.00
- CADFM-BR-015: Summary save status = not OK → Error 'I003' 'IMS UPDATE SUMRY FAILED' is logged and the run ends
- CADFM-BR-016: Summary credit limit = $4,000.00; Account credit limit = $5,000.00; Account cash credit limit = $1,000.00 → Summary credit limit becomes $5,000.00 and cash limit $1,000.00
- CADFM-BR-017: Approved count / amount = 3 / $900.00; Credit balance = $4,000.00; Cash balance = $200.00; Approved amount = $150.00 → Approved count 4, approved amount $1,050.00, credit balance $4,150.00, cash balance $0.00
- CADFM-BR-018: Previous request in the run = $80.00, recorded; Current request = $500.00, declined; Declined count / amount = 1 / $300.00 → Declined count 2, declined amount $380.00 (not $800.00)
- CADFM-BR-019: card in cross-reference = not found → No pending authorization detail is stored
- CADFM-BR-020: request authorization time = 143015; response code = '00'; approved amount = 45.00 → Detail stores authorization ID code 143015, response code '00', reason '0000' and approved amount 45.00
- CADFM-BR-021: current date YYDDD = 26335; current time = 14:30:15.250 → Date key 73664; time key 856984749

## Decision tables

None.

## Design notes

- CADFM-BR-013: Create the account's pending-totals row (keyed by account ID, with customer ID and zeroed totals plus this authorization) in the same transaction as the authorization record; a failed insert raises 'I003' and aborts the request.
- CADFM-BR-014: Update the existing pending-totals row for the account in place (an upsert shared with the insert case is acceptable); a failed update raises 'I003' and aborts the request. Guard against concurrent updates to the same account's totals.
- CADFM-BR-021: Store a full authorization timestamp (to the millisecond) on each pending authorization and index it descending per account; the inverted YYDDD/HHMMSS key is only a legacy device for newest-first ordering and need not be reproduced.

## Open questions

- SME-127: When an authorization is recorded, the account summary is updated and then the authorization detail is written as a separate step. If writing the detail fails, the run ends and the summary update is not reversed. Should the new system treat the summary update and the detail write as one all-or-nothing step? (Authorization domain architect) On CADFM-BR-014, CADFM-BR-013, CADFM-BR-012, CADFM-BR-016, CADFM-BR-017, CADFM-BR-018, CADFM-BR-020.
- SME-128: The approve/decline reply is sent to the requester before the authorization is recorded. If recording then fails, the requester has a reply but no matching recorded authorization exists. Is that acceptable, or must the authorization be recorded before the reply is sent? (Authorization business owner) On CADFM-BR-014, CADFM-BR-013, CADFM-BR-012, CADFM-BR-016, CADFM-BR-017, CADFM-BR-018, CADFM-BR-020.
- SME-129: On every approval, the account's pending cash balance is reset to zero instead of being added to. Is that intended or a legacy defect? And should the declined amount recorded on a decline be the amount of the current request? (Authorization business owner) On CADFM-BR-014, CADFM-BR-013, CADFM-BR-012, CADFM-BR-016, CADFM-BR-017, CADFM-BR-018, CADFM-BR-020.
- SME-130: An authorization is recorded whenever the card is found, even if its account record is missing, and the account summary's limits are refreshed from the account each time. What credit and cash limits should be used when the account record cannot be found? (Authorization domain architect) On CADFM-BR-014, CADFM-BR-013, CADFM-BR-012, CADFM-BR-016, CADFM-BR-017, CADFM-BR-018, CADFM-BR-020.
- SME-131: The warnings for a missing account and a missing customer read 'ACCT NOT FOUND IN XREF' and 'CUST NOT FOUND IN XREF', although the lookups are against the account and customer files, not the cross-reference. Should these messages be kept word for word or corrected? (Operations support) On CADFM-BR-014, CADFM-BR-013, CADFM-BR-012, CADFM-BR-016, CADFM-BR-017, CADFM-BR-018, CADFM-BR-020.
- SME-132: The decline reasons 4200 (card not active), 4300 (account closed), 5100 (card fraud) and 5200 (merchant fraud) exist, but nothing in the current authorization process ever triggers them because the card status, account status and fraud checks are not implemented. What conditions should trigger each of these declines, and should the new system implement those checks? (Card authorization policy owner / Fraud management team) On CADFM-BR-014, CADFM-BR-013, CADFM-BR-012, CADFM-BR-016, CADFM-BR-017, CADFM-BR-018, CADFM-BR-020.
- SME-133: What format and length should the date and time parts of the authorization detail key (stored in reverse order so the newest come first) have in the new data store? (Data architect) On CADFM-BR-014, CADFM-BR-013, CADFM-BR-012, CADFM-BR-016, CADFM-BR-017, CADFM-BR-018, CADFM-BR-020.
- DEF-002: Is this intended? The declined total adds the detail-record transaction amount before it is set for the current request, so it adds the previous request's amount (or uninitialised storage on the first request of a run) instead of the declined amount. (Subject-matter expert) On CADFM-BR-012, CADFM-BR-016, CADFM-BR-017, CADFM-BR-018.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (10 in all).
