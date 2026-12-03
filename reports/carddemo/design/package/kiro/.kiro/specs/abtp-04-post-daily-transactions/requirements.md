# Requirements: Post daily transactions (ABTP-C04)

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
