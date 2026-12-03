# Post daily transactions (ABTP-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as scheduled job · risk high

## Introduction

The nightly posting job applies each validated daily transaction to its category balance and account and records it as posted. It writes each rejected transaction, with its reason, to the daily rejects for follow-up. Card issuer operations depend on current balances and on every transaction being either posted or rejected, never both and never lost. The job must stop rather than leave balances and posted transactions out of step.

**User story:** As a card issuer, I want validated daily transactions posted to category balances and accounts and rejected ones written with their reason, so that balances stay current and every rejection can be followed up.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C04-N-01**: The system shall process every transaction in the day's file, posting those that pass all checks and rejecting the rest. (restates ABTP-REQ-F-032, ABTP-REQ-F-033)
- **ABTP-C04-N-02**: The system shall post each valid transaction by updating its category balance, then its account balances, then recording the posted transaction. (restates ABTP-REQ-F-034)
- **ABTP-C04-N-03**: The system shall add each posted transaction's amount to the category balance for its account, transaction type and category, create that balance at the transaction amount when none exists, and stop the run with error code 999 if the balance cannot be read or saved. (restates ABTP-REQ-F-035, ABTP-REQ-F-036, ABTP-REQ-F-037, ABTP-REQ-F-038, ABTP-REQ-F-039)
- **ABTP-C04-N-04**: The system shall add each posted amount to the account's current balance, and also to its current-cycle credit when the amount is zero or more, or to its current-cycle debit when it is negative. (restates ABTP-REQ-F-040, ABTP-REQ-F-041)
- **ABTP-C04-N-05**: The system shall record reason 109 'ACCOUNT RECORD NOT FOUND' when the account cannot be saved because it no longer exists, while still recording the transaction as posted and not as a reject. (restates ABTP-REQ-F-042)
- **ABTP-C04-N-06**: The system shall record each posted transaction with all its original details (id, type, category, source, description, amount, merchant, card number and original timestamp) and the run's processing timestamp, and stop the run with error code 999 if it cannot be recorded. (restates ABTP-REQ-F-043, ABTP-REQ-F-044, ABTP-REQ-F-045)
- **ABTP-C04-N-07**: The system shall keep each rejected transaction, unchanged, in the daily rejects with its 4-digit reason code and reason description, and stop the run with error code 999 if it cannot be kept. (restates ABTP-REQ-F-046, ABTP-REQ-F-047)
- **ABTP-C04-N-08**: The system shall report at the end of each run how many transactions were processed and how many were rejected, and end with a warning (return code 4) when any were rejected, otherwise with return code 0. (restates ABTP-REQ-F-048, ABTP-REQ-F-049)

## Requirements

### Requirement 1: ABTP-REQ-F-032 (design note)

**Business need (ABTP-C04-N-01):** The system shall process every transaction in the day's file, posting those that pass all checks and rejecting the rest.

**As built today:** The system shall read every transaction in the daily transaction file in turn, count each one read as processed, check it, and stop when the file ends.

#### Acceptance criteria

1. The system shall read every transaction in the daily transaction file in turn, count each one read as processed, check it, and stop when the file ends. (rules ABTP-BR-040)
2. GIVEN Daily transactions in file: 10 WHEN the Daily Transaction Posting processes these inputs THEN All 10 are read and checked, and the processed count is 10. (ABTP-C04-AC-01; ABTP-BR-040)

### Requirement 2: ABTP-REQ-F-033 (business rule)

**Business need (ABTP-C04-N-01):** The system shall process every transaction in the day's file, posting those that pass all checks and rejecting the rest.

**As built today:** When a transaction passes all checks (rejection reason stays 0), the system shall post it; otherwise it shall add one to the rejected count and write it to the daily reject file instead of posting it.

#### Acceptance criteria

1. When a transaction passes all checks (rejection reason stays 0), the system shall post it; otherwise it shall add one to the rejected count and write it to the daily reject file instead of posting it. (rules ABTP-BR-041)
2. GIVEN Rejection reason: 0 WHEN the Daily Transaction Posting processes these inputs THEN The transaction is posted. (ABTP-C04-AC-02; ABTP-BR-041)
3. GIVEN Rejection reason: 101 'ACCOUNT RECORD NOT FOUND' WHEN the Daily Transaction Posting processes these inputs THEN The transaction is not posted, the rejected count goes up by 1, and it is written to the reject file. (ABTP-C04-AC-03; ABTP-BR-041)

### Requirement 3: ABTP-REQ-F-034 (business rule)

**Business need (ABTP-C04-N-02):** The system shall post each valid transaction by updating its category balance, then its account balances, then recording the posted transaction.

**As built today:** When a daily transaction passes validation, the system shall first update the transaction category balance, then update the account balances, and then write the posted transaction record.

#### Acceptance criteria

1. When a daily transaction passes validation, the system shall first update the transaction category balance, then update the account balances, and then write the posted transaction record. (rules ABTP-BR-042, ABTP-BR-043)
2. GIVEN Validation result: Passed; Amount: $25.00 WHEN the nightly posting batch processes these inputs THEN The category balance is increased by $25.00, then the account is updated, then the posted transaction is written. (ABTP-C04-AC-04; ABTP-BR-042)
3. GIVEN validation result: passed (reason 0); transaction amount: 50.00 WHEN the Transaction Posting processes these inputs THEN The category balance and the account balances each go up by 50.00, and the transaction is written to the transaction file. (ABTP-C04-AC-05; ABTP-BR-043)

### Requirement 4: ABTP-REQ-F-035 (design note)

**Business need (ABTP-C04-N-03):** The system shall add each posted transaction's amount to the category balance for its account, transaction type and category, create that balance at the transaction amount when none exists, and stop the run with error code 999 if the balance cannot be read or saved.

**As built today:** When a transaction is posted, the system shall look up the category balance for the account found in the card cross-reference, the transaction type and the transaction category.

#### Acceptance criteria

1. When a transaction is posted, the system shall look up the category balance for the account found in the card cross-reference, the transaction type and the transaction category. (rules ABTP-BR-044)
2. GIVEN Account: 00000012345; Transaction type: 01; Category: 0001 WHEN the Category Balance Posting processes these inputs THEN The balance record for 00000012345 / 01 / 0001 is looked up. (ABTP-C04-AC-07; ABTP-BR-044)

### Requirement 5: ABTP-REQ-F-036 (business rule)

**Business need (ABTP-C04-N-03):** The system shall add each posted transaction's amount to the category balance for its account, transaction type and category, create that balance at the transaction amount when none exists, and stop the run with error code 999 if the balance cannot be read or saved.

**As built today:** When no category balance exists for that account, type and category, the system shall display 'TCATBAL record not found for key : ' with the key and create a new category balance whose balance equals the transaction amount.

#### Acceptance criteria

1. When no category balance exists for that account, type and category, the system shall display 'TCATBAL record not found for key : ' with the key and create a new category balance whose balance equals the transaction amount. (rules ABTP-BR-045)
2. GIVEN Existing balance for 00000012345 / 01 / 0001: none; Transaction amount: 50.00 WHEN the Category Balance Posting processes these inputs THEN A new category balance of 50.00 is created. (ABTP-C04-AC-08; ABTP-BR-045)

### Requirement 6: ABTP-REQ-F-037 (business rule)

**Business need (ABTP-C04-N-03):** The system shall add each posted transaction's amount to the category balance for its account, transaction type and category, create that balance at the transaction amount when none exists, and stop the run with error code 999 if the balance cannot be read or saved.

**As built today:** When a category balance already exists for that account, type and category, the system shall add the transaction amount to it and save the updated balance.

#### Acceptance criteria

1. When a category balance already exists for that account, type and category, the system shall add the transaction amount to it and save the updated balance. (rules ABTP-BR-046)
2. GIVEN Existing category balance: 50.00; Transaction amount: 25.50 WHEN the Category Balance Posting processes these inputs THEN The category balance becomes 75.50. (ABTP-C04-AC-09; ABTP-BR-046)
3. GIVEN Existing category balance: 75.50; Transaction amount: -20.00 WHEN the Category Balance Posting processes these inputs THEN The category balance becomes 55.50. (ABTP-C04-AC-10; ABTP-BR-046)

### Requirement 7: ABTP-REQ-F-038 (error handling)

**Business need (ABTP-C04-N-03):** The system shall add each posted transaction's amount to the category balance for its account, transaction type and category, create that balance at the transaction amount when none exists, and stop the run with error code 999 if the balance cannot be read or saved.

**As built today:** If looking up the category balance fails for any reason other than found or not found, then the system shall display 'ERROR READING TRANSACTION BALANCE FILE' with the file status and abend with code 999.

#### Acceptance criteria

1. If looking up the category balance fails for any reason other than found or not found, then the system shall display 'ERROR READING TRANSACTION BALANCE FILE' with the file status and abend with code 999. (rules ABTP-BR-047)
2. GIVEN Category balance file status on read: not '00' or '23' WHEN the Category Balance Posting processes these inputs THEN 'ERROR READING TRANSACTION BALANCE FILE' is shown and the job abends with code 999. (ABTP-C04-AC-11; ABTP-BR-047)

### Requirement 8: ABTP-REQ-F-039 (error handling)

**Business need (ABTP-C04-N-03):** The system shall add each posted transaction's amount to the category balance for its account, transaction type and category, create that balance at the transaction amount when none exists, and stop the run with error code 999 if the balance cannot be read or saved.

**As built today:** If creating or saving a category balance fails, then the system shall display 'ERROR WRITING TRANSACTION BALANCE FILE' (create) or 'ERROR REWRITING TRANSACTION BALANCE FILE' (update) with the file status and abend with code 999.

#### Acceptance criteria

1. If creating or saving a category balance fails, then the system shall display 'ERROR WRITING TRANSACTION BALANCE FILE' (create) or 'ERROR REWRITING TRANSACTION BALANCE FILE' (update) with the file status and abend with code 999. (rules ABTP-BR-048)
2. GIVEN Category balance exists: no; Write status: not '00' WHEN the Category Balance Posting processes these inputs THEN 'ERROR WRITING TRANSACTION BALANCE FILE' is shown and the job abends with code 999. (ABTP-C04-AC-12; ABTP-BR-048)
3. GIVEN Category balance exists: yes; Rewrite status: not '00' WHEN the Category Balance Posting processes these inputs THEN 'ERROR REWRITING TRANSACTION BALANCE FILE' is shown and the job abends with code 999. (ABTP-C04-AC-13; ABTP-BR-048)

### Requirement 9: ABTP-REQ-F-040 (business rule)

**Business need (ABTP-C04-N-04):** The system shall add each posted amount to the account's current balance, and also to its current-cycle credit when the amount is zero or more, or to its current-cycle debit when it is negative.

**As built today:** When a validated transaction is posted, the system shall add its amount to the account's current balance.

#### Acceptance criteria

1. When a validated transaction is posted, the system shall add its amount to the account's current balance. (rules ABTP-BR-049)
2. GIVEN Current balance: $1,000.00; Transaction amount: $120.00 WHEN the nightly posting batch processes these inputs THEN Current balance becomes $1,120.00. (ABTP-C04-AC-14; ABTP-BR-049)
3. GIVEN Current balance: $1,120.00; Transaction amount: -$40.00 WHEN the nightly posting batch processes these inputs THEN Current balance becomes $1,080.00. (ABTP-C04-AC-15; ABTP-BR-049)

### Requirement 10: ABTP-REQ-F-041 (business rule)

**Business need (ABTP-C04-N-04):** The system shall add each posted amount to the account's current balance, and also to its current-cycle credit when the amount is zero or more, or to its current-cycle debit when it is negative.

**As built today:** When the posted amount is zero or more, the system shall add it to the account's current-cycle credit total, and otherwise add the negative amount as-is to the current-cycle debit total.

#### Acceptance criteria

1. When the posted amount is zero or more, the system shall add it to the account's current-cycle credit total, and otherwise add the negative amount as-is to the current-cycle debit total. (rules ABTP-BR-050)
2. GIVEN Cycle credit: $300.00; Transaction amount: $120.00 WHEN the nightly posting batch processes these inputs THEN Cycle credit becomes $420.00; cycle debit is unchanged. (ABTP-C04-AC-16; ABTP-BR-050)
3. GIVEN Cycle debit: -$50.00; Transaction amount: -$40.00 WHEN the nightly posting batch processes these inputs THEN Cycle debit becomes -$90.00; cycle credit is unchanged. (ABTP-C04-AC-17; ABTP-BR-050)

### Requirement 11: ABTP-REQ-F-042 (error handling)

**Business need (ABTP-C04-N-05):** The system shall record reason 109 'ACCOUNT RECORD NOT FOUND' when the account cannot be saved because it no longer exists, while still recording the transaction as posted and not as a reject.

**As built today:** If the updated account cannot be saved because the account record is not found, then the system shall set reason code 109 with the description 'ACCOUNT RECORD NOT FOUND', while still writing the transaction as posted and not counting or writing it as a reject.

#### Acceptance criteria

1. If the updated account cannot be saved because the account record is not found, then the system shall set reason code 109 with the description 'ACCOUNT RECORD NOT FOUND', while still writing the transaction as posted and not counting or writing it as a reject. (rules ABTP-BR-051)
2. GIVEN Account record at save time: Not found; Transaction amount: $75.00 WHEN the nightly posting batch processes these inputs THEN Reason 109 'ACCOUNT RECORD NOT FOUND' is set internally, the posted transaction is still written, and no reject record is produced. (ABTP-C04-AC-18; ABTP-BR-051)

### Requirement 12: ABTP-REQ-F-043 (business rule)

**Business need (ABTP-C04-N-06):** The system shall record each posted transaction with all its original details (id, type, category, source, description, amount, merchant, card number and original timestamp) and the run's processing timestamp, and stop the run with error code 999 if it cannot be recorded.

**As built today:** When a daily transaction passes validation, the system shall write a posted transaction record carrying the daily record's ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number and original timestamp.

#### Acceptance criteria

1. When a daily transaction passes validation, the system shall write a posted transaction record carrying the daily record's ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number and original timestamp. (rules ABTP-BR-052)
2. GIVEN Transaction ID: 0000000000000123; Original timestamp: 2025-04-28-10.15.00.000000; Validation result: Passed WHEN the nightly posting batch processes these inputs THEN The transaction file gets a record with ID 0000000000000123, the same details and original timestamp 2025-04-28-10.15.00.000000. (ABTP-C04-AC-19; ABTP-BR-052)

### Requirement 13: ABTP-REQ-F-044 (design note)

**Business need (ABTP-C04-N-06):** The system shall record each posted transaction with all its original details (id, type, category, source, description, amount, merchant, card number and original timestamp) and the run's processing timestamp, and stop the run with error code 999 if it cannot be recorded.

**As built today:** The system shall stamp each posted transaction with the processing date and time of the run in the form YYYY-MM-DD-HH.MM.SS.hh0000.

#### Acceptance criteria

1. The system shall stamp each posted transaction with the processing date and time of the run in the form YYYY-MM-DD-HH.MM.SS.hh0000. (rules ABTP-BR-053)
2. GIVEN A posting run that processes a valid transaction at 14:05:09.37 on 2026-12-02 WHEN The posted transaction is recorded THEN Its processing timestamp is 2026-12-02-14.05.09.370000 (ABTP-C04-AC-25; ABTP-BR-053)

### Requirement 14: ABTP-REQ-F-045 (business rule)

**Business need (ABTP-C04-N-06):** The system shall record each posted transaction with all its original details (id, type, category, source, description, amount, merchant, card number and original timestamp) and the run's processing timestamp, and stop the run with error code 999 if it cannot be recorded.

**As built today:** If writing the posted transaction fails, then the system shall display 'ERROR WRITING TO TRANSACTION FILE' with the file status and abend with code 999.

#### Acceptance criteria

1. If writing the posted transaction fails, then the system shall display 'ERROR WRITING TO TRANSACTION FILE' with the file status and abend with code 999. (rules ABTP-BR-043, ABTP-BR-054)
2. GIVEN validation result: passed (reason 0); transaction file write: fails (status not '00') WHEN the Transaction Posting processes these inputs THEN The run shows 'ERROR WRITING TO TRANSACTION FILE' and the file status, then ends abnormally. (ABTP-C04-AC-06; ABTP-BR-043)
3. GIVEN Transaction file write status: 22 (duplicate key) WHEN the nightly posting batch processes these inputs THEN 'ERROR WRITING TO TRANSACTION FILE' and the file status are displayed and the job abends with code 999. (ABTP-C04-AC-20; ABTP-BR-054)

### Requirement 15: ABTP-REQ-F-046 (side effect)

**Business need (ABTP-C04-N-07):** The system shall keep each rejected transaction, unchanged, in the daily rejects with its 4-digit reason code and reason description, and stop the run with error code 999 if it cannot be kept.

**As built today:** When a transaction is rejected, the system shall write to the daily reject file a 430-byte record made of the original 350-byte transaction followed by an 80-byte trailer holding the 4-digit reason code and the 76-character reason description.

#### Acceptance criteria

1. When a transaction is rejected, the system shall write to the daily reject file a 430-byte record made of the original 350-byte transaction followed by an 80-byte trailer holding the 4-digit reason code and the 76-character reason description. (rules ABTP-BR-055)
2. GIVEN Transaction: card not in cross-reference WHEN the Transaction Rejection processes these inputs THEN Reject record = original transaction + '0100' + 'INVALID CARD NUMBER FOUND' padded to 76 characters. (ABTP-C04-AC-21; ABTP-BR-055)

### Requirement 16: ABTP-REQ-F-047 (error handling)

**Business need (ABTP-C04-N-07):** The system shall keep each rejected transaction, unchanged, in the daily rejects with its 4-digit reason code and reason description, and stop the run with error code 999 if it cannot be kept.

**As built today:** If writing a rejected transaction to the daily reject file fails, then the system shall display 'ERROR WRITING TO REJECTS FILE' with the file status and abend with code 999.

#### Acceptance criteria

1. If writing a rejected transaction to the daily reject file fails, then the system shall display 'ERROR WRITING TO REJECTS FILE' with the file status and abend with code 999. (rules ABTP-BR-056)
2. GIVEN Reject file write status: not '00' WHEN the Transaction Rejection processes these inputs THEN 'ERROR WRITING TO REJECTS FILE' is shown and the job abends with code 999. (ABTP-C04-AC-22; ABTP-BR-056)

### Requirement 17: ABTP-REQ-F-048 (formatting)

**Business need (ABTP-C04-N-08):** The system shall report at the end of each run how many transactions were processed and how many were rejected, and end with a warning (return code 4) when any were rejected, otherwise with return code 0.

**As built today:** When all transactions have been read, the system shall close all its files and report 'TRANSACTIONS PROCESSED :' and 'TRANSACTIONS REJECTED :' with the two counts, the processed count including the rejected ones.

#### Acceptance criteria

1. When all transactions have been read, the system shall close all its files and report 'TRANSACTIONS PROCESSED :' and 'TRANSACTIONS REJECTED :' with the two counts, the processed count including the rejected ones. (rules ABTP-BR-057)
2. GIVEN A daily transaction file of 10 transactions, 3 of which fail validation WHEN All transactions have been read THEN The run closes its files and reports 'TRANSACTIONS PROCESSED :' with 10 and 'TRANSACTIONS REJECTED :' with 3 (ABTP-C04-AC-26; ABTP-BR-057)

### Requirement 18: ABTP-REQ-F-049 (error handling)

**Business need (ABTP-C04-N-08):** The system shall report at the end of each run how many transactions were processed and how many were rejected, and end with a warning (return code 4) when any were rejected, otherwise with return code 0.

**As built today:** When at least one transaction was rejected in the run, the system shall end with job return code 4 (warning), and otherwise end with return code 0.

#### Acceptance criteria

1. When at least one transaction was rejected in the run, the system shall end with job return code 4 (warning), and otherwise end with return code 0. (rules ABTP-BR-058)
2. GIVEN Rejected count: 2 WHEN the Daily Transaction Posting processes these inputs THEN Return code 4. (ABTP-C04-AC-23; ABTP-BR-058)
3. GIVEN Rejected count: 0 WHEN the Daily Transaction Posting processes these inputs THEN Return code 0. (ABTP-C04-AC-24; ABTP-BR-058)

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVACT01Y

File record of CBTRN02C. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of CBTRN02C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVTRA01Y

File record of CBTRN02C. Source: `app/cpy/CVTRA01Y.cpy`.

Record `TRAN-CAT-BAL-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-CAT-KEY |  |  | group |  |  |  |
| TRANCAT-ACCT-ID | TRAN-CAT-KEY | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| TRANCAT-TYPE-CD | TRAN-CAT-KEY | X(02) | text, 2 characters |  |  |  |
| TRANCAT-CD | TRAN-CAT-KEY | 9(04) | unsigned integer, 4 digits (zoned decimal) |  |  |  |
| TRAN-CAT-BAL |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) |  |  |  |
| FILLER |  | X(22) | text, 22 characters |  |  |  |

#### CVTRA05Y

File record of CBTRN02C. Source: `app/cpy/CVTRA05Y.cpy`.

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

#### CVTRA06Y

File record of CBTRN02C. Source: `app/cpy/CVTRA06Y.cpy`.

Record `DALYTRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| DALYTRAN-ID |  | X(16) | text, 16 characters |  |  |  |
| DALYTRAN-TYPE-CD |  | X(02) | text, 2 characters |  |  |  |
| DALYTRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) |  |  |  |
| DALYTRAN-SOURCE |  | X(10) | text, 10 characters |  |  |  |
| DALYTRAN-DESC |  | X(100) | text, 100 characters |  |  |  |
| DALYTRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) |  |  |  |
| DALYTRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| DALYTRAN-MERCHANT-NAME |  | X(50) | text, 50 characters |  |  |  |
| DALYTRAN-MERCHANT-CITY |  | X(50) | text, 50 characters |  |  |  |
| DALYTRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters |  |  |  |
| DALYTRAN-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| DALYTRAN-ORIG-TS |  | X(26) | text, 26 characters |  |  |  |
| DALYTRAN-PROC-TS |  | X(26) | text, 26 characters |  |  |  |
| FILLER |  | X(20) | text, 20 characters |  |  |  |


## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-040 | Drive daily transaction posting loop | design note | THE Daily Transaction Posting SHALL read every transaction in the daily transaction file in turn, count each one read as processed, check it, and stop when the file ends. | high | app/cbl/CBTRN02C.cbl:202-231, app/cbl/CBTRN02C.cbl:176-186, app/cbl/CBTRN02C.cbl:81-84, app/cbl/CBTRN02C.cbl:446-465 |
| ABTP-BR-041 | Drive daily transaction posting loop | business rule | WHEN a transaction passes all checks (rejection reason stays 0), THE Daily Transaction Posting SHALL post it; otherwise it SHALL add one to the rejected count and write it to the daily reject file instead of posting it. | high | app/cbl/CBTRN02C.cbl:202-231, app/cbl/CBTRN02C.cbl:176-186, app/cbl/CBTRN02C.cbl:81-84, app/cbl/CBTRN02C.cbl:446-465 |
| ABTP-BR-042 | Sequence posting of a valid transaction | design note | WHEN a daily transaction passes validation, THE nightly posting batch SHALL first update the transaction category balance, then update the account balances, and then write the posted transaction record. | medium | app/cbl/CBTRN02C.cbl:424, app/cbl/CBTRN02C.cbl:440-442 |
| ABTP-BR-043 | Post validated transaction sequence | business rule | WHEN a daily transaction passes validation, THE Transaction Posting SHALL first update the category balance, then update the account, then record the transaction, ending the run abnormally if recording the transaction fails (message 'ERROR WRITING TO TRANSACTION FILE'). | medium | app/cbl/CBTRN02C.cbl:210-213, app/cbl/CBTRN02C.cbl:424-444, app/cbl/CBTRN02C.cbl:562-579 |
| ABTP-BR-044 | Locate existing category balance record | design note | WHEN a transaction is posted, THE Category Balance Posting SHALL look up the category balance for the account found in the card cross-reference, the transaction type and the transaction category. | high | app/cbl/CBTRN02C.cbl:467-542, app/cbl/CBTRN02C.cbl:91-97, app/cbl/CBTRN02C.cbl:424-442, app/cbl/CBTRN02C.cbl:707-711 |
| ABTP-BR-045 | Locate existing category balance record | business rule | WHEN no category balance exists for that account, type and category, THE Category Balance Posting SHALL display 'TCATBAL record not found for key : ' with the key and create a new category balance whose balance equals the transaction amount. | high | app/cbl/CBTRN02C.cbl:467-542, app/cbl/CBTRN02C.cbl:91-97, app/cbl/CBTRN02C.cbl:424-442, app/cbl/CBTRN02C.cbl:707-711 |
| ABTP-BR-046 | Add amount to existing category balance | business rule | WHEN a category balance already exists for that account, type and category, THE Category Balance Posting SHALL add the transaction amount to it and save the updated balance. | high | app/cbl/CBTRN02C.cbl:467-542, app/cbl/CBTRN02C.cbl:91-97, app/cbl/CBTRN02C.cbl:424-442, app/cbl/CBTRN02C.cbl:707-711 |
| ABTP-BR-047 | Locate existing category balance record | error handling | WHEN looking up the category balance fails for any reason other than found or not found, THE Category Balance Posting SHALL display 'ERROR READING TRANSACTION BALANCE FILE' with the file status and end the run abnormally with abend code 999. | high | app/cbl/CBTRN02C.cbl:467-542, app/cbl/CBTRN02C.cbl:91-97, app/cbl/CBTRN02C.cbl:424-442, app/cbl/CBTRN02C.cbl:707-711 |
| ABTP-BR-048 | Create new category balance record | error handling | WHEN creating or saving a category balance fails, THE Category Balance Posting SHALL display 'ERROR WRITING TRANSACTION BALANCE FILE' (create) or 'ERROR REWRITING TRANSACTION BALANCE FILE' (update) with the file status and end the run abnormally with abend code 999. | high | app/cbl/CBTRN02C.cbl:467-542, app/cbl/CBTRN02C.cbl:91-97, app/cbl/CBTRN02C.cbl:424-442, app/cbl/CBTRN02C.cbl:707-711 |
| ABTP-BR-049 | Update account balances for posted transaction | business rule | WHEN a validated transaction is posted, THE nightly posting batch SHALL add its amount to the account's current balance. | high | app/cbl/CBTRN02C.cbl:545-560, app/cbl/CBTRN02C.cbl:424-444, app/cbl/CBTRN02C.cbl:207-216 |
| ABTP-BR-050 | Update account balances for posted transaction | business rule | WHEN the posted amount is zero or more, THE nightly posting batch SHALL add it to the account's current-cycle credit total; otherwise it SHALL add the negative amount as-is to the current-cycle debit total, making that total more negative. | high | app/cbl/CBTRN02C.cbl:545-560, app/cbl/CBTRN02C.cbl:424-444, app/cbl/CBTRN02C.cbl:207-216 |
| ABTP-BR-051 | Update account balances for posted transaction | error handling | WHEN the updated account cannot be saved because the account record is not found, THE nightly posting batch SHALL set reason code 109 with the description 'ACCOUNT RECORD NOT FOUND', but the transaction is still written as posted and is not counted or written as a reject. | high | app/cbl/CBTRN02C.cbl:545-560, app/cbl/CBTRN02C.cbl:424-444, app/cbl/CBTRN02C.cbl:207-216 |
| ABTP-BR-052 | Assemble posted transaction record | business rule | WHEN a daily transaction passes validation, THE nightly posting batch SHALL write a posted transaction record carrying the daily record's ID, type, category, source, description, amount, merchant ID, name, city and ZIP, card number and original timestamp. | high | app/cbl/CBTRN02C.cbl:424-444, app/cbl/CBTRN02C.cbl:692-705, app/cbl/CBTRN02C.cbl:150-174, app/cbl/CBTRN02C.cbl:562-579 |
| ABTP-BR-053 | Assemble posted transaction record | design note | THE nightly posting batch SHALL stamp each posted transaction with the processing date and time of the run, in the form YYYY-MM-DD-HH.MM.SS.hh0000 (hundredths of a second followed by '0000'). | high | app/cbl/CBTRN02C.cbl:424-444, app/cbl/CBTRN02C.cbl:692-705, app/cbl/CBTRN02C.cbl:150-174, app/cbl/CBTRN02C.cbl:562-579 |
| ABTP-BR-054 | Write posted transaction | error handling | WHEN writing the posted transaction fails, THE nightly posting batch SHALL display 'ERROR WRITING TO TRANSACTION FILE' with the file status and abend the run with code 999. | high | app/cbl/CBTRN02C.cbl:424-444, app/cbl/CBTRN02C.cbl:692-705, app/cbl/CBTRN02C.cbl:150-174, app/cbl/CBTRN02C.cbl:562-579 |
| ABTP-BR-055 | Write rejected transaction with reason | side effect | WHEN a transaction is rejected, THE Transaction Rejection SHALL write to the daily reject file (DALYREJS) a 430-byte record: the original 350-byte transaction followed by an 80-byte trailer holding the 4-digit reason code and the 76-character reason description. | high | app/cbl/CBTRN02C.cbl:202-231, app/cbl/CBTRN02C.cbl:176-186, app/cbl/CBTRN02C.cbl:81-84, app/cbl/CBTRN02C.cbl:446-465 |
| ABTP-BR-056 | Write rejected transaction with reason | error handling | WHEN writing a rejected transaction to the daily reject file fails, THE Transaction Rejection SHALL display 'ERROR WRITING TO REJECTS FILE' with the file status and end the run abnormally with abend code 999. | high | app/cbl/CBTRN02C.cbl:202-231, app/cbl/CBTRN02C.cbl:176-186, app/cbl/CBTRN02C.cbl:81-84, app/cbl/CBTRN02C.cbl:446-465 |
| ABTP-BR-057 | Drive daily transaction posting loop | formatting | WHEN all transactions have been read, THE Daily Transaction Posting SHALL close all its files and report 'TRANSACTIONS PROCESSED :' and 'TRANSACTIONS REJECTED :' with the two counts, the processed count including the rejected ones. | high | app/cbl/CBTRN02C.cbl:202-231, app/cbl/CBTRN02C.cbl:176-186, app/cbl/CBTRN02C.cbl:81-84, app/cbl/CBTRN02C.cbl:446-465 |
| ABTP-BR-058 | Signal warning completion when rejects exist | error handling | WHEN at least one transaction was rejected in the run, THE Daily Transaction Posting SHALL end with job return code 4 (warning); otherwise it ends with return code 0. | high | app/cbl/CBTRN02C.cbl:202-231, app/cbl/CBTRN02C.cbl:176-186, app/cbl/CBTRN02C.cbl:81-84, app/cbl/CBTRN02C.cbl:446-465 |

### Worked examples

- ABTP-BR-040: Daily transactions in file = 10 → All 10 are read and checked, and the processed count is 10.
- ABTP-BR-041: Rejection reason = 0 → The transaction is posted.
- ABTP-BR-041: Rejection reason = 101 'ACCOUNT RECORD NOT FOUND' → The transaction is not posted, the rejected count goes up by 1, and it is written to the reject file.
- ABTP-BR-042: Validation result = Passed; Amount = $25.00 → The category balance is increased by $25.00, then the account is updated, then the posted transaction is written.
- ABTP-BR-043: validation result = passed (reason 0); transaction amount = 50.00 → The category balance and the account balances each go up by 50.00, and the transaction is written to the transaction file.
- ABTP-BR-043: validation result = passed (reason 0); transaction file write = fails (status not '00') → The run shows 'ERROR WRITING TO TRANSACTION FILE' and the file status, then ends abnormally.
- ABTP-BR-044: Account = 00000012345; Transaction type = 01; Category = 0001 → The balance record for 00000012345 / 01 / 0001 is looked up.
- ABTP-BR-045: Existing balance for 00000012345 / 01 / 0001 = none; Transaction amount = 50.00 → A new category balance of 50.00 is created.
- ABTP-BR-046: Existing category balance = 50.00; Transaction amount = 25.50 → The category balance becomes 75.50.
- ABTP-BR-046: Existing category balance = 75.50; Transaction amount = -20.00 → The category balance becomes 55.50.
- ABTP-BR-047: Category balance file status on read = not '00' or '23' → 'ERROR READING TRANSACTION BALANCE FILE' is shown and the job abends with code 999.
- ABTP-BR-048: Category balance exists = no; Write status = not '00' → 'ERROR WRITING TRANSACTION BALANCE FILE' is shown and the job abends with code 999.
- ABTP-BR-048: Category balance exists = yes; Rewrite status = not '00' → 'ERROR REWRITING TRANSACTION BALANCE FILE' is shown and the job abends with code 999.
- ABTP-BR-049: Current balance = $1,000.00; Transaction amount = $120.00 → Current balance becomes $1,120.00.
- ABTP-BR-049: Current balance = $1,120.00; Transaction amount = -$40.00 → Current balance becomes $1,080.00.
- ABTP-BR-050: Cycle credit = $300.00; Transaction amount = $120.00 → Cycle credit becomes $420.00; cycle debit is unchanged.
- ABTP-BR-050: Cycle debit = -$50.00; Transaction amount = -$40.00 → Cycle debit becomes -$90.00; cycle credit is unchanged.
- ABTP-BR-051: Account record at save time = Not found; Transaction amount = $75.00 → Reason 109 'ACCOUNT RECORD NOT FOUND' is set internally, the posted transaction is still written, and no reject record is produced.
- ABTP-BR-052: Transaction ID = 0000000000000123; Original timestamp = 2025-04-28-10.15.00.000000; Validation result = Passed → The transaction file gets a record with ID 0000000000000123, the same details and original timestamp 2025-04-28-10.15.00.000000.
- ABTP-BR-054: Transaction file write status = 22 (duplicate key) → 'ERROR WRITING TO TRANSACTION FILE' and the file status are displayed and the job abends with code 999.
- ABTP-BR-055: Transaction = card not in cross-reference → Reject record = original transaction + '0100' + 'INVALID CARD NUMBER FOUND' padded to 76 characters.
- ABTP-BR-056: Reject file write status = not '00' → 'ERROR WRITING TO REJECTS FILE' is shown and the job abends with code 999.
- ABTP-BR-058: Rejected count = 2 → Return code 4.
- ABTP-BR-058: Rejected count = 0 → Return code 0.

## Decision tables

#### Category balance posting

| Category balance lookup for account, type and category | Category balance action | Rule |
|---|---|---|
| Not found | Display 'TCATBAL record not found for key : ' and create a new category balance equal to the transaction amount | ABTP-BR-045 |
| Found | Add the transaction amount to the category balance and save it | ABTP-BR-046 |
| Other failure | Display 'ERROR READING TRANSACTION BALANCE FILE' and abend with code 999 | ABTP-BR-047 |


## Design notes

- ABTP-BR-040: A nightly scheduled job that goes through the day's transaction feed in order, adds one to a processed counter for each transaction, validates it, and finishes at the end of the feed.
- ABTP-BR-042: Posting is one unit of work in a fixed order: category balance, then account, then posted transaction. The new application should make the three updates succeed or fail together.
- ABTP-BR-044: A keyed lookup of the category balance by account id (from the card cross-reference), transaction type and transaction category, creating the balance when it does not exist.
- ABTP-BR-053: Take the processing timestamp from the system clock and format it as YYYY-MM-DD-HH.MM.SS followed by the hundredths of a second and '0000'. Store it as a timestamp, and use this text form only where a consumer needs it.

## Open questions

- SME-042: During daily posting, if the account cannot be found when its balance is being updated (reject reason 109), what should happen to the transaction? Should it be rejected, counted, or still written to the transaction master? Note that the category balance has already been updated by then. (Business analyst, account posting) On ABTP-BR-042, ABTP-BR-043, ABTP-BR-050, ABTP-BR-051, ABTP-BR-047, ABTP-BR-048, ABTP-BR-041, ABTP-BR-056, ABTP-BR-057, ABTP-BR-058, ABTP-BR-053, ABTP-BR-054.
- SME-043: For each transaction, daily posting updates the category balance and the account and writes the posted transaction. Should these three updates succeed or fail together, and how should a restart after a failure avoid posting a transaction twice? (Batch architecture team) On ABTP-BR-042, ABTP-BR-043, ABTP-BR-050, ABTP-BR-051, ABTP-BR-047, ABTP-BR-048, ABTP-BR-041, ABTP-BR-056, ABTP-BR-057, ABTP-BR-058, ABTP-BR-053, ABTP-BR-054.
- SME-044: Reject reasons 101 and 109 each appear with two different descriptions, for example 'ACCOUNT RECORD (ACCOUNT-FILE) NOT FOUND' and 'ACCOUNT RECORD NOT FOUND'. Which exact text must appear on the reject record? (Business analyst, transaction rejection) On ABTP-BR-042, ABTP-BR-043, ABTP-BR-050, ABTP-BR-051, ABTP-BR-047, ABTP-BR-048, ABTP-BR-041, ABTP-BR-056, ABTP-BR-057, ABTP-BR-058, ABTP-BR-053, ABTP-BR-054.
- SME-045: The job documentation says daily posting loads the daily transaction file, creates category balances and updates the transaction master. Does that fully match the posting behaviour described in the rules? (Application SME) On ABTP-BR-042, ABTP-BR-043, ABTP-BR-050, ABTP-BR-051, ABTP-BR-047, ABTP-BR-048, ABTP-BR-041, ABTP-BR-056, ABTP-BR-057, ABTP-BR-058, ABTP-BR-053, ABTP-BR-054.
- DEF-005: Is this intended? Reason 109 is set when the account rewrite fails, but the post/reject decision has already been made: the posted transaction is still written, the transaction is not counted as rejected, no reject record is written and the run's return code is not affected, so the balance update is silently lost. (Subject-matter expert) On ABTP-BR-050, ABTP-BR-051.
- DEF-116: Is this intended? If rewriting the account record fails, the code sets reason 109 'ACCOUNT RECORD NOT FOUND' after validation has already finished. Nothing reads that reason afterwards, so the transaction is still written and counted as posted, and no reject record is produced. The category balance has also already been updated by then. (Subject-matter expert) On ABTP-BR-043.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (26 in all).
