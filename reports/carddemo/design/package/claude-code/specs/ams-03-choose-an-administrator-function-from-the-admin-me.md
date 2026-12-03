# Choose an administrator function from the admin menu (AMS-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Technical · Application Menu and Signon · runs as online · risk high

## Introduction

Gives CardDemo administrators a numbered admin menu of 6 functions: user security (list, add, update, delete users) and transaction type maintenance. It must only open a valid option and must say so when the chosen function is not available. It must never let anyone other than an administrator reach these functions; today that rests only on sign-on sending just type 'A' users here.

**User story:** As a CardDemo administrator, I want to pick a numbered option from the admin menu, so that I can open the user-security and transaction-type administration functions.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **AMS-C03-N-01**: The system shall list the 6 admin options one per line, in option order, as the two-digit option number, '. ' and the option description. (restates AMS-REQ-F-027)
- **AMS-C03-N-02**: The system shall let the administrator submit an option number or sign off back to the sign-on screen, and shall reject any other action with 'Invalid key pressed. Please see below...'. (restates AMS-REQ-F-028, AMS-REQ-F-034, AMS-REQ-F-035)
- **AMS-C03-N-03**: The system shall accept the option as a one- or two-digit number, show it back as two digits, and reject anything that is not a number from 1 to 6 with 'Please enter a valid option number...'. (restates AMS-REQ-F-029, AMS-REQ-F-030)
- **AMS-C03-N-04**: The system shall open the chosen administration function as a fresh visit that knows it was opened from the admin menu. (restates AMS-REQ-F-031)
- **AMS-C03-N-05**: The system shall tell the administrator when the chosen function is not available, with the green message 'This option is not installed ...', instead of opening it. (restates AMS-REQ-F-032, AMS-REQ-F-033)
- **AMS-C03-N-06**: The system shall give the administration functions only to users signed on as administrators (user type 'A'). (restates AMS-REQ-N-003)

## Requirements

### Requirement 1: AMS-REQ-F-027 (formatting)

**Business need (AMS-C03-N-01):** The system shall list the 6 admin options one per line, in option order, as the two-digit option number, '. ' and the option description.

**As built today:** The system shall list each of the admin menu's 6 options as the two-digit option number, '. ' and the option description, one per screen line in option order.

#### Acceptance criteria

1. The system shall list each of the admin menu's 6 options as the two-digit option number, '. ' and the option description, one per screen line in option order. (rules AMS-BR-030)
2. GIVEN a signed-on administrator and the 6 admin menu options WHEN the admin menu is shown THEN 6 lines are listed in option order from '01' to '06', each as the two-digit option number, '. ' and the option description (e.g. '01. User List (Security)') (AMS-C03-AC-09; AMS-BR-030)

### Requirement 2: AMS-REQ-F-028 (business rule)

**Business need (AMS-C03-N-02):** The system shall let the administrator submit an option number or sign off back to the sign-on screen, and shall reject any other action with 'Invalid key pressed. Please see below...'.

**As built today:** When the administrator presses Enter on the redisplayed admin menu, the system shall process the entered option number.

#### Acceptance criteria

1. When the administrator presses Enter on the redisplayed admin menu, the system shall process the entered option number. (rules AMS-BR-031)
2. GIVEN a signed-on administrator on the redisplayed admin menu who has typed option '1' WHEN the administrator presses Enter THEN the entered option number is processed as option 01 and is not rejected as an invalid key (AMS-C03-AC-10; AMS-BR-031)

### Requirement 3: AMS-REQ-F-029 (design note)

**Business need (AMS-C03-N-03):** The system shall accept the option as a one- or two-digit number, show it back as two digits, and reject anything that is not a number from 1 to 6 with 'Please enter a valid option number...'.

**As built today:** When the administrator submits an option with Enter, the system shall ignore trailing blanks, right-justify the entry, replace blanks with '0', read it as a two-digit option number and show that number back in the option field.

#### Acceptance criteria

1. When the administrator submits an option with Enter, the system shall ignore trailing blanks, right-justify the entry, replace blanks with '0', read it as a two-digit option number and show that number back in the option field. (rules AMS-BR-032)
2. GIVEN Option entered: '3 ' WHEN the Admin Menu processes these inputs THEN Read as option 03 and redisplayed as '03'. (AMS-C03-AC-01; AMS-BR-032) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: AMS-REQ-F-030 (business rule)

**Business need (AMS-C03-N-03):** The system shall accept the option as a one- or two-digit number, show it back as two digits, and reject anything that is not a number from 1 to 6 with 'Please enter a valid option number...'.

**As built today:** If the entered option is not a number, is zero, or is greater than the number of admin options (6), then the system shall redisplay the admin menu with the message 'Please enter a valid option number...' and transfer to no program.

#### Acceptance criteria

1. If the entered option is not a number, is zero, or is greater than the number of admin options (6), then the system shall redisplay the admin menu with the message 'Please enter a valid option number...' and transfer to no program. (rules AMS-BR-033)
2. GIVEN Option entered: 7 WHEN the Admin Menu processes these inputs THEN Menu redisplayed with 'Please enter a valid option number...'. (AMS-C03-AC-02; AMS-BR-033) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Option entered: (blank) WHEN the Admin Menu processes these inputs THEN Treated as 00; menu redisplayed with 'Please enter a valid option number...'. (AMS-C03-AC-03; AMS-BR-033) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: AMS-REQ-F-031 (business rule)

**Business need (AMS-C03-N-04):** The system shall open the chosen administration function as a fresh visit that knows it was opened from the admin menu.

**As built today:** When an administrator enters a valid option number (1 to 6) on the admin menu and presses Enter, and the option's program name does not begin with 'DUMMY', the system shall record transaction 'CA00' and program 'COADM01C' as the origin, reset the program context to 0 and pass control to that option's program.

#### Acceptance criteria

1. When an administrator enters a valid option number (1 to 6) on the admin menu and presses Enter, and the option's program name does not begin with 'DUMMY', the system shall record transaction 'CA00' and program 'COADM01C' as the origin, reset the program context to 0 and pass control to that option's program. (rules AMS-BR-034)
2. GIVEN Option: 3; Key: Enter WHEN the Admin Menu processes these inputs THEN Control passes to 'COUSR02C' (User Update (Security)) with origin 'CA00' / 'COADM01C' and context 0. (AMS-C03-AC-04; AMS-BR-034) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Option: 1; Key: Enter WHEN the Admin Menu processes these inputs THEN Control passes to 'COUSR00C' (User List (Security)). (AMS-C03-AC-05; AMS-BR-034) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Option: 5; Key: Enter WHEN the Admin Menu processes these inputs THEN Control passes to 'COTRTLIC' (Transaction Type List/Update (Db2)). (AMS-C03-AC-06; AMS-BR-034) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: AMS-REQ-F-032 (error handling)

**Business need (AMS-C03-N-05):** The system shall tell the administrator when the chosen function is not available, with the green message 'This option is not installed ...', instead of opening it.

**As built today:** If the program for the selected admin menu option is not installed in the CICS region, then the system shall redisplay the admin menu with the message 'This option is not installed ...' shown in green.

#### Acceptance criteria

1. If the program for the selected admin menu option is not installed in the CICS region, then the system shall redisplay the admin menu with the message 'This option is not installed ...' shown in green. (rules AMS-BR-035)
2. GIVEN a signed-on administrator on the admin menu, and the function for a valid option is not installed WHEN the administrator enters that option number and presses Enter THEN the admin menu is redisplayed with the message 'This option is not installed ...' shown in green (AMS-C03-AC-11; AMS-BR-035)

### Requirement 7: AMS-REQ-F-033 (historical artifact)

**Business need (AMS-C03-N-05):** The system shall tell the administrator when the chosen function is not available, with the green message 'This option is not installed ...', instead of opening it.

**As built today:** Where a valid admin option's program name in the admin options table begins with 'DUMMY', the system shall not transfer control and shall redisplay the admin menu with the message 'This option is not installed ...' in green; none of the six current options is a 'DUMMY' placeholder.

#### Acceptance criteria

1. Where a valid admin option's program name in the admin options table begins with 'DUMMY', the system shall not transfer control and shall redisplay the admin menu with the message 'This option is not installed ...' in green; none of the six current options is a 'DUMMY' placeholder. (rules AMS-BR-036)
2. GIVEN a valid admin option whose program name in the admin options table begins with 'DUMMY' WHEN the administrator enters that option number and presses Enter THEN no function is opened and the admin menu is redisplayed with the message 'This option is not installed ...' in green (AMS-C03-AC-12; AMS-BR-036)

### Requirement 8: AMS-REQ-F-034 (legacy interaction)

**Business need (AMS-C03-N-02):** The system shall let the administrator submit an option number or sign off back to the sign-on screen, and shall reject any other action with 'Invalid key pressed. Please see below...'.

**As built today:** When the administrator presses PF3 on the admin menu, the system shall end the admin menu and return to the sign-on screen (program 'COSGN00C').

#### Acceptance criteria

1. When the administrator presses PF3 on the admin menu, the system shall end the admin menu and return to the sign-on screen (program 'COSGN00C'). (rules AMS-BR-037)

### Requirement 9: AMS-REQ-F-035 (legacy interaction)

**Business need (AMS-C03-N-02):** The system shall let the administrator submit an option number or sign off back to the sign-on screen, and shall reject any other action with 'Invalid key pressed. Please see below...'.

**As built today:** If the administrator presses any key other than Enter or PF3 on the redisplayed admin menu, then the system shall redisplay the admin menu with the message 'Invalid key pressed. Please see below...'.

#### Acceptance criteria

1. If the administrator presses any key other than Enter or PF3 on the redisplayed admin menu, then the system shall redisplay the admin menu with the message 'Invalid key pressed. Please see below...'. (rules AMS-BR-038)

### Requirement 10: AMS-REQ-N-003 (business rule)

**Business need (AMS-C03-N-06):** The system shall give the administration functions only to users signed on as administrators (user type 'A').

**As built today:** The system shall display the admin menu options and transfer to the selected user-security or transaction-type program without checking that the signed-on user is an administrator, relying on sign-on sending only administrators (type 'A') to the admin menu.

#### Acceptance criteria

1. The system shall display the admin menu options and transfer to the selected user-security or transaction-type program without checking that the signed-on user is an administrator, relying on sign-on sending only administrators (type 'A') to the admin menu. (rules AMS-BR-039)
2. GIVEN User type in session: 'U'; Option entered: 4 WHEN the Admin Menu processes these inputs THEN Admin Menu transfers to 'COUSR03C' (User Delete) with no user-type check. (AMS-C03-AC-07; AMS-BR-039)
3. GIVEN User type in session: 'A'; Sign-on: successful WHEN the Admin Menu processes these inputs THEN Sign-on routes the user to the Admin Menu. (AMS-C03-AC-08; AMS-BR-039)

## Screens and components

### Administration (S-ADMIN-HOME)

Home page for administrators, replacing the Admin Menu. User-security and transaction-type functions are links, so nobody types an option number. New: the page itself checks that the signed-in user is an administrator, rather than relying on sign-in to route only administrators here. The header and navigation come from S-APP-SHELL.

Prototype: `ui-reference/index.html#/S-ADMIN-HOME`. Replaces the legacy screens COADM1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| User security | section | User administration functions |  |  | AMS-REQ-F-027, AMS-REQ-N-003 |
| Users | link |  |  | S-USER-LIST | AMS-REQ-F-028, AMS-REQ-F-031 |
| Add user | link |  |  | S-USER-ADD | AMS-REQ-F-028, AMS-REQ-F-031 |
| Update user | link |  |  | S-USER-DETAIL | AMS-REQ-F-028, AMS-REQ-F-031 |
| Delete user | link |  |  | S-USER-DETAIL | AMS-REQ-F-028, AMS-REQ-F-031 |
| Transaction types | link |  |  | S-TRANTYPE-LIST | AMS-REQ-F-028, AMS-REQ-F-031 |
| Maintain transaction type | link |  |  | S-TRANTYPE-DETAIL | AMS-REQ-F-028, AMS-REQ-F-031 |
| Function not available | message | Says why a function could not open and what to do instead: 'This option is not installed ...' (choose another function), 'Please enter a valid option number...' (an unknown function link or shortcut; pick one of the listed functions) or 'Invalid key pressed. Please see below...' (an unsupported shortcut; use one of the listed shortcuts). | An option that is not a number, is zero or is greater than 6 gives 'Please enter a valid option number...' and opens nothing. An unsupported key gives 'Invalid key pressed. Please see below...'. A function that is not installed gives 'This option is not installed ...'. |  | AMS-REQ-F-029, AMS-REQ-F-030, AMS-REQ-F-032, AMS-REQ-F-033, AMS-REQ-F-035 |
| Sign out | button | Ends the session and returns to sign-in |  | S-SIGN-ON | AMS-REQ-F-034 |

Also in its journeys, with nothing of this capability: Sign in to CardDemo (S-SIGN-ON).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- AMS-BR-037 Menu key handling (Enter selects, PF3 signs off, other keys rejected): an exit key.
- AMS-BR-038 Reject unsupported key on menu: an unsupported key.

## Data models

- COADM02Y (working storage of COADM01C): see data-contracts.md.
- COCOM01Y (working storage of COADM01C): see data-contracts.md.
- COTTL01Y (working storage of COADM01C): see data-contracts.md.
- CSDAT01Y (working storage of COADM01C): see data-contracts.md.
- CSMSG01Y (working storage of COADM01C): see data-contracts.md.
- CSUSR01Y (working storage of COADM01C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| AMS-BR-030 | Compose numbered administrator option lines | formatting | THE Admin Menu SHALL list each of its 6 options as the two-digit option number, '. ', and the option description, one per screen line in option order. | medium | app/cbl/COADM01C.cbl:229-266, app/cpy/COADM02Y.cpy:22-59 |
| AMS-BR-031 | Menu key handling (Enter selects, PF3 signs off, other keys rejected) | business rule | WHEN the administrator presses Enter on the redisplayed Admin Menu, THE Admin Menu SHALL process the entered option number. | high | app/cbl/COADM01C.cbl:95-107, app/cbl/COADM01C.cbl:163-170, app/cpy/CSMSG01Y.cpy:20-21 |
| AMS-BR-032 | Normalize entered menu option | design note | WHEN the administrator submits an option with Enter, THE Admin Menu SHALL ignore trailing blanks, right-justify the entry, replace blanks with '0', read it as a two-digit option number and show that number back in the option field. | medium | app/cbl/COADM01C.cbl:119-129, app/cbl/COADM01C.cbl:45-46 |
| AMS-BR-033 | Reject invalid option number | business rule | WHEN the entered option is not a number, is zero, or is greater than the number of admin options (6), THE Admin Menu SHALL redisplay the menu with the message 'Please enter a valid option number...' and transfer to no program. | medium | app/cbl/COADM01C.cbl:131-138, app/cpy/COADM02Y.cpy:22 |
| AMS-BR-034 | Transfer to selected administrator function | business rule | WHEN an administrator enters a valid option number (1 to 6) on the Admin Menu and presses Enter, and the option's program name does not begin with 'DUMMY', THE Admin Menu SHALL record transaction 'CA00' and program 'COADM01C' as the origin, reset the program context to 0, and pass control to that option's program. | high | app/cbl/COADM01C.cbl:76-78, app/cbl/COADM01C.cbl:140-158, app/cbl/COADM01C.cbl:268-283, app/cbl/COADM01C.cbl:36-37 |
| AMS-BR-035 | Report missing function program | error handling | WHEN the program for the selected Admin Menu option is not installed in the CICS region, THE Admin Menu SHALL redisplay the menu with the message 'This option is not installed ...' shown in green. | high | app/cbl/COADM01C.cbl:76-78, app/cbl/COADM01C.cbl:140-158, app/cbl/COADM01C.cbl:268-283, app/cbl/COADM01C.cbl:36-37 |
| AMS-BR-036 | Report placeholder option not installed | historical artifact | WHEN a valid option is selected whose program name in the admin options table begins with 'DUMMY', THE Admin Menu SHALL not transfer control and SHALL redisplay the menu with the message 'This option is not installed ...' in green; none of the six current options is a 'DUMMY' placeholder. | high | app/cbl/COADM01C.cbl:76-78, app/cbl/COADM01C.cbl:140-158, app/cbl/COADM01C.cbl:268-283, app/cbl/COADM01C.cbl:36-37 |
| AMS-BR-037 | Menu key handling (Enter selects, PF3 signs off, other keys rejected) | legacy interaction | WHEN the administrator presses PF3 on the Admin Menu, THE Admin Menu SHALL end the menu and return to the sign-on screen (program 'COSGN00C'). | high | app/cbl/COADM01C.cbl:95-107, app/cbl/COADM01C.cbl:163-170, app/cpy/CSMSG01Y.cpy:20-21 |
| AMS-BR-038 | Reject unsupported key on menu | legacy interaction | WHEN the administrator presses any key other than Enter or PF3 on the redisplayed Admin Menu, THE Admin Menu SHALL redisplay the menu with the message 'Invalid key pressed. Please see below...'. | high | app/cbl/COADM01C.cbl:95-107, app/cbl/COADM01C.cbl:163-170, app/cpy/CSMSG01Y.cpy:20-21 |
| AMS-BR-039 | Admin menu performs no user-type authorization | business rule | THE Admin Menu SHALL display its options and transfer to the selected user-security or transaction-type program without checking that the signed-on user is an administrator; access relies on sign-on sending only administrators (type 'A') to this menu. | medium | app/cbl/COADM01C.cbl:86-109, app/cbl/COADM01C.cbl:140-148, app/cbl/COSGN00C.cbl:230-239 |

### Worked examples

- AMS-BR-032: Option entered = '3 ' → Read as option 03 and redisplayed as '03'.
- AMS-BR-033: Option entered = 7 → Menu redisplayed with 'Please enter a valid option number...'.
- AMS-BR-033: Option entered = (blank) → Treated as 00; menu redisplayed with 'Please enter a valid option number...'.
- AMS-BR-034: Option = 3; Key = Enter → Control passes to 'COUSR02C' (User Update (Security)) with origin 'CA00' / 'COADM01C' and context 0.
- AMS-BR-034: Option = 1; Key = Enter → Control passes to 'COUSR00C' (User List (Security)).
- AMS-BR-034: Option = 5; Key = Enter → Control passes to 'COTRTLIC' (Transaction Type List/Update (Db2)).
- AMS-BR-037: Key = PF3 → Control passes to sign-on program 'COSGN00C'.
- AMS-BR-038: Key = PF5 → Menu redisplayed with 'Invalid key pressed. Please see below...'.
- AMS-BR-039: User type in session = 'U'; Option entered = 4 → Admin Menu transfers to 'COUSR03C' (User Delete) with no user-type check.
- AMS-BR-039: User type in session = 'A'; Sign-on = successful → Sign-on routes the user to the Admin Menu.

## Decision tables

#### Admin menu key handling

| Key pressed on admin menu | Admin menu action | Rule |
|---|---|---|
| Enter | Process the entered option number | AMS-BR-031 |
| PF3 | End the menu and return to the sign-on screen (COSGN00C) | AMS-BR-037 |
| Any other key | Redisplay with 'Invalid key pressed. Please see below...' | AMS-BR-038 |

#### Admin menu option selection outcome

| Option number valid (numeric, 1 to 6) | Program name begins with 'DUMMY' | Program installed in CICS region | Admin menu result | Rule |
|---|---|---|---|---|
| No | - | - | Redisplay with 'Please enter a valid option number...'; transfer to no program | AMS-BR-033 |
| Yes | Yes | - | No transfer; redisplay with green 'This option is not installed ...' | AMS-BR-036 |
| Yes | No | Yes | Record CA00/COADM01C as origin, reset context to 0, pass control to the option's program | AMS-BR-034 |
| Yes | No | No | Redisplay with green 'This option is not installed ...' | AMS-BR-035 |


## Design notes

- AMS-BR-032: Turn the admin option field into a two-digit number before checking it (trim it, pad with leading zeros) and show the result back in the field. A numeric input of up to two digits does the same job.

## Open questions

- SME-076: What should PF3 do on the administrator menu: go back to the previous screen, sign off, or something else? (Business analyst / application owner) On AMS-BR-033, AMS-BR-030, AMS-BR-032, AMS-BR-034, AMS-BR-035, AMS-BR-036, AMS-BR-038.
- SME-077: Should an administrator menu option that contains letters or other non-digit characters be rejected with the message 'Please enter a valid option number...'? (Business analyst) On AMS-BR-033, AMS-BR-030, AMS-BR-032, AMS-BR-034, AMS-BR-035, AMS-BR-036, AMS-BR-038.
- SME-078: Today an administrator menu option is marked 'not installed' by starting its program name with 'DUMMY'. Should the new system use a setting for each option that says whether it is installed instead? (Application architect) On AMS-BR-033, AMS-BR-030, AMS-BR-032, AMS-BR-034, AMS-BR-035, AMS-BR-036, AMS-BR-038.
- SME-079: Is access to the administrator menu and its functions restricted outside the application today (for example by mainframe security)? Or must the new administrator menu itself allow only administrator users in? (Security administrator) On AMS-BR-039.
- DEF-182: Is this intended? The Admin Menu does not re-check the user type, so any session reaching transaction CA00 with a session area (for example one built by another program) gets the user-administration functions; protection depends entirely on the sign-on routing. (Subject-matter expert) On AMS-BR-039.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (12 in all).
