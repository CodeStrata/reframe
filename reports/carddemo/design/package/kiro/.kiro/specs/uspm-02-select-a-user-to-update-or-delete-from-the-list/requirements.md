# Requirements: Select a user to update or delete from the list (USPM-C02)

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
