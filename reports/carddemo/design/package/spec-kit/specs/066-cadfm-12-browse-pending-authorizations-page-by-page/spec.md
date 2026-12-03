# Feature specification: Browse pending authorizations page by page

**Feature:** CADFM-C12 · Card Authorization Decision and Fraud Management · Card Authorization Control

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CADFM-C12)

As a customer service representative, I want to page through an account's pending authorizations five at a time, newest first, so that I can find the authorization I need.

Lets a customer service representative page through an account's pending authorizations five at a time, newest first, each showing its transaction id, date, time, type, approval status ('A' or 'D'), match status and approved amount. It must never skip or repeat authorizations between pages, and must say when the user is already at the first or last page.

**Acceptance scenarios:**

1. **Given** Authorizations for account: 12; Action: Enter, **when** the Pending Authorization List processes these inputs, **then** Rows show authorizations 1-5; page number 1; start key = authorization 1; last key = authorization 5 (CADFM-C12-AC-01)
2. **Given** Authorizations for account: 3, **when** the Pending Authorization List processes these inputs, **then** Rows 1-3 filled, rows 4-5 empty (CADFM-C12-AC-02)
3. **Given** Authorizations for account: 12, **when** the Pending Authorization List processes these inputs, **then** Next-page indicator 'Y' (CADFM-C12-AC-03)
4. **Given** Authorizations for account: 5, **when** the Pending Authorization List processes these inputs, **then** Next-page indicator 'N' (CADFM-C12-AC-04)
5. **Given** Response code: 00, **when** the Pending Authorization List processes these inputs, **then** Status 'A' (CADFM-C12-AC-05)
6. **Given** Response code: 05, **when** the Pending Authorization List processes these inputs, **then** Status 'D' (CADFM-C12-AC-06)
7. **Given** Current page: 2; Key: PF7, **when** the Pending Authorization List processes these inputs, **then** Page 1 is rebuilt starting from its remembered first authorization (CADFM-C12-AC-07)
8. **Given** Last shown key: K5, **when** the Pending Authorization View processes these inputs, **then** The list is repositioned at K5 (CADFM-C12-AC-08)
9. **Given** Last shown key: blank, **when** the Pending Authorization View processes these inputs, **then** The starting key is cleared and no repositioning is done (CADFM-C12-AC-09)
10. **Given** a pending authorization with transaction id 'TX0000000000001', origination date stored as 261130, time 143005, authorization type '0100', match status 'P' and approved amount 45.00, **when** it is placed in a list row, **then** the row shows transaction id 'TX0000000000001', date 11/30/26, time 14:30:05, type '0100', its approval status, match status 'P' and amount +45.00, the row is selectable, and its authorization key is remembered for that row (CADFM-C12-AC-10)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C12-N-01**: The system shall list an account's pending authorizations newest first, five per page, and indicate whether a further page exists. (restates CADFM-REQ-F-088, CADFM-REQ-F-089)
- **CADFM-C12-N-02**: The system shall show for each listed authorization its transaction id, date as MM/DD/YY, time as HH:MM:SS, type, approval status, match status and approved amount with sign and two decimals, and let the user select it. (restates CADFM-REQ-F-090)
- **CADFM-C12-N-03**: The system shall show approval status 'A' for an authorization with response code '00' and 'D' for any other. (restates CADFM-REQ-F-091)
- **CADFM-C12-N-04**: The system shall let the user page back to the previous five authorizations, and show 'You are already at the top of the page...' on the first page. (restates CADFM-REQ-F-092, CADFM-REQ-F-093)
- **CADFM-C12-N-05**: The system shall let the user page forward to the next five authorizations after the last one shown, and show 'You are already at the bottom of the page...' with the current list kept when none remain. (restates CADFM-REQ-F-094, CADFM-REQ-F-095, CADFM-REQ-F-096, CADFM-REQ-F-097)

## Requirements

### Functional requirements

- **CADFM-REQ-F-088** (business rule): The system shall list an account's pending authorizations newest first, five per page, and indicate whether a further page exists. *As built today:* While no error has occurred, the system shall fill up to five rows per page with the account's authorizations in stored order, stopping early at the last one, adding 1 to the page number, remembering the first row's key as that page's start key and remembering the last row's key. Rules: CADFM-BR-088.
- **CADFM-REQ-F-089** (business rule): The system shall list an account's pending authorizations newest first, five per page, and indicate whether a further page exists. *As built today:* When all five rows were filled, the system shall read one more authorization ahead and set the next-page indicator to 'Y' if one exists, or 'N' if none remains. Rules: CADFM-BR-089.
- **CADFM-REQ-F-090** (formatting): The system shall show for each listed authorization its transaction id, date as MM/DD/YY, time as HH:MM:SS, type, approval status, match status and approved amount with sign and two decimals, and let the user select it. *As built today:* When an authorization is placed in a list row, the system shall show its transaction id, the origination date (stored YYMMDD) as MM/DD/YY, the time as HH:MM:SS, the authorization type, approval status, match status and the approved amount with sign and two decimals, make the row selectable, and remember its authorization key for that row. Rules: CADFM-BR-090.
- **CADFM-REQ-F-091** (business rule): The system shall show approval status 'A' for an authorization with response code '00' and 'D' for any other. *As built today:* When an authorization is placed in a list row, the system shall show approval status 'A' when its response code is '00' and 'D' for any other response code. Rules: CADFM-BR-091, CADFM-BR-092.
- **CADFM-REQ-F-092** (legacy interaction): The system shall let the user page back to the previous five authorizations, and show 'You are already at the top of the page...' on the first page. *As built today:* When the user presses PF7 and the page number is greater than 1, the system shall step the page number back by one, restart the list at the saved first authorization of that page and show up to five pending authorizations from there, without erasing the screen. Rules: CADFM-BR-093, CADFM-BR-094.
- **CADFM-REQ-F-093** (legacy interaction): The system shall let the user page back to the previous five authorizations, and show 'You are already at the top of the page...' on the first page. *As built today:* When the user presses PF7 and the page number is 1 or less, the system shall show 'You are already at the top of the page...' without reloading the list or erasing the screen. Rules: CADFM-BR-095.
- **CADFM-REQ-F-094** (legacy interaction): The system shall let the user page forward to the next five authorizations after the last one shown, and show 'You are already at the bottom of the page...' with the current list kept when none remain. *As built today:* When the user presses PF8, the system shall page the authorization list forward and redisplay the screen without erasing it. Rules: CADFM-BR-096.
- **CADFM-REQ-F-095** (design note): The system shall let the user page forward to the next five authorizations after the last one shown, and show 'You are already at the bottom of the page...' with the current list kept when none remain. *As built today:* When PF8 is pressed and an authorization was last shown, the system shall re-read the account summary and reposition the list at that last shown authorization, and when none was last shown it shall clear the starting key and not reposition. Rules: CADFM-BR-097.
- **CADFM-REQ-F-096** (legacy interaction): The system shall let the user page forward to the next five authorizations after the last one shown, and show 'You are already at the bottom of the page...' with the current list kept when none remain. *As built today:* When PF8 is pressed and more authorizations exist (next-page flag 'Y'), the system shall clear the list rows and show up to the next five authorizations after the last one shown, setting the next-page flag to 'Y' only if a further authorization follows. Rules: CADFM-BR-098.
- **CADFM-REQ-F-097** (legacy interaction): The system shall let the user page forward to the next five authorizations after the last one shown, and show 'You are already at the bottom of the page...' with the current list kept when none remain. *As built today:* When PF8 is pressed and no more authorizations exist (next-page flag 'N'), the system shall keep the current list and show 'You are already at the bottom of the page...'. Rules: CADFM-BR-099.

### Business rules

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

### Key entities

- CVACT01Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- CIPAUDTY (working storage)
- CIPAUSMY (working storage)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSMSG02Y (working storage)
- CVACT02Y (working storage)

### Needs clarification

- SME-134: When the user leaves the pending authorization list with the exit key, where should they be taken and what information goes with them? (Business analyst) On CADFM-BR-092, CADFM-BR-093, CADFM-BR-095, CADFM-BR-096, CADFM-BR-097, CADFM-BR-098, CADFM-BR-099, CADFM-BR-094.
- SME-135: When the user selects an authorization with 'S' on the list, which screen should open (presumably the authorization detail view), and what information does it need besides the selected authorization's key? (Business analyst) On CADFM-BR-092, CADFM-BR-093, CADFM-BR-095, CADFM-BR-096, CADFM-BR-097, CADFM-BR-098, CADFM-BR-099, CADFM-BR-094.
- SME-136: On the pending authorization list, how is it decided that a next page exists, and how is each page's starting point remembered so the user can page back? Does reading one record ahead determine whether a next page is available? (Development lead) On CADFM-BR-092, CADFM-BR-093, CADFM-BR-095, CADFM-BR-096, CADFM-BR-097, CADFM-BR-098, CADFM-BR-099, CADFM-BR-094.
- SME-137: The legacy database's found / not found / end-of-data status codes (blank, 'FW', 'GE') drive the authorization list. What are the equivalent conditions in the new authorization summary store, and does any other outcome need handling? (Data architect) On CADFM-BR-092, CADFM-BR-093, CADFM-BR-095, CADFM-BR-096, CADFM-BR-097, CADFM-BR-098, CADFM-BR-099, CADFM-BR-094.
- SME-138: When an account's card cross-reference, account record or customer record cannot be found, should its pending authorizations still be listed, or should the lookup stop with a not-found message? If several messages arise in one interaction, which one should the user see? (Card operations product owner) On CADFM-BR-092, CADFM-BR-093, CADFM-BR-095, CADFM-BR-096, CADFM-BR-097, CADFM-BR-098, CADFM-BR-099, CADFM-BR-094.
- SME-139: After paging back from page 2 to page 1, the page counter stays at 2, so a second 'previous page' does not say 'already at the top' and the page-2 starting point is overwritten. Is this expected behaviour to keep, or a defect to fix? (Card operations product owner) On CADFM-BR-095.
- SME-140: An authorization is shown as approved ('A') when its response code is '00' and declined ('D') otherwise. Reviewers disagreed on whether this rule is critical or costly if wrong. Please confirm the rule and how critical it is. (Card operations product owner) On CADFM-BR-091.
- DEF-065: Is this intended? After PF7 reloads a page, the page-forward routine adds one to the page number again when it reads the first row and overwrites that slot's saved start key, so going back from page 2 leaves the counter at 2 with page 1's key stored; a further PF7 redisplays page 1 instead of showing the top-of-page message, and going back from deeper pages cannot get past one step. Only 20 page keys are kept and the counter is not bounded. (Subject-matter expert) On CADFM-BR-093, CADFM-BR-095.
- DEF-066: Is this intended? Page start keys are kept for only 20 pages and the page number is never checked against that limit, so paging forward past page 20 writes outside the table. (Subject-matter expert) On CADFM-BR-089, CADFM-BR-094.

### Decision table gaps

None.
