# View a transaction's details (TIRC-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Transaction Inquiry Reporting and Consolidation · runs as online · risk high

## Introduction

Signed-on users look up a single transaction by its ID and see its full details, including amount, card and merchant. A transaction picked on the list opens directly. The screen must show exactly the transaction asked for, with its amount signed and to two decimals, and must say clearly when the ID is empty or not found.

**User story:** As a signed-on user, I want to look up a transaction by its ID, so that I can see its full details including amount, card and merchant.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C07-N-01**: The system shall let only signed-on users view transactions, sending anyone else to sign on. (restates TIRC-REQ-F-075)
- **TIRC-C07-N-02**: The system shall open the view empty and ready for a Tran ID, or already showing the transaction the user picked on the list. (restates TIRC-REQ-F-076, TIRC-REQ-F-077)
- **TIRC-C07-N-03**: The system shall look up and show the transaction with exactly the Tran ID entered, never leaving an earlier transaction's details on screen. (restates TIRC-REQ-F-078, TIRC-REQ-F-080)
- **TIRC-C07-N-04**: The system shall reply 'Tran ID can NOT be empty...' to a blank Tran ID, 'Transaction ID NOT found...' to an unknown one, and 'Unable to lookup Transaction...' (recording the failure) when the lookup fails. (restates TIRC-REQ-F-079, TIRC-REQ-F-081, TIRC-REQ-F-082)
- **TIRC-C07-N-05**: The system shall show the transaction's ID, card number, type and category codes, source, amount, description, original and processed timestamps, and merchant ID, name, city and ZIP, with the amount signed, 8 digits before the decimal point and 2 decimals. (restates TIRC-REQ-F-083, TIRC-REQ-F-084)
- **TIRC-C07-N-06**: The system shall let the user go back to where they came from (or the main menu), clear the screen, or go to the transaction list, and shall answer any other key with 'Invalid key pressed. Please see below...'. (restates TIRC-REQ-F-085, TIRC-REQ-F-086, TIRC-REQ-F-087, TIRC-REQ-F-088)
- **TIRC-C07-N-07**: The system shall look up transactions for viewing without changing them, and keep the user's session between interactions. (restates TIRC-REQ-N-002, TIRC-REQ-N-003)

## Requirements

### Requirement 1: TIRC-REQ-F-075 (business rule)

**Business need (TIRC-C07-N-01):** The system shall let only signed-on users view transactions, sending anyone else to sign on.

**As built today:** When the View Transaction program starts without any session data, the system shall transfer to the sign-on program (COSGN00C).

#### Acceptance criteria

1. When the View Transaction program starts without any session data, the system shall transfer to the sign-on program (COSGN00C). (rules TIRC-BR-072)
2. GIVEN Session data: none (transaction CT01 typed directly) WHEN the system processes these inputs THEN The sign-on screen COSGN00C is shown (TIRC-C07-AC-01; TIRC-BR-072)

### Requirement 2: TIRC-REQ-F-076 (legacy interaction)

**Business need (TIRC-C07-N-02):** The system shall open the view empty and ready for a Tran ID, or already showing the transaction the user picked on the list.

**As built today:** When the View Transaction screen is opened for the first time in a visit, the system shall clear the message and all fields, place the cursor on the Tran ID field and show the screen.

#### Acceptance criteria

1. When the View Transaction screen is opened for the first time in a visit, the system shall clear the message and all fields, place the cursor on the Tran ID field and show the screen. (rules TIRC-BR-073)

### Requirement 3: TIRC-REQ-F-077 (business rule)

**Business need (TIRC-C07-N-02):** The system shall open the view empty and ready for a Tran ID, or already showing the transaction the user picked on the list.

**As built today:** When the View Transaction screen is opened for the first time with a transaction already selected (for example with 'S' on the transaction list), the system shall put that ID in the Tran ID field and look it up and show it automatically.

#### Acceptance criteria

1. When the View Transaction screen is opened for the first time with a transaction already selected (for example with 'S' on the transaction list), the system shall put that ID in the Tran ID field and look it up and show it automatically. (rules TIRC-BR-074)
2. GIVEN Selected transaction: 0000000000000123 WHEN the screen processes these inputs THEN Transaction 0000000000000123 is shown without the user pressing Enter (TIRC-C07-AC-02; TIRC-BR-074)
3. GIVEN Selected transaction: 0000000000009999 (not on file) WHEN the screen processes these inputs THEN Message 'Transaction ID NOT found...' is shown (TIRC-C07-AC-03; TIRC-BR-074)

### Requirement 4: TIRC-REQ-F-078 (business rule)

**Business need (TIRC-C07-N-03):** The system shall look up and show the transaction with exactly the Tran ID entered, never leaving an earlier transaction's details on screen.

**As built today:** When the user presses Enter on the View Transaction screen, the system shall look up and show the transaction whose ID is entered.

#### Acceptance criteria

1. When the user presses Enter on the View Transaction screen, the system shall look up and show the transaction whose ID is entered. (rules TIRC-BR-075)
2. GIVEN Key: Enter; Tran ID: 0000000000000123 WHEN the screen processes these inputs THEN Transaction 0000000000000123 is looked up and shown (TIRC-C07-AC-04; TIRC-BR-075) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: TIRC-REQ-F-079 (business rule)

**Business need (TIRC-C07-N-04):** The system shall reply 'Tran ID can NOT be empty...' to a blank Tran ID, 'Transaction ID NOT found...' to an unknown one, and 'Unable to lookup Transaction...' (recording the failure) when the lookup fails.

**As built today:** If the user asks to view a transaction with the Tran ID left blank, then the system shall show 'Tran ID can NOT be empty...', put the cursor on the Tran ID field and not look anything up.

#### Acceptance criteria

1. If the user asks to view a transaction with the Tran ID left blank, then the system shall show 'Tran ID can NOT be empty...', put the cursor on the Tran ID field and not look anything up. (rules TIRC-BR-076)
2. GIVEN Tran ID: (blank); Key: Enter WHEN the View Transaction screen processes these inputs THEN Message 'Tran ID can NOT be empty...' is shown; no transaction is read (TIRC-C07-AC-05; TIRC-BR-076) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: TIRC-REQ-F-080 (design note)

**Business need (TIRC-C07-N-03):** The system shall look up and show the transaction with exactly the Tran ID entered, never leaving an earlier transaction's details on screen.

**As built today:** When a Tran ID is entered, the system shall clear the previously shown transaction details and read the transaction file (TRANSACT) for that exact ID.

#### Acceptance criteria

1. When a Tran ID is entered, the system shall clear the previously shown transaction details and read the transaction file (TRANSACT) for that exact ID. (rules TIRC-BR-077)
2. GIVEN Tran ID: 0000000000000123 WHEN the View Transaction screen processes these inputs THEN Old details are blanked and transaction 0000000000000123 is read from TRANSACT (TIRC-C07-AC-06; TIRC-BR-077) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: TIRC-REQ-F-081 (business rule)

**Business need (TIRC-C07-N-04):** The system shall reply 'Tran ID can NOT be empty...' to a blank Tran ID, 'Transaction ID NOT found...' to an unknown one, and 'Unable to lookup Transaction...' (recording the failure) when the lookup fails.

**As built today:** If no transaction exists with the entered Tran ID, then the system shall show 'Transaction ID NOT found...' with the cursor on the Tran ID field and no details.

#### Acceptance criteria

1. If no transaction exists with the entered Tran ID, then the system shall show 'Transaction ID NOT found...' with the cursor on the Tran ID field and no details. (rules TIRC-BR-078)
2. GIVEN Tran ID: 0000000000009999; On file: no WHEN the View Transaction screen processes these inputs THEN Message 'Transaction ID NOT found...' is shown (TIRC-C07-AC-07; TIRC-BR-078) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: TIRC-REQ-F-082 (error handling)

**Business need (TIRC-C07-N-04):** The system shall reply 'Tran ID can NOT be empty...' to a blank Tran ID, 'Transaction ID NOT found...' to an unknown one, and 'Unable to lookup Transaction...' (recording the failure) when the lookup fails.

**As built today:** If reading the transaction fails for any reason other than not found, then the system shall show 'Unable to lookup Transaction...' with the cursor on the Tran ID field and write the response and reason codes to the system log.

#### Acceptance criteria

1. If reading the transaction fails for any reason other than not found, then the system shall show 'Unable to lookup Transaction...' with the cursor on the Tran ID field and write the response and reason codes to the system log. (rules TIRC-BR-079)
2. GIVEN Tran ID: 0000000000000123; File read result: file not open WHEN the View Transaction screen processes these inputs THEN Message 'Unable to lookup Transaction...' is shown and 'RESP:… REAS:…' is logged (TIRC-C07-AC-08; TIRC-BR-079) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 9: TIRC-REQ-F-083 (formatting)

**Business need (TIRC-C07-N-05):** The system shall show the transaction's ID, card number, type and category codes, source, amount, description, original and processed timestamps, and merchant ID, name, city and ZIP, with the amount signed, 8 digits before the decimal point and 2 decimals.

**As built today:** When the transaction is found, the system shall show its transaction ID, card number, type code, category code, source, amount, description, original and processed timestamps, and merchant ID, name, city and ZIP.

#### Acceptance criteria

1. When the transaction is found, the system shall show its transaction ID, card number, type code, category code, source, amount, description, original and processed timestamps, and merchant ID, name, city and ZIP. (rules TIRC-BR-080)
2. GIVEN transaction 0000000000000042 exists with card 4111111111111111, type 01, category 0001, source POS TERM, description, original and processed timestamps, and merchant ID, name, city and ZIP WHEN the user enters Tran ID 0000000000000042 and presses Enter THEN the screen shows that transaction ID, card number, type code, category code, source, amount, description, original and processed timestamps, and merchant ID, name, city and ZIP (TIRC-C07-AC-12; TIRC-BR-080)

### Requirement 10: TIRC-REQ-F-084 (formatting)

**Business need (TIRC-C07-N-05):** The system shall show the transaction's ID, card number, type and category codes, source, amount, description, original and processed timestamps, and merchant ID, name, city and ZIP, with the amount signed, 8 digits before the decimal point and 2 decimals.

**As built today:** The system shall show the transaction amount on the View Transaction screen with a leading sign, 8 digits before the decimal point (leading zeros kept) and 2 decimals.

#### Acceptance criteria

1. The system shall show the transaction amount on the View Transaction screen with a leading sign, 8 digits before the decimal point (leading zeros kept) and 2 decimals. (rules TIRC-BR-081)
2. GIVEN a transaction with amount 125.5 WHEN it is shown on the View Transaction screen THEN the amount is shown as +00000125.50 (TIRC-C07-AC-13; TIRC-BR-081)

### Requirement 11: TIRC-REQ-F-085 (legacy interaction)

**Business need (TIRC-C07-N-06):** The system shall let the user go back to where they came from (or the main menu), clear the screen, or go to the transaction list, and shall answer any other key with 'Invalid key pressed. Please see below...'.

**As built today:** When the user presses PF3 on the View Transaction screen, the system shall return to the program that opened the screen, or to the main menu (COMEN01C) if no calling program is recorded.

#### Acceptance criteria

1. When the user presses PF3 on the View Transaction screen, the system shall return to the program that opened the screen, or to the main menu (COMEN01C) if no calling program is recorded. (rules TIRC-BR-082)

### Requirement 12: TIRC-REQ-F-086 (formatting)

**Business need (TIRC-C07-N-06):** The system shall let the user go back to where they came from (or the main menu), clear the screen, or go to the transaction list, and shall answer any other key with 'Invalid key pressed. Please see below...'.

**As built today:** When the user presses PF4 on the View Transaction screen, the system shall blank the Tran ID, all transaction details and the message, and show the empty screen with the cursor on the Tran ID field.

#### Acceptance criteria

1. When the user presses PF4 on the View Transaction screen, the system shall blank the Tran ID, all transaction details and the message, and show the empty screen with the cursor on the Tran ID field. (rules TIRC-BR-083)
2. GIVEN Key: PF4; Screen: showing transaction 0000000000000123 WHEN the screen processes these inputs THEN An empty View Transaction screen is shown (TIRC-C07-AC-09; TIRC-BR-083) *Legacy interaction: PF4, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 13: TIRC-REQ-F-087 (legacy interaction)

**Business need (TIRC-C07-N-06):** The system shall let the user go back to where they came from (or the main menu), clear the screen, or go to the transaction list, and shall answer any other key with 'Invalid key pressed. Please see below...'.

**As built today:** When the user presses PF5 on the View Transaction screen, the system shall go to the transaction list (COTRN00C).

#### Acceptance criteria

1. When the user presses PF5 on the View Transaction screen, the system shall go to the transaction list (COTRN00C). (rules TIRC-BR-084)

### Requirement 14: TIRC-REQ-F-088 (legacy interaction)

**Business need (TIRC-C07-N-06):** The system shall let the user go back to where they came from (or the main menu), clear the screen, or go to the transaction list, and shall answer any other key with 'Invalid key pressed. Please see below...'.

**As built today:** If the user presses any key other than Enter, PF3, PF4 or PF5 on the View Transaction screen, then the system shall show the screen again with the message 'Invalid key pressed. Please see below...'.

#### Acceptance criteria

1. If the user presses any key other than Enter, PF3, PF4 or PF5 on the View Transaction screen, then the system shall show the screen again with the message 'Invalid key pressed. Please see below...'. (rules TIRC-BR-085)

### Requirement 15: TIRC-REQ-N-002 (design note)

**Business need (TIRC-C07-N-07):** The system shall look up transactions for viewing without changing them, and keep the user's session between interactions.

**As built today:** When a transaction is looked up on the View Transaction screen, the system shall read it from the transaction file with an update lock that it never uses to change the record, holding the lock until the interaction ends.

#### Acceptance criteria

1. When a transaction is looked up on the View Transaction screen, the system shall read it from the transaction file with an update lock that it never uses to change the record, holding the lock until the interaction ends. (rules TIRC-BR-086)
2. GIVEN Tran ID: 0000000000000123 WHEN the system processes these inputs THEN The record is read for update, nothing is rewritten, and the lock is released when the screen is sent and the task ends (TIRC-C07-AC-10; TIRC-BR-086)

### Requirement 16: TIRC-REQ-N-003 (design note)

**Business need (TIRC-C07-N-07):** The system shall look up transactions for viewing without changing them, and keep the user's session between interactions.

**As built today:** The system shall end each View Transaction interaction by keeping the session data and waiting for the user's next key under transaction CT01.

#### Acceptance criteria

1. The system shall end each View Transaction interaction by keeping the session data and waiting for the user's next key under transaction CT01. (rules TIRC-BR-087)
2. GIVEN Screen: shown WHEN the View Transaction program processes these inputs THEN The next key press restarts the program under CT01 with the same session data (TIRC-C07-AC-11; TIRC-BR-087)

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
