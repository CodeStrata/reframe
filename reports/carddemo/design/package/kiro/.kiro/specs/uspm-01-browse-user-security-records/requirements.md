# Requirements: Browse user security records (USPM-C01)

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
