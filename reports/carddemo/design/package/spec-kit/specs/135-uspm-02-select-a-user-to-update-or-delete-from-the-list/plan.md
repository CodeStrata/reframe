# Implementation plan: Select a user to update or delete from the list (USPM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Users (S-USER-LIST)

Find a user by browsing a paged table that can start from a chosen user ID, and edit or delete a user straight from the row. This replaces typed U/D selection codes and the F7/F8 paging keys.

Prototype: `ui-reference/index.html#/S-USER-LIST`. Replaces the legacy screens COUSR0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Users | table | Columns: User ID, First name, Last name, User type (Admin or Regular). 10 rows a page. Pager has Previous, Next and the page number. Each row has Edit and Delete actions. The first page loads when the screen opens | Previous is disabled on the first page and announces 'You are already at the top of the page...'. Next is disabled on the last page and announces 'You are already at the bottom of the page...'. On reaching the end it says 'You have reached the bottom of the page...' or 'You have reached the top of the page...'. Rows offer only the Edit and Delete actions, so 'Invalid selection. Valid values are U and D' cannot occur |  | USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-024 |
| Edit | button | Opens the row's user with their details loaded |  | S-USER-DETAIL | USPM-REQ-F-022 |
| Delete | button | Opens the row's user with the delete confirmation open |  | S-USER-DETAIL | USPM-REQ-F-023 |

Also in its journeys, with nothing of this capability: User details (S-USER-DETAIL).

## Data model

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

## Design notes

- USPM-BR-023: When the list is submitted with no row marked, discard any previously remembered selected user and action, so a stale selection can never open the update or delete screen.

## Decision tables

#### User list row selection

| Any row marked | Marked row has user ID | Selection code of first marked row | Action taken | Rule |
|---|---|---|---|---|
| no | - | - | Clear saved selection; redisplay list | USPM-BR-024 |
| yes | no | any | Clear saved selection; redisplay list | USPM-BR-024 |
| yes | yes | 'U' or 'u' | Transfer to update user program (COUSR02C) with selected user ID | USPM-BR-025 |
| yes | yes | 'D' or 'd' | Transfer to delete user program (COUSR03C) with selected user ID | USPM-BR-026 |
| yes | yes | other | Show 'Invalid selection. Valid values are U and D'; redisplay first page from search user ID | USPM-BR-027 |

