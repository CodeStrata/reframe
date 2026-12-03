# Implementation plan: Browse user security records (USPM-C01)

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
| Start from user ID | search | User ID, up to 8 characters. The list starts at this ID, or at the first user when it is blank, and goes back to page 1 |  |  | USPM-REQ-F-007 |
| Search | button |  |  |  | USPM-REQ-F-004 |
| Users | table | Columns: User ID, First name, Last name, User type (Admin or Regular). 10 rows a page. Pager has Previous, Next and the page number. Each row has Edit and Delete actions. The first page loads when the screen opens | Previous is disabled on the first page and announces 'You are already at the top of the page...'. Next is disabled on the last page and announces 'You are already at the bottom of the page...'. On reaching the end it says 'You have reached the bottom of the page...' or 'You have reached the top of the page...'. Rows offer only the Edit and Delete actions, so 'Invalid selection. Valid values are U and D' cannot occur |  | USPM-REQ-F-002, USPM-REQ-F-004, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-010, USPM-REQ-F-011, USPM-REQ-F-012, USPM-REQ-F-013, USPM-REQ-F-014, USPM-REQ-F-015, USPM-REQ-F-016, USPM-REQ-F-017, USPM-REQ-F-019 |
| Status | message | Paging notices, read failures, and the success message carried back after a delete ('User <id> has been deleted ...'). Announced to screen readers | A failed read stops the page and shows 'Unable to lookup User...'. Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed |  | USPM-REQ-F-003, USPM-REQ-F-006, USPM-REQ-F-018 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Admin home | link |  |  |  | USPM-REQ-F-005 |

Also in its journeys, with nothing of this capability: User details (S-USER-DETAIL).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- USPM-BR-001 User list screen entry, re-entry and exit navigation: session plumbing.
- USPM-BR-002 Display user list on first entry: session plumbing.
- USPM-BR-004 Route operator key to list action: a paging key, session plumbing.
- USPM-BR-005 User list screen entry, re-entry and exit navigation: an exit key, session plumbing.
- USPM-BR-006 Reject unsupported key press: an unsupported key, a paging key.
- USPM-BR-007 Search list from entered user ID: a paging key.
- USPM-BR-009 Page user list forward: a paging key.
- USPM-BR-010 Block forward paging at bottom: a paging key.
- USPM-BR-011 Page user list forward: a paging key.
- USPM-BR-012 Page user list backward: a paging key.
- USPM-BR-013 Block backward paging at top: a paging key.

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

- USPM-BR-003: Each request to the user list starts from a clean view state: no error, end-of-list or more-pages flags, an empty message and focus on the search field; carry nothing over from the previous response except the paging state.
- USPM-BR-018: Return the user ID of the first row with each page (as a 'before' cursor) so the previous-page request can read the users keyed before it.
- USPM-BR-019: Return the user ID of the last row with each page (as an 'after' cursor) so the next-page request can read the users keyed after it; this needs a user ID-ordered range query.
- USPM-BR-021: Keep the list's paging state (page number, first and last user ID shown, more-pages flag) in the client or session between requests rather than in a conversational transaction.

## Decision tables

#### User list paging keys

| Key pressed | Page number | Next-page indicator | Paging result | Rule |
|---|---|---|---|---|
| PF7 | greater than 1 | any | Show up to 10 earlier users before the first user shown, filling rows 10 up to 1 | USPM-BR-012 |
| PF7 | 1 or less | any | Keep current list; show 'You are already at the top of the page...' | USPM-BR-013 |
| PF8 | any | 'Y' | Show up to the next 10 users after the last user shown, in rows 1 to 10 | USPM-BR-009 |
| PF8 | any | not 'Y' | Keep current list; show 'You are already at the bottom of the page...' with cursor on user ID search field | USPM-BR-011 |

#### Page number after a page is built

| Direction | All 10 rows filled | Further user exists beyond page | Page number and message | Rule |
|---|---|---|---|---|
| forward | yes | yes | Add 1 to page number; next-page indicator 'Y' | USPM-BR-014 |
| forward | yes | no | Add 1 to page number; next-page indicator 'N' | USPM-BR-014 |
| forward | no (end of file reached) | no | Next-page indicator 'N'; show 'You have reached the bottom of the page...'; add 1 to page number only if at least one user was shown | USPM-BR-015 |
| backward | yes | yes | Lower page number by 1 if above 1, otherwise set it to 1 | USPM-BR-016 |
| backward | yes | no | Set page number to 1 | USPM-BR-016 |
| backward | no (start of file reached) | no | Show 'You have reached the top of the page...'; leave page number unchanged | USPM-BR-017 |
| backward | no (start of file reached) | any | **Gap:** No rule says whether rows left unfilled when backward paging reaches the start of the file are cleared or how the remaining users are arranged on screen. | |

