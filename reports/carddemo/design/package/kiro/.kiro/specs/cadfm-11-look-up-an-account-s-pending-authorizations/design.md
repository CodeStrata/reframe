# Design: Look up an account's pending authorizations (CADFM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Lets a customer service representative enter an account and see its customer details, credit and cash limits and pending-authorization totals, with the first page of its pending authorizations. It must never show details for an account id that is blank or not numeric, and must say plainly when the account, its card link or its customer cannot be found or read.

Runs as online. Journeys: J07, J08.

## Screens and components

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

## Data models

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

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CADFM-BR-072 | Prefill account from calling function | legacy interaction | WHEN the list is opened from another screen for the first time (not a re-entry), THE Pending Authorization List Screen SHALL use the account number passed by the caller when it is numeric (otherwise leave the account blank), gather the account and authorization details, and display the screen cleared. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:199-219, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-358 |
| CADFM-BR-073 | Require account number entry | business rule | WHEN the user presses Enter on the Pending Authorization summary screen with the Account ID blank, THE Pending Authorization summary screen SHALL show 'Please enter Acct Id...', flag an error, clear the account being viewed and place the cursor on the Account ID field. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:221-234, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:261-337, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-358, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:254-257 |
| CADFM-BR-074 | Require numeric account number | business rule | WHEN the user presses Enter with an Account ID that is not all digits, THE Pending Authorization summary screen SHALL show 'Acct Id must be Numeric ...', flag an error, clear the account being viewed and place the cursor on the Account ID field. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:221-234, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:261-337, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-358, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:254-257 |
| CADFM-BR-075 | Process entered account on Enter | business rule | WHEN the user presses Enter with a numeric Account ID, THE Pending Authorization summary screen SHALL keep it as the current account for the session (CDEMO-ACCT-ID), load that account's details and its first page of pending authorizations, and redisplay the screen showing the account number. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:221-234, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:261-337, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-358, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:254-257 |
| CADFM-BR-076 | Capture selected authorization row | business rule | WHEN the user presses Enter with a numeric account number, THE Pending Authorization List SHALL keep that account number and take the selection code and authorization key of the first of rows 1-5 whose selection field is not blank, ignoring any later marked rows, or clear both when no row is marked. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:282-337, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:33-36 |
| CADFM-BR-077 | Look up card cross-reference by account | business rule | WHEN a valid account is entered, THE Pending Authorization summary screen SHALL find the account's card cross-reference by account number (alternate index CXACAIX), then read the account master (ACCTDAT) by the cross-reference account and the customer master (CUSTDAT) by the cross-reference customer, to show the account and customer details. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-755, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:812-963, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:36-41, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:415-418 |
| CADFM-BR-078 | Gather account and first authorization page | design note | WHEN an account number is present for the inquiry, THE Pending Authorization Inquiry SHALL look up the account's card cross-reference, account and customer, show their details, clear the five list rows, restart at page 0, and, when a pending-authorization summary exists for the account, load the first page of authorizations. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-358, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:415-454, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-808, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:966-984 |
| CADFM-BR-079 | Show customer and account limits | formatting | WHEN account details are gathered for an entered account, THE Pending Authorization View SHALL look up the card cross-reference, the account and the customer, and show the customer id, customer name, two address lines, phone number, credit limit and cash limit. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-807, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:966-984, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-357 |
| CADFM-BR-080 | Look up card cross-reference by account | business rule | WHEN no card cross-reference exists for the entered account, THE Pending Authorization summary screen SHALL show 'Account:<account> not found in XREF file. Resp:<code> Reas:<code>' with the cursor on the Account ID field. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-755, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:812-963, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:36-41, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:415-418 |
| CADFM-BR-081 | Look up account master record | business rule | WHEN the account master or customer master record is not found, THE Pending Authorization summary screen SHALL show 'Account:<account> not found in ACCT file. Resp:<code> Reas:<code>' or 'Customer:<customer> not found in CUST file. Resp:<code> Reas:<code>' respectively. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-755, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:812-963, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:36-41, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:415-418 |
| CADFM-BR-082 | Look up card cross-reference by account | error handling | WHEN reading the cross-reference, account master or customer master fails for any reason other than not found, THE Pending Authorization summary screen SHALL flag an error, show 'Account:<key> System error while reading XREF file.', '... ACCT file.' or 'Customer:<key> System error while reading CUST file.' with the response and reason codes, and not list pending authorizations. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-755, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:812-963, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:36-41, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:415-418 |
| CADFM-BR-083 | Retrieve pending authorization summary | design note | WHEN account details are gathered, THE Pending Authorization View SHALL read the account's pending-authorization summary by account id, treating it as found when the read succeeds and as not found when no summary exists (IMS status 'GE'). | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-807, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:966-984, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-357 |
| CADFM-BR-084 | Show authorization summary totals | formatting | WHEN the pending-authorization summary is found, THE Pending Authorization View SHALL show its approved count, declined count, approved amount, declined amount, credit balance and cash balance. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-807, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:966-984, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-357 |
| CADFM-BR-085 | Zero summary totals when absent | formatting | WHEN no pending-authorization summary exists for the account, THE Pending Authorization View SHALL show zero for the approved and declined counts and amounts and for the credit and cash balances. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-807, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:966-984, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-357 |
| CADFM-BR-086 | Screen navigation keys | legacy interaction | WHEN the user presses PF3 on the pending authorization list, THE Pending Authorization List Screen SHALL transfer to the main menu (COMEN01C), recording that it came from program COPAUS0C, transaction CPVS. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:224-250, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:665-677, app/cpy/CSMSG01Y.cpy:20-21 |
| CADFM-BR-087 | Reject unsupported key | legacy interaction | WHEN the user presses a key other than Enter, PF3, PF7 or PF8, THE Pending Authorization List Screen SHALL show 'Invalid key pressed. Please see below...' with the cursor on the account number and redisplay the screen. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:224-250, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:665-677, app/cpy/CSMSG01Y.cpy:20-21 |

### Worked examples

- CADFM-BR-072: Caller = Main menu option 11 'Pending Authorization View'; Account passed = 00000000011 → The screen opens showing account 00000000011 with its details and first page
- CADFM-BR-072: Account passed = not numeric → The screen opens with a blank account number and no details
- CADFM-BR-073: Key pressed = Enter; Account ID = (blank) → Message 'Please enter Acct Id...' is shown, the Account ID field is shown blank and no account or authorization details are loaded
- CADFM-BR-074: Key pressed = Enter; Account ID = 12A45678901 → Message 'Acct Id must be Numeric ...' is shown and the Account ID field is redisplayed blank
- CADFM-BR-075: Key pressed = Enter; Account ID = 00000000011 → Account 00000000011 is kept for the session, its details and first five pending authorizations are shown, and the Account ID field shows 00000000011
- CADFM-BR-076: Account number = 00000000011; Row 3 selection = S; Row 4 selection = S → Row 3's selection code and authorization key are kept; row 4 is ignored
- CADFM-BR-076: Account number = 00000000011; Row selections = all blank → No selection is kept; the list for the account is shown
- CADFM-BR-077: Account ID = 00000000011; Cross-reference = exists with customer 000000011 → Account limits and customer name and address for customer 000000011 are shown
- CADFM-BR-078: Account number = 00000000011; Pending summary = exists, 12 authorizations → Account and customer details are shown and page 1 of the authorizations is listed
- CADFM-BR-078: Account number = 00000000022; Pending summary = none → Account details are shown with zero counts and an empty list
- CADFM-BR-079: Account id = 00000000011; Account credit limit = 5000.00; Account cash limit = 1500.00 → The screen shows the customer id, name, address lines and phone, credit limit 5000.00 and cash limit 1500.00
- CADFM-BR-083: Account id = 00000000011; Summary record = exists → The summary is marked found ('Y') and its totals are used
- CADFM-BR-083: Account id = 00000000022; Summary record = none (status 'GE') → The summary is marked not found ('N')
- CADFM-BR-084: Approved count / amount = 3 / 250.00; Declined count / amount = 1 / 80.00; Credit balance / cash balance = 1200.00 / 100.00 → The screen shows approved 003 for 250.00, declined 001 for 80.00, credit balance 1200.00 and cash balance 100.00
- CADFM-BR-085: Account id = 00000000022; Summary record = none → All six summary fields show 0
- CADFM-BR-086: Key = PF3 → The main menu COMEN01C is shown
- CADFM-BR-087: Key = PF5 → Message 'Invalid key pressed. Please see below...' and the screen is redisplayed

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


## Design notes

- CADFM-BR-078: A single account-view query: look up the card link by account number, then the account and customer by their keys, and return the details with the first page of pending authorizations (empty when there are none), with paging reset to the start.
- CADFM-BR-083: A keyed lookup of the pending totals by account id; absence is a normal result (zero totals, no list), not an error.

## Open questions

- SME-134: When the user leaves the pending authorization list with the exit key, where should they be taken and what information goes with them? (Business analyst) On CADFM-BR-072, CADFM-BR-079, CADFM-BR-083, CADFM-BR-084, CADFM-BR-085, CADFM-BR-073, CADFM-BR-074, CADFM-BR-075, CADFM-BR-082, CADFM-BR-078, CADFM-BR-076, CADFM-BR-087.
- SME-135: When the user selects an authorization with 'S' on the list, which screen should open (presumably the authorization detail view), and what information does it need besides the selected authorization's key? (Business analyst) On CADFM-BR-072, CADFM-BR-079, CADFM-BR-083, CADFM-BR-084, CADFM-BR-085, CADFM-BR-073, CADFM-BR-074, CADFM-BR-075, CADFM-BR-082, CADFM-BR-078, CADFM-BR-076, CADFM-BR-087.
- SME-136: On the pending authorization list, how is it decided that a next page exists, and how is each page's starting point remembered so the user can page back? Does reading one record ahead determine whether a next page is available? (Development lead) On CADFM-BR-072, CADFM-BR-079, CADFM-BR-083, CADFM-BR-084, CADFM-BR-085, CADFM-BR-073, CADFM-BR-074, CADFM-BR-075, CADFM-BR-082, CADFM-BR-078, CADFM-BR-076, CADFM-BR-087.
- SME-137: The legacy database's found / not found / end-of-data status codes (blank, 'FW', 'GE') drive the authorization list. What are the equivalent conditions in the new authorization summary store, and does any other outcome need handling? (Data architect) On CADFM-BR-072, CADFM-BR-079, CADFM-BR-083, CADFM-BR-084, CADFM-BR-085, CADFM-BR-073, CADFM-BR-074, CADFM-BR-075, CADFM-BR-082, CADFM-BR-078, CADFM-BR-076, CADFM-BR-087.
- SME-138: When an account's card cross-reference, account record or customer record cannot be found, should its pending authorizations still be listed, or should the lookup stop with a not-found message? If several messages arise in one interaction, which one should the user see? (Card operations product owner) On CADFM-BR-072, CADFM-BR-079, CADFM-BR-083, CADFM-BR-084, CADFM-BR-085, CADFM-BR-073, CADFM-BR-074, CADFM-BR-075, CADFM-BR-082, CADFM-BR-078, CADFM-BR-076, CADFM-BR-087.
- DEF-011: Is this intended? When the account is not in the cross-reference, account or customer file, the error flag is not set, so the program continues to the next reads and the summary with stale keys and sends the screen more than once. (Subject-matter expert) On CADFM-BR-079, CADFM-BR-083, CADFM-BR-084, CADFM-BR-085.
- DEF-028: Is this intended? A not-found on the cross-reference, account or customer read does not set the error flag or stop: the screen is sent at once and processing continues with the next read using stale or empty keys, so the screen can be sent several times, a later not-found message overwrites the first, and pending authorizations for the entered account are still listed. (Subject-matter expert) On CADFM-BR-082.
- DEF-066: Is this intended? Page start keys are kept for only 20 pages and the page number is never checked against that limit, so paging forward past page 20 writes outside the table. (Subject-matter expert) On CADFM-BR-078.
- DEF-087: Is this intended? The authorization key comes from the keys remembered for the list last displayed, not the account just typed: if the user changes the account number and marks a row in the same Enter, the detail screen opens with the new account but the old account's authorization key. (Subject-matter expert) On CADFM-BR-076.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (18 in all).