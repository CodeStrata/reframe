# Feature specification: Choose an administrator function from the admin menu

**Feature:** AMS-C03 · Application Menu and Signon · Technical

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (AMS-C03)

As a CardDemo administrator, I want to pick a numbered option from the admin menu, so that I can open the user-security and transaction-type administration functions.

Gives CardDemo administrators a numbered admin menu of 6 functions: user security (list, add, update, delete users) and transaction type maintenance. It must only open a valid option and must say so when the chosen function is not available. It must never let anyone other than an administrator reach these functions; today that rests only on sign-on sending just type 'A' users here.

**Acceptance scenarios:**

1. **Given** Option entered: '3 ', **when** the Admin Menu processes these inputs, **then** Read as option 03 and redisplayed as '03'. (AMS-C03-AC-01)
2. **Given** Option entered: 7, **when** the Admin Menu processes these inputs, **then** Menu redisplayed with 'Please enter a valid option number...'. (AMS-C03-AC-02)
3. **Given** Option entered: (blank), **when** the Admin Menu processes these inputs, **then** Treated as 00; menu redisplayed with 'Please enter a valid option number...'. (AMS-C03-AC-03)
4. **Given** Option: 3; Key: Enter, **when** the Admin Menu processes these inputs, **then** Control passes to 'COUSR02C' (User Update (Security)) with origin 'CA00' / 'COADM01C' and context 0. (AMS-C03-AC-04)
5. **Given** Option: 1; Key: Enter, **when** the Admin Menu processes these inputs, **then** Control passes to 'COUSR00C' (User List (Security)). (AMS-C03-AC-05)
6. **Given** Option: 5; Key: Enter, **when** the Admin Menu processes these inputs, **then** Control passes to 'COTRTLIC' (Transaction Type List/Update (Db2)). (AMS-C03-AC-06)
7. **Given** User type in session: 'U'; Option entered: 4, **when** the Admin Menu processes these inputs, **then** Admin Menu transfers to 'COUSR03C' (User Delete) with no user-type check. (AMS-C03-AC-07)
8. **Given** User type in session: 'A'; Sign-on: successful, **when** the Admin Menu processes these inputs, **then** Sign-on routes the user to the Admin Menu. (AMS-C03-AC-08)
9. **Given** a signed-on administrator and the 6 admin menu options, **when** the admin menu is shown, **then** 6 lines are listed in option order from '01' to '06', each as the two-digit option number, '. ' and the option description (e.g. '01. User List (Security)') (AMS-C03-AC-09)
10. **Given** a signed-on administrator on the redisplayed admin menu who has typed option '1', **when** the administrator presses Enter, **then** the entered option number is processed as option 01 and is not rejected as an invalid key (AMS-C03-AC-10)
11. **Given** a signed-on administrator on the admin menu, and the function for a valid option is not installed, **when** the administrator enters that option number and presses Enter, **then** the admin menu is redisplayed with the message 'This option is not installed ...' shown in green (AMS-C03-AC-11)
12. **Given** a valid admin option whose program name in the admin options table begins with 'DUMMY', **when** the administrator enters that option number and presses Enter, **then** no function is opened and the admin menu is redisplayed with the message 'This option is not installed ...' in green (AMS-C03-AC-12)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **AMS-C03-N-01**: The system shall list the 6 admin options one per line, in option order, as the two-digit option number, '. ' and the option description. (restates AMS-REQ-F-027)
- **AMS-C03-N-02**: The system shall let the administrator submit an option number or sign off back to the sign-on screen, and shall reject any other action with 'Invalid key pressed. Please see below...'. (restates AMS-REQ-F-028, AMS-REQ-F-034, AMS-REQ-F-035)
- **AMS-C03-N-03**: The system shall accept the option as a one- or two-digit number, show it back as two digits, and reject anything that is not a number from 1 to 6 with 'Please enter a valid option number...'. (restates AMS-REQ-F-029, AMS-REQ-F-030)
- **AMS-C03-N-04**: The system shall open the chosen administration function as a fresh visit that knows it was opened from the admin menu. (restates AMS-REQ-F-031)
- **AMS-C03-N-05**: The system shall tell the administrator when the chosen function is not available, with the green message 'This option is not installed ...', instead of opening it. (restates AMS-REQ-F-032, AMS-REQ-F-033)
- **AMS-C03-N-06**: The system shall give the administration functions only to users signed on as administrators (user type 'A'). (restates AMS-REQ-N-003)

## Requirements

### Functional requirements

- **AMS-REQ-F-027** (formatting): The system shall list the 6 admin options one per line, in option order, as the two-digit option number, '. ' and the option description. *As built today:* The system shall list each of the admin menu's 6 options as the two-digit option number, '. ' and the option description, one per screen line in option order. Rules: AMS-BR-030.
- **AMS-REQ-F-028** (business rule): The system shall let the administrator submit an option number or sign off back to the sign-on screen, and shall reject any other action with 'Invalid key pressed. Please see below...'. *As built today:* When the administrator presses Enter on the redisplayed admin menu, the system shall process the entered option number. Rules: AMS-BR-031.
- **AMS-REQ-F-029** (design note): The system shall accept the option as a one- or two-digit number, show it back as two digits, and reject anything that is not a number from 1 to 6 with 'Please enter a valid option number...'. *As built today:* When the administrator submits an option with Enter, the system shall ignore trailing blanks, right-justify the entry, replace blanks with '0', read it as a two-digit option number and show that number back in the option field. Rules: AMS-BR-032.
- **AMS-REQ-F-030** (business rule): The system shall accept the option as a one- or two-digit number, show it back as two digits, and reject anything that is not a number from 1 to 6 with 'Please enter a valid option number...'. *As built today:* If the entered option is not a number, is zero, or is greater than the number of admin options (6), then the system shall redisplay the admin menu with the message 'Please enter a valid option number...' and transfer to no program. Rules: AMS-BR-033.
- **AMS-REQ-F-031** (business rule): The system shall open the chosen administration function as a fresh visit that knows it was opened from the admin menu. *As built today:* When an administrator enters a valid option number (1 to 6) on the admin menu and presses Enter, and the option's program name does not begin with 'DUMMY', the system shall record transaction 'CA00' and program 'COADM01C' as the origin, reset the program context to 0 and pass control to that option's program. Rules: AMS-BR-034.
- **AMS-REQ-F-032** (error handling): The system shall tell the administrator when the chosen function is not available, with the green message 'This option is not installed ...', instead of opening it. *As built today:* If the program for the selected admin menu option is not installed in the CICS region, then the system shall redisplay the admin menu with the message 'This option is not installed ...' shown in green. Rules: AMS-BR-035.
- **AMS-REQ-F-033** (historical artifact): The system shall tell the administrator when the chosen function is not available, with the green message 'This option is not installed ...', instead of opening it. *As built today:* Where a valid admin option's program name in the admin options table begins with 'DUMMY', the system shall not transfer control and shall redisplay the admin menu with the message 'This option is not installed ...' in green; none of the six current options is a 'DUMMY' placeholder. Rules: AMS-BR-036.
- **AMS-REQ-F-034** (legacy interaction): The system shall let the administrator submit an option number or sign off back to the sign-on screen, and shall reject any other action with 'Invalid key pressed. Please see below...'. *As built today:* When the administrator presses PF3 on the admin menu, the system shall end the admin menu and return to the sign-on screen (program 'COSGN00C'). Rules: AMS-BR-037.
- **AMS-REQ-F-035** (legacy interaction): The system shall let the administrator submit an option number or sign off back to the sign-on screen, and shall reject any other action with 'Invalid key pressed. Please see below...'. *As built today:* If the administrator presses any key other than Enter or PF3 on the redisplayed admin menu, then the system shall redisplay the admin menu with the message 'Invalid key pressed. Please see below...'. Rules: AMS-BR-038.
- **AMS-REQ-N-003** (business rule): The system shall give the administration functions only to users signed on as administrators (user type 'A'). *As built today:* The system shall display the admin menu options and transfer to the selected user-security or transaction-type program without checking that the signed-on user is an administrator, relying on sign-on sending only administrators (type 'A') to the admin menu. Rules: AMS-BR-039.

### Business rules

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

### Key entities

- COADM02Y (working storage)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSUSR01Y (working storage)

### Needs clarification

- SME-076: What should PF3 do on the administrator menu: go back to the previous screen, sign off, or something else? (Business analyst / application owner) On AMS-BR-033, AMS-BR-030, AMS-BR-032, AMS-BR-034, AMS-BR-035, AMS-BR-036, AMS-BR-038.
- SME-077: Should an administrator menu option that contains letters or other non-digit characters be rejected with the message 'Please enter a valid option number...'? (Business analyst) On AMS-BR-033, AMS-BR-030, AMS-BR-032, AMS-BR-034, AMS-BR-035, AMS-BR-036, AMS-BR-038.
- SME-078: Today an administrator menu option is marked 'not installed' by starting its program name with 'DUMMY'. Should the new system use a setting for each option that says whether it is installed instead? (Application architect) On AMS-BR-033, AMS-BR-030, AMS-BR-032, AMS-BR-034, AMS-BR-035, AMS-BR-036, AMS-BR-038.
- SME-079: Is access to the administrator menu and its functions restricted outside the application today (for example by mainframe security)? Or must the new administrator menu itself allow only administrator users in? (Security administrator) On AMS-BR-039.
- DEF-182: Is this intended? The Admin Menu does not re-check the user type, so any session reaching transaction CA00 with a session area (for example one built by another program) gets the user-administration functions; protection depends entirely on the sign-on routing. (Subject-matter expert) On AMS-BR-039.

### Decision table gaps

None.
