# Implementation plan: View an authorization's details (CADFM-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Pending authorizations (S-AUTH-LIST)

Look up an account and see its customer details, limits, pending-authorization totals and a paged table of its pending authorizations; open any authorization from its row.

Prototype: `ui-reference/index.html#/S-AUTH-LIST`. Replaces the legacy screens COPAU0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| View details | link | Row action on each authorization opening its details; replaces typing 'S' in a selection column | Only a row that holds an authorization can be opened; the legacy 'Invalid selection. Valid value is S' cannot occur because there is no selection code to type. | S-AUTH-DETAIL | CADFM-REQ-F-098, CADFM-REQ-F-099, CADFM-REQ-F-100 |

### Authorization details (S-AUTH-DETAIL)

See the full decision, processing codes, fraud status and merchant of one pending authorization, step to the account's next authorization, and mark or clear fraud on it.

Prototype: `ui-reference/index.html#/S-AUTH-DETAIL`. Replaces the legacy screens COPAU1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Status message | message | Live region for confirmations and errors on this authorization | Unsupported key (anything other than Refresh, Back, Mark/Remove fraud or Next authorization): the selected authorization is reloaded, the invalid-key message is shown and the screen redisplayed. No account or no authorization selected: details stay blank and nothing is read. Read errors: ' System error while reading Auth Summary: Code:<code>', ' System error while reading Auth Details: Code:<code>', ' System error while reading next Auth: Code:<code>'. |  | CADFM-REQ-F-102, CADFM-REQ-F-104, CADFM-REQ-F-105, CADFM-REQ-F-106, CADFM-REQ-F-113 |
| Refresh | button | Re-reads the selected authorization and clears any message |  |  | CADFM-REQ-F-101, CADFM-REQ-F-103 |
| Fraud status | display | Fraud confirmed (F) or Fraud removed (R) with the fraud report date; '-' when never reported |  |  | CADFM-REQ-F-112 |
| Card number | display | Card number |  |  | CADFM-REQ-F-107 |
| Date | display | Authorization date as MM/DD/YY |  |  | CADFM-REQ-F-107 |
| Time | display | Authorization time as HH:MM:SS |  |  | CADFM-REQ-F-107 |
| Amount | display | Approved amount, right-aligned currency |  |  | CADFM-REQ-F-107 |
| Response | display | Approved (green) when response code '00', otherwise Declined (red), always with the word as well as the colour |  |  | CADFM-REQ-F-110 |
| Reason | display | Response reason as code-description; '9999-ERROR' for an unknown code |  |  | CADFM-REQ-F-111 |
| Processing code | display | Processing code |  |  | CADFM-REQ-F-108 |
| Authorization type | display | Authorization type |  |  | CADFM-REQ-F-108 |
| Transaction ID | display | Transaction id |  |  | CADFM-REQ-F-108 |
| Match status | display | Match status |  |  | CADFM-REQ-F-108 |
| POS entry mode | display | POS entry mode |  |  | CADFM-REQ-F-108 |
| Source | display | Message source |  |  | CADFM-REQ-F-108 |
| Merchant category code | display | MCC |  |  | CADFM-REQ-F-108 |
| Card expiry | display | Card expiry as MM/YY |  |  | CADFM-REQ-F-108 |
| Merchant name | display | Merchant name |  |  | CADFM-REQ-F-109 |
| Merchant ID | display | Merchant id |  |  | CADFM-REQ-F-109 |
| Location | display | Merchant city, state and ZIP code |  |  | CADFM-REQ-F-109 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CADFM-BR-115 Reject unsupported key with message: an unsupported key, a paging key.

## Data model

#### CVACT01Y

File record of COPAUS0C. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of COPAUS0C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVCUS01Y

File record of COPAUS0C. Source: `app/cpy/CVCUS01Y.cpy`.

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

- CIPAUDTY (working storage of COPAUS0C, COPAUS1C): see data-contracts.md.
- CIPAUSMY (working storage of COPAUS0C, COPAUS1C): see data-contracts.md.
- COCOM01Y (working storage of COPAUS0C, COPAUS1C): see data-contracts.md.
- COTTL01Y (working storage of COPAUS0C, COPAUS1C): see data-contracts.md.
- CSDAT01Y (working storage of COPAUS0C, COPAUS1C): see data-contracts.md.
- CSMSG01Y (working storage of COPAUS0C, COPAUS1C): see data-contracts.md.
- CSMSG02Y (working storage of COPAUS0C, COPAUS1C): see data-contracts.md.
- CVACT02Y (working storage of COPAUS0C): see data-contracts.md.

## Design notes

- CADFM-BR-105: Pending authorizations are stored in two levels, a summary per account and the individual authorizations under it. Retrieval is a keyed lookup: first the account's summary by account id, then, only when the summary exists, the authorization under that account by its authorization key. Expose it as one 'get authorization (account id, authorization key)' query that returns not-found when either level is missing and a coded error for any other failure.

## Decision tables

#### Retrieving the selected authorization

| Summary read status | Detail read status | Retrieval result | Rule |
|---|---|---|---|
| Found (' ' or 'FW') | Found | Show the authorization details | CADFM-BR-105 |
| 'GE' or 'GB' | Not read | Mark authorizations exhausted, no error message, skip detail read | CADFM-BR-106 |
| Found (' ' or 'FW') | 'GE' or 'GB' | Mark authorizations exhausted, no error message | CADFM-BR-106 |
| Any other status | Not read | Set error flag, show ' System error while reading Auth Summary: Code:' and status | CADFM-BR-107 |
| Found (' ' or 'FW') | Any other status | Set error flag, show ' System error while reading Auth Details: Code:' and status | CADFM-BR-108 |

