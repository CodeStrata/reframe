# Feature specification: Show account and customer values on the update screen

**Feature:** ABTP-C08 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C08)

As an account maintenance operator, I want the screen to show either the stored values or the values I entered, so that I can review the account before and while changing it.

The account update screen shows the account and customer either as stored or as the operator has changed them, so the operator can review them before and while editing. It serves account maintenance operators. It must never show stale or mixed values: stored values when nothing has been changed, the operator's entries once they have changed something, and empty fields before an account is fetched.

**Acceptance scenarios:**

1. **Given** Screen state: details shown, **when** the Account Update Screen processes these inputs, **then** No field is flagged as in error and the information line shows 'Update account details presented above.'. (ABTP-C08-AC-01)
2. **Given** Stored credit limit: 5000.00; Stored expiry date: 2027-03-31, **when** the Account Update Screen processes these inputs, **then** The screen shows the credit limit as a currency amount and the expiry date as year 2027, month 03, day 31. (ABTP-C08-AC-02)
3. **Given** Stored SSN: 123456789; Stored phone 1: (212)555-0100, **when** the Account Update Screen processes these inputs, **then** The SSN shows as 123 / 45 / 6789 and phone 1 as 212 / 555 / 0100. (ABTP-C08-AC-03)
4. **Given** Entry: first entry from the main menu, **when** the Account Update screen processes these inputs, **then** All fields empty (ABTP-C08-AC-04)
5. **Given** Details fetched: no; Account number: (blank), **when** the Account Update screen processes these inputs, **then** Account and customer fields empty (ABTP-C08-AC-05)
6. **Given** State: 'S'; Stored credit limit: 5000.00, **when** the Account Update screen processes these inputs, **then** Screen shows 5000.00 (ABTP-C08-AC-06)
7. **Given** State: 'E'; Entered credit limit: 6000.00, **when** the Account Update screen processes these inputs, **then** Screen shows 6000.00 (ABTP-C08-AC-07)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C08-N-01**: The system shall show the stored account details (status; current balance, credit limit, cash credit limit, cycle credit and cycle debit as amounts; open, expiry and reissue dates; group) and customer details (id, SSN in 3-2-4 parts, FICO score, date of birth, names, address, state, ZIP, country, both phone numbers split into area code, prefix and line number, government id, EFT account and primary holder flag) for review, with the prompt 'Update account details presented above.'. (restates ABTP-REQ-F-072, ABTP-REQ-F-073, ABTP-REQ-F-074)
- **ABTP-C08-N-02**: The system shall show the account and customer fields empty until an account has been fetched, including on first entry and right after a save. (restates ABTP-REQ-F-075, ABTP-REQ-F-076)
- **ABTP-C08-N-03**: The system shall show the stored values while nothing has been changed, and the operator's entered values once changes have been entered. (restates ABTP-REQ-F-077)

## Requirements

### Functional requirements

- **ABTP-REQ-F-072** (formatting): The system shall show the stored account details (status; current balance, credit limit, cash credit limit, cycle credit and cycle debit as amounts; open, expiry and reissue dates; group) and customer details (id, SSN in 3-2-4 parts, FICO score, date of birth, names, address, state, ZIP, country, both phone numbers split into area code, prefix and line number, government id, EFT account and primary holder flag) for review, with the prompt 'Update account details presented above.'. *As built today:* When the account update screen shows the stored (original) account values, the system shall clear the field validation statuses and set the prompt 'Update account details presented above.'. Rules: ABTP-BR-086.
- **ABTP-REQ-F-073** (formatting): The system shall show the stored account details (status; current balance, credit limit, cash credit limit, cycle credit and cycle debit as amounts; open, expiry and reissue dates; group) and customer details (id, SSN in 3-2-4 parts, FICO score, date of birth, names, address, state, ZIP, country, both phone numbers split into area code, prefix and line number, government id, EFT account and primary holder flag) for review, with the prompt 'Update account details presented above.'. *As built today:* When the stored values are shown and the account or the customer was found, the system shall show the account's active status, current balance, credit limit, cash credit limit, cycle credit and cycle debit as currency amounts, the open, expiry and reissue dates as year, month and day, and the group id. Rules: ABTP-BR-087.
- **ABTP-REQ-F-074** (formatting): The system shall show the stored account details (status; current balance, credit limit, cash credit limit, cycle credit and cycle debit as amounts; open, expiry and reissue dates; group) and customer details (id, SSN in 3-2-4 parts, FICO score, date of birth, names, address, state, ZIP, country, both phone numbers split into area code, prefix and line number, government id, EFT account and primary holder flag) for review, with the prompt 'Update account details presented above.'. *As built today:* When the stored values are shown and the customer was found, the system shall show the customer id, the SSN in three parts (3, 2 and 4 digits), FICO score, date of birth, names, address, state, ZIP, country, both phone numbers split into area code, prefix and line number, government id, EFT account id and primary holder flag. Rules: ABTP-BR-088.
- **ABTP-REQ-F-075** (formatting): The system shall show the account and customer fields empty until an account has been fetched, including on first entry and right after a save. *As built today:* When the account update screen is shown on first entry or right after a save, the system shall show all account and customer fields empty. Rules: ABTP-BR-089.
- **ABTP-REQ-F-076** (formatting): The system shall show the account and customer fields empty until an account has been fetched, including on first entry and right after a save. *As built today:* When the screen is shown again after first entry and details are not fetched or the account number is zero, the system shall show the account and customer fields empty. Rules: ABTP-BR-090.
- **ABTP-REQ-F-077** (formatting): The system shall show the stored values while nothing has been changed, and the operator's entered values once changes have been entered. *As built today:* When the screen is shown again after first entry, the system shall show the values as fetched where details are shown without changes (state 'S'), and the operator's entered values where changes have been entered (state 'E', 'N', 'C', 'L' or 'F'). Rules: ABTP-BR-091.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-086 | Show stored account and customer values | formatting | WHEN the account update screen shows the stored (original) account values, THE Account Update Screen SHALL clear the field validation statuses and set the prompt 'Update account details presented above.'. | medium | app/cbl/COACTUPC.cbl:2787-2864, app/cbl/COACTUPC.cbl:2698-2723 |
| ABTP-BR-087 | Show stored account and customer values | formatting | WHEN the stored values are shown and the account or the customer was found, THE Account Update Screen SHALL show the account's active status, current balance, credit limit, cash credit limit, cycle credit and cycle debit as currency amounts, the open, expiry and reissue dates as year, month and day, and the group id. | medium | app/cbl/COACTUPC.cbl:2787-2864, app/cbl/COACTUPC.cbl:2698-2723 |
| ABTP-BR-088 | Show stored account and customer values | formatting | WHEN the stored values are shown and the customer was found, THE Account Update Screen SHALL show the customer id, the SSN in three parts (3, 2 and 4 digits), FICO score, date of birth, names, address, state, ZIP, country, both phone numbers split into area code, prefix and line number, government id, EFT account id and primary holder flag. | medium | app/cbl/COACTUPC.cbl:2787-2864, app/cbl/COACTUPC.cbl:2698-2723 |
| ABTP-BR-089 | Choose which account values to show | formatting | WHEN the Account Update screen is shown on first entry or right after a save, THE Account Update screen SHALL show all account and customer fields empty. | medium | app/cbl/COACTUPC.cbl:2698-2725, app/cbl/COACTUPC.cbl:2731-2781, app/cbl/COACTUPC.cbl:654-668, app/cbl/COACTUPC.cbl:2669 |
| ABTP-BR-090 | Choose which account values to show | formatting | WHEN the screen is shown again after first entry and details are not fetched or the account number is zero, THE Account Update screen SHALL show the account and customer fields empty. | medium | app/cbl/COACTUPC.cbl:2698-2725, app/cbl/COACTUPC.cbl:2731-2781, app/cbl/COACTUPC.cbl:654-668, app/cbl/COACTUPC.cbl:2669 |
| ABTP-BR-091 | Choose which account values to show | formatting | WHEN the screen is shown again after first entry and details are shown without changes (state 'S'), THE Account Update screen SHALL show the values as fetched; WHEN changes have been entered (state 'E', 'N', 'C', 'L' or 'F'), it SHALL show the operator's entered values. | medium | app/cbl/COACTUPC.cbl:2698-2725, app/cbl/COACTUPC.cbl:2731-2781, app/cbl/COACTUPC.cbl:654-668, app/cbl/COACTUPC.cbl:2669 |

### Key entities

- CSMSG02Y (file record)
- CVACT01Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSLKPCDY (working storage)
- CSMSG01Y (working storage)
- CSSETATY (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CSUTLDPY (working storage)
- CSUTLDWY (working storage)
- CVCRD01Y (working storage)

### Needs clarification

None.

### Decision table gaps

- Which values the account update screen shows: No rule says which values are shown when details are fetched and the state is none of 'S', 'E', 'N', 'C', 'L' or 'F'.
