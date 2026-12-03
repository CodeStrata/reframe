# Design: View a transaction's details (TIRC-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Signed-on users look up a single transaction by its ID and see its full details, including amount, card and merchant. A transaction picked on the list opens directly. The screen must show exactly the transaction asked for, with its amount signed and to two decimals, and must say clearly when the ID is empty or not found.

Runs as online. Journeys: J04.

## Screens and components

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

## Data models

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

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TIRC-BR-072 | View screen entry: sign-on guard and automatic lookup of a transaction picked from the list | business rule | WHEN the View Transaction program starts without any session data, THE system SHALL transfer to the sign-on program (COSGN00C). | high | app/cbl/COTRN01C.cbl:86-109, app/cbl/COTRN01C.cbl:136-139, app/cbl/COTRN00C.cbl:183-195 |
| TIRC-BR-073 | Show transaction view on first entry | legacy interaction | WHEN the View Transaction screen is opened for the first time in a visit, THE screen SHALL clear the message and all fields, place the cursor on the Tran ID field and show the screen. | high | app/cbl/COTRN01C.cbl:86-109, app/cbl/COTRN01C.cbl:136-139, app/cbl/COTRN00C.cbl:183-195 |
| TIRC-BR-074 | Show transaction view on first entry | business rule | WHEN the View Transaction screen is opened for the first time with a transaction already selected (for example with 'S' on the transaction list), THE screen SHALL put that ID in the Tran ID field and look it up and show it automatically. | high | app/cbl/COTRN01C.cbl:86-109, app/cbl/COTRN01C.cbl:136-139, app/cbl/COTRN00C.cbl:183-195 |
| TIRC-BR-075 | Route user action by pressed key | business rule | WHEN the user presses Enter on the View Transaction screen, THE screen SHALL look up and show the transaction whose ID is entered. | high | app/cbl/COTRN01C.cbl:110-133, app/cbl/COTRN01C.cbl:197-208, app/cbl/COTRN01C.cbl:301-326, app/cpy/CSMSG01Y.cpy:20-21 |
| TIRC-BR-076 | Require non-empty transaction ID | business rule | WHEN the user asks to view a transaction with the Tran ID left blank, THE View Transaction screen SHALL show 'Tran ID can NOT be empty...', put the cursor on the Tran ID field and not look anything up. | high | app/cbl/COTRN01C.cbl:144-192, app/cbl/COTRN01C.cbl:267-296 |
| TIRC-BR-077 | Look up transaction by ID | design note | WHEN a Tran ID is entered, THE View Transaction screen SHALL clear the previously shown transaction details and read the transaction file (TRANSACT) for that exact ID. | high | app/cbl/COTRN01C.cbl:144-192, app/cbl/COTRN01C.cbl:267-296 |
| TIRC-BR-078 | Report transaction not found | business rule | WHEN no transaction exists with the entered Tran ID, THE View Transaction screen SHALL show 'Transaction ID NOT found...' with the cursor on the Tran ID field and no details. | high | app/cbl/COTRN01C.cbl:144-192, app/cbl/COTRN01C.cbl:267-296 |
| TIRC-BR-079 | Transaction ID is required and must exist before details are shown | error handling | WHEN reading the transaction fails for any reason other than not found, THE View Transaction screen SHALL show 'Unable to lookup Transaction...' with the cursor on the Tran ID field, and write the response and reason codes to the system log. | high | app/cbl/COTRN01C.cbl:144-192, app/cbl/COTRN01C.cbl:267-296 |
| TIRC-BR-080 | Display retrieved transaction details | formatting | WHEN the transaction is found, THE View Transaction screen SHALL show its transaction ID, card number, type code, category code, source, amount, description, original and processed timestamps, and merchant ID, name, city and ZIP. | high | app/cbl/COTRN01C.cbl:144-192, app/cbl/COTRN01C.cbl:267-296 |
| TIRC-BR-081 | Transaction amount display format | formatting | THE View Transaction screen SHALL show the amount with a leading sign, 8 digits before the decimal point (leading zeros kept) and 2 decimals. | medium | app/cbl/COTRN01C.cbl:49, app/cbl/COTRN01C.cbl:177, app/cbl/COTRN01C.cbl:183, app/cpy/CVTRA05Y.cpy:10 |
| TIRC-BR-082 | Route user action by pressed key | legacy interaction | WHEN the user presses PF3 on the View Transaction screen, THE system SHALL return to the program that opened the screen, or to the main menu (COMEN01C) if no calling program is recorded. | high | app/cbl/COTRN01C.cbl:110-133, app/cbl/COTRN01C.cbl:197-208, app/cbl/COTRN01C.cbl:301-326, app/cpy/CSMSG01Y.cpy:20-21 |
| TIRC-BR-083 | Route user action by pressed key | formatting | WHEN the user presses PF4 on the View Transaction screen, THE screen SHALL blank the Tran ID, all transaction details and the message, and show the empty screen with the cursor on the Tran ID field. | high | app/cbl/COTRN01C.cbl:110-133, app/cbl/COTRN01C.cbl:197-208, app/cbl/COTRN01C.cbl:301-326, app/cpy/CSMSG01Y.cpy:20-21 |
| TIRC-BR-084 | Route user action by pressed key | legacy interaction | WHEN the user presses PF5 on the View Transaction screen, THE system SHALL go to the transaction list (COTRN00C). | high | app/cbl/COTRN01C.cbl:110-133, app/cbl/COTRN01C.cbl:197-208, app/cbl/COTRN01C.cbl:301-326, app/cpy/CSMSG01Y.cpy:20-21 |
| TIRC-BR-085 | Reject invalid key press | legacy interaction | WHEN the user presses any key other than Enter, PF3, PF4 or PF5, THE View Transaction screen SHALL be shown again with the message 'Invalid key pressed. Please see below...'. | high | app/cbl/COTRN01C.cbl:110-133, app/cbl/COTRN01C.cbl:197-208, app/cbl/COTRN01C.cbl:301-326, app/cpy/CSMSG01Y.cpy:20-21 |
| TIRC-BR-086 | View-only screen reads the transaction with an update lock | design note | WHEN a transaction is looked up on the View Transaction screen, THE system SHALL read it from the transaction file with an update lock that it never uses to change the record, holding the lock until the interaction ends. | medium | app/cbl/COTRN01C.cbl:269-278, app/cbl/COTRN01C.cbl:136-139 |
| TIRC-BR-087 | View screen entry: sign-on guard and automatic lookup of a transaction picked from the list | design note | THE View Transaction program SHALL end each interaction by keeping the session data and waiting for the user's next key under transaction CT01. | high | app/cbl/COTRN01C.cbl:86-109, app/cbl/COTRN01C.cbl:136-139, app/cbl/COTRN00C.cbl:183-195 |

### Worked examples

- TIRC-BR-072: Session data = none (transaction CT01 typed directly) → The sign-on screen COSGN00C is shown
- TIRC-BR-073: Opened from = main menu option 7; Selected transaction = (blank) → An empty View Transaction screen is shown
- TIRC-BR-074: Selected transaction = 0000000000000123 → Transaction 0000000000000123 is shown without the user pressing Enter
- TIRC-BR-074: Selected transaction = 0000000000009999 (not on file) → Message 'Transaction ID NOT found...' is shown
- TIRC-BR-075: Key = Enter; Tran ID = 0000000000000123 → Transaction 0000000000000123 is looked up and shown
- TIRC-BR-076: Tran ID = (blank); Key = Enter → Message 'Tran ID can NOT be empty...' is shown; no transaction is read
- TIRC-BR-077: Tran ID = 0000000000000123 → Old details are blanked and transaction 0000000000000123 is read from TRANSACT
- TIRC-BR-078: Tran ID = 0000000000009999; On file = no → Message 'Transaction ID NOT found...' is shown
- TIRC-BR-079: Tran ID = 0000000000000123; File read result = file not open → Message 'Unable to lookup Transaction...' is shown and 'RESP:… REAS:…' is logged
- TIRC-BR-082: Key = PF3; Opened from = COTRN00C → Control returns to the transaction list COTRN00C
- TIRC-BR-082: Key = PF3; Opened from = (none) → Control goes to the main menu COMEN01C
- TIRC-BR-083: Key = PF4; Screen = showing transaction 0000000000000123 → An empty View Transaction screen is shown
- TIRC-BR-084: Key = PF5 → The transaction list screen COTRN00C is shown
- TIRC-BR-085: Key = PF7 → Message 'Invalid key pressed. Please see below...' is shown
- TIRC-BR-086: Tran ID = 0000000000000123 → The record is read for update, nothing is rewritten, and the lock is released when the screen is sent and the task ends
- TIRC-BR-087: Screen = shown → The next key press restarts the program under CT01 with the same session data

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


## Design notes

- TIRC-BR-077: Get the transaction by its primary key (transaction ID) with a single read-only lookup, and clear the previous result before showing the new one.
- TIRC-BR-086: Read the transaction without any lock. The legacy update lock is never used to change the record, so a plain read-only query is enough.
- TIRC-BR-087: Keep the user's session (signed-on user, calling screen, selected transaction) between requests, so each interaction returns to the same view.

## Open questions

- SME-164: The view-transaction screen only displays a transaction, yet it locks the record for update while reading it. Is that lock deliberate (for example, to stop changes while someone is viewing it), or can the new system read the record without a lock? (Application architect) On TIRC-BR-086, TIRC-BR-076, TIRC-BR-077, TIRC-BR-078, TIRC-BR-080, TIRC-BR-084, TIRC-BR-085, TIRC-BR-074.
- SME-165: On the view-transaction screen, what should happen when someone opens it directly, with no information passed in from a previous screen? (Transaction inquiry product owner) On TIRC-BR-076, TIRC-BR-077, TIRC-BR-078, TIRC-BR-080, TIRC-BR-084, TIRC-BR-085, TIRC-BR-074.
- SME-166: On the view-transaction screen, what should happen, and what message should the user see, when looking up a transaction fails for a reason other than 'transaction not found'? (Transaction inquiry product owner) On TIRC-BR-076, TIRC-BR-077, TIRC-BR-078, TIRC-BR-080, TIRC-BR-084, TIRC-BR-085, TIRC-BR-074.
- SME-167: The view-transaction screen reads a legacy file called TRANSACT. Is that the transaction master data store? (Data migration team) On TIRC-BR-076, TIRC-BR-077, TIRC-BR-078, TIRC-BR-080, TIRC-BR-084, TIRC-BR-085, TIRC-BR-074.
- DEF-081: Is this intended? When a selected transaction is looked up on first entry, the screen is sent twice: once inside the lookup and again right after it, with the second send repeating the same content. (Subject-matter expert) On TIRC-BR-074, TIRC-BR-087.
- DEF-173: Is this intended? The stored amount holds 9 digits before the decimal point but the display holds only 8, so an amount of 100,000,000.00 or more loses its leading digit on screen (e.g. 123,456,789.00 shows '+23456789.00'). (Subject-matter expert) On TIRC-BR-081.
- DEF-192: Is this intended? A view-only screen reads the transaction for update, taking an exclusive lock it never needs; other tasks wanting that record must wait until this interaction ends. (Subject-matter expert) On TIRC-BR-086.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (13 in all).