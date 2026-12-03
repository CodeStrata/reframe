# Implementation plan: Add a new user (USPM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Add user (S-USER-ADD)

Create a new user with a name, user ID, password and user type so they can sign in. Fields are in the legacy order and every missing field is flagged inline. Focus moves to the first problem, checked in the order First name, Last name, User ID, Password, User type.

Prototype: `ui-reference/index.html#/S-USER-ADD`. Replaces the legacy screens COUSR1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| New user | form | Opens blank with focus on First name |  |  | USPM-REQ-F-026, USPM-REQ-F-030 |
| First name | text | Up to 20 characters | Required: 'First Name can NOT be empty...' |  | USPM-REQ-F-031 |
| Last name | text | Up to 20 characters | Required: 'Last Name can NOT be empty...' |  | USPM-REQ-F-032 |
| User ID | text | Up to 8 characters; the sign-in ID | Required: 'User ID can NOT be empty...'. Must be new: 'User ID already exist...' with focus on User ID |  | USPM-REQ-F-033, USPM-REQ-F-038 |
| Password | password | Up to 8 characters, masked, with a show/hide toggle | Required: 'Password can NOT be empty...' |  | USPM-REQ-F-034 |
| User type | select | Admin (A) or Regular (U); no default | Required: 'User Type can NOT be empty...' |  | USPM-REQ-F-035 |
| Add user | button | Saves the user. On success the form clears and focus returns to First name, ready for the next user |  |  | USPM-REQ-F-036, USPM-REQ-F-037 |
| Clear form | button |  |  |  | USPM-REQ-F-028 |
| Cancel | link | Leaves without saving |  | S-USER-LIST | USPM-REQ-F-027 |
| Status | message | Success in green: 'User <id> has been added ...'. Error summary listing each field to fix, with links to the fields. 'Unable to Add User...' if the save fails | Keys other than the listed shortcuts are ignored and nothing is saved, so 'Invalid key pressed. Please see below...' is not needed |  | USPM-REQ-F-029, USPM-REQ-F-039 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Admin home | link |  |  |  | USPM-REQ-F-027 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- USPM-BR-030 Add User screen navigation and access lifecycle: an exit key.
- USPM-BR-032 Add User screen navigation and access lifecycle: an unsupported key.

## Data model

#### CSUSR01Y

File record of COUSR01C. Source: `app/cpy/CSUSR01Y.cpy`.

Record `SEC-USER-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| SEC-USR-ID |  | X(08) | text, 8 characters |  |  |  |
| SEC-USR-FNAME |  | X(20) | text, 20 characters |  |  |  |
| SEC-USR-LNAME |  | X(20) | text, 20 characters |  |  |  |
| SEC-USR-PWD |  | X(08) | text, 8 characters |  |  |  |
| SEC-USR-TYPE |  | X(01) | text, 1 character |  |  |  |
| SEC-USR-FILLER |  | X(23) | text, 23 characters |  |  |  |

- COCOM01Y (working storage of COUSR01C): see data-contracts.md.
- COTTL01Y (working storage of COUSR01C): see data-contracts.md.
- CSDAT01Y (working storage of COUSR01C): see data-contracts.md.
- CSMSG01Y (working storage of COUSR01C): see data-contracts.md.

## Design notes

None.

## Decision tables

#### Add User on Enter

| First Name | Last Name | User ID | Password | User Type | Write result | Result | Rule |
|---|---|---|---|---|---|---|---|
| blank | any | any | any | any | - | 'First Name can NOT be empty...'; not saved | USPM-BR-034 |
| entered | blank | any | any | any | - | 'Last Name can NOT be empty...'; not saved | USPM-BR-035 |
| entered | entered | blank | any | any | - | 'User ID can NOT be empty...'; not saved | USPM-BR-036 |
| entered | entered | entered | blank | any | - | 'Password can NOT be empty...'; not saved | USPM-BR-037 |
| entered | entered | entered | entered | blank | - | 'User Type can NOT be empty...'; not saved | USPM-BR-038 |
| entered | entered | entered | entered | entered | success | User written to USRSEC; fields cleared; green 'User <id> has been added ...' | USPM-BR-040 |
| entered | entered | entered | entered | entered | User ID already exists | Not saved; 'User ID already exist...' | USPM-BR-041 |
| entered | entered | entered | entered | entered | other failure | 'Unable to Add User...' | USPM-BR-042 |
| entered | entered | entered | entered | entered (any value) | - | **Gap:** No rule restricts which User Type values are accepted; any non-blank value is saved as the user's role. | |

