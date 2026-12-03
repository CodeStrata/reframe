# Implementation plan: View a transaction's details (TIRC-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Transaction (S-TRANSACTION-VIEW)

Show one transaction in full, including card and merchant, opened from the list, from a payment, or by typing its ID.

Prototype: `ui-reference/index.html#/S-TRANSACTION-VIEW`. Replaces the legacy screens COTRN1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Transaction ID | search | Transaction ID; prefilled and looked up when opened from the list or a payment | Required: 'Tran ID can NOT be empty...' Must exist: 'Transaction ID NOT found...' |  | TIRC-REQ-F-077, TIRC-REQ-F-079, TIRC-REQ-F-081 |
| Show transaction | button |  |  |  | TIRC-REQ-F-078, TIRC-REQ-F-080, TIRC-REQ-N-002 |
| Clear | button | Blanks the ID, details and message |  |  | TIRC-REQ-F-076, TIRC-REQ-F-086 |
| Back to transactions | link |  |  | S-TRANSACTION-LIST | TIRC-REQ-F-087 |
| Message | message | 'Unable to lookup Transaction...' when the file cannot be read; other keys do nothing (no 'Invalid key pressed' message) |  |  | TIRC-REQ-F-082, TIRC-REQ-F-088 |
| Transaction ID | display |  |  |  | TIRC-REQ-F-083 |
| Amount | display | Signed amount with 2 decimals |  |  | TIRC-REQ-F-084 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Signed in as | display | Signed-on user ID with a Sign out link; a screen opened without a session goes to sign-on |  |  | TIRC-REQ-N-002 |
| Main navigation | nav | Links to Account view, Account update, Bill payment, Transactions, Add transaction and Transaction reports; Back returns to the screen it came from or the home menu (replaces F3) |  |  |  |

Also in its journeys, with nothing of this capability: Transactions (S-TRANSACTION-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TIRC-BR-073 Show transaction view on first entry: session plumbing.
- TIRC-BR-082 Route user action by pressed key: an exit key, session plumbing.
- TIRC-BR-084 Route user action by pressed key: an exit key.
- TIRC-BR-085 Reject invalid key press: an unsupported key.

## Data model

#### CVTRA05Y

File record of COTRN01C. Source: `app/cpy/CVTRA05Y.cpy`.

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

- COCOM01Y (working storage of COTRN01C): see data-contracts.md.
- COTTL01Y (working storage of COTRN01C): see data-contracts.md.
- CSDAT01Y (working storage of COTRN01C): see data-contracts.md.
- CSMSG01Y (working storage of COTRN01C): see data-contracts.md.

## Design notes

- TIRC-BR-077: Get the transaction by its primary key (transaction ID) with a single read-only lookup, and clear the previous result before showing the new one.
- TIRC-BR-086: Read the transaction without any lock. The legacy update lock is never used to change the record, so a plain read-only query is enough.
- TIRC-BR-087: Keep the user's session (signed-on user, calling screen, selected transaction) between requests, so each interaction returns to the same view.

## Decision tables

#### View Transaction key handling

| Key pressed | Calling program recorded | View Transaction response | Rule |
|---|---|---|---|
| Enter | any | Look up and show the transaction whose ID is entered | TIRC-BR-075 |
| PF3 | yes | Return to the program that opened the screen | TIRC-BR-082 |
| PF3 | no | Return to the main menu (COMEN01C) | TIRC-BR-082 |
| PF4 | any | Blank Tran ID, details and message; cursor on Tran ID | TIRC-BR-083 |
| PF5 | any | Go to the transaction list (COTRN00C) | TIRC-BR-084 |
| any other key | any | Show the screen again with 'Invalid key pressed. Please see below...' | TIRC-BR-085 |

#### Transaction lookup outcome

| Tran ID entered | Transaction file read result | View Transaction result | Rule |
|---|---|---|---|
| blank | not read | Show 'Tran ID can NOT be empty...', cursor on Tran ID, nothing looked up | TIRC-BR-076 |
| entered | not found | Show 'Transaction ID NOT found...', cursor on Tran ID, no details | TIRC-BR-078 |
| entered | other failure | Show 'Unable to lookup Transaction...', cursor on Tran ID; log response and reason codes | TIRC-BR-079 |
| entered | found | Show the transaction details | TIRC-BR-080 |

