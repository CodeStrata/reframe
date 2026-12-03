# Feature specification: Select a user to update or delete from the list

**Feature:** USPM-C02 · User Security Profile Management · User Security Profile Management

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (USPM-C02)

As an administrator, I want to mark a user on the list with U or D, so that I can go straight to updating or deleting that user's security record.

From the user list, an administrator marks one user with U to update or D to delete and goes straight to that screen with the user loaded. Only the first marked row counts. Any code other than U or D must be refused with a clear message, so no user is changed or deleted by mistake.

**Acceptance scenarios:**

1. **Given** row 3 selection: d; row 3 user ID: USER0003; rows 1-2 selection: blank, **when** the user list processes these inputs, **then** Selection 'd' and user USER0003 are saved and acted on. (USPM-C02-AC-01)
2. **Given** row 2 selection: U; row 2 user ID: USER0002; row 5 selection: D, **when** the user list processes these inputs, **then** Only row 2 (update of USER0002) is acted on; the mark on row 5 is ignored. (USPM-C02-AC-02)
3. **Given** selection marks on rows 1-10: all blank; key pressed: Enter, **when** the User List screen processes these inputs, **then** Selection action and selected user are blanked; the list is reloaded from the search user ID. (USPM-C02-AC-03)
4. **Given** all row selections: blank, **when** the user list processes these inputs, **then** The list is redisplayed from the search user ID (or the start); no program transfer. (USPM-C02-AC-04)
5. **Given** row 1 selection: u; row 1 user ID: ADMIN001, **when** the user list processes these inputs, **then** Control passes to COUSR02C with ADMIN001 as the selected user. (USPM-C02-AC-05)
6. **Given** row 3 selection: d; row 3 user ID: USER0003, **when** the user list processes these inputs, **then** Control passes to COUSR03C with USER0003 as the selected user. (USPM-C02-AC-06)
7. **Given** row 4 selection: X; row 4 user ID: USER0004, **when** the user list processes these inputs, **then** Message 'Invalid selection. Valid values are U and D' is shown and the list is refreshed; no transfer. (USPM-C02-AC-07)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C02-N-01**: The system shall act on only one selected user at a time, the first marked on the page, and ignore other marks. (restates USPM-REQ-F-020)
- **USPM-C02-N-02**: The system shall simply redisplay the list, opening nothing, when no user is selected. (restates USPM-REQ-F-021)
- **USPM-C02-N-03**: The system shall open the Update User screen for a user marked 'U' or 'u' and the Delete User screen for a user marked 'D' or 'd', with that user loaded and the user list recorded as where the administrator came from. (restates USPM-REQ-F-022, USPM-REQ-F-023)
- **USPM-C02-N-04**: The system shall reject any other selection code with 'Invalid selection. Valid values are U and D' and redisplay the list from the searched user ID. (restates USPM-REQ-F-024)

## Requirements

### Functional requirements

- **USPM-REQ-F-020** (business rule): The system shall act on only one selected user at a time, the first marked on the page, and ignore other marks. *As built today:* When the administrator presses Enter on the user list with selection codes typed against one or more rows, the system shall act only on the first marked row from row 1 to row 10, saving its selection code and user ID for the next program and ignoring marks on later rows. Rules: USPM-BR-022.
- **USPM-REQ-F-021** (business rule): The system shall simply redisplay the list, opening nothing, when no user is selected. *As built today:* When no row carries a selection code, or the marked row has no user ID, the system shall clear any remembered selection action and selected user and simply redisplay the list without opening the update or delete screen. Rules: USPM-BR-023, USPM-BR-024.
- **USPM-REQ-F-022** (business rule): The system shall open the Update User screen for a user marked 'U' or 'u' and the Delete User screen for a user marked 'D' or 'd', with that user loaded and the user list recorded as where the administrator came from. *As built today:* When the first marked row's selection code is 'U' or 'u', the system shall transfer control to the update user program (COUSR02C), passing the selected user ID and recording transaction CU00 and program COUSR00C as the origin. Rules: USPM-BR-025.
- **USPM-REQ-F-023** (business rule): The system shall open the Update User screen for a user marked 'U' or 'u' and the Delete User screen for a user marked 'D' or 'd', with that user loaded and the user list recorded as where the administrator came from. *As built today:* When the first marked row's selection code is 'D' or 'd', the system shall transfer control to the delete user program (COUSR03C), passing the selected user ID and recording transaction CU00 and program COUSR00C as the origin. Rules: USPM-BR-026.
- **USPM-REQ-F-024** (business rule): The system shall reject any other selection code with 'Invalid selection. Valid values are U and D' and redisplay the list from the searched user ID. *As built today:* If the first marked row's selection code is anything other than 'U', 'u', 'D' or 'd', then the system shall show 'Invalid selection. Valid values are U and D', place the cursor on the search user ID field and redisplay the first page of users from the search user ID (or the start). Rules: USPM-BR-027.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| USPM-BR-022 | Capture selection from user row one | business rule | WHEN the administrator presses Enter on the user list with selection codes typed against one or more rows, THE user list SHALL act only on the first marked row from top (row 1) to bottom (row 10), saving its selection code and user ID for the next program and ignoring marks on later rows. | high | app/cbl/COUSR00C.cbl:149-185, app/cbl/COUSR00C.cbl:187-217, app/cbl/COUSR00C.cbl:219-232, app/cbl/COUSR00C.cbl:281-336 |
| USPM-BR-023 | Clear selection when no row marked | design note | WHEN none of the ten rows on the user list has a selection mark and the operator presses Enter, THE User List screen SHALL clear any remembered selection action and selected user (CDEMO-CU00-USR-SEL-FLG, CDEMO-CU00-USR-SELECTED), so no update or delete screen is opened and the list is simply reloaded. | medium | app/cbl/COUSR00C.cbl:151-185, app/cbl/COUSR00C.cbl:187-188, app/cbl/COUSR00C.cbl:218-228 |
| USPM-BR-024 | Row action selection routes to update or delete | business rule | WHEN no row carries a selection code, or the marked row has no user ID, THE user list SHALL clear any saved selection and simply redisplay the list without transferring. | high | app/cbl/COUSR00C.cbl:149-185, app/cbl/COUSR00C.cbl:187-217, app/cbl/COUSR00C.cbl:219-232, app/cbl/COUSR00C.cbl:281-336 |
| USPM-BR-025 | Transfer selected user for U action | business rule | WHEN the first marked row's selection code is 'U' or 'u', THE user list SHALL transfer control to the update user program (COUSR02C), passing the selected user ID and recording transaction CU00 and program COUSR00C as the origin. | high | app/cbl/COUSR00C.cbl:149-185, app/cbl/COUSR00C.cbl:187-217, app/cbl/COUSR00C.cbl:219-232, app/cbl/COUSR00C.cbl:281-336 |
| USPM-BR-026 | Transfer selected user for D action | business rule | WHEN the first marked row's selection code is 'D' or 'd', THE user list SHALL transfer control to the delete user program (COUSR03C), passing the selected user ID and recording transaction CU00 and program COUSR00C as the origin. | high | app/cbl/COUSR00C.cbl:149-185, app/cbl/COUSR00C.cbl:187-217, app/cbl/COUSR00C.cbl:219-232, app/cbl/COUSR00C.cbl:281-336 |
| USPM-BR-027 | Reject invalid selection action | business rule | WHEN the first marked row's selection code is anything other than 'U', 'u', 'D' or 'd', THE user list SHALL show 'Invalid selection. Valid values are U and D', place the cursor on the search user ID field and redisplay the first page of users from the search user ID (or the start). | high | app/cbl/COUSR00C.cbl:149-185, app/cbl/COUSR00C.cbl:187-217, app/cbl/COUSR00C.cbl:219-232, app/cbl/COUSR00C.cbl:281-336 |

### Key entities

- CSUSR01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-197: What should the user list screen do when it is opened directly, without coming from another screen? (Business analyst) On USPM-BR-023, USPM-BR-022, USPM-BR-025, USPM-BR-026, USPM-BR-027.
- SME-198: What should pressing PF3 do on the user list screen? (Business analyst) On USPM-BR-023, USPM-BR-022, USPM-BR-025, USPM-BR-026, USPM-BR-027.
- SME-199: When the operator marks a user in the list with 'U' (update) or 'D' (delete), which screen opens for each, and how is that decided? (Application architect) On USPM-BR-023, USPM-BR-022, USPM-BR-025, USPM-BR-026, USPM-BR-027.
- SME-200: When the operator pages forward on the user list and the last row on the current page is empty, the system jumps past the end of the list. Is an empty next page intended, and what should the operator see? (Business analyst) On USPM-BR-023, USPM-BR-022, USPM-BR-025, USPM-BR-026, USPM-BR-027.
- SME-201: When paging back through the user list, if there turns out to be no further page, should the page number stay as it is? (Business analyst) On USPM-BR-023, USPM-BR-022, USPM-BR-025, USPM-BR-026, USPM-BR-027.
- SME-204: How critical is the rule that selecting a row in the user list with 'U' or 'D' sends the operator to the update or delete screen for that user? Is it central to the system's purpose, or costly if wrong? (Business owner) On USPM-BR-027.

### Decision table gaps

None.
