# Browse pending authorizations page by page (CADFM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk high

## Introduction

Lets a customer service representative page through an account's pending authorizations five at a time, newest first, each showing its transaction id, date, time, type, approval status ('A' or 'D'), match status and approved amount. It must never skip or repeat authorizations between pages, and must say when the user is already at the first or last page.

**User story:** As a customer service representative, I want to page through an account's pending authorizations five at a time, newest first, so that I can find the authorization I need.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C12-N-01**: The system shall list an account's pending authorizations newest first, five per page, and indicate whether a further page exists. (restates CADFM-REQ-F-088, CADFM-REQ-F-089)
- **CADFM-C12-N-02**: The system shall show for each listed authorization its transaction id, date as MM/DD/YY, time as HH:MM:SS, type, approval status, match status and approved amount with sign and two decimals, and let the user select it. (restates CADFM-REQ-F-090)
- **CADFM-C12-N-03**: The system shall show approval status 'A' for an authorization with response code '00' and 'D' for any other. (restates CADFM-REQ-F-091)
- **CADFM-C12-N-04**: The system shall let the user page back to the previous five authorizations, and show 'You are already at the top of the page...' on the first page. (restates CADFM-REQ-F-092, CADFM-REQ-F-093)
- **CADFM-C12-N-05**: The system shall let the user page forward to the next five authorizations after the last one shown, and show 'You are already at the bottom of the page...' with the current list kept when none remain. (restates CADFM-REQ-F-094, CADFM-REQ-F-095, CADFM-REQ-F-096, CADFM-REQ-F-097)

## Requirements

### Requirement 1: CADFM-REQ-F-088 (business rule)

**Business need (CADFM-C12-N-01):** The system shall list an account's pending authorizations newest first, five per page, and indicate whether a further page exists.

**As built today:** While no error has occurred, the system shall fill up to five rows per page with the account's authorizations in stored order, stopping early at the last one, adding 1 to the page number, remembering the first row's key as that page's start key and remembering the last row's key.

#### Acceptance criteria

1. While no error has occurred, the system shall fill up to five rows per page with the account's authorizations in stored order, stopping early at the last one, adding 1 to the page number, remembering the first row's key as that page's start key and remembering the last row's key. (rules CADFM-BR-088)
2. GIVEN Authorizations for account: 12; Action: Enter WHEN the Pending Authorization List processes these inputs THEN Rows show authorizations 1-5; page number 1; start key = authorization 1; last key = authorization 5 (CADFM-C12-AC-01; CADFM-BR-088)
3. GIVEN Authorizations for account: 3 WHEN the Pending Authorization List processes these inputs THEN Rows 1-3 filled, rows 4-5 empty (CADFM-C12-AC-02; CADFM-BR-088)

### Requirement 2: CADFM-REQ-F-089 (business rule)

**Business need (CADFM-C12-N-01):** The system shall list an account's pending authorizations newest first, five per page, and indicate whether a further page exists.

**As built today:** When all five rows were filled, the system shall read one more authorization ahead and set the next-page indicator to 'Y' if one exists, or 'N' if none remains.

#### Acceptance criteria

1. When all five rows were filled, the system shall read one more authorization ahead and set the next-page indicator to 'Y' if one exists, or 'N' if none remains. (rules CADFM-BR-089)
2. GIVEN Authorizations for account: 12 WHEN the Pending Authorization List processes these inputs THEN Next-page indicator 'Y' (CADFM-C12-AC-03; CADFM-BR-089)
3. GIVEN Authorizations for account: 5 WHEN the Pending Authorization List processes these inputs THEN Next-page indicator 'N' (CADFM-C12-AC-04; CADFM-BR-089)

### Requirement 3: CADFM-REQ-F-090 (formatting)

**Business need (CADFM-C12-N-02):** The system shall show for each listed authorization its transaction id, date as MM/DD/YY, time as HH:MM:SS, type, approval status, match status and approved amount with sign and two decimals, and let the user select it.

**As built today:** When an authorization is placed in a list row, the system shall show its transaction id, the origination date (stored YYMMDD) as MM/DD/YY, the time as HH:MM:SS, the authorization type, approval status, match status and the approved amount with sign and two decimals, make the row selectable, and remember its authorization key for that row.

#### Acceptance criteria

1. When an authorization is placed in a list row, the system shall show its transaction id, the origination date (stored YYMMDD) as MM/DD/YY, the time as HH:MM:SS, the authorization type, approval status, match status and the approved amount with sign and two decimals, make the row selectable, and remember its authorization key for that row. (rules CADFM-BR-090)
2. GIVEN a pending authorization with transaction id 'TX0000000000001', origination date stored as 261130, time 143005, authorization type '0100', match status 'P' and approved amount 45.00 WHEN it is placed in a list row THEN the row shows transaction id 'TX0000000000001', date 11/30/26, time 14:30:05, type '0100', its approval status, match status 'P' and amount +45.00, the row is selectable, and its authorization key is remembered for that row (CADFM-C12-AC-10; CADFM-BR-090)

### Requirement 4: CADFM-REQ-F-091 (business rule)

**Business need (CADFM-C12-N-03):** The system shall show approval status 'A' for an authorization with response code '00' and 'D' for any other.

**As built today:** When an authorization is placed in a list row, the system shall show approval status 'A' when its response code is '00' and 'D' for any other response code.

#### Acceptance criteria

1. When an authorization is placed in a list row, the system shall show approval status 'A' when its response code is '00' and 'D' for any other response code. (rules CADFM-BR-091, CADFM-BR-092)
2. GIVEN Response code: 00 WHEN the Pending Authorization List processes these inputs THEN Status 'A' (CADFM-C12-AC-05; CADFM-BR-092)
3. GIVEN Response code: 05 WHEN the Pending Authorization List processes these inputs THEN Status 'D' (CADFM-C12-AC-06; CADFM-BR-092)

### Requirement 5: CADFM-REQ-F-092 (legacy interaction)

**Business need (CADFM-C12-N-04):** The system shall let the user page back to the previous five authorizations, and show 'You are already at the top of the page...' on the first page.

**As built today:** When the user presses PF7 and the page number is greater than 1, the system shall step the page number back by one, restart the list at the saved first authorization of that page and show up to five pending authorizations from there, without erasing the screen.

#### Acceptance criteria

1. When the user presses PF7 and the page number is greater than 1, the system shall step the page number back by one, restart the list at the saved first authorization of that page and show up to five pending authorizations from there, without erasing the screen. (rules CADFM-BR-093, CADFM-BR-094)
2. GIVEN Current page: 2; Key: PF7 WHEN the Pending Authorization List processes these inputs THEN Page 1 is rebuilt starting from its remembered first authorization (CADFM-C12-AC-07; CADFM-BR-094) *Legacy interaction: PF7. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: CADFM-REQ-F-093 (legacy interaction)

**Business need (CADFM-C12-N-04):** The system shall let the user page back to the previous five authorizations, and show 'You are already at the top of the page...' on the first page.

**As built today:** When the user presses PF7 and the page number is 1 or less, the system shall show 'You are already at the top of the page...' without reloading the list or erasing the screen.

#### Acceptance criteria

1. When the user presses PF7 and the page number is 1 or less, the system shall show 'You are already at the top of the page...' without reloading the list or erasing the screen. (rules CADFM-BR-095)

### Requirement 7: CADFM-REQ-F-094 (legacy interaction)

**Business need (CADFM-C12-N-05):** The system shall let the user page forward to the next five authorizations after the last one shown, and show 'You are already at the bottom of the page...' with the current list kept when none remain.

**As built today:** When the user presses PF8, the system shall page the authorization list forward and redisplay the screen without erasing it.

#### Acceptance criteria

1. When the user presses PF8, the system shall page the authorization list forward and redisplay the screen without erasing it. (rules CADFM-BR-096)

### Requirement 8: CADFM-REQ-F-095 (design note)

**Business need (CADFM-C12-N-05):** The system shall let the user page forward to the next five authorizations after the last one shown, and show 'You are already at the bottom of the page...' with the current list kept when none remain.

**As built today:** When PF8 is pressed and an authorization was last shown, the system shall re-read the account summary and reposition the list at that last shown authorization, and when none was last shown it shall clear the starting key and not reposition.

#### Acceptance criteria

1. When PF8 is pressed and an authorization was last shown, the system shall re-read the account summary and reposition the list at that last shown authorization, and when none was last shown it shall clear the starting key and not reposition. (rules CADFM-BR-097)
2. GIVEN Last shown key: K5 WHEN the Pending Authorization View processes these inputs THEN The list is repositioned at K5 (CADFM-C12-AC-08; CADFM-BR-097) *Legacy interaction: PF8, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Last shown key: blank WHEN the Pending Authorization View processes these inputs THEN The starting key is cleared and no repositioning is done (CADFM-C12-AC-09; CADFM-BR-097) *Legacy interaction: PF8, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 9: CADFM-REQ-F-096 (legacy interaction)

**Business need (CADFM-C12-N-05):** The system shall let the user page forward to the next five authorizations after the last one shown, and show 'You are already at the bottom of the page...' with the current list kept when none remain.

**As built today:** When PF8 is pressed and more authorizations exist (next-page flag 'Y'), the system shall clear the list rows and show up to the next five authorizations after the last one shown, setting the next-page flag to 'Y' only if a further authorization follows.

#### Acceptance criteria

1. When PF8 is pressed and more authorizations exist (next-page flag 'Y'), the system shall clear the list rows and show up to the next five authorizations after the last one shown, setting the next-page flag to 'Y' only if a further authorization follows. (rules CADFM-BR-098)

### Requirement 10: CADFM-REQ-F-097 (legacy interaction)

**Business need (CADFM-C12-N-05):** The system shall let the user page forward to the next five authorizations after the last one shown, and show 'You are already at the bottom of the page...' with the current list kept when none remain.

**As built today:** When PF8 is pressed and no more authorizations exist (next-page flag 'N'), the system shall keep the current list and show 'You are already at the bottom of the page...'.

#### Acceptance criteria

1. When PF8 is pressed and no more authorizations exist (next-page flag 'N'), the system shall keep the current list and show 'You are already at the bottom of the page...'. (rules CADFM-BR-099)

## Screens and components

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
| CADFM-BR-088 | Fill up to five authorization rows | business rule | WHILE no error has occurred, THE Pending Authorization List SHALL fill up to five rows per page with the account's authorizations in stored order, stopping early at the last one, adding 1 to the page number and remembering the first row's key as that page's start key, and remembering the last row's key. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-358, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:415-454, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-808, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:966-984 |
| CADFM-BR-089 | Fill up to five authorization rows | business rule | WHEN all five rows were filled, THE Pending Authorization List SHALL read one more authorization ahead and set the next-page indicator to 'Y' if one exists, or 'N' if none remains. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-358, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:415-454, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-808, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:966-984 |
| CADFM-BR-090 | Format authorization and derive approval status | formatting | WHEN an authorization is placed in a list row, THE Pending Authorization List SHALL show its transaction id, the origination date (stored YYMMDD) as MM/DD/YY, the time as HH:MM:SS, the authorization type, approval status, match status and the approved amount with sign and two decimals, make the row selectable, and remember its authorization key for that row. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:522-605, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:55-60, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:22-23 |
| CADFM-BR-091 | Authorization approved/declined indicator derived from response code | formatting | WHEN a pending authorization is listed on the Pending Authorization View screen, THE authorization summary screen SHALL show its approval status as 'A' if the authorization response code (PA-AUTH-RESP-CODE) is '00', and as 'D' for any other response code. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:536-540, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:550-551, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:30 |
| CADFM-BR-092 | Format authorization and derive approval status | business rule | WHEN an authorization is placed in a list row, THE Pending Authorization List SHALL show approval status 'A' when its response code is '00' and 'D' for any other response code. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:522-605, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:55-60, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:22-23 |
| CADFM-BR-093 | Page backward on previous-page key | legacy interaction | WHEN the user presses PF7 and the page number is greater than 1, THE Pending Authorization summary screen SHALL step the page number back by one, restart the list at the saved first authorization of that page and show up to five pending authorizations from there, without erasing the screen. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:239-241, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:362-385, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:415-443, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:488-497 |
| CADFM-BR-094 | Fill up to five authorization rows | design note | WHEN the user pages back (PF7), THE Pending Authorization List SHALL fill the first row by repositioning on the remembered start key of the page being shown, then continue with the following authorizations. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-358, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:415-454, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:750-808, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:966-984 |
| CADFM-BR-095 | Warn already at first page | legacy interaction | WHEN the user presses PF7 and the page number is 1 or less, THE Pending Authorization summary screen SHALL show 'You are already at the top of the page...' without reloading the list or erasing the screen. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:239-241, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:362-385, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:415-443, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:488-497 |
| CADFM-BR-096 | Page forward on next-page key | legacy interaction | WHEN the operator presses PF8, THE Pending Authorization View SHALL page the authorization list forward and redisplay the screen without erasing it. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:242-244, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:388-412, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:417-453, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:116-125 |
| CADFM-BR-097 | Position at last shown authorization | design note | WHEN PF8 is pressed and an authorization was last shown, THE Pending Authorization View SHALL re-read the account summary and reposition the list at that last shown authorization; when none was last shown it SHALL clear the starting key and not reposition. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:242-244, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:388-412, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:417-453, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:116-125 |
| CADFM-BR-098 | Load next authorization page | legacy interaction | WHEN PF8 is pressed and more authorizations exist (next-page flag 'Y'), THE Pending Authorization View SHALL clear the list rows and show up to the next five authorizations after the last one shown, setting the next-page flag to 'Y' only if a further authorization follows. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:242-244, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:388-412, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:417-453, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:116-125 |
| CADFM-BR-099 | Warn already at last page | legacy interaction | WHEN PF8 is pressed and no more authorizations exist (next-page flag 'N'), THE Pending Authorization View SHALL keep the current list and show 'You are already at the bottom of the page...'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:242-244, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:388-412, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:417-453, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:116-125 |

### Worked examples

- CADFM-BR-088: Authorizations for account = 12; Action = Enter → Rows show authorizations 1-5; page number 1; start key = authorization 1; last key = authorization 5
- CADFM-BR-088: Authorizations for account = 3 → Rows 1-3 filled, rows 4-5 empty
- CADFM-BR-089: Authorizations for account = 12 → Next-page indicator 'Y'
- CADFM-BR-089: Authorizations for account = 5 → Next-page indicator 'N'
- CADFM-BR-092: Response code = 00 → Status 'A'
- CADFM-BR-092: Response code = 05 → Status 'D'
- CADFM-BR-093: Account ID = 00000000011; Page number = 2; Key pressed = PF7 → The first five pending authorizations of page 1 are shown again
- CADFM-BR-094: Current page = 2; Key = PF7 → Page 1 is rebuilt starting from its remembered first authorization
- CADFM-BR-095: Page number = 1; Key pressed = PF7 → Message 'You are already at the top of the page...' is shown
- CADFM-BR-096: Key pressed = PF8 → The list pages forward and the screen is redisplayed without erase
- CADFM-BR-097: Last shown key = K5 → The list is repositioned at K5
- CADFM-BR-097: Last shown key = blank → The starting key is cleared and no repositioning is done
- CADFM-BR-098: Next-page flag = Y; Last shown = record 5 (K5); Authorizations on file = 12 → Records 6-10 are shown and the next-page flag stays 'Y'
- CADFM-BR-099: Next-page flag = N; Key pressed = PF8 → Message 'You are already at the bottom of the page...'

## Decision tables

#### Paging keys

| Key | Page number | Next-page flag | List result | Rule |
|---|---|---|---|---|
| PF7 | Greater than 1 | - | Step back one page and show up to five from the page's saved start key | CADFM-BR-093 |
| PF7 | 1 or less | - | Show 'You are already at the top of the page...' | CADFM-BR-095 |
| PF8 | - | 'Y' | Show up to the next five authorizations | CADFM-BR-098 |
| PF8 | - | 'N' | Keep list, show 'You are already at the bottom of the page...' | CADFM-BR-099 |


## Design notes

- CADFM-BR-094: Keyset pagination backward: keep the first authorization key of each page shown so paging back re-queries from that key, newest first, for up to five rows.
- CADFM-BR-097: Keyset pagination forward: query the five authorizations after the last key shown (plus one to know whether a further page exists); with no last key, start from the beginning.

## Open questions

- SME-134: When the user leaves the pending authorization list with the exit key, where should they be taken and what information goes with them? (Business analyst) On CADFM-BR-092, CADFM-BR-093, CADFM-BR-095, CADFM-BR-096, CADFM-BR-097, CADFM-BR-098, CADFM-BR-099, CADFM-BR-094.
- SME-135: When the user selects an authorization with 'S' on the list, which screen should open (presumably the authorization detail view), and what information does it need besides the selected authorization's key? (Business analyst) On CADFM-BR-092, CADFM-BR-093, CADFM-BR-095, CADFM-BR-096, CADFM-BR-097, CADFM-BR-098, CADFM-BR-099, CADFM-BR-094.
- SME-136: On the pending authorization list, how is it decided that a next page exists, and how is each page's starting point remembered so the user can page back? Does reading one record ahead determine whether a next page is available? (Development lead) On CADFM-BR-092, CADFM-BR-093, CADFM-BR-095, CADFM-BR-096, CADFM-BR-097, CADFM-BR-098, CADFM-BR-099, CADFM-BR-094.
- SME-137: The legacy database's found / not found / end-of-data status codes (blank, 'FW', 'GE') drive the authorization list. What are the equivalent conditions in the new authorization summary store, and does any other outcome need handling? (Data architect) On CADFM-BR-092, CADFM-BR-093, CADFM-BR-095, CADFM-BR-096, CADFM-BR-097, CADFM-BR-098, CADFM-BR-099, CADFM-BR-094.
- SME-138: When an account's card cross-reference, account record or customer record cannot be found, should its pending authorizations still be listed, or should the lookup stop with a not-found message? If several messages arise in one interaction, which one should the user see? (Card operations product owner) On CADFM-BR-092, CADFM-BR-093, CADFM-BR-095, CADFM-BR-096, CADFM-BR-097, CADFM-BR-098, CADFM-BR-099, CADFM-BR-094.
- SME-139: After paging back from page 2 to page 1, the page counter stays at 2, so a second 'previous page' does not say 'already at the top' and the page-2 starting point is overwritten. Is this expected behaviour to keep, or a defect to fix? (Card operations product owner) On CADFM-BR-095.
- SME-140: An authorization is shown as approved ('A') when its response code is '00' and declined ('D') otherwise. Reviewers disagreed on whether this rule is critical or costly if wrong. Please confirm the rule and how critical it is. (Card operations product owner) On CADFM-BR-091.
- DEF-065: Is this intended? After PF7 reloads a page, the page-forward routine adds one to the page number again when it reads the first row and overwrites that slot's saved start key, so going back from page 2 leaves the counter at 2 with page 1's key stored; a further PF7 redisplays page 1 instead of showing the top-of-page message, and going back from deeper pages cannot get past one step. Only 20 page keys are kept and the counter is not bounded. (Subject-matter expert) On CADFM-BR-093, CADFM-BR-095.
- DEF-066: Is this intended? Page start keys are kept for only 20 pages and the page number is never checked against that limit, so paging forward past page 20 writes outside the table. (Subject-matter expert) On CADFM-BR-089, CADFM-BR-094.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (10 in all).
