# Enter and check the account to update (ABTP-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk high

## Introduction

On the account update screen the operator first enters the number of the account to update, and only that number is checked before the account is looked up. It serves account maintenance operators. It must never look up an account from a missing, non-numeric or all-zero number, and must always tell the operator what to enter next.

**User story:** As an account maintenance operator, I want to enter the number of the account I want to update and have it checked, so that only a valid account is looked up for update.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C06-N-01**: The system shall start each account update by asking only for the account number, ignore any other entries until the account has been fetched, and treat a blank or '*' number as not entered. (restates ABTP-REQ-F-051, ABTP-REQ-F-052)
- **ABTP-C06-N-02**: The system shall refuse to search without an account number, showing 'No input received'. (restates ABTP-REQ-F-053)
- **ABTP-C06-N-03**: The system shall accept only a numeric, non-zero account number as the account to look up, and otherwise show 'Account Number if supplied must be a 11 digit Non-Zero Number'. (restates ABTP-REQ-F-054, ABTP-REQ-F-055)
- **ABTP-C06-N-04**: The system shall prompt 'Enter or update id of account to update' whenever no account has been fetched and no other information message applies. (restates ABTP-REQ-F-056, ABTP-REQ-F-057, ABTP-REQ-F-058)
- **ABTP-C06-N-05**: The system shall always show the operator the current information message and the current error message. (restates ABTP-REQ-F-059)

## Requirements

### Requirement 1: ABTP-REQ-F-051 (design note)

**Business need (ABTP-C06-N-01):** The system shall start each account update by asking only for the account number, ignore any other entries until the account has been fetched, and treat a blank or '*' number as not entered.

**As built today:** When the operator submits the account update screen, the system shall clear the previously entered new values, treat an account number entered as '*' or left blank as not supplied, and otherwise take the entered number as the search key for the account to update.

#### Acceptance criteria

1. When the operator submits the account update screen, the system shall clear the previously entered new values, treat an account number entered as '*' or left blank as not supplied, and otherwise take the entered number as the search key for the account to update. (rules ABTP-BR-061, ABTP-BR-062)
2. GIVEN account number: 00000012345; state: details not fetched WHEN the account update processes these inputs THEN Only the account number is taken; other screen fields are ignored (ABTP-C06-AC-01; ABTP-BR-061) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN account number: * WHEN the account update processes these inputs THEN Account number treated as not supplied (ABTP-C06-AC-02; ABTP-BR-061) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Account number entered: '*' WHEN the Account Update Input Capture processes these inputs THEN The account is treated as not supplied, and the later check reports 'Account number not provided'. (ABTP-C06-AC-03; ABTP-BR-062)
5. GIVEN Account number entered: 00000000001 WHEN the Account Update Input Capture processes these inputs THEN Account 00000000001 is the selected account. (ABTP-C06-AC-04; ABTP-BR-062)

### Requirement 2: ABTP-REQ-F-052 (design note)

**Business need (ABTP-C06-N-01):** The system shall start each account update by asking only for the account number, ignore any other entries until the account has been fetched, and treat a blank or '*' number as not entered.

**As built today:** While no account details have been fetched yet, the system shall capture and validate only the account number, ignore the other fields on the screen, clear any previously held account data and apply no other field checks.

#### Acceptance criteria

1. While no account details have been fetched yet, the system shall capture and validate only the account number, ignore the other fields on the screen, clear any previously held account data and apply no other field checks. (rules ABTP-BR-061, ABTP-BR-063, ABTP-BR-064, ABTP-BR-065)
2. GIVEN account number: 00000012345; state: details not fetched WHEN the account update processes these inputs THEN Only the account number is taken; other screen fields are ignored (ABTP-C06-AC-01; ABTP-BR-061) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account details fetched: No; Credit limit entered: 9000.00 WHEN the Account Update Input Capture processes these inputs THEN Only the account number is taken; the credit limit entry is ignored. (ABTP-C06-AC-05; ABTP-BR-063)
4. GIVEN Details fetched: no; Account number: 00000000011; First name: JOHN WHEN the Account Update screen processes these inputs THEN Only the account number is checked; the name entry is ignored (ABTP-C06-AC-06; ABTP-BR-064) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
5. GIVEN Details fetched: no; Account number: 00000000011; State: ZZ WHEN the Account Update screen processes these inputs THEN No state check is made; only the account number is checked (ABTP-C06-AC-07; ABTP-BR-065)

### Requirement 3: ABTP-REQ-F-053 (business rule)

**Business need (ABTP-C06-N-02):** The system shall refuse to search without an account number, showing 'No input received'.

**As built today:** If no account has been fetched yet and the account number is left blank or entered as '*', then the system shall reject the search, flag an input error, mark the search key as blank, clear the account number to zeros and show 'No input received'.

#### Acceptance criteria

1. If no account has been fetched yet and the account number is left blank or entered as '*', then the system shall reject the search, flag an input error, mark the search key as blank, clear the account number to zeros and show 'No input received'. (rules ABTP-BR-066, ABTP-BR-067)
2. GIVEN account number: blank WHEN the account update validation processes these inputs THEN Search rejected; the screen shows 'No input received' and the account number is set to 00000000000 (ABTP-C06-AC-08; ABTP-BR-066) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Details fetched: no; Account number: (blank) WHEN the Account Update screen processes these inputs THEN Error message 'No input received' (ABTP-C06-AC-09; ABTP-BR-067)
4. GIVEN Details fetched: no; Account number: '*' WHEN the Account Update screen processes these inputs THEN Error message 'No input received' (ABTP-C06-AC-10; ABTP-BR-067)

### Requirement 4: ABTP-REQ-F-054 (business rule)

**Business need (ABTP-C06-N-03):** The system shall accept only a numeric, non-zero account number as the account to look up, and otherwise show 'Account Number if supplied must be a 11 digit Non-Zero Number'.

**As built today:** If the account number entered for the search is not numeric or is all zeros, then the system shall reject the search and, if no other message is pending, show 'Account Number if supplied must be a 11 digit Non-Zero Number'.

#### Acceptance criteria

1. If the account number entered for the search is not numeric or is all zeros, then the system shall reject the search and, if no other message is pending, show 'Account Number if supplied must be a 11 digit Non-Zero Number'. (rules ABTP-BR-068)
2. GIVEN No account has been fetched and no other message is pending WHEN The operator submits account number '12AB5678901' THEN The search is rejected and the screen shows 'Account Number if supplied must be a 11 digit Non-Zero Number' (ABTP-C06-AC-15; ABTP-BR-068)
3. GIVEN No account has been fetched and no other message is pending WHEN The operator submits account number '00000000000' THEN The search is rejected and the screen shows 'Account Number if supplied must be a 11 digit Non-Zero Number' (ABTP-C06-AC-16; ABTP-BR-068)

### Requirement 5: ABTP-REQ-F-055 (business rule)

**Business need (ABTP-C06-N-03):** The system shall accept only a numeric, non-zero account number as the account to look up, and otherwise show 'Account Number if supplied must be a 11 digit Non-Zero Number'.

**As built today:** When the account number entered for the search is numeric and not zero, the system shall accept it as a valid search key and carry it forward as the account to look up.

#### Acceptance criteria

1. When the account number entered for the search is numeric and not zero, the system shall accept it as a valid search key and carry it forward as the account to look up. (rules ABTP-BR-069)
2. GIVEN No account has been fetched WHEN The operator submits account number '00000012345' THEN The number is accepted as the search key and 00000012345 is carried forward as the account to look up (ABTP-C06-AC-17; ABTP-BR-069)

### Requirement 6: ABTP-REQ-F-056 (formatting)

**Business need (ABTP-C06-N-04):** The system shall prompt 'Enter or update id of account to update' whenever no account has been fetched and no other information message applies.

**As built today:** When the account update screen is shown on first entry or reset after a save, the system shall show the information message 'Enter or update id of account to update'.

#### Acceptance criteria

1. When the account update screen is shown on first entry or reset after a save, the system shall show the information message 'Enter or update id of account to update'. (rules ABTP-BR-070)
2. GIVEN Entry: first entry from the main menu WHEN the Account Update screen processes these inputs THEN Information message 'Enter or update id of account to update' (ABTP-C06-AC-11; ABTP-BR-070) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: ABTP-REQ-F-057 (formatting)

**Business need (ABTP-C06-N-04):** The system shall prompt 'Enter or update id of account to update' whenever no account has been fetched and no other information message applies.

**As built today:** When the account update screen is sent and it is not the first entry and no account details have been fetched yet, the system shall show the information message 'Enter or update id of account to update'.

#### Acceptance criteria

1. When the account update screen is sent and it is not the first entry and no account details have been fetched yet, the system shall show the information message 'Enter or update id of account to update'. (rules ABTP-BR-071)
2. GIVEN First entry: No; Account details fetched: No WHEN the Account Update Screen processes these inputs THEN The information line shows 'Enter or update id of account to update'. (ABTP-C06-AC-12; ABTP-BR-071) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: ABTP-REQ-F-058 (formatting)

**Business need (ABTP-C06-N-04):** The system shall prompt 'Enter or update id of account to update' whenever no account has been fetched and no other information message applies.

**As built today:** While the screen is in none of the states that set their own information message and no information message is set yet, the system shall show the information message 'Enter or update id of account to update'.

#### Acceptance criteria

1. While the screen is in none of the states that set their own information message and no information message is set yet, the system shall show the information message 'Enter or update id of account to update'. (rules ABTP-BR-072)
2. GIVEN screen state: none of the listed states; information message: blank WHEN the account update screen processes these inputs THEN The screen shows 'Enter or update id of account to update' (ABTP-C06-AC-13; ABTP-BR-072) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 9: ABTP-REQ-F-059 (formatting)

**Business need (ABTP-C06-N-05):** The system shall always show the operator the current information message and the current error message.

**As built today:** The system shall always show the current information message and the current error or return message in their own message lines when the account update screen is sent.

#### Acceptance criteria

1. The system shall always show the current information message and the current error or return message in their own message lines when the account update screen is sent. (rules ABTP-BR-073)
2. GIVEN information message: 'Changes validated.Press F5 to save'; return message: blank WHEN the account update screen processes these inputs THEN The info line shows 'Changes validated.Press F5 to save' and the error line is blank (ABTP-C06-AC-14; ABTP-BR-073)

## Screens and components

### Update account (S-ACCOUNT-EDIT)

Change an account's status, dates, limits and balances and its customer's personal and contact details; every field is checked, the changes are reviewed against the stored values in a dialog, and then saved as one unit.

Prototype: `ui-reference/index.html#/S-ACCOUNT-EDIT`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account number | text | 11-digit account number; prefilled and read-only when opened from Account view or once details are loaded. Until an account is loaded, the other fields are empty and cannot be edited. | Required: 'No input received'. Must be an 11-digit number that is not all zeros: 'Account Number if supplied must be a 11 digit Non-Zero Number'. |  | ABTP-REQ-F-051, ABTP-REQ-F-052, ABTP-REQ-F-053 |
| Status | message | Where the update stands: 'Enter or update id of account to update', 'Update account details presented above.', 'Changes validated. Review and save.', 'Changes committed to database' |  |  | ABTP-REQ-F-056, ABTP-REQ-F-057, ABTP-REQ-F-058 |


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
| ABTP-BR-061 | Capture entered account identifier | design note | WHEN the operator submits the account update screen, THE account update SHALL clear the previously entered new values, treat an account number of '*' or blank as not supplied and otherwise take it as the search key, and read no other field while details have not yet been fetched. | medium | app/cbl/COACTUPC.cbl:1032-1062 |
| ABTP-BR-062 | Interpret entered account number | design note | WHEN the operator submits the account update screen, THE Account Update Input Capture SHALL treat an account number entered as '*' or left blank as not supplied, and otherwise take the entered number as the account to update. | medium | app/cbl/COACTUPC.cbl:1047-1062, app/cbl/COACTUPC.cbl:1783-1797 |
| ABTP-BR-063 | Interpret entered account number | design note | WHEN no account details have been fetched yet, THE Account Update Input Capture SHALL capture only the account number and ignore the other fields on the screen. | medium | app/cbl/COACTUPC.cbl:1047-1062, app/cbl/COACTUPC.cbl:1783-1797 |
| ABTP-BR-064 | Validate search key before details fetched | design note | WHEN the operator submits the screen before any account details have been fetched, THE Account Update screen SHALL validate only the account number and clear any previously held account data before deciding the next step. | medium | app/cbl/COACTUPC.cbl:1429-1449, app/cbl/COACTUPC.cbl:1036-1046, app/cbl/COACTUPC.cbl:1783-1797, app/cbl/COACTUPC.cbl:489-490 |
| ABTP-BR-065 | Skip editing when details not fetched | design note | WHEN the inputs are checked before account details have been fetched, THE Account Update screen SHALL stop after the account number check and apply no other field checks. | medium | app/cbl/COACTUPC.cbl:1429-1449 |
| ABTP-BR-066 | Reject missing account number | business rule | WHEN no account has been fetched yet and the operator leaves the account number blank, THE account update validation SHALL reject the search, mark the search key as blank, clear the account number to zeros and show 'No input received'. | medium | app/cbl/COACTUPC.cbl:1783-1797, app/cbl/COACTUPC.cbl:1433-1446, app/cbl/COACTUPC.cbl:483-490 |
| ABTP-BR-067 | Validate search key before details fetched | business rule | WHEN the operator submits the screen before details are fetched and the account number is blank or '*', THE Account Update screen SHALL flag an input error and show the message 'No input received'. | medium | app/cbl/COACTUPC.cbl:1429-1449, app/cbl/COACTUPC.cbl:1036-1046, app/cbl/COACTUPC.cbl:1783-1797, app/cbl/COACTUPC.cbl:489-490 |
| ABTP-BR-068 | Reject non-numeric or zero account number | business rule | WHEN the account number entered for the search is not numeric or is all zeros, THE account update validation SHALL reject the search and, if no other message is pending, show 'Account Number if supplied must be a 11 digit Non-Zero Number'. | medium | app/cbl/COACTUPC.cbl:1799-1817, app/cbl/COACTUPC.cbl:2568-2576 |
| ABTP-BR-069 | Reject non-numeric or zero account number | business rule | WHEN the account number entered for the search is numeric and not zero, THE account update validation SHALL accept it as a valid search key and carry it forward as the account to look up. | medium | app/cbl/COACTUPC.cbl:1799-1817, app/cbl/COACTUPC.cbl:2568-2576 |
| ABTP-BR-070 | Prompt for account on first entry | formatting | WHEN the Account Update screen is shown on first entry (or reset after a save), THE Account Update screen SHALL show the information message 'Enter or update id of account to update'. | medium | app/cbl/COACTUPC.cbl:2955-2961, app/cbl/COACTUPC.cbl:468-469, app/cpy/COCOM01Y.cpy:30 |
| ABTP-BR-071 | Prompt for account when details not fetched | formatting | WHEN the account update screen is sent and it is not the first entry and no account details have been fetched yet, THE Account Update Screen SHALL show the information message 'Enter or update id of account to update'. | medium | app/cbl/COACTUPC.cbl:2955-2961, app/cbl/COACTUPC.cbl:468-469, app/cbl/COACTUPC.cbl:2978 |
| ABTP-BR-072 | Default to account prompt and show messages | formatting | WHEN the screen is in none of the states that set their own information message and no information message is set yet, THE account update screen SHALL show the information message 'Enter or update id of account to update'. | medium | app/cbl/COACTUPC.cbl:2955-2982, app/cbl/COACTUPC.cbl:463-469 |
| ABTP-BR-073 | Default to account prompt and show messages | formatting | THE account update screen SHALL always show the current information message and the current error or return message in their own message lines when the screen is sent. | medium | app/cbl/COACTUPC.cbl:2955-2982, app/cbl/COACTUPC.cbl:463-469 |

### Worked examples

- ABTP-BR-061: account number = 00000012345; state = details not fetched → Only the account number is taken; other screen fields are ignored
- ABTP-BR-061: account number = * → Account number treated as not supplied
- ABTP-BR-062: Account number entered = '*' → The account is treated as not supplied, and the later check reports 'Account number not provided'.
- ABTP-BR-062: Account number entered = 00000000001 → Account 00000000001 is the selected account.
- ABTP-BR-063: Account details fetched = No; Credit limit entered = 9000.00 → Only the account number is taken; the credit limit entry is ignored.
- ABTP-BR-064: Details fetched = no; Account number = 00000000011; First name = JOHN → Only the account number is checked; the name entry is ignored
- ABTP-BR-065: Details fetched = no; Account number = 00000000011; State = ZZ → No state check is made; only the account number is checked
- ABTP-BR-066: account number = blank → Search rejected; the screen shows 'No input received' and the account number is set to 00000000000
- ABTP-BR-067: Details fetched = no; Account number = (blank) → Error message 'No input received'
- ABTP-BR-067: Details fetched = no; Account number = '*' → Error message 'No input received'
- ABTP-BR-070: Entry = first entry from the main menu → Information message 'Enter or update id of account to update'
- ABTP-BR-071: First entry = No; Account details fetched = No → The information line shows 'Enter or update id of account to update'.
- ABTP-BR-072: screen state = none of the listed states; information message = blank → The screen shows 'Enter or update id of account to update'
- ABTP-BR-073: information message = 'Changes validated.Press F5 to save'; return message = blank → The info line shows 'Changes validated.Press F5 to save' and the error line is blank

## Decision tables

#### Account number search key check (before details are fetched)

| Account number supplied (not blank or '*') | Account number numeric | Account number all zeros | Search result | Rule |
|---|---|---|---|---|
| No | - | - | Reject search, flag input error, mark search key blank, clear account number to zeros, show 'No input received' | ABTP-BR-066 |
| No | - | - | Flag input error and show 'No input received' | ABTP-BR-067 |
| Yes | No | - | Reject search; show 'Account Number if supplied must be a 11 digit Non-Zero Number' if no other message is pending | ABTP-BR-068 |
| Yes | Yes | Yes | Reject search; show 'Account Number if supplied must be a 11 digit Non-Zero Number' if no other message is pending | ABTP-BR-068 |
| Yes | Yes | No | Accept as valid search key and carry forward as the account to look up | ABTP-BR-069 |


## Design notes

- ABTP-BR-061: Model the screen as a two-step form. The search step binds only the account number (blank or '*' means empty) and discards any pending new values. The edit step is reached only after the account has been fetched.
- ABTP-BR-062: Input normalisation for the account number: blank or '*' means no value, and any other entry is the search key.
- ABTP-BR-063: In the search step the request model contains only the account number. Other fields are not bound.
- ABTP-BR-064: On a search submission, clear any account and customer data that the session holds from an earlier lookup before validating the account number.
- ABTP-BR-065: Validation in the search step checks only the account number. The field validations of the edit step are not applied.

## Open questions

- SME-059: On the account update screen, what should happen when the account is found but its customer record is missing? Should retrieval stop there, and what should the system record and show to the operator? (Product owner) On ABTP-BR-063, ABTP-BR-066, ABTP-BR-069, ABTP-BR-067.
- DEF-114: Is this intended? The message 'Account number not provided' set for a blank account number is always overwritten with 'No input received' right after, so the more specific message is never shown. (Subject-matter expert) On ABTP-BR-066.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (17 in all).
