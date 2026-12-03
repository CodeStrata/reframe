# Implementation plan: Browse pending authorizations page by page (CADFM-C12)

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
| Pending authorizations | table | Columns: Transaction ID, Date (MM/DD/YY), Time (HH:MM:SS), Type, Status (Approved in green when response code '00', otherwise Declined in red, with the word as well as the colour), Match status, Amount (right-aligned). Rows in stored order, a page at a time; arrow keys move between rows. |  |  | CADFM-REQ-F-088, CADFM-REQ-F-089, CADFM-REQ-F-090, CADFM-REQ-F-091 |
| Previous page | button | Table pager: shows the previous page; disabled on the first page | On the first page the button is disabled and announces 'You are already at the top of the page...' |  | CADFM-REQ-F-092, CADFM-REQ-F-093 |
| Next page | button | Table pager: shows the next page; disabled when no more authorizations exist | On the last page the button is disabled and announces 'You are already at the bottom of the page...' |  | CADFM-REQ-F-094, CADFM-REQ-F-095, CADFM-REQ-F-096, CADFM-REQ-F-097 |

Also in its journeys, with nothing of this capability: Authorization details (S-AUTH-DETAIL).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CADFM-BR-093 Page backward on previous-page key: a paging key.
- CADFM-BR-095 Warn already at first page: a paging key.
- CADFM-BR-096 Page forward on next-page key: a paging key.
- CADFM-BR-098 Load next authorization page: a paging key.
- CADFM-BR-099 Warn already at last page: a paging key.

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

- CIPAUDTY (working storage of COPAUS0C): see data-contracts.md.
- CIPAUSMY (working storage of COPAUS0C): see data-contracts.md.
- COCOM01Y (working storage of COPAUS0C): see data-contracts.md.
- COTTL01Y (working storage of COPAUS0C): see data-contracts.md.
- CSDAT01Y (working storage of COPAUS0C): see data-contracts.md.
- CSMSG01Y (working storage of COPAUS0C): see data-contracts.md.
- CSMSG02Y (working storage of COPAUS0C): see data-contracts.md.
- CVACT02Y (working storage of COPAUS0C): see data-contracts.md.

## Design notes

- CADFM-BR-094: Keyset pagination backward: keep the first authorization key of each page shown so paging back re-queries from that key, newest first, for up to five rows.
- CADFM-BR-097: Keyset pagination forward: query the five authorizations after the last key shown (plus one to know whether a further page exists); with no last key, start from the beginning.

## Decision tables

#### Paging keys

| Key | Page number | Next-page flag | List result | Rule |
|---|---|---|---|---|
| PF7 | Greater than 1 | - | Step back one page and show up to five from the page's saved start key | CADFM-BR-093 |
| PF7 | 1 or less | - | Show 'You are already at the top of the page...' | CADFM-BR-095 |
| PF8 | - | 'Y' | Show up to the next five authorizations | CADFM-BR-098 |
| PF8 | - | 'N' | Keep list, show 'You are already at the bottom of the page...' | CADFM-BR-099 |

