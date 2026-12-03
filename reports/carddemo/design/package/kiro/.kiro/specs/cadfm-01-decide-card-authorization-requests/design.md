# Design: Decide card authorization requests (CADFM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Approves or declines every incoming card authorization request against the card's account and the credit still available on it, for the card issuer and the merchants waiting on an answer. It must never approve an amount above the available credit, and must never approve a card it cannot find; such requests are declined with reason '3100' and are not recorded.

Runs as online.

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
| CADFM-BR-001 | Orchestrate single authorization processing | business rule | WHEN an authorization request has been parsed, THE authorization processor SHALL start from approve, look up the card, read the account, customer and pending summary only when the card is found, make the decision, send the response, and record the authorization only when the card is found. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:438-465 |
| CADFM-BR-002 | Decide credit availability for authorization | business rule | WHEN a pending-authorization summary exists for the account, THE authorization processor SHALL compute available credit as the summary credit limit minus the summary credit balance and decline the request with response '05' and reason '4100' (insufficient funds) when the amount exceeds it; an amount equal to available credit is approved. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:664-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:535-547 |
| CADFM-BR-003 | Decide credit availability for authorization | business rule | WHEN no summary exists but the account record was found, THE authorization processor SHALL compute available credit as the account credit limit minus the account current balance and decline with '05' and reason '4100' when the amount exceeds it. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:664-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:535-547 |
| CADFM-BR-004 | Decide credit availability for authorization | business rule | WHEN neither a summary nor the account record was found, THE authorization processor SHALL decline the request with response '05' and reason '3100', regardless of amount. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:664-718, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:535-547 |
| CADFM-BR-005 | Set approval or decline response code | business rule | WHEN the authorization decision is decline or approve, THE Authorization Response Coding SHALL set response code '05' with approved amount 0 for declines, or '00' with the full requested amount for approvals | medium | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:685-686,688-696, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:685-696 |
| CADFM-BR-006 | Look up card in cross-reference | business rule | WHEN the card number is not in the card cross-reference, THE authorization processor SHALL log warning 'A001' 'CARD NOT FOUND IN XREF' with the card number, treat card and account as not found, skip the account, customer and summary reads, and continue to the decision. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:445-465, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:472-513, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:680-704, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1000-1020 |
| CADFM-BR-007 | Unknown card handling (XREF lookup) | business rule | WHEN the card is not in the cross-reference, THE authorization processor SHALL still send a reply, normally declined '05' with reason '3100', and SHALL NOT update the pending-authorization summary or record an authorization detail. | high | app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:445-465, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:472-513, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:680-704, app/app-authorization-ims-db2-mq/cbl/COPAUA0C.cbl:1000-1020 |

### Worked examples

- CADFM-BR-001: card in cross-reference = not found → Response sent ('05', reason '3100' on the first request of a task); nothing recorded in the pending authorization store
- CADFM-BR-001: card in cross-reference = found → Account, customer and summary read; response sent; summary updated and detail stored
- CADFM-BR-002: Summary credit limit = $5,000.00; Summary credit balance = $4,800.00; Amount = $250.00 → Declined '05', reason '4100'
- CADFM-BR-002: Summary credit limit = $5,000.00; Summary credit balance = $4,800.00; Amount = $200.00 → Approved '00' for $200.00
- CADFM-BR-003: Summary = none; Account credit limit = $3,000.00; Account current balance = $2,900.00; Amount = $150.00 → Declined '05', reason '4100'
- CADFM-BR-004: Summary = none; Account = not found; Amount = $10.00 → Declined '05', reason '3100'
- CADFM-BR-005: Requested transaction amount = 250.00; Available credit (limit minus balance) = 1000.00 → Approved: response code '00', approved amount 250.00
- CADFM-BR-005: Requested transaction amount = 1200.00; Available credit (limit minus balance) = 1000.00 → Declined: response code '05', approved amount 0
- CADFM-BR-005: Card number = not in card cross-reference; Requested transaction amount = 50.00 → Declined: response code '05', approved amount 0
- CADFM-BR-006: Card = 4111111111111111 (not in cross-reference) → Warning 'A001' 'CARD NOT FOUND IN XREF' is logged and processing continues
- CADFM-BR-007: Card = 4111111111111111 (not in cross-reference); Earlier request in run = none → Reply '05' reason '3100'; no summary or detail written

## Decision tables

#### Authorization approve/decline decision

| Card in cross-reference | Pending authorization summary exists | Account record found | Amount compared with available credit | Response sent | Rule |
|---|---|---|---|---|---|
| Yes | Yes | Any | Exceeds summary credit limit minus summary credit balance | Decline: response '05', reason '4100', approved amount 0 | CADFM-BR-002 |
| Yes | Yes | Any | Equal to or below summary credit limit minus summary credit balance | Approve: response '00', approved amount = requested amount | CADFM-BR-002 |
| Yes | No | Yes | Exceeds account credit limit minus account current balance | Decline: response '05', reason '4100', approved amount 0 | CADFM-BR-003 |
| Yes | No | Yes | Equal to or below account credit limit minus account current balance | Approve: response '00', approved amount = requested amount | CADFM-BR-003 |
| Yes | No | No | Any | Decline: response '05', reason '3100' | CADFM-BR-004 |
| No | Not read | Not read | Any | Reply normally declined: response '05', reason '3100'; nothing recorded | CADFM-BR-007 |
| No | Not read | Not read | Any | **Gap:** The rules say an unknown card is 'normally' declined with '3100'; confirm whether any unknown-card request can be answered otherwise. | |
| Yes | Any | Any | Any | **Gap:** No rule says whether a customer not found in the customer master (warning 'A003') affects the approve/decline decision. | |


## Design notes

None.

## Open questions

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

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (11 in all).