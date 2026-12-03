# Decide and answer card authorization requests (CADFM-C09)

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
| CADFM-BR-061 | Assign decline reason code | business rule | WHEN a request is approved, THE authorization processor SHALL return reason code '0000'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:664-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:137-145, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:647-651 |
| CADFM-BR-062 | Assign decline reason code | business rule | WHEN a request is declined and the card was not in the cross-reference, the account was not found, or the customer was not found, THE authorization processor SHALL return reason code '3100'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:664-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:137-145, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:647-651 |
| CADFM-BR-063 | Assign decline reason code | business rule | WHEN a request is declined for insufficient available credit and none of the not-found conditions applies, THE authorization processor SHALL return reason code '4100'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:664-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:137-145, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:647-651 |
| CADFM-BR-064 | Assign decline reason code | historical artifact | THE authorization processor SHALL map card not active to '4200', account closed to '4300', card fraud to '5100', merchant fraud to '5200' and any other decline to '9000', but nothing in the program sets these conditions, so these codes are never returned today. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:664-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:137-145, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:647-651 |
| CADFM-BR-065 | Format comma-separated authorization response | design note | WHEN the approve or decline decision for an authorization request has been made, THE authorization processor SHALL build the reply as comma-separated text of card number, transaction id, authorization id code (the request's auth time), response code ('00' or '05'), reason code and approved amount, each followed by a comma. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:660-662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:685-698, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:720-731, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:738-779 |
| CADFM-BR-066 | Send authorization response to requester | design note | THE authorization processor SHALL put the reply on the reply-to queue named in the request, as a reply message carrying the request's correlation id, non-persistent, expiring after 50 tenths of a second, and outside the unit of work so it is sent even if later database updates are backed out. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:660-662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:685-698, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:720-731, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:738-779 |
| CADFM-BR-067 | Send authorization response to requester | error handling | WHEN the reply cannot be put on the reply queue, THE authorization processor SHALL write a critical error 'M004' 'FAILED TO PUT ON REPLY MQ' with the MQ completion and reason codes to the CSSL log and end the run. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:660-662, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:685-698, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:720-731, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:738-779 |

### Worked examples

- CADFM-BR-061: decision = approved → Response code '00', reason '0000'
- CADFM-BR-062: card in cross-reference = found; account record = not found; pending summary = none → Declined with response code '05', reason '3100'
- CADFM-BR-062: customer record = not found; amount = above available credit → Declined with reason '3100' (not '4100')
- CADFM-BR-063: available credit = 100.00; amount = 150.00; account and customer = found → Declined with response code '05', reason '4100'
- CADFM-BR-064: declined request = any → Reason is '3100' or '4100'; '4200', '4300', '5100', '5200' and '9000' do not occur
- CADFM-BR-065: decision = declined for insufficient funds → The reply carries response code '05', reason '4100' and approved amount 0.00.
- CADFM-BR-066: request correlation id = X; request reply-to queue = R → The reply is put on queue R with correlation id X and expires if not read within 5 seconds.
- CADFM-BR-067: reply put result = failed → An error record with location 'M004' and message 'FAILED TO PUT ON REPLY MQ' is logged and the processor stops taking further requests.

## Decision tables

#### Authorization reason code

| Decision | Card, account or customer not found | Insufficient available credit | Other decline condition | Reason code returned | Rule |
|---|---|---|---|---|---|
| Approved | - | - | - | '0000' | CADFM-BR-061 |
| Declined | Yes | - | - | '3100' | CADFM-BR-062 |
| Declined | No | Yes | - | '4100' | CADFM-BR-063 |
| Declined | No | No | Card not active | '4200' (never set today) | CADFM-BR-064 |
| Declined | No | No | Account closed | '4300' (never set today) | CADFM-BR-064 |
| Declined | No | No | Card fraud | '5100' (never set today) | CADFM-BR-064 |
| Declined | No | No | Merchant fraud | '5200' (never set today) | CADFM-BR-064 |
| Declined | No | No | Any other | '9000' (never set today) | CADFM-BR-064 |
| Approved | Yes | - | - | **Gap:** No rule says whether a request can be approved when the card, account or customer is not found. | |
| Approved | No | Yes | - | **Gap:** No rule says whether a request can be approved with insufficient available credit. | |
| Declined | Yes or No | - | Card not active, account closed, card fraud or merchant fraud | **Gap:** Codes 4200-5200 are mapped but no rule sets these conditions; confirm whether they should be implemented and how they rank against 3100 and 4100. | |


## Design notes

- CADFM-BR-065: Define the authorization response as a message contract: card number, transaction id, authorization id code, response code, reason code and approved amount, comma-separated with a comma after each field, for compatibility with existing requesters.
- CADFM-BR-066: Publish the response to the request's reply-to destination with its correlation id, non-persistent with a 5-second time-to-live, and outside the request's database transaction so it is sent even if later updates roll back.

## Open questions

- SME-127: When an authorization is recorded, the account summary is updated and then the authorization detail is written as a separate step. If writing the detail fails, the run ends and the summary update is not reversed. Should the new system treat the summary update and the detail write as one all-or-nothing step? (Authorization domain architect) On CADFM-BR-064, CADFM-BR-065, CADFM-BR-067.
- SME-128: The approve/decline reply is sent to the requester before the authorization is recorded. If recording then fails, the requester has a reply but no matching recorded authorization exists. Is that acceptable, or must the authorization be recorded before the reply is sent? (Authorization business owner) On CADFM-BR-064, CADFM-BR-065, CADFM-BR-066, CADFM-BR-067.
- SME-129: On every approval, the account's pending cash balance is reset to zero instead of being added to. Is that intended or a legacy defect? And should the declined amount recorded on a decline be the amount of the current request? (Authorization business owner) On CADFM-BR-064, CADFM-BR-065, CADFM-BR-067.
- SME-130: An authorization is recorded whenever the card is found, even if its account record is missing, and the account summary's limits are refreshed from the account each time. What credit and cash limits should be used when the account record cannot be found? (Authorization domain architect) On CADFM-BR-064, CADFM-BR-065, CADFM-BR-067.
- SME-131: The warnings for a missing account and a missing customer read 'ACCT NOT FOUND IN XREF' and 'CUST NOT FOUND IN XREF', although the lookups are against the account and customer files, not the cross-reference. Should these messages be kept word for word or corrected? (Operations support) On CADFM-BR-064, CADFM-BR-065, CADFM-BR-067.
- SME-132: The decline reasons 4200 (card not active), 4300 (account closed), 5100 (card fraud) and 5200 (merchant fraud) exist, but nothing in the current authorization process ever triggers them because the card status, account status and fraud checks are not implemented. What conditions should trigger each of these declines, and should the new system implement those checks? (Card authorization policy owner / Fraud management team) On CADFM-BR-062, CADFM-BR-064, CADFM-BR-065, CADFM-BR-067.
- SME-133: What format and length should the date and time parts of the authorization detail key (stored in reverse order so the newest come first) have in the new data store? (Data architect) On CADFM-BR-064, CADFM-BR-065, CADFM-BR-067.
- DEF-086: Is this intended? A customer-not-found condition takes precedence over insufficient funds, so a decline for lack of credit is reported as '3100' when the customer record is missing; the reasons 4200-5200 can never be returned because their conditions are never set (the profile step that might set them is an empty stub). (Subject-matter expert) On CADFM-BR-062, CADFM-BR-064.
- DEF-100: Is this intended? The STRING pointer (WS-RESP-LENGTH) starts at 1 and is never reset between messages, so the reply length sent includes one extra byte, and for the second and later requests in the same run the new reply is appended after the previous one in the 200-byte buffer, sending earlier replies' text and eventually overflowing. (Subject-matter expert) On CADFM-BR-065, CADFM-BR-066, CADFM-BR-067.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).
