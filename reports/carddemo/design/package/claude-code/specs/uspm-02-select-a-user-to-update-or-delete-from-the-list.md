# Select a user to update or delete from the list (USPM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

User Security Profile Management · User Security Profile Management · runs as online · risk high

## Introduction

From the user list, an administrator marks one user with U to update or D to delete and goes straight to that screen with the user loaded. Only the first marked row counts. Any code other than U or D must be refused with a clear message, so no user is changed or deleted by mistake.

**User story:** As an administrator, I want to mark a user on the list with U or D, so that I can go straight to updating or deleting that user's security record.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C02-N-01**: The system shall act on only one selected user at a time, the first marked on the page, and ignore other marks. (restates USPM-REQ-F-020)
- **USPM-C02-N-02**: The system shall simply redisplay the list, opening nothing, when no user is selected. (restates USPM-REQ-F-021)
- **USPM-C02-N-03**: The system shall open the Update User screen for a user marked 'U' or 'u' and the Delete User screen for a user marked 'D' or 'd', with that user loaded and the user list recorded as where the administrator came from. (restates USPM-REQ-F-022, USPM-REQ-F-023)
- **USPM-C02-N-04**: The system shall reject any other selection code with 'Invalid selection. Valid values are U and D' and redisplay the list from the searched user ID. (restates USPM-REQ-F-024)

## Requirements

### Requirement 1: USPM-REQ-F-020 (business rule)

**Business need (USPM-C02-N-01):** The system shall act on only one selected user at a time, the first marked on the page, and ignore other marks.

**As built today:** When the administrator presses Enter on the user list with selection codes typed against one or more rows, the system shall act only on the first marked row from row 1 to row 10, saving its selection code and user ID for the next program and ignoring marks on later rows.

#### Acceptance criteria

1. When the administrator presses Enter on the user list with selection codes typed against one or more rows, the system shall act only on the first marked row from row 1 to row 10, saving its selection code and user ID for the next program and ignoring marks on later rows. (rules USPM-BR-022)
2. GIVEN row 3 selection: d; row 3 user ID: USER0003; rows 1-2 selection: blank WHEN the user list processes these inputs THEN Selection 'd' and user USER0003 are saved and acted on. (USPM-C02-AC-01; USPM-BR-022) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN row 2 selection: U; row 2 user ID: USER0002; row 5 selection: D WHEN the user list processes these inputs THEN Only row 2 (update of USER0002) is acted on; the mark on row 5 is ignored. (USPM-C02-AC-02; USPM-BR-022) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: USPM-REQ-F-021 (business rule)

**Business need (USPM-C02-N-02):** The system shall simply redisplay the list, opening nothing, when no user is selected.

**As built today:** When no row carries a selection code, or the marked row has no user ID, the system shall clear any remembered selection action and selected user and simply redisplay the list without opening the update or delete screen.

#### Acceptance criteria

1. When no row carries a selection code, or the marked row has no user ID, the system shall clear any remembered selection action and selected user and simply redisplay the list without opening the update or delete screen. (rules USPM-BR-023, USPM-BR-024)
2. GIVEN selection marks on rows 1-10: all blank; key pressed: Enter WHEN the User List screen processes these inputs THEN Selection action and selected user are blanked; the list is reloaded from the search user ID. (USPM-C02-AC-03; USPM-BR-023) *Legacy interaction: Enter, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN all row selections: blank WHEN the user list processes these inputs THEN The list is redisplayed from the search user ID (or the start); no program transfer. (USPM-C02-AC-04; USPM-BR-024) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: USPM-REQ-F-022 (business rule)

**Business need (USPM-C02-N-03):** The system shall open the Update User screen for a user marked 'U' or 'u' and the Delete User screen for a user marked 'D' or 'd', with that user loaded and the user list recorded as where the administrator came from.

**As built today:** When the first marked row's selection code is 'U' or 'u', the system shall transfer control to the update user program (COUSR02C), passing the selected user ID and recording transaction CU00 and program COUSR00C as the origin.

#### Acceptance criteria

1. When the first marked row's selection code is 'U' or 'u', the system shall transfer control to the update user program (COUSR02C), passing the selected user ID and recording transaction CU00 and program COUSR00C as the origin. (rules USPM-BR-025)
2. GIVEN row 1 selection: u; row 1 user ID: ADMIN001 WHEN the user list processes these inputs THEN Control passes to COUSR02C with ADMIN001 as the selected user. (USPM-C02-AC-05; USPM-BR-025)

### Requirement 4: USPM-REQ-F-023 (business rule)

**Business need (USPM-C02-N-03):** The system shall open the Update User screen for a user marked 'U' or 'u' and the Delete User screen for a user marked 'D' or 'd', with that user loaded and the user list recorded as where the administrator came from.

**As built today:** When the first marked row's selection code is 'D' or 'd', the system shall transfer control to the delete user program (COUSR03C), passing the selected user ID and recording transaction CU00 and program COUSR00C as the origin.

#### Acceptance criteria

1. When the first marked row's selection code is 'D' or 'd', the system shall transfer control to the delete user program (COUSR03C), passing the selected user ID and recording transaction CU00 and program COUSR00C as the origin. (rules USPM-BR-026)
2. GIVEN row 3 selection: d; row 3 user ID: USER0003 WHEN the user list processes these inputs THEN Control passes to COUSR03C with USER0003 as the selected user. (USPM-C02-AC-06; USPM-BR-026)

### Requirement 5: USPM-REQ-F-024 (business rule)

**Business need (USPM-C02-N-04):** The system shall reject any other selection code with 'Invalid selection. Valid values are U and D' and redisplay the list from the searched user ID.

**As built today:** If the first marked row's selection code is anything other than 'U', 'u', 'D' or 'd', then the system shall show 'Invalid selection. Valid values are U and D', place the cursor on the search user ID field and redisplay the first page of users from the search user ID (or the start).

#### Acceptance criteria

1. If the first marked row's selection code is anything other than 'U', 'u', 'D' or 'd', then the system shall show 'Invalid selection. Valid values are U and D', place the cursor on the search user ID field and redisplay the first page of users from the search user ID (or the start). (rules USPM-BR-027)
2. GIVEN row 4 selection: X; row 4 user ID: USER0004 WHEN the user list processes these inputs THEN Message 'Invalid selection. Valid values are U and D' is shown and the list is refreshed; no transfer. (USPM-C02-AC-07; USPM-BR-027) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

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
