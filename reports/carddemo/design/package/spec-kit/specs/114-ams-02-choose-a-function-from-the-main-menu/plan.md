# Implementation plan: Choose a function from the main menu (AMS-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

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

## Data model

- COCOM01Y (working storage of COMEN01C): see data-contracts.md.
- COMEN02Y (working storage of COMEN01C): see data-contracts.md.
- COTTL01Y (working storage of COMEN01C): see data-contracts.md.
- CSDAT01Y (working storage of COMEN01C): see data-contracts.md.
- CSMSG01Y (working storage of COMEN01C): see data-contracts.md.
- CSUSR01Y (working storage of COMEN01C): see data-contracts.md.

## Design notes

- AMS-BR-017: Treat the first request for the menu (arrival from sign-on or from a function) differently from a submitted form: on arrival, show the menu with no message and no input to check.
- AMS-BR-018: Handle a submitted menu form by its action: 'select' checks and dispatches the option, 'back/exit' goes to the sign-on screen, and any other action is rejected with the invalid-key message.
- AMS-BR-021: Turn the option field into a two-digit number before checking it (trim it, pad with leading zeros so '3' becomes '03') and show the result back in the field. A numeric input of up to two digits does the same job.
- AMS-BR-029: When no function is opened, keep the signed-on session and the menu as the current page, so the user's next action is handled by the main menu.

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

