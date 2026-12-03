# Browse user security records (USPM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

User Security Profile Management · User Security Profile Management · runs as online · risk high

## Introduction

Administrators browse the application's users ten at a time, starting from a user ID they choose, and page forward and back to find the user whose access they need to manage. Each page must show users in user ID order without skipping or repeating anyone between pages. It must also say clearly when the top or bottom of the list has been reached, and only signed-on users may reach it.

**User story:** As an administrator, I want to browse the users of the CardDemo application page by page from a chosen user ID, so that I can find the user whose access I need to manage.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C01-N-01**: The system shall show the user list only to a signed-on session and send anyone else to sign-on. (restates USPM-REQ-F-001)
- **USPM-C01-N-02**: The system shall open the user list on its first page of up to ten users, in user ID order, from the first user. (restates USPM-REQ-F-002)
- **USPM-C01-N-03**: The system shall start each user list interaction with no leftover message or error, with the focus on the user ID search field. (restates USPM-REQ-F-003)
- **USPM-C01-N-04**: The system shall let the administrator search or select (Enter), page back (PF7), page forward (PF8) and return to the Admin menu (PF3) from the user list, and answer any other key with 'Invalid key pressed. Please see below...'. (restates USPM-REQ-F-004, USPM-REQ-F-005, USPM-REQ-F-006)
- **USPM-C01-N-05**: The system shall let the administrator jump to a user ID, listing that user first and the users after it, and clear the search field once the list is shown. (restates USPM-REQ-F-007)
- **USPM-C01-N-06**: The system shall page forward and back through users ten at a time in user ID order, continuing exactly from the last or first user shown so no user is skipped or repeated, and keep track of the page number. (restates USPM-REQ-F-008, USPM-REQ-F-010, USPM-REQ-F-012, USPM-REQ-F-014, USPM-REQ-F-016, USPM-REQ-F-017)
- **USPM-C01-N-07**: The system shall tell the administrator when no further users exist, with 'You have reached the bottom of the page...' or 'You have reached the top of the page...' while paging and 'You are already at the bottom of the page...' or 'You are already at the top of the page...' when asked to go beyond the ends, keeping the current list on screen. (restates USPM-REQ-F-009, USPM-REQ-F-011, USPM-REQ-F-013, USPM-REQ-F-015)
- **USPM-C01-N-08**: The system shall stop building the list and show 'Unable to lookup User...' when the users cannot be read. (restates USPM-REQ-F-018)
- **USPM-C01-N-09**: The system shall keep the administrator's place in the list (page number, first and last user shown, whether more users follow) between interactions on the screen. (restates USPM-REQ-F-019)

## Requirements

### Requirement 1: USPM-REQ-F-001 (legacy interaction)

**Business need (USPM-C01-N-01):** The system shall show the user list only to a signed-on session and send anyone else to sign-on.

**As built today:** If the user list program is started without any caller data, then the system shall send the operator to the sign-on program (COSGN00C) instead of showing the list.

#### Acceptance criteria

1. If the user list program is started without any caller data, then the system shall send the operator to the sign-on program (COSGN00C) instead of showing the list. (rules USPM-BR-001)

### Requirement 2: USPM-REQ-F-002 (legacy interaction)

**Business need (USPM-C01-N-02):** The system shall open the user list on its first page of up to ten users, in user ID order, from the first user.

**As built today:** When the user list is entered from another screen for the first time, the system shall mark itself as re-entered, clear the screen, and load and display the first page of up to ten users from the start of the user security file.

#### Acceptance criteria

1. When the user list is entered from another screen for the first time, the system shall mark itself as re-entered, clear the screen, and load and display the first page of up to ten users from the start of the user security file. (rules USPM-BR-002)

### Requirement 3: USPM-REQ-F-003 (design note)

**Business need (USPM-C01-N-03):** The system shall start each user list interaction with no leftover message or error, with the focus on the user ID search field.

**As built today:** The system shall, at the start of every user list interaction, reset its error, end-of-list and next-page indicators, choose a full screen erase, blank the message line and place the cursor on the user ID search field.

#### Acceptance criteria

1. The system shall, at the start of every user list interaction, reset its error, end-of-list and next-page indicators, choose a full screen erase, blank the message line and place the cursor on the user ID search field. (rules USPM-BR-003)
2. GIVEN previous message: 'You are already at the bottom of the page...'; key pressed: Enter WHEN the User List screen processes these inputs THEN The old message is cleared before the new interaction is processed. (USPM-C01-AC-01; USPM-BR-003) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: USPM-REQ-F-004 (legacy interaction)

**Business need (USPM-C01-N-04):** The system shall let the administrator search or select (Enter), page back (PF7), page forward (PF8) and return to the Admin menu (PF3) from the user list, and answer any other key with 'Invalid key pressed. Please see below...'.

**As built today:** While the user list is in re-entry mode, the system shall run selection and search processing when the operator presses Enter, show the previous page for PF7 and show the next page for PF8.

#### Acceptance criteria

1. While the user list is in re-entry mode, the system shall run selection and search processing when the operator presses Enter, show the previous page for PF7 and show the next page for PF8. (rules USPM-BR-004)

### Requirement 5: USPM-REQ-F-005 (legacy interaction)

**Business need (USPM-C01-N-04):** The system shall let the administrator search or select (Enter), page back (PF7), page forward (PF8) and return to the Admin menu (PF3) from the user list, and answer any other key with 'Invalid key pressed. Please see below...'.

**As built today:** When the operator presses PF3 on the user list, the system shall return the operator to the Admin menu (COADM01C).

#### Acceptance criteria

1. When the operator presses PF3 on the user list, the system shall return the operator to the Admin menu (COADM01C). (rules USPM-BR-005)

### Requirement 6: USPM-REQ-F-006 (legacy interaction)

**Business need (USPM-C01-N-04):** The system shall let the administrator search or select (Enter), page back (PF7), page forward (PF8) and return to the Admin menu (PF3) from the user list, and answer any other key with 'Invalid key pressed. Please see below...'.

**As built today:** If the operator presses any key other than Enter, PF3, PF7 or PF8 on the user list, then the system shall redisplay the screen with the message 'Invalid key pressed. Please see below...' and the cursor on the user ID search field.

#### Acceptance criteria

1. If the operator presses any key other than Enter, PF3, PF7 or PF8 on the user list, then the system shall redisplay the screen with the message 'Invalid key pressed. Please see below...' and the cursor on the user ID search field. (rules USPM-BR-006)

### Requirement 7: USPM-REQ-F-007 (business rule)

**Business need (USPM-C01-N-05):** The system shall let the administrator jump to a user ID, listing that user first and the users after it, and clear the search field once the list is shown.

**As built today:** When the list is built with Enter, including first display, the system shall reset the page number to 0, start at the user ID typed in the search field (or at the first user if blank), show that user without skipping it, build the next page forward and clear the search field when no error occurred.

#### Acceptance criteria

1. When the list is built with Enter, including first display, the system shall reset the page number to 0, start at the user ID typed in the search field (or at the first user if blank), show that user without skipping it, build the next page forward and clear the search field when no error occurred. (rules USPM-BR-007, USPM-BR-008)
2. GIVEN Key pressed: Enter; Search user ID: USER0005 WHEN the User List processes these inputs THEN USER0005 is in row 1 and the page number is 1. (USPM-C01-AC-02; USPM-BR-008) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: USPM-REQ-F-008 (legacy interaction)

**Business need (USPM-C01-N-06):** The system shall page forward and back through users ten at a time in user ID order, continuing exactly from the last or first user shown so no user is skipped or repeated, and keep track of the page number.

**As built today:** When the administrator presses PF8 and the next-page indicator is 'Y', the system shall start reading at the last user ID shown (or at the end of the user file if none is saved), skip that user, clear the rows, and show up to the next 10 users in rows 1 to 10.

#### Acceptance criteria

1. When the administrator presses PF8 and the next-page indicator is 'Y', the system shall start reading at the last user ID shown (or at the end of the user file if none is saved), skip that user, clear the rows, and show up to the next 10 users in rows 1 to 10. (rules USPM-BR-009)

### Requirement 9: USPM-REQ-F-009 (legacy interaction)

**Business need (USPM-C01-N-07):** The system shall tell the administrator when no further users exist, with 'You have reached the bottom of the page...' or 'You have reached the top of the page...' while paging and 'You are already at the bottom of the page...' or 'You are already at the top of the page...' when asked to go beyond the ends, keeping the current list on screen.

**As built today:** When the administrator presses PF8 and the next-page indicator is not 'Y' because the last page loaded found no further users, the system shall keep the current list on screen without erasing it and show 'You are already at the bottom of the page...' with the cursor on the user ID search field.

#### Acceptance criteria

1. When the administrator presses PF8 and the next-page indicator is not 'Y' because the last page loaded found no further users, the system shall keep the current list on screen without erasing it and show 'You are already at the bottom of the page...' with the cursor on the user ID search field. (rules USPM-BR-010, USPM-BR-011)

### Requirement 10: USPM-REQ-F-010 (legacy interaction)

**Business need (USPM-C01-N-06):** The system shall page forward and back through users ten at a time in user ID order, continuing exactly from the last or first user shown so no user is skipped or repeated, and keep track of the page number.

**As built today:** When the administrator presses PF7 and the page number is greater than 1, the system shall start reading at the first user ID shown on the current page (or at the start of the user file if none is saved), skip that user, and show up to 10 earlier users, filling rows from row 10 up to row 1.

#### Acceptance criteria

1. When the administrator presses PF7 and the page number is greater than 1, the system shall start reading at the first user ID shown on the current page (or at the start of the user file if none is saved), skip that user, and show up to 10 earlier users, filling rows from row 10 up to row 1. (rules USPM-BR-012)

### Requirement 11: USPM-REQ-F-011 (legacy interaction)

**Business need (USPM-C01-N-07):** The system shall tell the administrator when no further users exist, with 'You have reached the bottom of the page...' or 'You have reached the top of the page...' while paging and 'You are already at the bottom of the page...' or 'You are already at the top of the page...' when asked to go beyond the ends, keeping the current list on screen.

**As built today:** When the administrator presses PF7 and the page number is 1 or less, the system shall keep the current list on screen without erasing it and show the message 'You are already at the top of the page...'.

#### Acceptance criteria

1. When the administrator presses PF7 and the page number is 1 or less, the system shall keep the current list on screen without erasing it and show the message 'You are already at the top of the page...'. (rules USPM-BR-013)

### Requirement 12: USPM-REQ-F-012 (business rule)

**Business need (USPM-C01-N-06):** The system shall page forward and back through users ten at a time in user ID order, continuing exactly from the last or first user shown so no user is skipped or repeated, and keep track of the page number.

**As built today:** When forward paging has filled all 10 rows, the system shall add 1 to the page number and read one user ahead, setting the next-page indicator to 'Y' if another user exists and 'N' if not.

#### Acceptance criteria

1. When forward paging has filled all 10 rows, the system shall add 1 to the page number and read one user ahead, setting the next-page indicator to 'Y' if another user exists and 'N' if not. (rules USPM-BR-014)
2. GIVEN Users in file: 25; Page before PF8: 1 WHEN the User List processes these inputs THEN Users 11 to 20 are shown, the page becomes 2 and the next-page indicator is 'Y'. (USPM-C01-AC-03; USPM-BR-014)
3. GIVEN Users in file: 20; Page before PF8: 1 WHEN the User List processes these inputs THEN Users 11 to 20 are shown, the page becomes 2 and the next-page indicator is 'N'. (USPM-C01-AC-04; USPM-BR-014)

### Requirement 13: USPM-REQ-F-013 (business rule)

**Business need (USPM-C01-N-07):** The system shall tell the administrator when no further users exist, with 'You have reached the bottom of the page...' or 'You have reached the top of the page...' while paging and 'You are already at the bottom of the page...' or 'You are already at the top of the page...' when asked to go beyond the ends, keeping the current list on screen.

**As built today:** When the end of the user file is reached before 10 rows are filled, the system shall set the next-page indicator to 'N', show 'You have reached the bottom of the page...', and add 1 to the page number only if at least one user was shown.

#### Acceptance criteria

1. When the end of the user file is reached before 10 rows are filled, the system shall set the next-page indicator to 'N', show 'You have reached the bottom of the page...', and add 1 to the page number only if at least one user was shown. (rules USPM-BR-015)
2. GIVEN Users in file: 23; Page before PF8: 2; Last user shown: user 20 WHEN the User List processes these inputs THEN Users 21 to 23 fill rows 1 to 3, rows 4 to 10 are blank, the page becomes 3 and the next-page indicator is 'N'. (USPM-C01-AC-05; USPM-BR-015)

### Requirement 14: USPM-REQ-F-014 (business rule)

**Business need (USPM-C01-N-06):** The system shall page forward and back through users ten at a time in user ID order, continuing exactly from the last or first user shown so no user is skipped or repeated, and keep track of the page number.

**As built today:** When backward paging has filled all 10 rows, the system shall look for one more earlier user and lower the page number by 1 if one exists and the page number is above 1, otherwise set the page number to 1.

#### Acceptance criteria

1. When backward paging has filled all 10 rows, the system shall look for one more earlier user and lower the page number by 1 if one exists and the page number is above 1, otherwise set the page number to 1. (rules USPM-BR-016)
2. GIVEN Page number before PF7: 3; Earlier user before the 10 shown: exists WHEN the User List processes these inputs THEN Page number becomes 2. (USPM-C01-AC-06; USPM-BR-016)
3. GIVEN Page number before PF7: 2; Earlier user before the 10 shown: none WHEN the User List processes these inputs THEN Page number becomes 1. (USPM-C01-AC-07; USPM-BR-016)

### Requirement 15: USPM-REQ-F-015 (formatting)

**Business need (USPM-C01-N-07):** The system shall tell the administrator when no further users exist, with 'You have reached the bottom of the page...' or 'You have reached the top of the page...' while paging and 'You are already at the bottom of the page...' or 'You are already at the top of the page...' when asked to go beyond the ends, keeping the current list on screen.

**As built today:** When backward paging reaches the start of the user file before all 10 rows are filled, the system shall show the message 'You have reached the top of the page...' and leave the page number unchanged.

#### Acceptance criteria

1. When backward paging reaches the start of the user file before all 10 rows are filled, the system shall show the message 'You have reached the top of the page...' and leave the page number unchanged. (rules USPM-BR-017)
2. GIVEN Key pressed: PF7; Page number: 2; Users before the first shown: 4 WHEN the User List processes these inputs THEN 4 users fill rows 10 to 7, 'You have reached the top of the page...' is shown and the page stays 2. (USPM-C01-AC-08; USPM-BR-017)

### Requirement 16: USPM-REQ-F-016 (design note)

**Business need (USPM-C01-N-06):** The system shall page forward and back through users ten at a time in user ID order, continuing exactly from the last or first user shown so no user is skipped or repeated, and keep track of the page number.

**As built today:** When a user is placed in row 1 of the list, the system shall remember that user ID as the first user of the page so that the next PF7 starts from it.

#### Acceptance criteria

1. When a user is placed in row 1 of the list, the system shall remember that user ID as the first user of the page so that the next PF7 starts from it. (rules USPM-BR-018)
2. GIVEN User placed in row 1: USER0011 WHEN the User List processes these inputs THEN USER0011 is saved as the first user of the page and is where the next PF7 starts. (USPM-C01-AC-09; USPM-BR-018) *Legacy interaction: PF7. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 17: USPM-REQ-F-017 (design note)

**Business need (USPM-C01-N-06):** The system shall page forward and back through users ten at a time in user ID order, continuing exactly from the last or first user shown so no user is skipped or repeated, and keep track of the page number.

**As built today:** When a user is placed in row 10 of the list, the system shall remember that user ID as the last user of the page so that the next PF8 starts from it.

#### Acceptance criteria

1. When a user is placed in row 10 of the list, the system shall remember that user ID as the last user of the page so that the next PF8 starts from it. (rules USPM-BR-019)
2. GIVEN User placed in row 10: USER0020 WHEN the User List processes these inputs THEN USER0020 is saved as the last user of the page and is where the next PF8 starts. (USPM-C01-AC-10; USPM-BR-019) *Legacy interaction: PF8. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 18: USPM-REQ-F-018 (error handling)

**Business need (USPM-C01-N-08):** The system shall stop building the list and show 'Unable to lookup User...' when the users cannot be read.

**As built today:** If reading the user file fails with an error other than not found or end of file, then the system shall stop building the page and show 'Unable to lookup User...'.

#### Acceptance criteria

1. If reading the user file fails with an error other than not found or end of file, then the system shall stop building the page and show 'Unable to lookup User...'. (rules USPM-BR-020)
2. GIVEN User file read result: I/O error WHEN the User List processes these inputs THEN The page is not built and 'Unable to lookup User...' is shown. (USPM-C01-AC-11; USPM-BR-020)

### Requirement 19: USPM-REQ-F-019 (design note)

**Business need (USPM-C01-N-09):** The system shall keep the administrator's place in the list (page number, first and last user shown, whether more users follow) between interactions on the screen.

**As built today:** When an interaction with the user list ends without leaving the screen, the system shall wait for the next key under transaction CU00, keeping the caller data, current page number, first and last user IDs shown and the next-page indicator.

#### Acceptance criteria

1. When an interaction with the user list ends without leaving the screen, the system shall wait for the next key under transaction CU00, keeping the caller data, current page number, first and last user IDs shown and the next-page indicator. (rules USPM-BR-021)
2. GIVEN key pressed: PF8; page shown: 2 WHEN the User List screen processes these inputs THEN The program waits for the next key under transaction CU00 and remembers it is on page 2. (USPM-C01-AC-12; USPM-BR-021)

## Screens and components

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
| USPM-BR-001 | User list screen entry, re-entry and exit navigation | legacy interaction | WHEN the user list program is started without any caller data (no commarea), THE User List screen SHALL send the operator to the sign-on program (COSGN00C) instead of showing the list. | high | app/cbl/COUSR00C.cbl:98-144, app/cbl/COUSR00C.cbl:506-517, app/cbl/COUSR00C.cbl:522-544, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-002 | Display user list on first entry | legacy interaction | WHEN the user list is entered from another screen for the first time (not in re-entry mode), THE User List screen SHALL mark itself as re-entered, clear the screen, load the first page of up to ten users from the start of the user security file and display it. | high | app/cbl/COUSR00C.cbl:98-144, app/cbl/COUSR00C.cbl:506-517, app/cbl/COUSR00C.cbl:522-544, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-003 | Display user list on first entry | design note | THE User List screen SHALL, at the start of every interaction, reset its error, end-of-list and next-page indicators, choose a full screen erase, blank the message line and place the cursor on the user ID search field. | high | app/cbl/COUSR00C.cbl:98-144, app/cbl/COUSR00C.cbl:506-517, app/cbl/COUSR00C.cbl:522-544, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-004 | Route operator key to list action | legacy interaction | WHEN the operator presses a key on the user list while in re-entry mode, THE User List screen SHALL run selection and search processing for Enter, show the previous page for PF7 and show the next page for PF8. | high | app/cbl/COUSR00C.cbl:98-144, app/cbl/COUSR00C.cbl:506-517, app/cbl/COUSR00C.cbl:522-544, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-005 | User list screen entry, re-entry and exit navigation | legacy interaction | WHEN the operator presses PF3 on the user list, THE User List screen SHALL return the operator to the Admin menu (COADM01C). | high | app/cbl/COUSR00C.cbl:98-144, app/cbl/COUSR00C.cbl:506-517, app/cbl/COUSR00C.cbl:522-544, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-006 | Reject unsupported key press | legacy interaction | WHEN the operator presses any key other than Enter, PF3, PF7 or PF8 on the user list, THE User List screen SHALL redisplay the screen with the message 'Invalid key pressed. Please see below...' and the cursor on the user ID search field. | high | app/cbl/COUSR00C.cbl:98-144, app/cbl/COUSR00C.cbl:506-517, app/cbl/COUSR00C.cbl:522-544, app/cpy/CSMSG01Y.cpy:20-21 |
| USPM-BR-007 | Search list from entered user ID | legacy interaction | WHEN Enter processing reaches the list refresh, THE User List Browsing SHALL start the list at the entered user ID (or at the beginning when none is entered), reset the page number to 0, build the next page forward, and clear the search field when no error occurred | medium | app/cbl/COUSR00C.cbl:218-222,224,227-228,230-232, app/cbl/COUSR00C.cbl:218-232 |
| USPM-BR-008 | Position browse for forward page | business rule | WHEN the list is built with Enter (including first display), THE User List SHALL reset the page number, start at the user ID typed in the search field (or the first user if blank) and show that user without skipping it. | high | app/cbl/COUSR00C.cbl:260-277, app/cbl/COUSR00C.cbl:282-331, app/cbl/COUSR00C.cbl:218-228, app/cbl/COUSR00C.cbl:433-438 |
| USPM-BR-009 | Page user list forward | legacy interaction | WHEN the administrator presses PF8 and the next-page indicator is 'Y', THE User List SHALL start reading at the last user ID shown (or at the end of the user file if none is saved), skip that user, clear the rows, and show up to the next 10 users in rows 1 to 10. | high | app/cbl/COUSR00C.cbl:260-277, app/cbl/COUSR00C.cbl:282-331, app/cbl/COUSR00C.cbl:218-228, app/cbl/COUSR00C.cbl:433-438 |
| USPM-BR-010 | Block forward paging at bottom | legacy interaction | WHEN the operator presses PF8 on the user list and the last page loaded found no further users, THE User List screen SHALL keep the current list without erasing the screen and show 'You are already at the bottom of the page...' with the cursor on the user ID search field. | medium | app/cbl/COUSR00C.cbl:260-277, app/cbl/COUSR00C.cbl:308-323, app/cbl/COUSR00C.cbl:528-544 |
| USPM-BR-011 | Page user list forward | legacy interaction | WHEN the administrator presses PF8 and the next-page indicator is not 'Y', THE User List SHALL keep the current list on screen without erasing it and show the message 'You are already at the bottom of the page...'. | high | app/cbl/COUSR00C.cbl:260-277, app/cbl/COUSR00C.cbl:282-331, app/cbl/COUSR00C.cbl:218-228, app/cbl/COUSR00C.cbl:433-438 |
| USPM-BR-012 | Page user list backward | legacy interaction | WHEN the administrator presses PF7 on the user list and the page number is greater than 1, THE User List SHALL start reading at the first user ID shown on the current page (or at the start of the user file if none is saved), skip that user, and show up to 10 earlier users, filling rows from row 10 up to row 1. | high | app/cbl/COUSR00C.cbl:237-255, app/cbl/COUSR00C.cbl:336-379, app/cbl/COUSR00C.cbl:384-392, app/cbl/COUSR00C.cbl:653-682 |
| USPM-BR-013 | Block backward paging at top | legacy interaction | WHEN the administrator presses PF7 and the page number is 1 or less, THE User List SHALL keep the current list on screen without erasing it and show the message 'You are already at the top of the page...'. | high | app/cbl/COUSR00C.cbl:237-255, app/cbl/COUSR00C.cbl:336-379, app/cbl/COUSR00C.cbl:384-392, app/cbl/COUSR00C.cbl:653-682 |
| USPM-BR-014 | Advance page number after forward page | business rule | WHEN all 10 rows are filled, THE User List SHALL add 1 to the page number and read one user ahead, setting the next-page indicator to 'Y' if another user exists and 'N' if not. | high | app/cbl/COUSR00C.cbl:260-277, app/cbl/COUSR00C.cbl:282-331, app/cbl/COUSR00C.cbl:218-228, app/cbl/COUSR00C.cbl:433-438 |
| USPM-BR-015 | Advance page number after forward page | business rule | WHEN the end of the user file is reached before 10 rows are filled, THE User List SHALL set the next-page indicator to 'N', show 'You have reached the bottom of the page...', and add 1 to the page number only if at least one user was shown. | high | app/cbl/COUSR00C.cbl:260-277, app/cbl/COUSR00C.cbl:282-331, app/cbl/COUSR00C.cbl:218-228, app/cbl/COUSR00C.cbl:433-438 |
| USPM-BR-016 | Recalculate page number after backward paging | business rule | WHEN backward paging has filled all 10 rows, THE User List SHALL look for one more earlier user and lower the page number by 1 if one exists and the page number is above 1, otherwise set the page number to 1. | high | app/cbl/COUSR00C.cbl:237-255, app/cbl/COUSR00C.cbl:336-379, app/cbl/COUSR00C.cbl:384-392, app/cbl/COUSR00C.cbl:653-682 |
| USPM-BR-017 | Backward paging and page-number floor | formatting | WHEN backward paging reaches the start of the user file before all 10 rows are filled, THE User List SHALL show the message 'You have reached the top of the page...' and leave the page number unchanged. | high | app/cbl/COUSR00C.cbl:237-255, app/cbl/COUSR00C.cbl:336-379, app/cbl/COUSR00C.cbl:384-392, app/cbl/COUSR00C.cbl:653-682 |
| USPM-BR-018 | Fill first row and record page start | design note | WHEN a user is placed in row 1 of the list, THE User List SHALL remember that user ID as the first user of the page (CDEMO-CU00-USRID-FIRST) so the next PF7 starts from it. | high | app/cbl/COUSR00C.cbl:237-255, app/cbl/COUSR00C.cbl:336-379, app/cbl/COUSR00C.cbl:384-392, app/cbl/COUSR00C.cbl:653-682 |
| USPM-BR-019 | Fill tenth row and record page end | design note | WHEN a user is placed in row 10 of the list, THE User List SHALL remember that user ID as the last user of the page (CDEMO-CU00-USRID-LAST) so the next PF8 starts from it. | high | app/cbl/COUSR00C.cbl:260-277, app/cbl/COUSR00C.cbl:282-331, app/cbl/COUSR00C.cbl:218-228, app/cbl/COUSR00C.cbl:433-438 |
| USPM-BR-020 | Position browse for forward page | error handling | WHEN reading the user file fails with an error other than not found or end of file, THE User List SHALL stop building the page and show 'Unable to lookup User...'. | high | app/cbl/COUSR00C.cbl:260-277, app/cbl/COUSR00C.cbl:282-331, app/cbl/COUSR00C.cbl:218-228, app/cbl/COUSR00C.cbl:433-438 |
| USPM-BR-021 | User list screen entry, re-entry and exit navigation | design note | WHEN an interaction with the user list ends without leaving the screen, THE User List screen SHALL wait for the next key under transaction CU00, keeping the caller data, current page number, first and last user IDs shown and the next-page indicator. | high | app/cbl/COUSR00C.cbl:98-144, app/cbl/COUSR00C.cbl:506-517, app/cbl/COUSR00C.cbl:522-544, app/cpy/CSMSG01Y.cpy:20-21 |

### Worked examples

- USPM-BR-001: caller data length = 0 → Control passes to sign-on program COSGN00C; no user list is shown.
- USPM-BR-002: entered from = Admin menu option 1 'User List (Security)'; program context = 0 (not re-entry) → The first page of users is shown, with page number 1 and no message.
- USPM-BR-003: previous message = 'You are already at the bottom of the page...'; key pressed = Enter → The old message is cleared before the new interaction is processed.
- USPM-BR-004: key pressed = PF8; more users after this page = yes → The next ten users are shown.
- USPM-BR-004: key pressed = Enter; user ID search = USER0005 → The list is reloaded starting from user ID USER0005.
- USPM-BR-005: key pressed = PF3 → Control passes to the Admin menu program COADM01C.
- USPM-BR-006: key pressed = PF5 → Screen redisplayed with 'Invalid key pressed. Please see below...'.
- USPM-BR-007: Search User ID = USER0005; Key = Enter → The list starts at USER0005, page number is reset to 0, the next page of users is shown and the search field is cleared
- USPM-BR-007: Search User ID = (blank); Key = Enter → The list starts from the first user in the user security file, page number reset to 0
- USPM-BR-008: Key pressed = Enter; Search user ID = USER0005 → USER0005 is in row 1 and the page number is 1.
- USPM-BR-009: Key pressed = PF8; Next-page indicator = Y; Last user ID shown = USER0020 → USER0020 is skipped and the following users fill the list from row 1.
- USPM-BR-010: key pressed = PF8; more users after this page = no (next-page indicator 'N') → List stays as shown with message 'You are already at the bottom of the page...'.
- USPM-BR-011: Key pressed = PF8; Next-page indicator = N → The list is unchanged and 'You are already at the bottom of the page...' is shown.
- USPM-BR-012: Key pressed = PF7; Page number = 3; First user ID shown = USER0021 → USER0021 is skipped; USER0011 to USER0020 are shown, USER0020 in row 10 and USER0011 in row 1.
- USPM-BR-013: Key pressed = PF7; Page number = 1 → The same users stay on screen with 'You are already at the top of the page...'.
- USPM-BR-014: Users in file = 25; Page before PF8 = 1 → Users 11 to 20 are shown, the page becomes 2 and the next-page indicator is 'Y'.
- USPM-BR-014: Users in file = 20; Page before PF8 = 1 → Users 11 to 20 are shown, the page becomes 2 and the next-page indicator is 'N'.
- USPM-BR-015: Users in file = 23; Page before PF8 = 2; Last user shown = user 20 → Users 21 to 23 fill rows 1 to 3, rows 4 to 10 are blank, the page becomes 3 and the next-page indicator is 'N'.
- USPM-BR-016: Page number before PF7 = 3; Earlier user before the 10 shown = exists → Page number becomes 2.
- USPM-BR-016: Page number before PF7 = 2; Earlier user before the 10 shown = none → Page number becomes 1.
- USPM-BR-017: Key pressed = PF7; Page number = 2; Users before the first shown = 4 → 4 users fill rows 10 to 7, 'You have reached the top of the page...' is shown and the page stays 2.
- USPM-BR-018: User placed in row 1 = USER0011 → USER0011 is saved as the first user of the page and is where the next PF7 starts.
- USPM-BR-019: User placed in row 10 = USER0020 → USER0020 is saved as the last user of the page and is where the next PF8 starts.
- USPM-BR-020: User file read result = I/O error → The page is not built and 'Unable to lookup User...' is shown.
- USPM-BR-021: key pressed = PF8; page shown = 2 → The program waits for the next key under transaction CU00 and remembers it is on page 2.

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


## Design notes

- USPM-BR-003: Each request to the user list starts from a clean view state: no error, end-of-list or more-pages flags, an empty message and focus on the search field; carry nothing over from the previous response except the paging state.
- USPM-BR-018: Return the user ID of the first row with each page (as a 'before' cursor) so the previous-page request can read the users keyed before it.
- USPM-BR-019: Return the user ID of the last row with each page (as an 'after' cursor) so the next-page request can read the users keyed after it; this needs a user ID-ordered range query.
- USPM-BR-021: Keep the list's paging state (page number, first and last user ID shown, more-pages flag) in the client or session between requests rather than in a conversational transaction.

## Open questions

- SME-197: What should the user list screen do when it is opened directly, without coming from another screen? (Business analyst) On USPM-BR-007, USPM-BR-010, USPM-BR-012, USPM-BR-013, USPM-BR-016, USPM-BR-018, USPM-BR-009, USPM-BR-011, USPM-BR-015, USPM-BR-020, USPM-BR-019, USPM-BR-003, USPM-BR-004, USPM-BR-006.
- SME-198: What should pressing PF3 do on the user list screen? (Business analyst) On USPM-BR-007, USPM-BR-010, USPM-BR-012, USPM-BR-013, USPM-BR-016, USPM-BR-018, USPM-BR-009, USPM-BR-011, USPM-BR-015, USPM-BR-020, USPM-BR-019, USPM-BR-003, USPM-BR-004, USPM-BR-006.
- SME-199: When the operator marks a user in the list with 'U' (update) or 'D' (delete), which screen opens for each, and how is that decided? (Application architect) On USPM-BR-007, USPM-BR-010, USPM-BR-012, USPM-BR-013, USPM-BR-016, USPM-BR-018, USPM-BR-009, USPM-BR-011, USPM-BR-015, USPM-BR-020, USPM-BR-019, USPM-BR-003, USPM-BR-004, USPM-BR-006.
- SME-200: When the operator pages forward on the user list and the last row on the current page is empty, the system jumps past the end of the list. Is an empty next page intended, and what should the operator see? (Business analyst) On USPM-BR-007, USPM-BR-010, USPM-BR-012, USPM-BR-013, USPM-BR-016, USPM-BR-018, USPM-BR-009, USPM-BR-011, USPM-BR-015, USPM-BR-020, USPM-BR-019, USPM-BR-003, USPM-BR-004, USPM-BR-006.
- SME-201: When paging back through the user list, if there turns out to be no further page, should the page number stay as it is? (Business analyst) On USPM-BR-007, USPM-BR-010, USPM-BR-012, USPM-BR-013, USPM-BR-016, USPM-BR-018, USPM-BR-009, USPM-BR-011, USPM-BR-015, USPM-BR-020, USPM-BR-019, USPM-BR-003, USPM-BR-004, USPM-BR-006.
- SME-202: When paging back and fewer than 10 earlier users exist (for example after starting the list partway through), the page is only partly filled and the page number is not reset. Should paging back instead return to the start of the list and show a full page 1? (Business analyst) On USPM-BR-018.
- SME-203: When the operator enters a user ID to start the user list from, should the list start at the first user ID equal to or after that value (a prefix or partial search), or show only an exact match? (Business analyst) On USPM-BR-007.
- DEF-023: Is this intended? If the start of the file is reached before 10 rows are filled, the page-number adjustment is skipped, so the page number stays the same (for example 2) even though the list is now at the top. The upper rows are left blank. (Subject-matter expert) On USPM-BR-012, USPM-BR-013, USPM-BR-016, USPM-BR-018.
- DEF-024: Is this intended? The browse starts at or after the saved boundary user ID (GTEQ is the default), and one record is always skipped. If that user was deleted since the page was shown, the next user is skipped instead and never appears in the list. (Subject-matter expert) On USPM-BR-009, USPM-BR-011, USPM-BR-015, USPM-BR-020, USPM-BR-019.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (12 in all).
