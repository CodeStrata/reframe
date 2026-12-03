# Choose a function from the main menu (AMS-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Technical · Application Menu and Signon · runs as online · risk high

## Introduction

Gives regular CardDemo users a numbered main menu of 11 functions: account, card, transaction, report, bill payment and pending authorization. Choosing a number opens that function. It must never open a function for someone who has not signed on, never let a regular user into an admin-only option, and never act on an invalid option number.

**User story:** As a regular CardDemo user, I want to pick a numbered option from the main menu, so that I can open account, card, transaction, report, bill payment and pending authorization functions I am allowed to use.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **AMS-C02-N-01**: The system shall show the main menu only to signed-on users and send anyone without a session to the sign-on screen. (restates AMS-REQ-N-001)
- **AMS-C02-N-02**: The system shall show the main menu with no message on arrival, and shall keep the user on the menu between actions until they choose a function or leave. (restates AMS-REQ-F-015, AMS-REQ-F-026)
- **AMS-C02-N-03**: The system shall list the 11 menu options one per line as the option number, '. ' and the option name (e.g. '01. Account View'). (restates AMS-REQ-F-018)
- **AMS-C02-N-04**: The system shall let the user submit an option number or go back to the sign-on screen, and shall reject any other action with 'Invalid key pressed. Please see below...'. (restates AMS-REQ-F-016, AMS-REQ-F-017)
- **AMS-C02-N-05**: The system shall accept the option as a one- or two-digit number, show it back as two digits (e.g. '3' as '03'), and reject anything that is not a number from 1 to 11 with 'Please enter a valid option number...'. (restates AMS-REQ-F-019, AMS-REQ-F-020)
- **AMS-C02-N-06**: The system shall stop a regular user ('U') from opening an admin-only ('A') option, with the message 'No access - Admin Only option... '. (restates AMS-REQ-N-002)
- **AMS-C02-N-07**: The system shall open the chosen function as a fresh visit that knows it was opened from the main menu: 1 Account View, 2 Account Update, 3 Credit Card List, 4 Credit Card View, 5 Credit Card Update, 6 Transaction List, 7 Transaction View, 8 Transaction Add, 9 Transaction Reports, 10 Bill Payment, 11 Pending Authorization View. (restates AMS-REQ-F-021, AMS-REQ-F-022, AMS-REQ-F-023)
- **AMS-C02-N-08**: The system shall tell the user when Pending Authorization View is not available, with the red message 'This option Pending Authorization View is not installed...'. (restates AMS-REQ-F-024)
- **AMS-C02-N-09**: The system shall announce an option that is listed but not yet built with the green message 'This option <first word of option name>is coming soon ...' instead of opening it. (restates AMS-REQ-F-025)

## Requirements

### Requirement 1: AMS-REQ-N-001 (legacy interaction)

**Business need (AMS-C02-N-01):** The system shall show the main menu only to signed-on users and send anyone without a session to the sign-on screen.

**As built today:** When the main menu transaction (CM00) starts without any session data, the system shall send the user to the sign-on screen (COSGN00C).

#### Acceptance criteria

1. When the main menu transaction (CM00) starts without any session data, the system shall send the user to the sign-on screen (COSGN00C). (rules AMS-BR-016)

### Requirement 2: AMS-REQ-F-015 (design note)

**Business need (AMS-C02-N-02):** The system shall show the main menu with no message on arrival, and shall keep the user on the menu between actions until they choose a function or leave.

**As built today:** When the main menu is entered for the first time in a visit (program context 0), the system shall mark the session as re-entry (context 1) and display an empty menu.

#### Acceptance criteria

1. When the main menu is entered for the first time in a visit (program context 0), the system shall mark the session as re-entry (context 1) and display an empty menu. (rules AMS-BR-017)
2. GIVEN program context: 0 WHEN the main menu processes these inputs THEN A blank menu is displayed and the context becomes 1. (AMS-C02-AC-01; AMS-BR-017)

### Requirement 3: AMS-REQ-F-016 (design note)

**Business need (AMS-C02-N-04):** The system shall let the user submit an option number or go back to the sign-on screen, and shall reject any other action with 'Invalid key pressed. Please see below...'.

**As built today:** When the main menu is re-entered (program context 1), the system shall read the submitted screen and act on the key pressed: Enter processes the option and PF3 returns to the sign-on screen (COSGN00C).

#### Acceptance criteria

1. When the main menu is re-entered (program context 1), the system shall read the submitted screen and act on the key pressed: Enter processes the option and PF3 returns to the sign-on screen (COSGN00C). (rules AMS-BR-018)
2. GIVEN program context: 1; key pressed: PF3 WHEN the main menu processes these inputs THEN User is returned to sign-on (COSGN00C). (AMS-C02-AC-02; AMS-BR-018) *Legacy interaction: Enter, PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: AMS-REQ-F-017 (legacy interaction)

**Business need (AMS-C02-N-04):** The system shall let the user submit an option number or go back to the sign-on screen, and shall reject any other action with 'Invalid key pressed. Please see below...'.

**As built today:** If the user presses a key other than Enter or PF3 on the main menu, then the system shall redisplay the main menu with the message 'Invalid key pressed. Please see below...' and take no other action.

#### Acceptance criteria

1. If the user presses a key other than Enter or PF3 on the main menu, then the system shall redisplay the main menu with the message 'Invalid key pressed. Please see below...' and take no other action. (rules AMS-BR-019, AMS-BR-018)
2. GIVEN a signed-on regular user on the redisplayed main menu (program context 1) WHEN the user presses a key other than Enter or PF3 (e.g. PF5) THEN the main menu is redisplayed with the message 'Invalid key pressed. Please see below...', no option is processed and the user stays on the main menu (AMS-C02-AC-15; AMS-BR-019, AMS-BR-018)

### Requirement 5: AMS-REQ-F-018 (formatting)

**Business need (AMS-C02-N-03):** The system shall list the 11 menu options one per line as the option number, '. ' and the option name (e.g. '01. Account View').

**As built today:** The system shall, whenever the main menu is shown, list each of the 11 menu options on its own line as the option number, '. ' and the option name (e.g. '01. Account View'), leaving the screen's 12th option line empty.

#### Acceptance criteria

1. The system shall, whenever the main menu is shown, list each of the 11 menu options on its own line as the option number, '. ' and the option name (e.g. '01. Account View'), leaving the screen's 12th option line empty. (rules AMS-BR-020)
2. GIVEN a signed-on regular user and the 11 main menu options WHEN the main menu is shown THEN each of the 11 options appears on its own line as the option number, '. ' and the option name, the first being '01. Account View', and the 12th option line is empty (AMS-C02-AC-12; AMS-BR-020)

### Requirement 6: AMS-REQ-F-019 (design note)

**Business need (AMS-C02-N-05):** The system shall accept the option as a one- or two-digit number, show it back as two digits (e.g. '3' as '03'), and reject anything that is not a number from 1 to 11 with 'Please enter a valid option number...'.

**As built today:** When the user submits a menu option with Enter, the system shall drop trailing blanks, right-align the entry in two positions, turn any remaining blanks into zeros (e.g. '3' becomes '03') and show the resulting number back in the option field.

#### Acceptance criteria

1. When the user submits a menu option with Enter, the system shall drop trailing blanks, right-align the entry in two positions, turn any remaining blanks into zeros (e.g. '3' becomes '03') and show the resulting number back in the option field. (rules AMS-BR-021)
2. GIVEN option entered: 3 WHEN the main menu processes these inputs THEN The option is read as 03 (Credit Card List). (AMS-C02-AC-03; AMS-BR-021) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN option entered: " 7" WHEN the main menu processes these inputs THEN The option is read as 07 (Transaction View). (AMS-C02-AC-04; AMS-BR-021) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: AMS-REQ-F-020 (business rule)

**Business need (AMS-C02-N-05):** The system shall accept the option as a one- or two-digit number, show it back as two digits (e.g. '3' as '03'), and reject anything that is not a number from 1 to 11 with 'Please enter a valid option number...'.

**As built today:** If the entered option is not numeric, is zero, or is greater than the number of menu options (11), then the system shall redisplay the main menu with the message 'Please enter a valid option number...' and not open any function.

#### Acceptance criteria

1. If the entered option is not numeric, is zero, or is greater than the number of menu options (11), then the system shall redisplay the main menu with the message 'Please enter a valid option number...' and not open any function. (rules AMS-BR-022)
2. GIVEN option entered: 12 WHEN the main menu processes these inputs THEN 'Please enter a valid option number...' (AMS-C02-AC-05; AMS-BR-022) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN option entered: 0 WHEN the main menu processes these inputs THEN 'Please enter a valid option number...' (AMS-C02-AC-06; AMS-BR-022) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN option entered: AB WHEN the main menu processes these inputs THEN 'Please enter a valid option number...' (AMS-C02-AC-07; AMS-BR-022) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: AMS-REQ-N-002 (business rule)

**Business need (AMS-C02-N-06):** The system shall stop a regular user ('U') from opening an admin-only ('A') option, with the message 'No access - Admin Only option... '.

**As built today:** If a regular user ('U') selects an option whose user type is admin-only ('A'), then the system shall deny access, flag an error and redisplay the main menu with 'No access - Admin Only option... '.

#### Acceptance criteria

1. If a regular user ('U') selects an option whose user type is admin-only ('A'), then the system shall deny access, flag an error and redisplay the main menu with 'No access - Admin Only option... '. (rules AMS-BR-023)
2. GIVEN User type: 'U'; Option selected: 8 (Transaction Add, user type 'U' in the menu table) WHEN the Menu Access Control processes these inputs THEN Access is allowed; today every one of the 11 menu options is marked 'U', so 'No access - Admin Only option... ' is never shown. (AMS-C02-AC-08; AMS-BR-023)
3. GIVEN User type: 'U'; Option's user type: 'A' (would require a change to the menu table) WHEN the Menu Access Control processes these inputs THEN The menu is redisplayed with 'No access - Admin Only option... ' and the option's program is not started. (AMS-C02-AC-09; AMS-BR-023)

### Requirement 9: AMS-REQ-F-021 (legacy interaction)

**Business need (AMS-C02-N-07):** The system shall open the chosen function as a fresh visit that knows it was opened from the main menu: 1 Account View, 2 Account Update, 3 Credit Card List, 4 Credit Card View, 5 Credit Card Update, 6 Transaction List, 7 Transaction View, 8 Transaction Add, 9 Transaction Reports, 10 Bill Payment, 11 Pending Authorization View.

**As built today:** When the user enters a valid option whose program is neither COPAUS0C nor a 'DUMMY' placeholder, the system shall record transaction 'CM00' and program 'COMEN01C' as the caller, reset the program context to 0 and transfer control to that option's program with the session data.

#### Acceptance criteria

1. When the user enters a valid option whose program is neither COPAUS0C nor a 'DUMMY' placeholder, the system shall record transaction 'CM00' and program 'COMEN01C' as the caller, reset the program context to 0 and transfer control to that option's program with the session data. (rules AMS-BR-024)

### Requirement 10: AMS-REQ-F-022 (business rule)

**Business need (AMS-C02-N-07):** The system shall open the chosen function as a fresh visit that knows it was opened from the main menu: 1 Account View, 2 Account Update, 3 Credit Card List, 4 Credit Card View, 5 Credit Card Update, 6 Transaction List, 7 Transaction View, 8 Transaction Add, 9 Transaction Reports, 10 Bill Payment, 11 Pending Authorization View.

**As built today:** The system shall route main menu options 1 to 10 to: 1 Account View (COACTVWC), 2 Account Update (COACTUPC), 3 Credit Card List (COCRDLIC), 4 Credit Card View (COCRDSLC), 5 Credit Card Update (COCRDUPC), 6 Transaction List (COTRN00C), 7 Transaction View (COTRN01C), 8 Transaction Add (COTRN02C), 9 Transaction Reports (CORPT00C) and 10 Bill Payment (COBIL00C).

#### Acceptance criteria

1. The system shall route main menu options 1 to 10 to: 1 Account View (COACTVWC), 2 Account Update (COACTUPC), 3 Credit Card List (COCRDLIC), 4 Credit Card View (COCRDSLC), 5 Credit Card Update (COCRDUPC), 6 Transaction List (COTRN00C), 7 Transaction View (COTRN01C), 8 Transaction Add (COTRN02C), 9 Transaction Reports (CORPT00C) and 10 Bill Payment (COBIL00C). (rules AMS-BR-025)
2. GIVEN option entered: 8 WHEN the main menu processes these inputs THEN Control passes to Transaction Add (COTRN02C). (AMS-C02-AC-10; AMS-BR-025)

### Requirement 11: AMS-REQ-F-023 (legacy interaction)

**Business need (AMS-C02-N-07):** The system shall open the chosen function as a fresh visit that knows it was opened from the main menu: 1 Account View, 2 Account Update, 3 Credit Card List, 4 Credit Card View, 5 Credit Card Update, 6 Transaction List, 7 Transaction View, 8 Transaction Add, 9 Transaction Reports, 10 Bill Payment, 11 Pending Authorization View.

**As built today:** When the user selects option 11 'Pending Authorization View' and its program (COPAUS0C) is installed in CICS, the system shall record transaction 'CM00' and program 'COMEN01C' as the caller, reset the program context to 0 (first entry) and transfer control to COPAUS0C with the session data.

#### Acceptance criteria

1. When the user selects option 11 'Pending Authorization View' and its program (COPAUS0C) is installed in CICS, the system shall record transaction 'CM00' and program 'COMEN01C' as the caller, reset the program context to 0 (first entry) and transfer control to COPAUS0C with the session data. (rules AMS-BR-026)

### Requirement 12: AMS-REQ-F-024 (error handling)

**Business need (AMS-C02-N-08):** The system shall tell the user when Pending Authorization View is not available, with the red message 'This option Pending Authorization View is not installed...'.

**As built today:** If the user selects option 11 'Pending Authorization View' and its program (COPAUS0C) is not installed in CICS, then the system shall redisplay the main menu with the red message 'This option Pending Authorization View is not installed...'.

#### Acceptance criteria

1. If the user selects option 11 'Pending Authorization View' and its program (COPAUS0C) is not installed in CICS, then the system shall redisplay the main menu with the red message 'This option Pending Authorization View is not installed...'. (rules AMS-BR-027)
2. GIVEN a signed-on regular user on the main menu, and the Pending Authorization View function is not installed WHEN the user enters option '11' and presses Enter THEN the main menu is redisplayed with the red message 'This option Pending Authorization View is not installed...' and no function is opened (AMS-C02-AC-13; AMS-BR-027)

### Requirement 13: AMS-REQ-F-025 (historical artifact)

**Business need (AMS-C02-N-09):** The system shall announce an option that is listed but not yet built with the green message 'This option <first word of option name>is coming soon ...' instead of opening it.

**As built today:** Where an option's program name starts with 'DUMMY', the system shall show the green message 'This option <first word of option name>is coming soon ...' instead of opening a function; none of the 11 current menu options uses such a program.

#### Acceptance criteria

1. Where an option's program name starts with 'DUMMY', the system shall show the green message 'This option <first word of option name>is coming soon ...' instead of opening a function; none of the 11 current menu options uses such a program. (rules AMS-BR-028)
2. GIVEN a main menu option whose function is a placeholder (its program name starts with 'DUMMY') WHEN the user enters that option's number and presses Enter THEN no function is opened and the main menu shows the green message 'This option <first word of option name>is coming soon ...' (AMS-C02-AC-14; AMS-BR-028)

### Requirement 14: AMS-REQ-F-026 (design note)

**Business need (AMS-C02-N-02):** The system shall show the main menu with no message on arrival, and shall keep the user on the menu between actions until they choose a function or leave.

**As built today:** The system shall, when the main menu ends without transferring to another program, return control with transaction 'CM00' and the session data so the user's next key press comes back to the main menu.

#### Acceptance criteria

1. The system shall, when the main menu ends without transferring to another program, return control with transaction 'CM00' and the session data so the user's next key press comes back to the main menu. (rules AMS-BR-029)
2. GIVEN option entered: 99 WHEN the main menu processes these inputs THEN Error shown; the next key press is handled again by the main menu under CM00. (AMS-C02-AC-11; AMS-BR-029)

## Screens and components

### Home (S-HOME)

Home page for regular users, replacing the Main Menu. Every function is a link grouped by subject, so nobody types an option number and invalid or admin-only options cannot be picked. Opening Home without a session goes to sign-in. The header and navigation come from S-APP-SHELL.

Prototype: `ui-reference/index.html#/S-HOME`. Replaces the legacy screens COMEN1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Accounts | section | Account and bill payment functions |  |  | AMS-REQ-F-015, AMS-REQ-F-018, AMS-REQ-N-001 |
| View account | link |  |  | S-ACCOUNT-VIEW | AMS-REQ-F-021, AMS-REQ-F-022 |
| Update account | link |  |  | S-ACCOUNT-EDIT | AMS-REQ-F-021, AMS-REQ-F-022 |
| Pay bill | link |  |  | S-BILL-PAY | AMS-REQ-F-021, AMS-REQ-F-022 |
| Credit cards | link |  |  | S-CARD-LIST | AMS-REQ-F-021, AMS-REQ-F-022 |
| View card | link |  |  | S-CARD-DETAIL | AMS-REQ-F-021, AMS-REQ-F-022 |
| Update card | link |  |  | S-CARD-UPDATE | AMS-REQ-F-021, AMS-REQ-F-022 |
| Pending authorizations | link | When the function is unavailable, shown disabled with 'This option Pending Authorization View is not installed...' |  | S-AUTH-LIST | AMS-REQ-F-023, AMS-REQ-F-024 |
| Transactions | link |  |  | S-TRANSACTION-LIST | AMS-REQ-F-021, AMS-REQ-F-022 |
| View transaction | link |  |  | S-TRANSACTION-VIEW | AMS-REQ-F-021, AMS-REQ-F-022 |
| Add transaction | link |  |  | S-TRANSACTION-ADD | AMS-REQ-F-021, AMS-REQ-F-022 |
| Transaction reports | link |  |  | S-REPORT-REQUEST | AMS-REQ-F-021, AMS-REQ-F-022 |
| Function not available | message | Says why a function could not open and what to do instead: 'No access - Admin Only option... ' (choose a function for your role), 'This option Pending Authorization View is not installed...', 'This option <name> is coming soon ...', 'Please enter a valid option number...' (an unknown function link or shortcut; pick one of the listed functions) or 'Invalid key pressed. Please see below...' (an unsupported shortcut; use one of the listed shortcuts). | Only listed, installed functions for the user's type open. A regular user asking for an admin-only function is refused with 'No access - Admin Only option... '. An option that is not numeric, is zero or is greater than 11 gives 'Please enter a valid option number...' and opens nothing. An unsupported key gives 'Invalid key pressed. Please see below...' and does nothing else. |  | AMS-REQ-F-017, AMS-REQ-F-019, AMS-REQ-F-020, AMS-REQ-F-024, AMS-REQ-F-025, AMS-REQ-N-002 |
| Sign out | button | Ends the session and returns to sign-in |  | S-SIGN-ON | AMS-REQ-F-016, AMS-REQ-F-026 |

Also in its journeys, with nothing of this capability: Sign in to CardDemo (S-SIGN-ON).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- AMS-BR-016 Menu session entry guard and first-display vs re-entry lifecycle: session plumbing.
- AMS-BR-019 Reject unsupported key press: an unsupported key.
- AMS-BR-024 Transfer to selected menu function: session plumbing.
- AMS-BR-026 Transfer to installed pending authorization view: session plumbing.

## Data models

- COCOM01Y (working storage of COMEN01C): see data-contracts.md.
- COMEN02Y (working storage of COMEN01C): see data-contracts.md.
- COTTL01Y (working storage of COMEN01C): see data-contracts.md.
- CSDAT01Y (working storage of COMEN01C): see data-contracts.md.
- CSMSG01Y (working storage of COMEN01C): see data-contracts.md.
- CSUSR01Y (working storage of COMEN01C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| AMS-BR-016 | Menu session entry guard and first-display vs re-entry lifecycle | legacy interaction | WHEN the main menu transaction (CM00) starts without any session data, THE main menu SHALL send the user to the sign-on screen (COSGN00C). | medium | app/cbl/COMEN01C.cbl:82-110, app/cbl/COMEN01C.cbl:196-203, app/cpy/COCOM01Y.cpy:29-31 |
| AMS-BR-017 | Menu session entry guard and first-display vs re-entry lifecycle | design note | WHEN the main menu is entered for the first time in a visit (program context 0), THE main menu SHALL mark the session as re-entry (context 1) and display an empty menu. | medium | app/cbl/COMEN01C.cbl:82-110, app/cbl/COMEN01C.cbl:196-203, app/cpy/COCOM01Y.cpy:29-31 |
| AMS-BR-018 | Menu session entry guard and first-display vs re-entry lifecycle | design note | WHEN the main menu is re-entered (program context 1), THE main menu SHALL read the submitted screen and act on the key pressed: Enter processes the option, PF3 returns to the sign-on screen (COSGN00C), and any other key is rejected. | medium | app/cbl/COMEN01C.cbl:82-110, app/cbl/COMEN01C.cbl:196-203, app/cpy/COCOM01Y.cpy:29-31 |
| AMS-BR-019 | Reject unsupported key press | legacy interaction | WHEN the user presses a key other than Enter or PF3 on the main menu, THE main menu SHALL redisplay with the message 'Invalid key pressed. Please see below...' and take no other action. | medium | app/cbl/COMEN01C.cbl:93-103, app/cpy/CSMSG01Y.cpy:20-21 |
| AMS-BR-020 | Compose numbered menu option lines | formatting | WHENEVER the main menu is shown, THE main menu SHALL list each of the 11 menu options on its own line as the option number, '. ' and the option name (e.g. '01. Account View'); the screen's 12th option line stays empty. | medium | app/cbl/COMEN01C.cbl:208-211, app/cbl/COMEN01C.cbl:262-303, app/cpy/COMEN02Y.cpy:21-90 |
| AMS-BR-021 | Normalize entered option number | design note | WHEN the user submits a menu option with Enter, THE main menu SHALL drop trailing blanks, right-align the entry in two positions, turn any remaining blanks into zeros (e.g. '3' becomes '03'), and show the resulting number back in the option field. | high | app/cbl/COMEN01C.cbl:45-46, app/cbl/COMEN01C.cbl:115-134, app/cpy/COMEN02Y.cpy:21, app/cpy-bms/COMEN01.CPY:132 |
| AMS-BR-022 | Reject invalid option number | business rule | WHEN the entered option is not numeric, is zero, or is greater than the number of menu options (11), THE main menu SHALL redisplay with the message 'Please enter a valid option number...' and not open any function. | high | app/cbl/COMEN01C.cbl:45-46, app/cbl/COMEN01C.cbl:115-134, app/cpy/COMEN02Y.cpy:21, app/cpy-bms/COMEN01.CPY:132 |
| AMS-BR-023 | Block admin-only option for regular users | business rule | IF a regular user (`'U'`) selects an option whose user type is admin-only (`'A'`), THEN THE Menu Access Control SHALL deny access, flag an error, and redisplay the menu with 'No access - Admin Only option... ' | low | app/cbl/COMEN01C.cbl:136-138,140-143, app/cbl/COMEN01C.cbl:136-143 |
| AMS-BR-024 | Transfer to selected menu function | legacy interaction | WHEN the user enters a valid option whose program is neither COPAUS0C nor a 'DUMMY' placeholder, THE main menu SHALL record transaction 'CM00' and program 'COMEN01C' as the caller, reset the program context to 0 and transfer control to that option's program with the session data. | high | app/cbl/COMEN01C.cbl:145-146, app/cbl/COMEN01C.cbl:177-188, app/cpy/COMEN02Y.cpy:25-84 |
| AMS-BR-025 | Transfer to selected menu function | business rule | THE main menu SHALL route options 1 to 10 to: 1 Account View (COACTVWC), 2 Account Update (COACTUPC), 3 Credit Card List (COCRDLIC), 4 Credit Card View (COCRDSLC), 5 Credit Card Update (COCRDUPC), 6 Transaction List (COTRN00C), 7 Transaction View (COTRN01C), 8 Transaction Add (COTRN02C), 9 Transaction Reports (CORPT00C), 10 Bill Payment (COBIL00C). | high | app/cbl/COMEN01C.cbl:145-146, app/cbl/COMEN01C.cbl:177-188, app/cpy/COMEN02Y.cpy:25-84 |
| AMS-BR-026 | Transfer to installed pending authorization view | legacy interaction | WHEN the user selects option 11 'Pending Authorization View' and its program (COPAUS0C) is installed in CICS, THE main menu SHALL record transaction 'CM00' and program 'COMEN01C' as the caller, reset the program context to 0 (first entry) and transfer control to COPAUS0C with the session data. | high | app/cbl/COMEN01C.cbl:145-176, app/cbl/COMEN01C.cbl:188-191, app/cpy/COMEN02Y.cpy:21-90, app/app-authorization-ims-db2-mq/csd/CRDDEMO2.csd:18 |
| AMS-BR-027 | Report pending authorization not installed | error handling | WHEN the user selects option 11 'Pending Authorization View' and its program (COPAUS0C) is not installed in CICS, THE main menu SHALL redisplay with the red message 'This option Pending Authorization View is not installed...'. | high | app/cbl/COMEN01C.cbl:145-176, app/cbl/COMEN01C.cbl:188-191, app/cpy/COMEN02Y.cpy:21-90, app/app-authorization-ims-db2-mq/csd/CRDDEMO2.csd:18 |
| AMS-BR-028 | Announce coming-soon option | historical artifact | THE main menu SHALL contain a 'coming soon' branch that shows a green message 'This option <first word of option name>is coming soon ...' when an option's program name starts with 'DUMMY', but none of the 11 current menu options uses such a program, so this message never appears today. | high | app/cbl/COMEN01C.cbl:145-176, app/cbl/COMEN01C.cbl:188-191, app/cpy/COMEN02Y.cpy:21-90, app/app-authorization-ims-db2-mq/csd/CRDDEMO2.csd:18 |
| AMS-BR-029 | Menu session entry guard and first-display vs re-entry lifecycle | design note | THE main menu SHALL, when it ends without transferring to another program, return control with transaction 'CM00' and the session data so the user's next key press comes back to the menu. | medium | app/cbl/COMEN01C.cbl:82-110, app/cbl/COMEN01C.cbl:196-203, app/cpy/COCOM01Y.cpy:29-31 |

### Worked examples

- AMS-BR-016: session data passed = none → User is transferred to sign-on (COSGN00C).
- AMS-BR-017: program context = 0 → A blank menu is displayed and the context becomes 1.
- AMS-BR-018: program context = 1; key pressed = PF3 → User is returned to sign-on (COSGN00C).
- AMS-BR-019: key pressed = PF5 → Menu redisplays with 'Invalid key pressed. Please see below...'
- AMS-BR-021: option entered = 3 → The option is read as 03 (Credit Card List).
- AMS-BR-021: option entered = 7 → The option is read as 07 (Transaction View).
- AMS-BR-022: option entered = 12 → 'Please enter a valid option number...'
- AMS-BR-022: option entered = 0 → 'Please enter a valid option number...'
- AMS-BR-022: option entered = AB → 'Please enter a valid option number...'
- AMS-BR-023: User type = 'U'; Option selected = 8 (Transaction Add, user type 'U' in the menu table) → Access is allowed; today every one of the 11 menu options is marked 'U', so 'No access - Admin Only option... ' is never shown.
- AMS-BR-023: User type = 'U'; Option's user type = 'A' (would require a change to the menu table) → The menu is redisplayed with 'No access - Admin Only option... ' and the option's program is not started.
- AMS-BR-024: option entered = 10 → Control passes to Bill Payment (COBIL00C) with caller CM00 / COMEN01C and context 0.
- AMS-BR-024: option entered = 1 → Control passes to Account View (COACTVWC).
- AMS-BR-025: option entered = 8 → Control passes to Transaction Add (COTRN02C).
- AMS-BR-026: option entered = 11; COPAUS0C installed = yes → Control passes to the Pending Authorization View with caller CM00 / COMEN01C and context 0.
- AMS-BR-029: option entered = 99 → Error shown; the next key press is handled again by the main menu under CM00.

## Decision tables

#### Main menu entry and key handling

| Session data present | Program context | Key pressed | Main menu action | Rule |
|---|---|---|---|---|
| No | - | - | Send the user to the sign-on screen (COSGN00C) | AMS-BR-016 |
| Yes | 0 (first entry) | - | Mark session as re-entry (context 1) and display an empty menu | AMS-BR-017 |
| Yes | 1 (re-entry) | Enter | Process the entered option | AMS-BR-018 |
| Yes | 1 (re-entry) | PF3 | Return to the sign-on screen (COSGN00C) | AMS-BR-018 |
| Yes | 1 (re-entry) | Any other key | Redisplay with 'Invalid key pressed. Please see below...' and take no other action | AMS-BR-019 |

#### Main menu option selection outcome

| Option number valid (numeric, 1 to 11) | Regular user ('U') selecting admin-only ('A') option | Option's program | Program installed in CICS | Main menu result | Rule |
|---|---|---|---|---|---|
| No | - | - | - | Redisplay with 'Please enter a valid option number...'; no function opened | AMS-BR-022 |
| Yes | Yes | - | - | Deny access, flag error, redisplay with 'No access - Admin Only option... ' | AMS-BR-023 |
| Yes | No | Other than COPAUS0C or 'DUMMY' | - | Record CM00/COMEN01C as caller, reset context to 0, transfer to the option's program | AMS-BR-024 |
| Yes | No | COPAUS0C (option 11) | Yes | Record CM00/COMEN01C as caller, reset context to 0, transfer to COPAUS0C | AMS-BR-026 |
| Yes | No | COPAUS0C (option 11) | No | Redisplay with red 'This option Pending Authorization View is not installed...' | AMS-BR-027 |
| Yes | No | Begins with 'DUMMY' | - | Show green 'This option <first word of option name>is coming soon ...' | AMS-BR-028 |
| Yes | No | Other than COPAUS0C or 'DUMMY' | No | **Gap:** No rule says what the main menu does when one of the programs for options 1 to 10 is not installed in CICS; only option 11 has a not-installed message. | |


## Design notes

- AMS-BR-017: Treat the first request for the menu (arrival from sign-on or from a function) differently from a submitted form: on arrival, show the menu with no message and no input to check.
- AMS-BR-018: Handle a submitted menu form by its action: 'select' checks and dispatches the option, 'back/exit' goes to the sign-on screen, and any other action is rejected with the invalid-key message.
- AMS-BR-021: Turn the option field into a two-digit number before checking it (trim it, pad with leading zeros so '3' becomes '03') and show the result back in the field. A numeric input of up to two digits does the same job.
- AMS-BR-029: When no function is opened, keep the signed-on session and the menu as the current page, so the user's next action is handled by the main menu.

## Open questions

- SME-124: The menu's 'coming soon' message reads 'This option ' + the first word of the option name + 'is coming soon...', with no space before 'is' and only the first word of multi-word option names shown. Is this the intended wording, or a legacy defect to correct? (Business analyst) On AMS-BR-023, AMS-BR-019, AMS-BR-020, AMS-BR-021, AMS-BR-022, AMS-BR-025, AMS-BR-026, AMS-BR-027, AMS-BR-028.
- SME-125: The menu's 'not installed' message cuts the option name at the first double space, while the 'coming soon' message cuts it at the first single space. Should both messages use the same rule? (Business analyst) On AMS-BR-023, AMS-BR-019, AMS-BR-020, AMS-BR-021, AMS-BR-022, AMS-BR-025, AMS-BR-026, AMS-BR-027, AMS-BR-028.
- SME-126: When the main menu transfers the user to a selected function, what information (for example user identity and user type) must be passed along with them? (Solution architect) On AMS-BR-023, AMS-BR-019, AMS-BR-020, AMS-BR-021, AMS-BR-022, AMS-BR-025, AMS-BR-026, AMS-BR-027, AMS-BR-028.
- DEF-054: Is this intended? After rejecting an invalid option, the program still runs the admin-only check, using the invalid number (0 or 12-99) as a position in the 12-entry menu table. That reads outside the defined options before the dispatch is skipped. (Subject-matter expert) On AMS-BR-021, AMS-BR-022.
- DEF-096: Is this intended? The coming-soon message joins the option's first word straight onto 'is coming soon ...' with no space between them (e.g. 'This option Accountis coming soon ...'). The branch is currently unused. (Subject-matter expert) On AMS-BR-026, AMS-BR-027, AMS-BR-028.
- DEF-180: Is this intended? When there is no session data, the program writes 'COSGN00C' into the caller field instead of the target field. It still reaches sign-on only because the sign-on routine defaults an empty target to COSGN00C. (Subject-matter expert) On AMS-BR-029.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (15 in all).
