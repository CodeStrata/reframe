# Requirements: Show account and customer values on the update screen (ABTP-C08)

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
