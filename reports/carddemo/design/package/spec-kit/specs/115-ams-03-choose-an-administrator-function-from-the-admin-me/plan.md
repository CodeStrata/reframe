# Implementation plan: Choose an administrator function from the admin menu (AMS-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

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

## Data model

- COADM02Y (working storage of COADM01C): see data-contracts.md.
- COCOM01Y (working storage of COADM01C): see data-contracts.md.
- COTTL01Y (working storage of COADM01C): see data-contracts.md.
- CSDAT01Y (working storage of COADM01C): see data-contracts.md.
- CSMSG01Y (working storage of COADM01C): see data-contracts.md.
- CSUSR01Y (working storage of COADM01C): see data-contracts.md.

## Design notes

- AMS-BR-032: Turn the admin option field into a two-digit number before checking it (trim it, pad with leading zeros) and show the result back in the field. A numeric input of up to two digits does the same job.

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

