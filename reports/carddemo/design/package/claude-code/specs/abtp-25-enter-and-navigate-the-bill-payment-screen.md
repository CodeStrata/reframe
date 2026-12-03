# Enter and navigate the bill payment screen (ABTP-C25)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk high

## Introduction

Lets a signed-in card holder open the bill payment screen. They can start with an empty screen or with an account they already picked elsewhere, which the screen fills in and looks up straight away. They can then go back, clear the screen or carry on. It must never be reachable without a valid session, and an unsupported key must not do anything.

**User story:** As a card holder using the online system, I want to open the bill payment screen, start from an account already chosen and move back or clear the screen, so that I can pay a bill without re-entering what I have already selected.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C25-N-01**: The system shall open bill payment ready for an account ID to be entered or, when an account was already chosen on the previous screen, shall fill in that account, show its balance and ask for confirmation without the user re-entering it. (restates ABTP-REQ-F-209, ABTP-REQ-F-210)
- **ABTP-C25-N-02**: The system shall let the user go back from bill payment to the screen they came from (or to the main menu when there is none) and clear the bill payment screen, and shall answer any other unsupported key with 'Invalid key pressed. Please see below...'. (restates ABTP-REQ-F-211, ABTP-REQ-F-212, ABTP-REQ-F-213)
- **ABTP-C25-N-03**: The system shall allow bill payment only within a signed-in session and send anyone without one to the sign-on screen. (restates ABTP-REQ-N-002)

## Requirements

### Requirement 1: ABTP-REQ-F-209 (formatting)

**Business need (ABTP-C25-N-01):** The system shall open bill payment ready for an account ID to be entered or, when an account was already chosen on the previous screen, shall fill in that account, show its balance and ask for confirmation without the user re-entering it.

**As built today:** When the bill payment function is first entered from another screen, the system shall clear the screen, place the cursor on the account ID and display the bill payment screen.

#### Acceptance criteria

1. When the bill payment function is first entered from another screen, the system shall clear the screen, place the cursor on the account ID and display the bill payment screen. (rules ABTP-BR-241)
2. GIVEN Arrived from: Main menu option 10 'Bill Payment' WHEN the Bill Payment function processes these inputs THEN An empty bill payment screen is shown with the cursor on Account ID (ABTP-C25-AC-01; ABTP-BR-241) *Legacy interaction: clear, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: ABTP-REQ-F-210 (legacy interaction)

**Business need (ABTP-C25-N-01):** The system shall open bill payment ready for an account ID to be entered or, when an account was already chosen on the previous screen, shall fill in that account, show its balance and ask for confirmation without the user re-entering it.

**As built today:** When the bill payment function is first entered with an account ID already chosen by the caller, the system shall fill in that account ID and process it as if Enter were pressed, showing its balance and asking for confirmation.

#### Acceptance criteria

1. When the bill payment function is first entered with an account ID already chosen by the caller, the system shall fill in that account ID and process it as if Enter were pressed, showing its balance and asking for confirmation. (rules ABTP-BR-242)

### Requirement 3: ABTP-REQ-F-211 (design note)

**Business need (ABTP-C25-N-02):** The system shall let the user go back from bill payment to the screen they came from (or to the main menu when there is none) and clear the bill payment screen, and shall answer any other unsupported key with 'Invalid key pressed. Please see below...'.

**As built today:** When the user presses PF3 on the bill payment screen, the system shall return to the program that called it, or to the main menu when no caller is recorded.

#### Acceptance criteria

1. When the user presses PF3 on the bill payment screen, the system shall return to the program that called it, or to the main menu when no caller is recorded. (rules ABTP-BR-243)
2. GIVEN Key: PF3; Calling program: COMEN01C WHEN the Bill Payment function processes these inputs THEN Control returns to the main menu (ABTP-C25-AC-02; ABTP-BR-243) *Legacy interaction: PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key: PF3; Calling program: (none) WHEN the Bill Payment function processes these inputs THEN Control goes to COMEN01C (ABTP-C25-AC-03; ABTP-BR-243) *Legacy interaction: PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: ABTP-REQ-F-212 (legacy interaction)

**Business need (ABTP-C25-N-02):** The system shall let the user go back from bill payment to the screen they came from (or to the main menu when there is none) and clear the bill payment screen, and shall answer any other unsupported key with 'Invalid key pressed. Please see below...'.

**As built today:** When the user presses PF4 on the bill payment screen, the system shall clear the screen.

#### Acceptance criteria

1. When the user presses PF4 on the bill payment screen, the system shall clear the screen. (rules ABTP-BR-244)

### Requirement 5: ABTP-REQ-F-213 (legacy interaction)

**Business need (ABTP-C25-N-02):** The system shall let the user go back from bill payment to the screen they came from (or to the main menu when there is none) and clear the bill payment screen, and shall answer any other unsupported key with 'Invalid key pressed. Please see below...'.

**As built today:** If any key other than Enter, PF3 or PF4 is pressed on the bill payment screen, then the system shall show 'Invalid key pressed. Please see below...'.

#### Acceptance criteria

1. If any key other than Enter, PF3 or PF4 is pressed on the bill payment screen, then the system shall show 'Invalid key pressed. Please see below...'. (rules ABTP-BR-244)

### Requirement 6: ABTP-REQ-N-002 (business rule)

**Business need (ABTP-C25-N-03):** The system shall allow bill payment only within a signed-in session and send anyone without one to the sign-on screen.

**As built today:** If the bill payment function is started without session data, then the system shall send the user to the sign-on screen.

#### Acceptance criteria

1. If the bill payment function is started without session data, then the system shall send the user to the sign-on screen. (rules ABTP-BR-245)
2. GIVEN Session data: none WHEN the Bill Payment function processes these inputs THEN The user is sent to sign-on COSGN00C (ABTP-C25-AC-04; ABTP-BR-245)

## Screens and components

### Pay bill (S-BILL-PAY)

Look up an account's current balance and pay it in full, confirmed in a dialog, with the resulting payment transaction shown and linked.

Prototype: `ui-reference/index.html#/S-BILL-PAY`. Replaces the legacy screens COBIL0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account ID | text | 11-digit account ID (prefilled when opened from Account view, and the balance is then shown at once) | Required: 'Acct ID can NOT be empty...' Must exist: 'Account ID NOT found...' |  | ABTP-REQ-F-209, ABTP-REQ-F-210 |
| Clear | button | Clears the account ID, balance and messages |  |  | ABTP-REQ-F-212, ABTP-REQ-F-213 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Signed in as | display | Signed-on user ID with a Sign out link; a screen opened without a session goes to sign-on |  |  | ABTP-REQ-N-002 |
| Main navigation | nav | Links to Account view, Account update, Bill payment, Transactions, Add transaction and Transaction reports; Back returns to the screen it came from or the home menu (replaces F3) |  |  | ABTP-REQ-F-211 |

Also in its journeys, with nothing of this capability: Transaction (S-TRANSACTION-VIEW).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- ABTP-BR-242 Show bill payment screen on first entry: session plumbing.
- ABTP-BR-244 Bill pay screen navigation and session entry rules: an unsupported key.

## Data models

#### CVACT01Y

File record of COBIL00C. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character |  |  |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters |  |  |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters |  |  |  |
| FILLER |  | X(178) | text, 178 characters |  |  |  |

#### CVACT03Y

File record of COBIL00C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVTRA05Y

File record of COBIL00C. Source: `app/cpy/CVTRA05Y.cpy`.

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

- COCOM01Y (working storage of COBIL00C): see data-contracts.md.
- COTTL01Y (working storage of COBIL00C): see data-contracts.md.
- CSDAT01Y (working storage of COBIL00C): see data-contracts.md.
- CSMSG01Y (working storage of COBIL00C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-241 | Show bill payment screen on first entry | formatting | WHEN the bill payment function is first entered from another screen, THE Bill Payment function SHALL clear the screen, place the cursor on the account ID and display the bill payment screen. | medium | app/cbl/COBIL00C.cbl:111-122, app/cbl/COBIL00C.cbl:154-244 |
| ABTP-BR-242 | Show bill payment screen on first entry | legacy interaction | WHEN the bill payment function is first entered with an account ID already chosen by the caller (CDEMO-CB00-TRN-SELECTED), THE Bill Payment function SHALL fill in that account ID and process it as if Enter were pressed, showing its balance and asking for confirmation. | medium | app/cbl/COBIL00C.cbl:111-122, app/cbl/COBIL00C.cbl:154-244 |
| ABTP-BR-243 | Bill pay screen navigation and session entry rules | design note | WHEN the user presses PF3 on the bill payment screen, THE Bill Payment function SHALL return to the program that called it, or to the main menu (COMEN01C) when no caller is recorded. | medium | app/cbl/COBIL00C.cbl:107-149, app/cbl/COBIL00C.cbl:273-284, app/cpy/CSMSG01Y.cpy:20-21 |
| ABTP-BR-244 | Bill pay screen navigation and session entry rules | legacy interaction | WHEN the user presses PF4, THE Bill Payment function SHALL clear the screen; WHEN any key other than Enter, PF3 or PF4 is pressed, it SHALL show 'Invalid key pressed. Please see below...'. | medium | app/cbl/COBIL00C.cbl:107-149, app/cbl/COBIL00C.cbl:273-284, app/cpy/CSMSG01Y.cpy:20-21 |
| ABTP-BR-245 | Bill pay screen navigation and session entry rules | business rule | WHEN the bill payment function is started without session data, THE Bill Payment function SHALL send the user to the sign-on screen (COSGN00C). | medium | app/cbl/COBIL00C.cbl:107-149, app/cbl/COBIL00C.cbl:273-284, app/cpy/CSMSG01Y.cpy:20-21 |

### Worked examples

- ABTP-BR-241: Arrived from = Main menu option 10 'Bill Payment' → An empty bill payment screen is shown with the cursor on Account ID
- ABTP-BR-242: Pre-selected account ID = 00000000001; Account balance = 250.00 → The screen shows the account, balance 250.00 and 'Confirm to make a bill payment...'
- ABTP-BR-243: Key = PF3; Calling program = COMEN01C → Control returns to the main menu
- ABTP-BR-243: Key = PF3; Calling program = (none) → Control goes to COMEN01C
- ABTP-BR-244: Key = PF5 → Message 'Invalid key pressed. Please see below...' is shown
- ABTP-BR-245: Session data = none → The user is sent to sign-on COSGN00C

## Decision tables

None.

## Design notes

- ABTP-BR-243: The session must record which screen opened bill payment, so that Back can return there. When the session has no calling screen, Back goes to the main menu.

## Open questions

- SME-082: For a bill payment, must the payment record and the reduction of the account balance succeed or fail together? Today the balance can be reduced even if the payment record was not written, and the payment record stays if the balance update fails. (Finance / accounting SME) On ABTP-BR-242.
- SME-083: Must the new system guarantee that two bill payments made at the same time never get the same transaction ID? Today the ID is the last ID plus one. (Architecture team) On ABTP-BR-242.
- SME-084: What type and length must a generated bill payment transaction ID have? (Data architecture team) On ABTP-BR-242.
- SME-085: If the bill payment record is written but saving the account balance then fails, what message should the operator see? (Business analyst) On ABTP-BR-242.
- SME-086: What should the bill payment screen do when it is opened without any data from the screen that called it? What should it do when the operator returns to it in a way the current rules do not cover? (Business analyst) On ABTP-BR-242.
- SME-087: Which data store holds bill payment transactions? (Data architecture team) On ABTP-BR-242.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).
