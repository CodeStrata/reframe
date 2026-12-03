# Implementation plan: Update a user's security record (USPM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### User details (S-USER-DETAIL)

Review one user, change their name, password or user type, or delete them, all in one place. This merges the legacy Update User and Delete User screens. The user ID is prefilled when the screen is opened from the Users table, and another user can be fetched by ID. Deleting asks for confirmation in a dialog that shows the user's details.

Prototype: `ui-reference/index.html#/S-USER-DETAIL`. Replaces the legacy screens COUSR2A, COUSR3A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| User ID | text | Prefilled and looked up automatically when opened from the Users table; can be changed to fetch another user | Required for find, save or delete: 'User ID can NOT be empty...'. Unknown ID: 'User ID NOT found...'; the profile fields stay blank and focus stays on User ID |  | USPM-REQ-F-048 |
| First name | text | Up to 20 characters | Required: 'First Name can NOT be empty...' |  | USPM-REQ-F-049 |
| Last name | text | Up to 20 characters | Required: 'Last Name can NOT be empty...' |  | USPM-REQ-F-050 |
| Password | password | Current password held masked and never revealed; type a new one to replace it (up to 8 characters) | Required: 'Password can NOT be empty...' |  | USPM-REQ-F-051 |
| User type | select | Admin (A) or Regular (U) | Required: 'User Type can NOT be empty...' |  | USPM-REQ-F-052 |
| Save | button | Checks User ID, First name, Last name, Password and User type, then writes only the fields that changed | If nothing changed: 'Please modify to update ...' |  | USPM-REQ-F-047, USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056 |
| Status | message | Success in green: 'User <id> has been updated ...'. Error summary with links to the fields. 'Unable to lookup User...' or 'Unable to Update User...' when the user store fails (response codes logged). 'User ID NOT found...' if the user vanished before the save | Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed |  | USPM-REQ-F-057, USPM-REQ-F-058 |

Also in its journeys, with nothing of this capability: Users (S-USER-LIST).

## Data model

#### CSUSR01Y

File record of COUSR02C. Source: `app/cpy/CSUSR01Y.cpy`.

Record `SEC-USER-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| SEC-USR-ID |  | X(08) | text, 8 characters |  |  |  |
| SEC-USR-FNAME |  | X(20) | text, 20 characters |  |  |  |
| SEC-USR-LNAME |  | X(20) | text, 20 characters |  |  |  |
| SEC-USR-PWD |  | X(08) | text, 8 characters |  |  |  |
| SEC-USR-TYPE |  | X(01) | text, 1 character |  |  |  |
| SEC-USR-FILLER |  | X(23) | text, 23 characters |  |  |  |

- COCOM01Y (working storage of COUSR02C): see data-contracts.md.
- COTTL01Y (working storage of COUSR02C): see data-contracts.md.
- CSDAT01Y (working storage of COUSR02C): see data-contracts.md.
- CSMSG01Y (working storage of COUSR02C): see data-contracts.md.

## Design notes

None.

## Decision tables

#### Update User save

| User ID | First Name | Last Name | Password | User Type | Any field changed | Rewrite result | Result | Rule |
|---|---|---|---|---|---|---|---|---|
| blank | any | any | any | any | - | - | 'User ID can NOT be empty...'; not saved | USPM-BR-051 |
| entered | blank | any | any | any | - | - | 'First Name can NOT be empty...'; not saved | USPM-BR-052 |
| entered | entered | blank | any | any | - | - | 'Last Name can NOT be empty...'; not saved | USPM-BR-053 |
| entered | entered | entered | blank | any | - | - | 'Password can NOT be empty...'; not saved | USPM-BR-054 |
| entered | entered | entered | entered | blank | - | - | 'User Type can NOT be empty...'; not saved | USPM-BR-055 |
| entered | entered | entered | entered | entered | no | - | Not written; 'Please modify to update ...' in red | USPM-BR-058 |
| entered | entered | entered | entered | entered | yes | success | USRSEC rewritten; 'User <id> has been updated ...' in green | USPM-BR-059 |
| entered | entered | entered | entered | entered | yes | not found | 'User ID NOT found...' | USPM-BR-060 |
| entered | entered | entered | entered | entered | yes | other failure | 'Unable to Update User...'; response codes logged | USPM-BR-060 |
| entered | entered | entered | entered | entered | - | read for update fails | **Gap:** No rule says what is shown when reading the stored user record for update (before comparing fields) fails. | |
| entered | entered | entered | entered | entered | any | any (PF3 save-and-exit) | **Gap:** R47 names PF3 as save-and-exit, but no rule says where PF3 takes the administrator after the save, or whether it exits when the save is rejected. | |

