# Requirements: Browse pending authorizations page by page (CADFM-C12)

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
