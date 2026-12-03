# Enter and leave the Transaction Add screen (TIRC-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Transaction Inquiry Reporting and Consolidation · runs as online · risk high

## Introduction

Signed-on users open the Transaction Add screen to an empty form and leave it back to where they came from. Only signed-on users may reach the screen.

**User story:** As a signed-on user, I want to open the Transaction Add screen and move back to where I came from, so that I can add transactions within a signed-on session.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C11-N-01**: The system shall let only signed-on users add transactions, sending anyone else to sign on. (restates TIRC-REQ-F-118)
- **TIRC-C11-N-02**: The system shall open the Transaction Add screen with an empty form ready for the account ID. (restates TIRC-REQ-F-119)
- **TIRC-C11-N-03**: The system shall return the user to the screen they came from, or the main menu, when they leave, and shall answer unsupported keys with 'Invalid key pressed. Please see below...'. (restates TIRC-REQ-F-120, TIRC-REQ-F-121)

## Requirements

### Requirement 1: TIRC-REQ-F-118 (business rule)

**Business need (TIRC-C11-N-01):** The system shall let only signed-on users add transactions, sending anyone else to sign on.

**As built today:** When the Transaction Add program is started without any session data, the system shall transfer to the sign-on screen (COSGN00C).

#### Acceptance criteria

1. When the Transaction Add program is started without any session data, the system shall transfer to the sign-on screen (COSGN00C). (rules TIRC-BR-117)
2. GIVEN Session data: none (transaction CT02 typed directly) WHEN the Transaction Add screen processes these inputs THEN Control passes to sign-on COSGN00C (TIRC-C11-AC-01; TIRC-BR-117)

### Requirement 2: TIRC-REQ-F-119 (formatting)

**Business need (TIRC-C11-N-02):** The system shall open the Transaction Add screen with an empty form ready for the account ID.

**As built today:** When the Transaction Add screen is opened from another screen, the system shall display an empty entry screen with the cursor on the account ID.

#### Acceptance criteria

1. When the Transaction Add screen is opened from another screen, the system shall display an empty entry screen with the cursor on the account ID. (rules TIRC-BR-118)
2. GIVEN Menu option: 8 'Transaction Add' WHEN the Transaction Add screen processes these inputs THEN An empty Transaction Add screen is shown with the cursor on Account ID (TIRC-C11-AC-02; TIRC-BR-118) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TIRC-REQ-F-120 (legacy interaction)

**Business need (TIRC-C11-N-03):** The system shall return the user to the screen they came from, or the main menu, when they leave, and shall answer unsupported keys with 'Invalid key pressed. Please see below...'.

**As built today:** When the user presses PF3 on the Transaction Add screen, the system shall transfer to the program that called it, or to the main menu (COMEN01C) when no calling program is recorded, passing itself (COTRN02C, transaction CT02) as the origin.

#### Acceptance criteria

1. When the user presses PF3 on the Transaction Add screen, the system shall transfer to the program that called it, or to the main menu (COMEN01C) when no calling program is recorded, passing itself (COTRN02C, transaction CT02) as the origin. (rules TIRC-BR-119)

### Requirement 4: TIRC-REQ-F-121 (legacy interaction)

**Business need (TIRC-C11-N-03):** The system shall return the user to the screen they came from, or the main menu, when they leave, and shall answer unsupported keys with 'Invalid key pressed. Please see below...'.

**As built today:** If the user presses a key other than Enter, PF3, PF4 or PF5 on the Transaction Add screen, then the system shall redisplay the screen with 'Invalid key pressed. Please see below...'.

#### Acceptance criteria

1. If the user presses a key other than Enter, PF3, PF4 or PF5 on the Transaction Add screen, then the system shall redisplay the screen with 'Invalid key pressed. Please see below...'. (rules TIRC-BR-120)

## Screens and components

### Add transaction (S-TRANSACTION-ADD)

Key in a new transaction for an account or card, have every field checked, confirm it and record it; can start from a copy of the last transaction.

Prototype: `ui-reference/index.html#/S-TRANSACTION-ADD`. Replaces the legacy screens COTRN2A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account ID | text | 11-digit account ID; the card number is filled in from it | Enter an account ID or a card number: 'Account or Card Number must be entered...'. Digits only: 'Account ID must be Numeric...'. Must exist: 'Account ID NOT found...' |  |  |
| Result | message | Success (green, icon and text): 'Transaction added successfully. Your Tran ID is <id>.' Failure: 'Unable to lookup Acct in XREF AIX file...', 'Tran ID already exist...' or 'Unable to Add Transaction...'. Other keys do nothing (no 'Invalid key pressed' message) |  |  |  |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Signed in as | display | Signed-on user ID with a Sign out link; a screen opened without a session goes to sign-on |  |  |  |
| Main navigation | nav | Links to Account view, Account update, Bill payment, Transactions, Add transaction and Transaction reports; Back returns to the screen it came from or the home menu (replaces F3) |  |  |  |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TIRC-BR-119 Screen navigation and session entry rules: an exit key, session plumbing.
- TIRC-BR-120 Screen navigation and session entry rules: an unsupported key.

## Data models

#### CVACT03Y

File record of COTRN02C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVTRA05Y

File record of COTRN02C. Source: `app/cpy/CVTRA05Y.cpy`.

Record `TRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-ID |  | X(16) | text, 16 characters |  |  |  |
| TRAN-TYPE-CD |  | X(02) | text, 2 characters |  |  |  |
| TRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) |  |  |  |
| TRAN-SOURCE |  | X(10) | text, 10 characters |  |  |  |
| TRAN-DESC |  | X(100) | text, 100 characters |  |  |  |
| TRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) |  |  |  |
| TRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| TRAN-MERCHANT-NAME |  | X(50) | text, 50 characters |  |  |  |
| TRAN-MERCHANT-CITY |  | X(50) | text, 50 characters |  |  |  |
| TRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters |  |  |  |
| TRAN-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| TRAN-ORIG-TS |  | X(26) | text, 26 characters |  |  |  |
| TRAN-PROC-TS |  | X(26) | text, 26 characters |  |  |  |
| FILLER |  | X(20) | text, 20 characters |  |  |  |

- COCOM01Y (working storage of COTRN02C): see data-contracts.md.
- COTTL01Y (working storage of COTRN02C): see data-contracts.md.
- CSDAT01Y (working storage of COTRN02C): see data-contracts.md.
- CSMSG01Y (working storage of COTRN02C): see data-contracts.md.
- CVACT01Y (working storage of COTRN02C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TIRC-BR-117 | Screen navigation and session entry rules | business rule | WHEN the Transaction Add program is started without any session data, THE Transaction Add screen SHALL transfer to the sign-on screen (COSGN00C). | medium | app/cbl/COTRN02C.cbl:115-159, app/cbl/COTRN02C.cbl:500-511, app/cpy/CSMSG01Y.cpy:20-21 |
| TIRC-BR-118 | Handle first entry and prefill card | formatting | WHEN the Transaction Add screen is opened from another screen, THE Transaction Add screen SHALL display an empty entry screen with the cursor on the account ID. | medium | app/cbl/COTRN02C.cbl:115-130, app/cbl/COTRN02C.cbl:71-80, app/cbl/COMEN01C.cbl:183-187 |
| TIRC-BR-119 | Screen navigation and session entry rules | legacy interaction | WHEN the user presses PF3 on the Transaction Add screen, THE Transaction Add screen SHALL transfer to the program that called it, or to the main menu (COMEN01C) when no calling program is recorded, passing itself (COTRN02C, transaction CT02) as the origin. | medium | app/cbl/COTRN02C.cbl:115-159, app/cbl/COTRN02C.cbl:500-511, app/cpy/CSMSG01Y.cpy:20-21 |
| TIRC-BR-120 | Screen navigation and session entry rules | legacy interaction | WHEN the user presses a key other than Enter, PF3, PF4 or PF5 on the Transaction Add screen, THE Transaction Add screen SHALL redisplay with 'Invalid key pressed. Please see below...'. | medium | app/cbl/COTRN02C.cbl:115-159, app/cbl/COTRN02C.cbl:500-511, app/cpy/CSMSG01Y.cpy:20-21 |

### Worked examples

- TIRC-BR-117: Session data = none (transaction CT02 typed directly) → Control passes to sign-on COSGN00C
- TIRC-BR-118: Menu option = 8 'Transaction Add' → An empty Transaction Add screen is shown with the cursor on Account ID
- TIRC-BR-119: Key pressed = PF3; Calling program = COMEN01C → Control passes to COMEN01C with origin COTRN02C
- TIRC-BR-119: Key pressed = PF3; Calling program = blank → Control passes to COMEN01C
- TIRC-BR-120: Key pressed = PF7 → Screen redisplayed with 'Invalid key pressed. Please see below...'

## Decision tables

#### Transaction Add key handling

| Key pressed | Calling program recorded | Transaction Add response | Rule |
|---|---|---|---|
| Enter | any | Validate the entry (account/card, then detail fields) |  |
| PF3 | yes | Transfer to the calling program, passing COTRN02C / CT02 as origin | TIRC-BR-119 |
| PF3 | no | Transfer to the main menu (COMEN01C), passing COTRN02C / CT02 as origin | TIRC-BR-119 |
| any other key than Enter, PF3, PF4, PF5 | any | Redisplay with 'Invalid key pressed. Please see below...' | TIRC-BR-120 |
| PF4 | any | **Gap:** PF4 is accepted as a valid key but no rule says what it does on the Transaction Add screen. | |
| PF5 | any | **Gap:** PF5 is accepted as a valid key but no rule says what it does on the Transaction Add screen. | |


## Design notes

None.

## Open questions

- SME-168: On the add-transaction screen, what should the exit key (PF3) do? (Business analyst) On TIRC-BR-118.
- SME-169: On the add-transaction screen, what should happen when someone opens it directly, with no information passed in from a previous screen? (Business analyst) On TIRC-BR-118.
- SME-174: When the add-transaction screen first opens, the selected transaction ID is put into the Card Number field. Is that meant to pre-fill a card number, or is it a defect? (Card operations SME) On TIRC-BR-120.
- DEF-128: Is this intended? The program fills in the card number from a pre-selected value and processes the entry at once, but no program in the source passes that value, so this path cannot run. (Subject-matter expert) On TIRC-BR-118.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (2 in all).
