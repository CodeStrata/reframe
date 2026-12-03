# Design: Select a user to update or delete from the list (USPM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

From the user list, an administrator marks one user with U to update or D to delete and goes straight to that screen with the user loaded. Only the first marked row counts. Any code other than U or D must be refused with a clear message, so no user is changed or deleted by mistake.

Runs as online. Journeys: J22, J23.

## Screens and components

### Users (S-USER-LIST)

Find a user by browsing a paged table that can start from a chosen user ID, and edit or delete a user straight from the row. This replaces typed U/D selection codes and the F7/F8 paging keys.

Prototype: `ui-reference/index.html#/S-USER-LIST`. Replaces the legacy screens COUSR0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Users | table | Columns: User ID, First name, Last name, User type (Admin or Regular). 10 rows a page. Pager has Previous, Next and the page number. Each row has Edit and Delete actions. The first page loads when the screen opens | Previous is disabled on the first page and announces 'You are already at the top of the page...'. Next is disabled on the last page and announces 'You are already at the bottom of the page...'. On reaching the end it says 'You have reached the bottom of the page...' or 'You have reached the top of the page...'. Rows offer only the Edit and Delete actions, so 'Invalid selection. Valid values are U and D' cannot occur |  | USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-024 |
| Edit | button | Opens the row's user with their details loaded |  | S-USER-DETAIL | USPM-REQ-F-022 |
| Delete | button | Opens the row's user with the delete confirmation open |  | S-USER-DETAIL | USPM-REQ-F-023 |

Also in its journeys, with nothing of this capability: User details (S-USER-DETAIL).

## Data models

#### CSUSR01Y

File record of COUSR00C. Source: `app/cpy/CSUSR01Y.cpy`.

Record `SEC-USER-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| SEC-USR-ID |  | X(08) | text, 8 characters |  |  |  |
| SEC-USR-FNAME |  | X(20) | text, 20 characters |  |  |  |
| SEC-USR-LNAME |  | X(20) | text, 20 characters |  |  |  |
| SEC-USR-PWD |  | X(08) | text, 8 characters |  |  |  |
| SEC-USR-TYPE |  | X(01) | text, 1 character |  |  |  |
| SEC-USR-FILLER |  | X(23) | text, 23 characters |  |  |  |

- COCOM01Y (working storage of COUSR00C): see data-contracts.md.
- COTTL01Y (working storage of COUSR00C): see data-contracts.md.
- CSDAT01Y (working storage of COUSR00C): see data-contracts.md.
- CSMSG01Y (working storage of COUSR00C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-022 | Capture selection from user row one | business rule | WHEN the administrator presses Enter on the user list with selection codes typed against one or more rows, THE user list SHALL act only on the first marked row from top (row 1) to bottom (row 10), saving its selection code and user ID for the next program and ignoring marks on later rows. | high | app/cbl/COUSR00C.cbl:149-185, app/cbl/COUSR00C.cbl:187-217, app/cbl/COUSR00C.cbl:219-232, app/cbl/COUSR00C.cbl:281-336 |
| USPM-BR-023 | Clear selection when no row marked | design note | WHEN none of the ten rows on the user list has a selection mark and the operator presses Enter, THE User List screen SHALL clear any remembered selection action and selected user (CDEMO-CU00-USR-SEL-FLG, CDEMO-CU00-USR-SELECTED), so no update or delete screen is opened and the list is simply reloaded. | medium | app/cbl/COUSR00C.cbl:151-185, app/cbl/COUSR00C.cbl:187-188, app/cbl/COUSR00C.cbl:218-228 |
| USPM-BR-024 | Row action selection routes to update or delete | business rule | WHEN no row carries a selection code, or the marked row has no user ID, THE user list SHALL clear any saved selection and simply redisplay the list without transferring. | high | app/cbl/COUSR00C.cbl:149-185, app/cbl/COUSR00C.cbl:187-217, app/cbl/COUSR00C.cbl:219-232, app/cbl/COUSR00C.cbl:281-336 |
| USPM-BR-025 | Transfer selected user for U action | business rule | WHEN the first marked row's selection code is 'U' or 'u', THE user list SHALL transfer control to the update user program (COUSR02C), passing the selected user ID and recording transaction CU00 and program COUSR00C as the origin. | high | app/cbl/COUSR00C.cbl:149-185, app/cbl/COUSR00C.cbl:187-217, app/cbl/COUSR00C.cbl:219-232, app/cbl/COUSR00C.cbl:281-336 |
| USPM-BR-026 | Transfer selected user for D action | business rule | WHEN the first marked row's selection code is 'D' or 'd', THE user list SHALL transfer control to the delete user program (COUSR03C), passing the selected user ID and recording transaction CU00 and program COUSR00C as the origin. | high | app/cbl/COUSR00C.cbl:149-185, app/cbl/COUSR00C.cbl:187-217, app/cbl/COUSR00C.cbl:219-232, app/cbl/COUSR00C.cbl:281-336 |
| USPM-BR-027 | Reject invalid selection action | business rule | WHEN the first marked row's selection code is anything other than 'U', 'u', 'D' or 'd', THE user list SHALL show 'Invalid selection. Valid values are U and D', place the cursor on the search user ID field and redisplay the first page of users from the search user ID (or the start). | high | app/cbl/COUSR00C.cbl:149-185, app/cbl/COUSR00C.cbl:187-217, app/cbl/COUSR00C.cbl:219-232, app/cbl/COUSR00C.cbl:281-336 |

### Worked examples

- USPM-BR-022: row 3 selection = d; row 3 user ID = USER0003; rows 1-2 selection = blank → Selection 'd' and user USER0003 are saved and acted on.
- USPM-BR-022: row 2 selection = U; row 2 user ID = USER0002; row 5 selection = D → Only row 2 (update of USER0002) is acted on; the mark on row 5 is ignored.
- USPM-BR-023: selection marks on rows 1-10 = all blank; key pressed = Enter → Selection action and selected user are blanked; the list is reloaded from the search user ID.
- USPM-BR-024: all row selections = blank → The list is redisplayed from the search user ID (or the start); no program transfer.
- USPM-BR-025: row 1 selection = u; row 1 user ID = ADMIN001 → Control passes to COUSR02C with ADMIN001 as the selected user.
- USPM-BR-026: row 3 selection = d; row 3 user ID = USER0003 → Control passes to COUSR03C with USER0003 as the selected user.
- USPM-BR-027: row 4 selection = X; row 4 user ID = USER0004 → Message 'Invalid selection. Valid values are U and D' is shown and the list is refreshed; no transfer.

## Decision tables

#### User list row selection

| Any row marked | Marked row has user ID | Selection code of first marked row | Action taken | Rule |
|---|---|---|---|---|
| no | - | - | Clear saved selection; redisplay list | USPM-BR-024 |
| yes | no | any | Clear saved selection; redisplay list | USPM-BR-024 |
| yes | yes | 'U' or 'u' | Transfer to update user program (COUSR02C) with selected user ID | USPM-BR-025 |
| yes | yes | 'D' or 'd' | Transfer to delete user program (COUSR03C) with selected user ID | USPM-BR-026 |
| yes | yes | other | Show 'Invalid selection. Valid values are U and D'; redisplay first page from search user ID | USPM-BR-027 |


## Design notes

- USPM-BR-023: When the list is submitted with no row marked, discard any previously remembered selected user and action, so a stale selection can never open the update or delete screen.

## Open questions

- SME-197: What should the user list screen do when it is opened directly, without coming from another screen? (Business analyst) On USPM-BR-023, USPM-BR-022, USPM-BR-025, USPM-BR-026, USPM-BR-027.
- SME-198: What should pressing PF3 do on the user list screen? (Business analyst) On USPM-BR-023, USPM-BR-022, USPM-BR-025, USPM-BR-026, USPM-BR-027.
- SME-199: When the operator marks a user in the list with 'U' (update) or 'D' (delete), which screen opens for each, and how is that decided? (Application architect) On USPM-BR-023, USPM-BR-022, USPM-BR-025, USPM-BR-026, USPM-BR-027.
- SME-200: When the operator pages forward on the user list and the last row on the current page is empty, the system jumps past the end of the list. Is an empty next page intended, and what should the operator see? (Business analyst) On USPM-BR-023, USPM-BR-022, USPM-BR-025, USPM-BR-026, USPM-BR-027.
- SME-201: When paging back through the user list, if there turns out to be no further page, should the page number stay as it is? (Business analyst) On USPM-BR-023, USPM-BR-022, USPM-BR-025, USPM-BR-026, USPM-BR-027.
- SME-204: How critical is the rule that selecting a row in the user list with 'U' or 'D' sends the operator to the update or delete screen for that user? Is it central to the system's purpose, or costly if wrong? (Business owner) On USPM-BR-027.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).