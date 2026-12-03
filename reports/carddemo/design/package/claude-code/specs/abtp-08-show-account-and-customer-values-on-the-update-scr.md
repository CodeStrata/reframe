# Show account and customer values on the update screen (ABTP-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk high

## Introduction

The account update screen shows the account and customer either as stored or as the operator has changed them, so the operator can review them before and while editing. It serves account maintenance operators. It must never show stale or mixed values: stored values when nothing has been changed, the operator's entries once they have changed something, and empty fields before an account is fetched.

**User story:** As an account maintenance operator, I want the screen to show either the stored values or the values I entered, so that I can review the account before and while changing it.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C08-N-01**: The system shall show the stored account details (status; current balance, credit limit, cash credit limit, cycle credit and cycle debit as amounts; open, expiry and reissue dates; group) and customer details (id, SSN in 3-2-4 parts, FICO score, date of birth, names, address, state, ZIP, country, both phone numbers split into area code, prefix and line number, government id, EFT account and primary holder flag) for review, with the prompt 'Update account details presented above.'. (restates ABTP-REQ-F-072, ABTP-REQ-F-073, ABTP-REQ-F-074)
- **ABTP-C08-N-02**: The system shall show the account and customer fields empty until an account has been fetched, including on first entry and right after a save. (restates ABTP-REQ-F-075, ABTP-REQ-F-076)
- **ABTP-C08-N-03**: The system shall show the stored values while nothing has been changed, and the operator's entered values once changes have been entered. (restates ABTP-REQ-F-077)

## Requirements

### Requirement 1: ABTP-REQ-F-072 (formatting)

**Business need (ABTP-C08-N-01):** The system shall show the stored account details (status; current balance, credit limit, cash credit limit, cycle credit and cycle debit as amounts; open, expiry and reissue dates; group) and customer details (id, SSN in 3-2-4 parts, FICO score, date of birth, names, address, state, ZIP, country, both phone numbers split into area code, prefix and line number, government id, EFT account and primary holder flag) for review, with the prompt 'Update account details presented above.'.

**As built today:** When the account update screen shows the stored (original) account values, the system shall clear the field validation statuses and set the prompt 'Update account details presented above.'.

#### Acceptance criteria

1. When the account update screen shows the stored (original) account values, the system shall clear the field validation statuses and set the prompt 'Update account details presented above.'. (rules ABTP-BR-086)
2. GIVEN Screen state: details shown WHEN the Account Update Screen processes these inputs THEN No field is flagged as in error and the information line shows 'Update account details presented above.'. (ABTP-C08-AC-01; ABTP-BR-086) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: ABTP-REQ-F-073 (formatting)

**Business need (ABTP-C08-N-01):** The system shall show the stored account details (status; current balance, credit limit, cash credit limit, cycle credit and cycle debit as amounts; open, expiry and reissue dates; group) and customer details (id, SSN in 3-2-4 parts, FICO score, date of birth, names, address, state, ZIP, country, both phone numbers split into area code, prefix and line number, government id, EFT account and primary holder flag) for review, with the prompt 'Update account details presented above.'.

**As built today:** When the stored values are shown and the account or the customer was found, the system shall show the account's active status, current balance, credit limit, cash credit limit, cycle credit and cycle debit as currency amounts, the open, expiry and reissue dates as year, month and day, and the group id.

#### Acceptance criteria

1. When the stored values are shown and the account or the customer was found, the system shall show the account's active status, current balance, credit limit, cash credit limit, cycle credit and cycle debit as currency amounts, the open, expiry and reissue dates as year, month and day, and the group id. (rules ABTP-BR-087)
2. GIVEN Stored credit limit: 5000.00; Stored expiry date: 2027-03-31 WHEN the Account Update Screen processes these inputs THEN The screen shows the credit limit as a currency amount and the expiry date as year 2027, month 03, day 31. (ABTP-C08-AC-02; ABTP-BR-087)

### Requirement 3: ABTP-REQ-F-074 (formatting)

**Business need (ABTP-C08-N-01):** The system shall show the stored account details (status; current balance, credit limit, cash credit limit, cycle credit and cycle debit as amounts; open, expiry and reissue dates; group) and customer details (id, SSN in 3-2-4 parts, FICO score, date of birth, names, address, state, ZIP, country, both phone numbers split into area code, prefix and line number, government id, EFT account and primary holder flag) for review, with the prompt 'Update account details presented above.'.

**As built today:** When the stored values are shown and the customer was found, the system shall show the customer id, the SSN in three parts (3, 2 and 4 digits), FICO score, date of birth, names, address, state, ZIP, country, both phone numbers split into area code, prefix and line number, government id, EFT account id and primary holder flag.

#### Acceptance criteria

1. When the stored values are shown and the customer was found, the system shall show the customer id, the SSN in three parts (3, 2 and 4 digits), FICO score, date of birth, names, address, state, ZIP, country, both phone numbers split into area code, prefix and line number, government id, EFT account id and primary holder flag. (rules ABTP-BR-088)
2. GIVEN Stored SSN: 123456789; Stored phone 1: (212)555-0100 WHEN the Account Update Screen processes these inputs THEN The SSN shows as 123 / 45 / 6789 and phone 1 as 212 / 555 / 0100. (ABTP-C08-AC-03; ABTP-BR-088)

### Requirement 4: ABTP-REQ-F-075 (formatting)

**Business need (ABTP-C08-N-02):** The system shall show the account and customer fields empty until an account has been fetched, including on first entry and right after a save.

**As built today:** When the account update screen is shown on first entry or right after a save, the system shall show all account and customer fields empty.

#### Acceptance criteria

1. When the account update screen is shown on first entry or right after a save, the system shall show all account and customer fields empty. (rules ABTP-BR-089)
2. GIVEN Entry: first entry from the main menu WHEN the Account Update screen processes these inputs THEN All fields empty (ABTP-C08-AC-04; ABTP-BR-089)

### Requirement 5: ABTP-REQ-F-076 (formatting)

**Business need (ABTP-C08-N-02):** The system shall show the account and customer fields empty until an account has been fetched, including on first entry and right after a save.

**As built today:** When the screen is shown again after first entry and details are not fetched or the account number is zero, the system shall show the account and customer fields empty.

#### Acceptance criteria

1. When the screen is shown again after first entry and details are not fetched or the account number is zero, the system shall show the account and customer fields empty. (rules ABTP-BR-090)
2. GIVEN Details fetched: no; Account number: (blank) WHEN the Account Update screen processes these inputs THEN Account and customer fields empty (ABTP-C08-AC-05; ABTP-BR-090)

### Requirement 6: ABTP-REQ-F-077 (formatting)

**Business need (ABTP-C08-N-03):** The system shall show the stored values while nothing has been changed, and the operator's entered values once changes have been entered.

**As built today:** When the screen is shown again after first entry, the system shall show the values as fetched where details are shown without changes (state 'S'), and the operator's entered values where changes have been entered (state 'E', 'N', 'C', 'L' or 'F').

#### Acceptance criteria

1. When the screen is shown again after first entry, the system shall show the values as fetched where details are shown without changes (state 'S'), and the operator's entered values where changes have been entered (state 'E', 'N', 'C', 'L' or 'F'). (rules ABTP-BR-091)
2. GIVEN State: 'S'; Stored credit limit: 5000.00 WHEN the Account Update screen processes these inputs THEN Screen shows 5000.00 (ABTP-C08-AC-06; ABTP-BR-091)
3. GIVEN State: 'E'; Entered credit limit: 6000.00 WHEN the Account Update screen processes these inputs THEN Screen shows 6000.00 (ABTP-C08-AC-07; ABTP-BR-091)

## Screens and components

### Update account (S-ACCOUNT-EDIT)

Change an account's status, dates, limits and balances and its customer's personal and contact details; every field is checked, the changes are reviewed against the stored values in a dialog, and then saved as one unit.

Prototype: `ui-reference/index.html#/S-ACCOUNT-EDIT`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account number | text | 11-digit account number; prefilled and read-only when opened from Account view or once details are loaded. Until an account is loaded, the other fields are empty and cannot be edited. | Required: 'No input received'. Must be an 11-digit number that is not all zeros: 'Account Number if supplied must be a 11 digit Non-Zero Number'. |  |  |
| Status | message | Where the update stands: 'Enter or update id of account to update', 'Update account details presented above.', 'Changes validated. Review and save.', 'Changes committed to database' |  |  |  |
| Discard changes | button | Drops the entered changes and reloads the stored account and customer values |  |  | ABTP-REQ-F-077 |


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
| ABTP-BR-086 | Show stored account and customer values | formatting | WHEN the account update screen shows the stored (original) account values, THE Account Update Screen SHALL clear the field validation statuses and set the prompt 'Update account details presented above.'. | medium | app/cbl/COACTUPC.cbl:2787-2864, app/cbl/COACTUPC.cbl:2698-2723 |
| ABTP-BR-087 | Show stored account and customer values | formatting | WHEN the stored values are shown and the account or the customer was found, THE Account Update Screen SHALL show the account's active status, current balance, credit limit, cash credit limit, cycle credit and cycle debit as currency amounts, the open, expiry and reissue dates as year, month and day, and the group id. | medium | app/cbl/COACTUPC.cbl:2787-2864, app/cbl/COACTUPC.cbl:2698-2723 |
| ABTP-BR-088 | Show stored account and customer values | formatting | WHEN the stored values are shown and the customer was found, THE Account Update Screen SHALL show the customer id, the SSN in three parts (3, 2 and 4 digits), FICO score, date of birth, names, address, state, ZIP, country, both phone numbers split into area code, prefix and line number, government id, EFT account id and primary holder flag. | medium | app/cbl/COACTUPC.cbl:2787-2864, app/cbl/COACTUPC.cbl:2698-2723 |
| ABTP-BR-089 | Choose which account values to show | formatting | WHEN the Account Update screen is shown on first entry or right after a save, THE Account Update screen SHALL show all account and customer fields empty. | medium | app/cbl/COACTUPC.cbl:2698-2725, app/cbl/COACTUPC.cbl:2731-2781, app/cbl/COACTUPC.cbl:654-668, app/cbl/COACTUPC.cbl:2669 |
| ABTP-BR-090 | Choose which account values to show | formatting | WHEN the screen is shown again after first entry and details are not fetched or the account number is zero, THE Account Update screen SHALL show the account and customer fields empty. | medium | app/cbl/COACTUPC.cbl:2698-2725, app/cbl/COACTUPC.cbl:2731-2781, app/cbl/COACTUPC.cbl:654-668, app/cbl/COACTUPC.cbl:2669 |
| ABTP-BR-091 | Choose which account values to show | formatting | WHEN the screen is shown again after first entry and details are shown without changes (state 'S'), THE Account Update screen SHALL show the values as fetched; WHEN changes have been entered (state 'E', 'N', 'C', 'L' or 'F'), it SHALL show the operator's entered values. | medium | app/cbl/COACTUPC.cbl:2698-2725, app/cbl/COACTUPC.cbl:2731-2781, app/cbl/COACTUPC.cbl:654-668, app/cbl/COACTUPC.cbl:2669 |

### Worked examples

- ABTP-BR-086: Screen state = details shown → No field is flagged as in error and the information line shows 'Update account details presented above.'.
- ABTP-BR-087: Stored credit limit = 5000.00; Stored expiry date = 2027-03-31 → The screen shows the credit limit as a currency amount and the expiry date as year 2027, month 03, day 31.
- ABTP-BR-088: Stored SSN = 123456789; Stored phone 1 = (212)555-0100 → The SSN shows as 123 / 45 / 6789 and phone 1 as 212 / 555 / 0100.
- ABTP-BR-089: Entry = first entry from the main menu → All fields empty
- ABTP-BR-090: Details fetched = no; Account number = (blank) → Account and customer fields empty
- ABTP-BR-091: State = 'S'; Stored credit limit = 5000.00 → Screen shows 5000.00
- ABTP-BR-091: State = 'E'; Entered credit limit = 6000.00 → Screen shows 6000.00

## Decision tables

#### Which values the account update screen shows

| First entry or right after a save | Details fetched and account number not zero | Screen state | Values shown | Rule |
|---|---|---|---|---|
| Yes | - | - | All account and customer fields empty | ABTP-BR-089 |
| No | No | - | Account and customer fields empty | ABTP-BR-090 |
| No | Yes | S (shown without changes) | Values as fetched | ABTP-BR-091 |
| No | Yes | E, N, C, L or F (changes entered) | Operator's entered values | ABTP-BR-091 |
| No | Yes | Any other state | **Gap:** No rule says which values are shown when details are fetched and the state is none of 'S', 'E', 'N', 'C', 'L' or 'F'. | |


## Design notes

None.

## Open questions

None.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).
