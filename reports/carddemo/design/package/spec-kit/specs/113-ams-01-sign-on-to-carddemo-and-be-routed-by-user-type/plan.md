# Implementation plan: Sign on to CardDemo and be routed by user type (AMS-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online and scheduled job.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Sign in to CardDemo (S-SIGN-ON)

Sign in with User ID and Password. After sign-in, administrators go to Administration and everyone else goes to Home. The date, time and titles come from the shared S-APP-SHELL header.

Prototype: `ui-reference/index.html#/S-SIGN-ON`. Replaces the legacy screens COSGN0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Sign in | form | User ID and Password, submitted together with Enter or the Sign in button. Opens empty, with no message and focus on User ID. |  |  | AMS-REQ-F-001, AMS-REQ-F-002, AMS-REQ-F-014 |
| User ID | text | User ID, up to 8 characters. Focused when the page opens. Not case-sensitive: it is upper-cased before it is checked. | Required. If blank: 'Please enter User ID ...', focus returns to User ID and the user is not looked up. If no user has this ID: 'User not found. Try again ...' and focus returns to User ID. |  | AMS-REQ-F-001, AMS-REQ-F-003, AMS-REQ-F-005, AMS-REQ-F-008 |
| Password | password | Password, up to 8 characters, hidden as typed. Not case-sensitive: it is upper-cased before it is checked. | Required when a User ID is given. If blank: 'Please enter Password ...', focus moves to Password and the user is not looked up. If it does not match the stored password: 'Wrong Password. Try again ...' and focus moves to Password. |  | AMS-REQ-F-004, AMS-REQ-F-005, AMS-REQ-F-007 |
| Sign in | button | Checks the credentials. On success, records the User ID and user type in the session, then opens Administration (S-ADMIN-HOME) for type 'A' users and Home for everyone else. |  | S-HOME | AMS-REQ-F-002, AMS-REQ-F-006, AMS-REQ-F-010, AMS-REQ-F-011 |
| Sign-in problem | message | Error above the form, announced to screen readers and linked to the field to fix: 'Please enter User ID ...', 'Please enter Password ...', 'Wrong Password. Try again ...', 'User not found. Try again ...', 'Unable to verify the User ...' (try again, and contact support if it keeps happening; focus goes to User ID), or 'Invalid key pressed. Please see below...' for an unsupported shortcut. | Shows the message of the sign-in check that failed. Empty when the page first opens. |  | AMS-REQ-F-003, AMS-REQ-F-004, AMS-REQ-F-007, AMS-REQ-F-008, AMS-REQ-F-009, AMS-REQ-F-013 |
| Exit CardDemo | button | Clears the form and shows 'Thank you for using CardDemo application...' |  |  | AMS-REQ-F-012 |

Also in its journeys, with nothing of this capability: Home (S-HOME), Administration (S-ADMIN-HOME).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- AMS-BR-014 Reject unsupported key with message: an unsupported key.

## Data model

#### CSUSR01Y

File record of COSGN00C. Source: `app/cpy/CSUSR01Y.cpy`.

Record `SEC-USER-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| SEC-USR-ID |  | X(08) | text, 8 characters |  |  |  |
| SEC-USR-FNAME |  | X(20) | text, 20 characters |  |  |  |
| SEC-USR-LNAME |  | X(20) | text, 20 characters |  |  |  |
| SEC-USR-PWD |  | X(08) | text, 8 characters |  |  |  |
| SEC-USR-TYPE |  | X(01) | text, 1 character |  |  |  |
| SEC-USR-FILLER |  | X(23) | text, 23 characters |  |  |  |

- COCOM01Y (working storage of COSGN00C): see data-contracts.md.
- COTTL01Y (working storage of COSGN00C): see data-contracts.md.
- CSDAT01Y (working storage of COSGN00C): see data-contracts.md.
- CSMSG01Y (working storage of COSGN00C): see data-contracts.md.

## Design notes

- AMS-BR-015: The sign-on page stays open and accepts the next submission until the user signs on or leaves. Each submission is handled as its own request, and the only thing kept between requests is the session (no state on the server per screen).

## Decision tables

#### Sign-on credential check outcome

| User ID entered | Password entered | User security record lookup | Password matches stored password | Sign-on result | Rule |
|---|---|---|---|---|---|
| No | - | Not performed | - | Redisplay with 'Please enter User ID ...', cursor on User ID | AMS-BR-003 |
| Yes | No | Not performed | - | Redisplay with 'Please enter Password ...', cursor on Password | AMS-BR-004 |
| Yes | Yes | User not found | - | Redisplay with 'User not found. Try again ...', cursor on User ID | AMS-BR-009 |
| Yes | Yes | Read failed (other than not found) | - | Redisplay with 'Unable to verify the User ...', cursor on User ID | AMS-BR-010 |
| Yes | Yes | User found | No | Redisplay with 'Wrong Password. Try again ...', cursor on Password | AMS-BR-008 |
| Yes | Yes | User found | Yes | Record session (CC00, COSGN00C, User ID, user type, context 0) and go to the user's menu | AMS-BR-007 |

#### Sign-on screen key handling

| Key pressed on sign-on screen | Sign-on action | Rule |
|---|---|---|
| Enter | Check the entered User ID and Password | AMS-BR-002 |
| PF3 | Clear screen, show 'Thank you for using CardDemo application...' and end the transaction | AMS-BR-013 |
| Any other key | Redisplay with 'Invalid key pressed. Please see below...' | AMS-BR-014 |

