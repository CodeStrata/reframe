# Navigate the account update screen (ABTP-C22)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk medium

## Introduction

Guides the account maintenance operator through the account update screen: choose an account, edit it, confirm with F5, discard with F12, leave with F3, and start a new search after a save. It serves account maintenance operators. It must never save without an explicit F5 on validated changes, and must always make clear which action applies next.

**User story:** As an account maintenance operator, I want the account update screen to guide me from choosing an account, through editing and confirming, back to a fresh search, so that I always know which keys apply and what happens next.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C22-N-01**: The system shall start account update with a clean screen asking 'Enter or update id of account to update'. (restates ABTP-REQ-F-180)
- **ABTP-C22-N-02**: The system shall show the account and its customer for editing with 'Update account details presented above.' once the operator enters a valid account number. (restates ABTP-REQ-F-181)
- **ABTP-C22-N-03**: The system shall check each submission, decide the next step and show the screen again. (restates ABTP-REQ-F-182)
- **ABTP-C22-N-04**: The system shall let the operator discard their edits with F12 and see the stored values again. (restates ABTP-REQ-F-183)
- **ABTP-C22-N-05**: The system shall save only on F5 while validated changes await confirmation, showing 'Changes validated.Press F5 to save' again for any other key without re-checking. (restates ABTP-REQ-F-184, ABTP-REQ-F-185)
- **ABTP-C22-N-06**: The system shall accept Enter and F3 at any time, F5 only while changes await confirmation and F12 only after details are fetched, and treat any other key as Enter. (restates ABTP-REQ-F-185)
- **ABTP-C22-N-07**: The system shall return the operator to the screen they came from, or to the main menu, when they press F3. (restates ABTP-REQ-F-186)
- **ABTP-C22-N-08**: The system shall start a fresh search with 'Enter or update id of account to update' on the next submission after a save completes or fails. (restates ABTP-REQ-F-187)

## Requirements

### Requirement 1: ABTP-REQ-F-180 (formatting)

**Business need (ABTP-C22-N-01):** The system shall start account update with a clean screen asking 'Enter or update id of account to update'.

**As built today:** When the operator first arrives at account update (from the main menu, or with no data carried over), the system shall clear any earlier state and ask for the account number with 'Enter or update id of account to update'.

#### Acceptance criteria

1. When the operator first arrives at account update (from the main menu, or with no data carried over), the system shall clear any earlier state and ask for the account number with 'Enter or update id of account to update'. (rules ABTP-BR-204)
2. GIVEN arrived from: COMEN01C, first time WHEN the account update screen processes these inputs THEN Empty update screen with 'Enter or update id of account to update' (ABTP-C22-AC-01; ABTP-BR-204) *Legacy interaction: clear, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: ABTP-REQ-F-181 (business rule)

**Business need (ABTP-C22-N-02):** The system shall show the account and its customer for editing with 'Update account details presented above.' once the operator enters a valid account number.

**As built today:** When no account details are shown yet and the operator presses Enter with a valid account number, the system shall read the account and its customer and, if the customer is found, show the details for editing (state 'S') with 'Update account details presented above.'.

#### Acceptance criteria

1. When no account details are shown yet and the operator presses Enter with a valid account number, the system shall read the account and its customer and, if the customer is found, show the details for editing (state 'S') with 'Update account details presented above.'. (rules ABTP-BR-205)
2. GIVEN account number: 00000000001; customer on file: yes WHEN the account update processes these inputs THEN Account and customer details shown with 'Update account details presented above.' (ABTP-C22-AC-02; ABTP-BR-205) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: ABTP-REQ-F-182 (design note)

**Business need (ABTP-C22-N-03):** The system shall check each submission, decide the next step and show the screen again.

**As built today:** When the operator submits the screen and it is not a first arrival, not F3 and not after a completed or failed save, the system shall read the screen, check the entries, decide the next state and show the screen again.

#### Acceptance criteria

1. When the operator submits the screen and it is not a first arrival, not F3 and not after a completed or failed save, the system shall read the screen, check the entries, decide the next state and show the screen again. (rules ABTP-BR-206)
2. GIVEN state: S; key: Enter WHEN the account update processes these inputs THEN Entries read, checked, and the screen is shown again with the resulting message (ABTP-C22-AC-03; ABTP-BR-206) *Legacy interaction: F3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: ABTP-REQ-F-183 (business rule)

**Business need (ABTP-C22-N-04):** The system shall let the operator discard their edits with F12 and see the stored values again.

**As built today:** When account details are shown and the operator presses F12, the system shall discard the entered changes, re-read the account and customer and show the stored values (state 'S').

#### Acceptance criteria

1. When account details are shown and the operator presses F12, the system shall discard the entered changes, re-read the account and customer and show the stored values (state 'S'). (rules ABTP-BR-207, ABTP-BR-208)
2. GIVEN credit limit typed: 9000.00; stored credit limit: 5000.00; key: F12 WHEN the account update processes these inputs THEN Screen shows credit limit 5000.00 again; nothing saved (ABTP-C22-AC-04; ABTP-BR-207) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN state: showing details; key: F12; credit limit typed: 9000.00 WHEN the account update processes these inputs THEN The stored credit limit is shown again; nothing is saved (ABTP-C22-AC-05; ABTP-BR-208) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: ABTP-REQ-F-184 (legacy interaction)

**Business need (ABTP-C22-N-05):** The system shall save only on F5 while validated changes await confirmation, showing 'Changes validated.Press F5 to save' again for any other key without re-checking.

**As built today:** While changes are validated and awaiting confirmation ('N'), when the operator presses a key other than F5, the system shall not save and shall show the details again with 'Changes validated.Press F5 to save', without re-checking the fields.

#### Acceptance criteria

1. While changes are validated and awaiting confirmation ('N'), when the operator presses a key other than F5, the system shall not save and shall show the details again with 'Changes validated.Press F5 to save', without re-checking the fields. (rules ABTP-BR-209)

### Requirement 6: ABTP-REQ-F-185 (business rule)

**Business need (ABTP-C22-N-05, ABTP-C22-N-06):** The system shall save only on F5 while validated changes await confirmation, showing 'Changes validated.Press F5 to save' again for any other key without re-checking. The system shall accept Enter and F3 at any time, F5 only while changes await confirmation and F12 only after details are fetched, and treat any other key as Enter.

**As built today:** The system shall accept Enter and F3 at any time, F5 only while changes await confirmation (state 'N'), and F12 only after account details have been fetched, and shall treat any other key as Enter.

#### Acceptance criteria

1. The system shall accept Enter and F3 at any time, F5 only while changes await confirmation (state 'N'), and F12 only after account details have been fetched, and shall treat any other key as Enter. (rules ABTP-BR-210, ABTP-BR-211)
2. GIVEN state: S; key: F5 WHEN the account update processes these inputs THEN Treated as Enter; nothing saved (ABTP-C22-AC-06; ABTP-BR-210) *Legacy interaction: F5, F12, F3, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN state: showing details ('S'); key: F5 WHEN the account update processes these inputs THEN Processed as Enter; nothing is saved (ABTP-C22-AC-07; ABTP-BR-211) *Legacy interaction: Enter, F3, F5, F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN state: any; key: F7 WHEN the account update processes these inputs THEN Processed as Enter (ABTP-C22-AC-08; ABTP-BR-211) *Legacy interaction: Enter, F3, F5, F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
5. GIVEN state: changes await confirmation ('N'); key: F5 WHEN the account update processes these inputs THEN The save is attempted (ABTP-C22-AC-09; ABTP-BR-211) *Legacy interaction: Enter, F3, F5, F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: ABTP-REQ-F-186 (design note)

**Business need (ABTP-C22-N-07):** The system shall return the operator to the screen they came from, or to the main menu, when they press F3.

**As built today:** When the operator presses F3, the system shall commit and transfer to the calling program and transaction, or to the main menu COMEN01C / CM00 when no caller is recorded.

#### Acceptance criteria

1. When the operator presses F3, the system shall commit and transfer to the calling program and transaction, or to the main menu COMEN01C / CM00 when no caller is recorded. (rules ABTP-BR-212)
2. GIVEN key: F3; calling program: none recorded WHEN the account update processes these inputs THEN Control passes to COMEN01C with transaction CM00 (ABTP-C22-AC-10; ABTP-BR-212) *Legacy interaction: F3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: ABTP-REQ-F-187 (business rule)

**Business need (ABTP-C22-N-08):** The system shall start a fresh search with 'Enter or update id of account to update' on the next submission after a save completes or fails.

**As built today:** When a save has completed ('C') or failed ('L' or 'F') and the operator next submits the screen, the system shall clear the selected account and screen state and ask for a new account number with 'Enter or update id of account to update'.

#### Acceptance criteria

1. When a save has completed ('C') or failed ('L' or 'F') and the operator next submits the screen, the system shall clear the selected account and screen state and ask for a new account number with 'Enter or update id of account to update'. (rules ABTP-BR-213)
2. GIVEN previous state: C; key: Enter WHEN the account update processes these inputs THEN Empty search screen with 'Enter or update id of account to update' (ABTP-C22-AC-11; ABTP-BR-213) *Legacy interaction: clear, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

## Screens and components

### Update account (S-ACCOUNT-EDIT)

Change an account's status, dates, limits and balances and its customer's personal and contact details; every field is checked, the changes are reviewed against the stored values in a dialog, and then saved as one unit.

Prototype: `ui-reference/index.html#/S-ACCOUNT-EDIT`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account number | text | 11-digit account number; prefilled and read-only when opened from Account view or once details are loaded. Until an account is loaded, the other fields are empty and cannot be edited. | Required: 'No input received'. Must be an 11-digit number that is not all zeros: 'Account Number if supplied must be a 11 digit Non-Zero Number'. |  |  |
| Load account | button | Reads the card cross-reference, account and customer and fills the form with the stored values |  |  |  |
| Status | message | Where the update stands: 'Enter or update id of account to update', 'Update account details presented above.', 'Changes validated. Review and save.', 'Changes committed to database' |  |  |  |
| Discard changes | button | Drops the entered changes and reloads the stored account and customer values |  |  | ABTP-REQ-F-183 |
| Save these changes? | dialog | Each changed field with its stored and new value; the form behind cannot be edited while it is open. Save changes, or Back to editing (Esc). |  |  | ABTP-REQ-F-184 |
| Save result | message | Success: 'Changes committed to database' (then another account can be loaded). Failure: 'Changes unsuccessful. Please try again' with the reason: 'Could not lock account record for update', 'Could not lock customer record for update', 'Update of record failed', or 'Record changed by some one else. Please review' (stored values reloaded) |  |  |  |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Main navigation | nav | Links to Account view, Account update, Bill payment, Transactions, Add transaction and Transaction reports; Back returns to the screen it came from or the home menu (replaces F3) |  |  | ABTP-REQ-F-186 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- ABTP-BR-209 Keep state for errors or unconfirmed changes: an unsupported key.

## Data models

#### CSMSG02Y

File record of COACTUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters |  |  |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters |  |  |  |
| ABEND-REASON |  | X(50) | text, 50 characters |  |  |  |
| ABEND-MSG |  | X(72) | text, 72 characters |  |  |  |

#### CVACT01Y

File record of COACTUPC. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of COACTUPC. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVCUS01Y

File record of COACTUPC. Source: `app/cpy/CVCUS01Y.cpy`.

Record `CUSTOMER-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| CUST-FIRST-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-MIDDLE-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-LAST-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-ADDR-LINE-1 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-LINE-2 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-LINE-3 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-STATE-CD |  | X(02) | text, 2 characters |  |  |  |
| CUST-ADDR-COUNTRY-CD |  | X(03) | text, 3 characters |  |  |  |
| CUST-ADDR-ZIP |  | X(10) | text, 10 characters |  |  |  |
| CUST-PHONE-NUM-1 |  | X(15) | text, 15 characters |  |  |  |
| CUST-PHONE-NUM-2 |  | X(15) | text, 15 characters |  |  |  |
| CUST-SSN |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| CUST-GOVT-ISSUED-ID |  | X(20) | text, 20 characters |  |  |  |
| CUST-DOB-YYYY-MM-DD |  | X(10) | text, 10 characters |  |  |  |
| CUST-EFT-ACCOUNT-ID |  | X(10) | text, 10 characters |  |  |  |
| CUST-PRI-CARD-HOLDER-IND |  | X(01) | text, 1 character |  |  |  |
| CUST-FICO-CREDIT-SCORE |  | 9(03) | unsigned integer, 3 digits (zoned decimal) |  |  |  |
| FILLER |  | X(168) | text, 168 characters |  |  |  |

- COCOM01Y (working storage of COACTUPC): see data-contracts.md.
- COTTL01Y (working storage of COACTUPC): see data-contracts.md.
- CSDAT01Y (working storage of COACTUPC): see data-contracts.md.
- CSLKPCDY (working storage of COACTUPC): see data-contracts.md.
- CSMSG01Y (working storage of COACTUPC): see data-contracts.md.
- CSSETATY (working storage of COACTUPC): see data-contracts.md.
- CSSTRPFY (working storage of COACTUPC): see data-contracts.md.
- CSUSR01Y (working storage of COACTUPC): see data-contracts.md.
- CSUTLDPY (working storage of COACTUPC): see data-contracts.md.
- CSUTLDWY (working storage of COACTUPC): see data-contracts.md.
- CVCRD01Y (working storage of COACTUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-204 | Show search screen on first entry | formatting | WHEN the operator first arrives at account update (from the main menu, or with no data carried over), THE account update screen SHALL clear any earlier state and ask for the account number with 'Enter or update id of account to update'. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-205 | Fetch account details for editing | business rule | WHEN no account details are shown yet and the operator presses Enter with a valid account number, THE account update SHALL read the account and its customer and, if the customer is found, show the details for editing (state 'S') with 'Update account details presented above.'. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-206 | Process operator input and respond | design note | WHEN the operator submits the screen and it is not a first arrival, not F3 and not after a completed or failed save, THE account update SHALL read the screen, check the entries, decide the next state and show the screen again. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-207 | Fetch account details for editing | business rule | WHEN account details are shown and the operator presses F12, THE account update SHALL discard the edits, read the account again and show the stored values (state 'S'). | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-208 | Function key eligibility depends on update stage | business rule | WHEN the operator presses F12 after details have been fetched, THE account update SHALL re-read the account and customer and show the stored values again, discarding the entered changes. | high | app/cbl/COACTUPC.cbl:898-916, app/cbl/COACTUPC.cbl:927-959, app/cbl/COACTUPC.cbl:2568-2580, app/cbl/COACTUPC.cbl:556-559 |
| ABTP-BR-209 | Keep state for errors or unconfirmed changes | legacy interaction | WHEN changes are validated and awaiting confirmation ('N') and the operator presses a key other than F5, THE account update SHALL not save and SHALL show the details again with 'Changes validated.Press F5 to save', without re-checking the fields. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-210 | Account update screen state machine with explicit save confirmation | business rule | THE account update SHALL accept F5 only while changes await confirmation ('N') and F12 only once details are shown; any other key except F3 SHALL be treated as Enter. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-211 | Restrict allowed keys by update state | design note | THE account update SHALL accept Enter and F3 at any time, F5 only while changes await confirmation (state 'N'), and F12 only after account details have been fetched, and SHALL treat any other key as Enter. | high | app/cbl/COACTUPC.cbl:898-916, app/cbl/COACTUPC.cbl:927-959, app/cbl/COACTUPC.cbl:2568-2580, app/cbl/COACTUPC.cbl:556-559 |
| ABTP-BR-212 | Function key eligibility depends on update stage | design note | WHEN the operator presses F3, THE account update SHALL commit and transfer to the calling program and transaction, or to the main menu COMEN01C / CM00 when no caller is recorded. | high | app/cbl/COACTUPC.cbl:898-916, app/cbl/COACTUPC.cbl:927-959, app/cbl/COACTUPC.cbl:2568-2580, app/cbl/COACTUPC.cbl:556-559 |
| ABTP-BR-213 | Restart after completed or failed save | business rule | WHEN a save has completed ('C') or failed ('L' or 'F') and the operator next submits the screen, THE account update SHALL clear the selected account and screen state and ask for a new account number with 'Enter or update id of account to update'. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |

### Worked examples

- ABTP-BR-204: arrived from = COMEN01C, first time → Empty update screen with 'Enter or update id of account to update'
- ABTP-BR-205: account number = 00000000001; customer on file = yes → Account and customer details shown with 'Update account details presented above.'
- ABTP-BR-206: state = S; key = Enter → Entries read, checked, and the screen is shown again with the resulting message
- ABTP-BR-207: credit limit typed = 9000.00; stored credit limit = 5000.00; key = F12 → Screen shows credit limit 5000.00 again; nothing saved
- ABTP-BR-208: state = showing details; key = F12; credit limit typed = 9000.00 → The stored credit limit is shown again; nothing is saved
- ABTP-BR-209: state = N; key = Enter → No save; confirmation prompt shown again
- ABTP-BR-210: state = S; key = F5 → Treated as Enter; nothing saved
- ABTP-BR-211: state = showing details ('S'); key = F5 → Processed as Enter; nothing is saved
- ABTP-BR-211: state = any; key = F7 → Processed as Enter
- ABTP-BR-211: state = changes await confirmation ('N'); key = F5 → The save is attempted
- ABTP-BR-212: key = F3; calling program = none recorded → Control passes to COMEN01C with transaction CM00
- ABTP-BR-213: previous state = C; key = Enter → Empty search screen with 'Enter or update id of account to update'

## Decision tables

#### Key handling on the account update screen

| Key pressed | Update state | Action | Rule |
|---|---|---|---|
| F3 | Any | Commit and transfer to caller, or to COMEN01C / CM00 | ABTP-BR-212 |
| F5 | Changes await confirmation ('N') | Accepted: lock and save account and customer | ABTP-BR-211 |
| F5 | Not awaiting confirmation | Treated as Enter | ABTP-BR-210 |
| F12 | Details fetched | Discard edits, re-read and show stored values ('S') | ABTP-BR-208 |
| F12 | Details not fetched | Treated as Enter | ABTP-BR-211 |
| Other than F5 (incl. Enter) | Changes await confirmation ('N') | No save; re-show 'Changes validated.Press F5 to save' without re-checking | ABTP-BR-209 |
| Any except F3 | Save completed ('C') or failed ('L'/'F') | Clear account and state; ask 'Enter or update id of account to update' | ABTP-BR-213 |
| Enter | No details shown, valid account number | Read account and customer; show details ('S') | ABTP-BR-205 |
| Enter | No details shown, invalid account number | **Gap:** No rule in this function gives the message or state when the account number for update is invalid or the account/customer is not found. | |


## Design notes

- ABTP-BR-206: Model the update screen as a request/response state machine: each submission reads the inputs, runs the checks for the current state, computes the next state and renders the screen; first arrival, exit and post-save submissions are handled before this path.
- ABTP-BR-211: Enable actions by state: Submit and Exit always, Save only in 'validated awaiting confirmation', Reset only after details are fetched; any other action is handled as Submit. Enforce this on the server, not only by hiding buttons.
- ABTP-BR-212: Exit ends the edit session's open work and navigates to the calling screen recorded in the session, or to the main menu when none is recorded.

## Open questions

- SME-058: After a save on the account update screen succeeds, what should happen next: should the screen start over at the search screen, or go back to showing the saved account details? (Product owner) On ABTP-BR-204, ABTP-BR-213, ABTP-BR-206, ABTP-BR-211.
- SME-059: On the account update screen, what should happen when the account is found but its customer record is missing? Should retrieval stop there, and what should the system record and show to the operator? (Product owner) On ABTP-BR-207.
- SME-067: When an account update is saved, must the account and customer changes succeed or fail together? Today the account change can be saved even if the customer change then fails. (Architecture team) On ABTP-BR-209.
- SME-068: How should the account and customer records be locked while an update is saved, and when should the operator see 'Could not lock account record for update'? (Architecture team) On ABTP-BR-209.
- DEF-076: Is this intended? There are three possible defects. (1) If the customer record cannot be locked at save time (only the message 'Could not lock customer record for update' is set), none of the failure outcomes match, so the state becomes 'C' and 'Changes committed to database' is shown although nothing was saved. (2) In state 'N' the field checks are skipped, so values the operator types after validation are saved by F5 without being checked. (3) The decision step's branch for state 'C' can never run, because the main dispatch handles 'C' before that step is reached. (Subject-matter expert) On ABTP-BR-204, ABTP-BR-213, ABTP-BR-206, ABTP-BR-205, ABTP-BR-207, ABTP-BR-209.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (11 in all).
