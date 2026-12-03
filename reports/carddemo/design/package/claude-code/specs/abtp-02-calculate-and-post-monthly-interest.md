# Calculate and post monthly interest (ABTP-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as scheduled job · risk high

## Introduction

A monthly scheduled job works out interest on each account's category balances at the disclosure group rate, records an interest transaction for each one and adds the total to the account's balance. It serves the card issuer and the cardholders whose statements show the interest. It must never charge interest at the wrong rate, skip or double-post an account's interest, or keep going when an account or its card cannot be found.

**User story:** As a card issuer, I want monthly interest computed for each category balance and posted to the account, so that accounts carry the interest owed on their balances.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C02-N-01**: The system shall work through every category balance, grouped by account, transaction type and category, once per monthly interest run. (restates ABTP-REQ-F-010)
- **ABTP-C02-N-02**: The system shall charge each category balance the interest rate of the account's disclosure group for that transaction type and category, fall back to the 'DEFAULT' group's rate when the account's group has none, and stop the run if no rate can be found. (restates ABTP-REQ-F-011, ABTP-REQ-F-012)
- **ABTP-C02-N-03**: The system shall compute monthly interest on each category balance as balance times annual rate divided by 1200, and charge nothing where the rate is 0. (restates ABTP-REQ-F-013, ABTP-REQ-F-014)
- **ABTP-C02-N-04**: The system shall record each interest charge as a transaction of type '01', category '05', source 'System', described 'Int. for a/c ' plus the account id, for the interest amount on the account's card, and stop the run if it cannot be recorded. (restates ABTP-REQ-F-015)
- **ABTP-C02-N-05**: The system shall calculate and post no fees as part of the interest run. (restates ABTP-REQ-F-016)
- **ABTP-C02-N-06**: The system shall add each account's total monthly interest to its current balance and reset its current cycle credit and debit to 0, once per account, and stop the run if the account cannot be updated. (restates ABTP-REQ-F-017, ABTP-REQ-F-018, ABTP-REQ-F-019, ABTP-REQ-F-020, ABTP-REQ-F-024)
- **ABTP-C02-N-07**: The system shall end the run when all category balances have been processed, without adding the last account's accumulated interest to its balance. (restates ABTP-REQ-F-021)
- **ABTP-C02-N-08**: The system shall stop the interest run with error code 999 and 'ACCOUNT NOT FOUND: ' plus the account number when a category balance belongs to an account that has no account record or no card cross-reference. (restates ABTP-REQ-F-022, ABTP-REQ-F-023)

## Requirements

### Requirement 1: ABTP-REQ-F-010 (design note)

**Business need (ABTP-C02-N-01):** The system shall work through every category balance, grouped by account, transaction type and category, once per monthly interest run.

**As built today:** The system shall read the category balance records one at a time in key order (account, transaction type, category), counting and displaying each one, and process each until the end of the file is reached.

#### Acceptance criteria

1. The system shall read the category balance records one at a time in key order (account, transaction type, category), counting and displaying each one, and process each until the end of the file is reached. (rules ABTP-BR-011)
2. GIVEN Category balance records: 5 records across 2 accounts WHEN the interest posting batch processes these inputs THEN All 5 records are read and processed in key order, the record count reaches 5, and the run then closes its files. (ABTP-C02-AC-01; ABTP-BR-011)

### Requirement 2: ABTP-REQ-F-011 (business rule)

**Business need (ABTP-C02-N-02):** The system shall charge each category balance the interest rate of the account's disclosure group for that transaction type and category, fall back to the 'DEFAULT' group's rate when the account's group has none, and stop the run if no rate can be found.

**As built today:** The system shall look up each category balance's interest rate in the disclosure group file using the account's group, the balance's transaction type and its transaction category as the key.

#### Acceptance criteria

1. The system shall look up each category balance's interest rate in the disclosure group file using the account's group, the balance's transaction type and its transaction category as the key. (rules ABTP-BR-012)
2. GIVEN Account group: GOLD; Transaction type: 01; Transaction category: 0001 WHEN the interest posting batch processes these inputs THEN The rate is taken from the disclosure group record for GOLD / 01 / 0001. (ABTP-C02-AC-02; ABTP-BR-012)

### Requirement 3: ABTP-REQ-F-012 (business rule)

**Business need (ABTP-C02-N-02):** The system shall charge each category balance the interest rate of the account's disclosure group for that transaction type and category, fall back to the 'DEFAULT' group's rate when the account's group has none, and stop the run if no rate can be found.

**As built today:** If no interest rate record exists for the account's group, type and category, then the system shall retry the rate lookup using the 'DEFAULT' account group, and abend if that lookup fails or the original lookup errors.

#### Acceptance criteria

1. If no interest rate record exists for the account's group, type and category, then the system shall retry the rate lookup using the 'DEFAULT' account group, and abend if that lookup fails or the original lookup errors. (rules ABTP-BR-013)
2. GIVEN Account group: GOLD; Transaction type / category: 01 / 0001; Disclosure group record for GOLD/01/0001: not on file (status '23'); Disclosure group record for DEFAULT/01/0001: on file, rate 15.00 WHEN the Interest Rate Determination processes these inputs THEN The job displays 'DISCLOSURE GROUP RECORD MISSING' and 'TRY WITH DEFAULT GROUP CODE', then uses the DEFAULT group's rate of 15.00 for this category balance. (ABTP-C02-AC-03; ABTP-BR-013)
3. GIVEN Disclosure group record for the account's group: not on file (status '23'); Disclosure group record for DEFAULT: not on file WHEN the Interest Rate Determination processes these inputs THEN The job displays 'ERROR READING DEFAULT DISCLOSURE GROUP' with the file status and abends. (ABTP-C02-AC-04; ABTP-BR-013)
4. GIVEN Disclosure group file read status: any error other than '00' or '23' WHEN the Interest Rate Determination processes these inputs THEN The job displays 'ERROR READING DISCLOSURE GROUP FILE' with the file status and abends without trying the DEFAULT group. (ABTP-C02-AC-05; ABTP-BR-013)

### Requirement 4: ABTP-REQ-F-013 (business rule)

**Business need (ABTP-C02-N-03):** The system shall compute monthly interest on each category balance as balance times annual rate divided by 1200, and charge nothing where the rate is 0.

**As built today:** When a category balance has a non-zero interest rate, the system shall compute monthly interest as balance times rate divided by 1200 and add it to the account's accumulated interest.

#### Acceptance criteria

1. When a category balance has a non-zero interest rate, the system shall compute monthly interest as balance times rate divided by 1200 and add it to the account's accumulated interest. (rules ABTP-BR-014)
2. GIVEN Category balance: 1200.00; Interest rate: 18.00; Account's accumulated interest so far: 5.00 WHEN the Interest Calculation processes these inputs THEN Monthly interest is 1200.00 × 18.00 / 1200 = 18.00; accumulated interest becomes 23.00 and an interest transaction of 18.00 is written. (ABTP-C02-AC-06; ABTP-BR-014)
3. GIVEN Category balance: 500.00; Interest rate: 0 WHEN the Interest Calculation processes these inputs THEN No interest is computed and no interest transaction is written for this category balance. (ABTP-C02-AC-07; ABTP-BR-014)

### Requirement 5: ABTP-REQ-F-014 (business rule)

**Business need (ABTP-C02-N-03):** The system shall compute monthly interest on each category balance as balance times annual rate divided by 1200, and charge nothing where the rate is 0.

**As built today:** When the rate found for a category balance is 0, the system shall compute no interest for it, write no interest transaction and leave the account's interest total unchanged.

#### Acceptance criteria

1. When the rate found for a category balance is 0, the system shall compute no interest for it, write no interest transaction and leave the account's interest total unchanged. (rules ABTP-BR-015)
2. GIVEN Category balance: $500.00; Rate found: 0.00 WHEN the interest posting batch processes these inputs THEN No interest and no interest transaction are produced for this category. (ABTP-C02-AC-08; ABTP-BR-015)
3. GIVEN Category balance: $500.00; Rate found: 18.00 WHEN the interest posting batch processes these inputs THEN Interest of $7.50 is computed and an interest transaction is written. (ABTP-C02-AC-09; ABTP-BR-015)

### Requirement 6: ABTP-REQ-F-015 (business rule)

**Business need (ABTP-C02-N-04):** The system shall record each interest charge as a transaction of type '01', category '05', source 'System', described 'Int. for a/c ' plus the account id, for the interest amount on the account's card, and stop the run if it cannot be recorded.

**As built today:** When monthly interest has been computed for a category balance, the system shall write an interest transaction with id = run date plus incremented suffix, type '01', category '05', source 'System', description 'Int. for a/c ' plus account id, amount = monthly interest, the account's card number and current timestamps, and abend if the write fails.

#### Acceptance criteria

1. When monthly interest has been computed for a category balance, the system shall write an interest transaction with id = run date plus incremented suffix, type '01', category '05', source 'System', description 'Int. for a/c ' plus account id, amount = monthly interest, the account's card number and current timestamps, and abend if the write fails. (rules ABTP-BR-014, ABTP-BR-016)
2. GIVEN Category balance: 1200.00; Interest rate: 18.00; Account's accumulated interest so far: 5.00 WHEN the Interest Calculation processes these inputs THEN Monthly interest is 1200.00 × 18.00 / 1200 = 18.00; accumulated interest becomes 23.00 and an interest transaction of 18.00 is written. (ABTP-C02-AC-06; ABTP-BR-014)
3. GIVEN Transaction file write status: not '00' WHEN the Interest Transaction Generation processes these inputs THEN The job displays 'ERROR WRITING TRANSACTION RECORD' with the file status and abends. (ABTP-C02-AC-10; ABTP-BR-016)

### Requirement 7: ABTP-REQ-F-016 (historical artifact)

**Business need (ABTP-C02-N-05):** The system shall calculate and post no fees as part of the interest run.

**As built today:** When interest is computed for a category balance with a non-zero rate, the system shall run the fee step, which calculates and posts no fees.

#### Acceptance criteria

1. When interest is computed for a category balance with a non-zero rate, the system shall run the fee step, which calculates and posts no fees. (rules ABTP-BR-017)
2. GIVEN Category balance: $500.00; Rate found: 18.00 WHEN the interest posting batch processes these inputs THEN Interest of $7.50 is posted as a transaction; no fee transaction or fee amount is produced. (ABTP-C02-AC-11; ABTP-BR-017)

### Requirement 8: ABTP-REQ-F-017 (design note)

**Business need (ABTP-C02-N-06):** The system shall add each account's total monthly interest to its current balance and reset its current cycle credit and debit to 0, once per account, and stop the run if the account cannot be updated.

**As built today:** When the record read is the first category balance record of the run, the system shall post nothing for a previous account and mark that the first account has now been seen.

#### Acceptance criteria

1. When the record read is the first category balance record of the run, the system shall post nothing for a previous account and mark that the first account has now been seen. (rules ABTP-BR-018)
2. GIVEN First record's account: 00000000001; First-time flag: 'Y' WHEN the interest posting batch processes these inputs THEN No account is updated, and the flag becomes 'N'. (ABTP-C02-AC-12; ABTP-BR-018)

### Requirement 9: ABTP-REQ-F-018 (business rule)

**Business need (ABTP-C02-N-06):** The system shall add each account's total monthly interest to its current balance and reset its current cycle credit and debit to 0, once per account, and stop the run if the account cannot be updated.

**As built today:** When a category balance record belongs to a different account than the record before it and it is not the first account of the run, the system shall post the previous account's accumulated interest to that account before moving on.

#### Acceptance criteria

1. When a category balance record belongs to a different account than the record before it and it is not the first account of the run, the system shall post the previous account's accumulated interest to that account before moving on. (rules ABTP-BR-019)
2. GIVEN Account 00000000001 interest from its categories: $19.27 and $5.10; Account 00000000001 current balance: $1,000.00; Next record's account: 00000000002 WHEN the interest posting batch processes these inputs THEN Account 00000000001's current balance becomes $1,024.37 and the account record is rewritten. (ABTP-C02-AC-13; ABTP-BR-019)

### Requirement 10: ABTP-REQ-F-019 (design note)

**Business need (ABTP-C02-N-06):** The system shall add each account's total monthly interest to its current balance and reset its current cycle credit and debit to 0, once per account, and stop the run if the account cannot be updated.

**As built today:** When a category balance record starts a new account, the system shall reset the accumulated interest to 0, remember the new account number, and read the new account's master record and its card cross-reference by account number.

#### Acceptance criteria

1. When a category balance record starts a new account, the system shall reset the accumulated interest to 0, remember the new account number, and read the new account's master record and its card cross-reference by account number. (rules ABTP-BR-020)
2. GIVEN Previous account: 00000000001; Record's account: 00000000002 WHEN the interest posting batch processes these inputs THEN The interest total restarts at 0, and account 00000000002 and its card number are loaded for the interest transactions that follow. (ABTP-C02-AC-14; ABTP-BR-020)

### Requirement 11: ABTP-REQ-F-020 (business rule)

**Business need (ABTP-C02-N-06):** The system shall add each account's total monthly interest to its current balance and reset its current cycle credit and debit to 0, once per account, and stop the run if the account cannot be updated.

**As built today:** When an account's accumulated interest is posted, the system shall add the accumulated interest to the account's current balance, set its current cycle credit and cycle debit to 0, and rewrite the account record, even when the accumulated interest is 0.

#### Acceptance criteria

1. When an account's accumulated interest is posted, the system shall add the accumulated interest to the account's current balance, set its current cycle credit and cycle debit to 0, and rewrite the account record, even when the accumulated interest is 0. (rules ABTP-BR-021)
2. GIVEN Current balance: $1,000.00; Accumulated interest: $24.37; Cycle credit: $300.00; Cycle debit: $850.00 WHEN the interest posting batch processes these inputs THEN Balance becomes $1,024.37; cycle credit and cycle debit become $0.00; the account is rewritten. (ABTP-C02-AC-15; ABTP-BR-021)
3. GIVEN Accumulated interest: $0.00; Cycle debit: $120.00 WHEN the interest posting batch processes these inputs THEN Balance is unchanged and cycle debit becomes $0.00. (ABTP-C02-AC-16; ABTP-BR-021)

### Requirement 12: ABTP-REQ-F-021 (business rule)

**Business need (ABTP-C02-N-07):** The system shall end the run when all category balances have been processed, without adding the last account's accumulated interest to its balance.

**As built today:** When the end of the category balance file is reached, the system shall close its files and end without posting the last account's accumulated interest to its balance.

#### Acceptance criteria

1. When the end of the category balance file is reached, the system shall close its files and end without posting the last account's accumulated interest to its balance. (rules ABTP-BR-022)
2. GIVEN Last account in file: 00000000002; Its accumulated interest: $12.00; Its current balance: $500.00 WHEN the interest posting batch processes these inputs THEN The $12.00 interest transaction is written, but the account's balance stays $500.00. (ABTP-C02-AC-17; ABTP-BR-022)

### Requirement 13: ABTP-REQ-F-022 (error handling)

**Business need (ABTP-C02-N-08):** The system shall stop the interest run with error code 999 and 'ACCOUNT NOT FOUND: ' plus the account number when a category balance belongs to an account that has no account record or no card cross-reference.

**As built today:** If a category balance record starts an account that has no account master record, then the system shall display 'ACCOUNT NOT FOUND: ' with the account number and 'ERROR READING ACCOUNT FILE' with the file status, and abend with code 999 without processing further records.

#### Acceptance criteria

1. If a category balance record starts an account that has no account master record, then the system shall display 'ACCOUNT NOT FOUND: ' with the account number and 'ERROR READING ACCOUNT FILE' with the file status, and abend with code 999 without processing further records. (rules ABTP-BR-023)
2. GIVEN A category balance record for account 00000000099, which has no account master record WHEN The interest run reaches that record as the start of a new account THEN It displays 'ACCOUNT NOT FOUND: ' with 00000000099 and 'ERROR READING ACCOUNT FILE' with the file status, ends abnormally with code 999 and processes no further category balance records (ABTP-C02-AC-19; ABTP-BR-023)

### Requirement 14: ABTP-REQ-F-023 (error handling)

**Business need (ABTP-C02-N-08):** The system shall stop the interest run with error code 999 and 'ACCOUNT NOT FOUND: ' plus the account number when a category balance belongs to an account that has no account record or no card cross-reference.

**As built today:** If a category balance record starts an account that has no card cross-reference record, then the system shall display 'ACCOUNT NOT FOUND: ' with the account number and 'ERROR READING XREF FILE' with the file status, and abend with code 999.

#### Acceptance criteria

1. If a category balance record starts an account that has no card cross-reference record, then the system shall display 'ACCOUNT NOT FOUND: ' with the account number and 'ERROR READING XREF FILE' with the file status, and abend with code 999. (rules ABTP-BR-024)
2. GIVEN A category balance record for account 00000000088, which has an account master record but no card cross-reference record WHEN The interest run reaches that record as the start of a new account THEN It displays 'ACCOUNT NOT FOUND: ' with 00000000088 and 'ERROR READING XREF FILE' with the file status, and ends abnormally with code 999 (ABTP-C02-AC-20; ABTP-BR-024)

### Requirement 15: ABTP-REQ-F-024 (error handling)

**Business need (ABTP-C02-N-06):** The system shall add each account's total monthly interest to its current balance and reset its current cycle credit and debit to 0, once per account, and stop the run if the account cannot be updated.

**As built today:** If rewriting the account record fails, then the system shall display 'ERROR RE-WRITING ACCOUNT FILE' and the file status, and abend with code 999.

#### Acceptance criteria

1. If rewriting the account record fails, then the system shall display 'ERROR RE-WRITING ACCOUNT FILE' and the file status, and abend with code 999. (rules ABTP-BR-025)
2. GIVEN Account rewrite file status: not '00' WHEN the interest posting batch processes these inputs THEN 'ERROR RE-WRITING ACCOUNT FILE' and the status are displayed, then 'ABENDING PROGRAM', and the job abends with code 999. (ABTP-C02-AC-18; ABTP-BR-025)

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVACT01Y

File record of CBACT04C. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of CBACT04C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVTRA01Y

File record of CBACT04C. Source: `app/cpy/CVTRA01Y.cpy`.

Record `TRAN-CAT-BAL-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-CAT-KEY |  |  | group |  |  |  |
| TRANCAT-ACCT-ID | TRAN-CAT-KEY | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| TRANCAT-TYPE-CD | TRAN-CAT-KEY | X(02) | text, 2 characters |  |  |  |
| TRANCAT-CD | TRAN-CAT-KEY | 9(04) | unsigned integer, 4 digits (zoned decimal) |  |  |  |
| TRAN-CAT-BAL |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) |  |  |  |
| FILLER |  | X(22) | text, 22 characters |  |  |  |

#### CVTRA02Y

File record of CBACT04C. Source: `app/cpy/CVTRA02Y.cpy`.

Record `DIS-GROUP-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| DIS-GROUP-KEY |  |  | group |  |  |  |
| DIS-ACCT-GROUP-ID | DIS-GROUP-KEY | X(10) | text, 10 characters |  |  |  |
| DIS-TRAN-TYPE-CD | DIS-GROUP-KEY | X(02) | text, 2 characters |  |  |  |
| DIS-TRAN-CAT-CD | DIS-GROUP-KEY | 9(04) | unsigned integer, 4 digits (zoned decimal) |  |  |  |
| DIS-INT-RATE |  | S9(04)V99 | signed decimal, 4 integer and 2 fraction digits (zoned decimal) |  |  |  |
| FILLER |  | X(28) | text, 28 characters |  |  |  |

#### CVTRA05Y

File record of CBACT04C. Source: `app/cpy/CVTRA05Y.cpy`.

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


## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-011 | Process category balances until exhausted | design note | THE interest posting batch SHALL read the category balance records one at a time in key order (account, transaction type, category), counting and displaying each one, and process each until the end of the file is reached. | medium | app/cbl/CBACT04C.cbl:137, app/cbl/CBACT04C.cbl:188-193, app/cbl/CBACT04C.cbl:218-232, app/cbl/CBACT04C.cbl:325-348 |
| ABTP-BR-012 | Look up rate and gate interest | business rule | THE interest posting batch SHALL look up each category balance's interest rate in the disclosure group file, using the account's group, the balance's transaction type and its transaction category as the key. | high | app/cbl/CBACT04C.cbl:210-217, app/cbl/CBACT04C.cbl:415-440, app/cbl/CBACT04C.cbl:462-468 |
| ABTP-BR-013 | Fall back to default rate group | business rule | IF no interest rate record exists for the account's group, type and category, THEN THE Interest Rate Determination SHALL retry the rate lookup using the 'DEFAULT' account group, and abend if that lookup fails or the original lookup errors (physical store: `DISCGRP-FILE`) | medium | app/cbl/CBACT04C.cbl:415-416,422-426,428-430,434-439,443-444,452-454,458-459, app/cbl/CBACT04C.cbl:415-460 |
| ABTP-BR-014 | Compute monthly interest per category | business rule | WHEN a category balance has a non-zero interest rate, THE Interest Calculation SHALL compute monthly interest as balance times rate divided by 1200, add it to the account's accumulated interest, and write an interest transaction | medium | app/cbl/CBACT04C.cbl:462,464-465,467-468, app/cbl/CBACT04C.cbl:462-470 |
| ABTP-BR-015 | Look up rate and gate interest | business rule | WHEN the rate found for a category balance is 0, THE interest posting batch SHALL compute no interest for it, write no interest transaction, and leave the account's interest total unchanged. | high | app/cbl/CBACT04C.cbl:210-217, app/cbl/CBACT04C.cbl:415-440, app/cbl/CBACT04C.cbl:462-468 |
| ABTP-BR-016 | Write system interest transaction | side effect | WHEN monthly interest has been computed for a category balance, THE Interest Transaction Generation SHALL write a transaction with id = run date plus incremented suffix, type '01', category '05', source 'System', description 'Int. for a/c ' plus account id, amount = monthly interest, the account's card number and current timestamps, and abend if the write fails (physical store: `TRANSACT-FILE`) | medium | app/cbl/CBACT04C.cbl:473-474,476-480,482-498,500,507-509,513-514, app/cbl/CBACT04C.cbl:473-515 |
| ABTP-BR-017 | Fee assessment placeholder (not implemented) | historical artifact | WHEN interest is computed for a category balance with a non-zero rate, THE interest posting batch SHALL run the fee step, which does nothing today, so no fees are calculated or posted (1400-COMPUTE-FEES, marked 'To be implemented'). | medium | app/cbl/CBACT04C.cbl:214-217, app/cbl/CBACT04C.cbl:518-520 |
| ABTP-BR-018 | Handle account change between balances | design note | WHEN the record read is the first category balance record of the run, THE interest posting batch SHALL post nothing for a previous account and SHALL mark that the first account has now been seen (first-time flag 'Y' set to 'N'). | high | app/cbl/CBACT04C.cbl:188-206, app/cbl/CBACT04C.cbl:167-170, app/cbl/CBACT04C.cbl:350-356, app/cbl/CBACT04C.cbl:372-413 |
| ABTP-BR-019 | Handle account change between balances | business rule | WHEN a category balance record belongs to a different account than the record before it and it is not the first account of the run, THE interest posting batch SHALL post the previous account's accumulated interest to that account before moving on (1050-UPDATE-ACCOUNT). | high | app/cbl/CBACT04C.cbl:188-206, app/cbl/CBACT04C.cbl:167-170, app/cbl/CBACT04C.cbl:350-356, app/cbl/CBACT04C.cbl:372-413 |
| ABTP-BR-020 | Handle account change between balances | design note | WHEN a category balance record starts a new account, THE interest posting batch SHALL reset the accumulated interest to 0, remember the new account number, and read the new account's master record and its card cross-reference (by account number). | high | app/cbl/CBACT04C.cbl:188-206, app/cbl/CBACT04C.cbl:167-170, app/cbl/CBACT04C.cbl:350-356, app/cbl/CBACT04C.cbl:372-413 |
| ABTP-BR-021 | Post accumulated interest to account | business rule | WHEN an account's accumulated interest is posted, THE interest posting batch SHALL add the accumulated interest to the account's current balance, set its current cycle credit and cycle debit to 0, and rewrite the account record, even when the accumulated interest is 0. | high | app/cbl/CBACT04C.cbl:350-370, app/cbl/CBACT04C.cbl:628-632, app/cbl/CBACT04C.cbl:194-196 |
| ABTP-BR-022 | Process category balances until exhausted | business rule | WHEN the end of the category balance file is reached, THE interest posting batch SHALL close its files and end without posting the last account's accumulated interest to its balance (the end-of-file posting branch is never reached). | medium | app/cbl/CBACT04C.cbl:137, app/cbl/CBACT04C.cbl:188-193, app/cbl/CBACT04C.cbl:218-232, app/cbl/CBACT04C.cbl:325-348 |
| ABTP-BR-023 | Account and card cross-reference must exist for every balance account | error handling | WHEN a category balance record starts an account that has no account master record, THE interest posting batch SHALL display 'ACCOUNT NOT FOUND: ' with the account number and 'ERROR READING ACCOUNT FILE' with the file status, then abend with code 999 without processing further records. | medium | app/cbl/CBACT04C.cbl:372-413, app/cbl/CBACT04C.cbl:628-632, app/cbl/CBACT04C.cbl:200-205 |
| ABTP-BR-024 | Account and card cross-reference must exist for every balance account | error handling | WHEN a category balance record starts an account that has no card cross-reference record, THE interest posting batch SHALL display 'ACCOUNT NOT FOUND: ' with the account number and 'ERROR READING XREF FILE' with the file status, then abend with code 999. | medium | app/cbl/CBACT04C.cbl:372-413, app/cbl/CBACT04C.cbl:628-632, app/cbl/CBACT04C.cbl:200-205 |
| ABTP-BR-025 | Post accumulated interest to account | error handling | WHEN rewriting the account record fails, THE interest posting batch SHALL display 'ERROR RE-WRITING ACCOUNT FILE' and the file status, then abend the program with code 999. | high | app/cbl/CBACT04C.cbl:350-370, app/cbl/CBACT04C.cbl:628-632, app/cbl/CBACT04C.cbl:194-196 |

### Worked examples

- ABTP-BR-011: Category balance records = 5 records across 2 accounts → All 5 records are read and processed in key order, the record count reaches 5, and the run then closes its files.
- ABTP-BR-012: Account group = GOLD; Transaction type = 01; Transaction category = 0001 → The rate is taken from the disclosure group record for GOLD / 01 / 0001.
- ABTP-BR-013: Account group = GOLD; Transaction type / category = 01 / 0001; Disclosure group record for GOLD/01/0001 = not on file (status '23'); Disclosure group record for DEFAULT/01/0001 = on file, rate 15.00 → The job displays 'DISCLOSURE GROUP RECORD MISSING' and 'TRY WITH DEFAULT GROUP CODE', then uses the DEFAULT group's rate of 15.00 for this category balance.
- ABTP-BR-013: Disclosure group record for the account's group = not on file (status '23'); Disclosure group record for DEFAULT = not on file → The job displays 'ERROR READING DEFAULT DISCLOSURE GROUP' with the file status and abends.
- ABTP-BR-013: Disclosure group file read status = any error other than '00' or '23' → The job displays 'ERROR READING DISCLOSURE GROUP FILE' with the file status and abends without trying the DEFAULT group.
- ABTP-BR-014: Category balance = 1200.00; Interest rate = 18.00; Account's accumulated interest so far = 5.00 → Monthly interest is 1200.00 × 18.00 / 1200 = 18.00; accumulated interest becomes 23.00 and an interest transaction of 18.00 is written.
- ABTP-BR-014: Category balance = 500.00; Interest rate = 0 → No interest is computed and no interest transaction is written for this category balance.
- ABTP-BR-015: Category balance = $500.00; Rate found = 0.00 → No interest and no interest transaction are produced for this category.
- ABTP-BR-015: Category balance = $500.00; Rate found = 18.00 → Interest of $7.50 is computed and an interest transaction is written.
- ABTP-BR-016: Transaction file write status = not '00' → The job displays 'ERROR WRITING TRANSACTION RECORD' with the file status and abends.
- ABTP-BR-017: Category balance = $500.00; Rate found = 18.00 → Interest of $7.50 is posted as a transaction; no fee transaction or fee amount is produced.
- ABTP-BR-018: First record's account = 00000000001; First-time flag = 'Y' → No account is updated, and the flag becomes 'N'.
- ABTP-BR-019: Account 00000000001 interest from its categories = $19.27 and $5.10; Account 00000000001 current balance = $1,000.00; Next record's account = 00000000002 → Account 00000000001's current balance becomes $1,024.37 and the account record is rewritten.
- ABTP-BR-020: Previous account = 00000000001; Record's account = 00000000002 → The interest total restarts at 0, and account 00000000002 and its card number are loaded for the interest transactions that follow.
- ABTP-BR-021: Current balance = $1,000.00; Accumulated interest = $24.37; Cycle credit = $300.00; Cycle debit = $850.00 → Balance becomes $1,024.37; cycle credit and cycle debit become $0.00; the account is rewritten.
- ABTP-BR-021: Accumulated interest = $0.00; Cycle debit = $120.00 → Balance is unchanged and cycle debit becomes $0.00.
- ABTP-BR-022: Last account in file = 00000000002; Its accumulated interest = $12.00; Its current balance = $500.00 → The $12.00 interest transaction is written, but the account's balance stays $500.00.
- ABTP-BR-025: Account rewrite file status = not '00' → 'ERROR RE-WRITING ACCOUNT FILE' and the status are displayed, then 'ABENDING PROGRAM', and the job abends with code 999.

## Decision tables

#### Interest rate determination

| Rate record for the account's group, type and category | Rate record for the 'DEFAULT' group | Rate found | Interest action | Rule |
|---|---|---|---|---|
| Found | Not looked up | Non-zero | Compute monthly interest (balance x rate / 1200), add to accumulated interest, write interest transaction | ABTP-BR-014 |
| Found | Not looked up | 0 | No interest computed, no interest transaction, interest total unchanged | ABTP-BR-015 |
| Not found | Found | Any | Use the 'DEFAULT' group rate | ABTP-BR-013 |
| Not found | Not found | - | Abend | ABTP-BR-013 |
| Lookup errors | - | - | Abend | ABTP-BR-013 |

#### Account change between category balances

| Record read | Account differs from previous record | Posting action | Rule |
|---|---|---|---|
| First category balance of the run | - | Post nothing for a previous account; mark first account seen; reset accumulated interest to 0 and read the account and cross-reference | ABTP-BR-018 |
| Later category balance | Yes | Post the previous account's accumulated interest, then reset accumulated interest to 0 and read the new account and cross-reference | ABTP-BR-019 |
| End of file | - | Close files and end without posting the last account's accumulated interest | ABTP-BR-022 |
| End of file | - | **Gap:** The last account's accumulated interest is never posted to its balance; confirm whether this is intended. | |


## Design notes

- ABTP-BR-011: A monthly scheduled job that streams category balances ordered by account, transaction type and category, keeps a running count for the run log, and processes each one until none remain. The ordering is what lets interest be totalled per account.
- ABTP-BR-018: Control-break bookkeeping: the first record of the run opens the first account group, and nothing is posted for a previous account. If the new application groups records by account, it does not need this flag.
- ABTP-BR-020: On each new account group, start the interest total at 0 and fetch the account record and its card cross-reference by account id (keyed lookups). The interest transactions then carry the card number, and the account can be updated at the end of the group.

## Open questions

- SME-010: The interest calculation run has its processing date fixed at '2022071800'. In the new system, should the processing date come from the business calendar or be supplied by the operator for each run? (Batch operations) On ABTP-BR-014, ABTP-BR-016, ABTP-BR-013, ABTP-BR-022, ABTP-BR-020, ABTP-BR-015, ABTP-BR-025.
- SME-011: What format and length rules apply to the generated interest transaction ID, including its run-date part and its running sequence suffix? (Data architecture team) On ABTP-BR-014, ABTP-BR-016, ABTP-BR-013, ABTP-BR-022, ABTP-BR-020, ABTP-BR-015, ABTP-BR-025.
- SME-012: If the interest run fails partway, accounts already updated keep their posted interest, but the interest transactions written for them are discarded. Should the account updates and the interest transactions be committed together, and how should a failed run be restarted without posting interest twice? (Batch operations) On ABTP-BR-014, ABTP-BR-016, ABTP-BR-013, ABTP-BR-022, ABTP-BR-020, ABTP-BR-015, ABTP-BR-025.
- SME-013: The run is documented as computing interest and fees, but only interest is calculated. Should this monthly run charge fees (late, over-limit, annual and so on)? If so, what are the fee rules and amounts? Or are fees deliberately out of scope for the new system? (Product owner / credit policy owner) On ABTP-BR-014, ABTP-BR-016, ABTP-BR-013, ABTP-BR-022, ABTP-BR-017, ABTP-BR-020, ABTP-BR-015, ABTP-BR-025.
- SME-014: The last account processed in the interest run gets its interest transactions written but never gets the interest added to its current balance. Has this been seen in production? Or does a later step, such as transaction posting, add the interest to the balance, so that this direct balance update is redundant or counts the interest twice? (Finance / billing SME) On ABTP-BR-020.
- DEF-003: Is this intended? The batch never posts the last account in the file. When the final read hits end of file, the flag becomes 'Y' inside the THEN branch, so the ELSE branch that would perform 1050-UPDATE-ACCOUNT (lines 219-220) never runs and the loop ends. The last account's interest transactions are written, but its balance is not increased and its cycle totals are not reset. (Subject-matter expert) On ABTP-BR-020.
- DEF-073: Is this intended? The posting runs only when the next account starts. The end-of-file branch that should post the last account can never run, so the last account in the file keeps its old balance and its cycle credit and debit are not reset. (Subject-matter expert) On ABTP-BR-021, ABTP-BR-025.
- DEF-117: Is this intended? The ELSE branch at lines 219-220, meant to post the final account at end of file, is dead code. The flag is set to 'Y' inside the THEN branch, and the PERFORM UNTIL ends before the ELSE can run, so the last account's balance update and cycle reset never happen. (Subject-matter expert) On ABTP-BR-022.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (20 in all).
