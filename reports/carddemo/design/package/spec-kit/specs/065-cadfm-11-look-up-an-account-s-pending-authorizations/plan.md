# Implementation plan: Look up an account's pending authorizations (CADFM-C11)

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
| Find account | form | Account ID search submitted with Enter; prefilled with the account passed from the calling screen when numeric |  |  | CADFM-REQ-F-074, CADFM-REQ-F-077 |
| Account ID | search | Account ID (up to 11 digits); kept as the current account for the session | Required: 'Please enter Acct Id...'. Digits only: 'Acct Id must be Numeric ...'. Must exist: 'Account:<account> not found in XREF file.', 'Account:<account> not found in ACCT file.' or 'Customer:<customer> not found in CUST file.' Errors appear under the field, focus returns to it and the previous account's details are cleared. |  | CADFM-REQ-F-075, CADFM-REQ-F-076, CADFM-REQ-F-078, CADFM-REQ-F-080, CADFM-REQ-F-081 |
| Find | button | Loads the account's details, totals and first page of authorizations |  |  | CADFM-REQ-F-077, CADFM-REQ-F-078 |
| Status message | message | Live region for errors and notices: lookup errors, system read errors, and the unsupported-key notice | Unsupported key (anything other than Enter, Main menu, Previous page or Next page): 'Invalid key pressed. Please see below...' with focus returned to Account ID and the screen redisplayed. System errors: 'Account:<key> System error while reading XREF file.' (or ACCT / CUST file) with the response and reason codes. |  | CADFM-REQ-F-082, CADFM-REQ-F-087 |
| Customer ID | display | Customer id |  |  | CADFM-REQ-F-079 |
| Customer name | display | Customer name |  |  | CADFM-REQ-F-079 |
| Address | display | Address lines 1 and 2 |  |  | CADFM-REQ-F-079 |
| Phone | display | Phone number |  |  | CADFM-REQ-F-079 |
| Credit limit | display | Credit limit, formatted currency |  |  | CADFM-REQ-F-079 |
| Cash limit | display | Cash limit, formatted currency |  |  | CADFM-REQ-F-079 |
| Credit balance | display | Pending-authorization credit balance; 0 when no summary exists |  |  | CADFM-REQ-F-083, CADFM-REQ-F-084, CADFM-REQ-F-085 |
| Cash balance | display | Pending-authorization cash balance; 0 when no summary exists |  |  | CADFM-REQ-F-083, CADFM-REQ-F-084, CADFM-REQ-F-085 |
| Approved | display | Approved count and approved amount; 0 when no summary exists |  |  | CADFM-REQ-F-084, CADFM-REQ-F-085 |
| Declined | display | Declined count and declined amount; 0 when no summary exists |  |  | CADFM-REQ-F-084, CADFM-REQ-F-085 |
| View details | link | Row action on each authorization opening its details; replaces typing 'S' in a selection column | Only a row that holds an authorization can be opened; the legacy 'Invalid selection. Valid value is S' cannot occur because there is no selection code to type. | S-AUTH-DETAIL |  |

Also in its journeys, with nothing of this capability: Authorization details (S-AUTH-DETAIL).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CADFM-BR-072 Prefill account from calling function: session plumbing.
- CADFM-BR-086 Screen navigation keys: an exit key.
- CADFM-BR-087 Reject unsupported key: an unsupported key, a paging key.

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

- CADFM-BR-078: A single account-view query: look up the card link by account number, then the account and customer by their keys, and return the details with the first page of pending authorizations (empty when there are none), with paging reset to the start.
- CADFM-BR-083: A keyed lookup of the pending totals by account id; absence is a normal result (zero totals, no list), not an error.

## Decision tables

#### Enter on the pending authorization list

| Account ID | Selection on first marked row | Screen result | Rule |
|---|---|---|---|
| Blank | - | Show 'Please enter Acct Id...', flag error, cursor on Account ID | CADFM-BR-073 |
| Not all digits | - | Show 'Acct Id must be Numeric ...', flag error, cursor on Account ID | CADFM-BR-074 |
| Numeric | None marked | Keep account, load details and first page, redisplay | CADFM-BR-075 |
| Numeric | 'S' or 's' with authorization key | Open authorization detail screen (COPAUS1C) |  |
| Numeric | Other value | Show 'Invalid selection. Valid value is S', reload details and first page |  |
| Numeric | 'S' or 's' on a row with no authorization key | **Gap:** No rule says what happens when 'S' is typed on an empty row. | |

