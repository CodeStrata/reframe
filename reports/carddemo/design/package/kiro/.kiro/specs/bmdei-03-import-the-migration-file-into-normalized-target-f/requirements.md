# Requirements: Import the migration file into normalized target files (BMDEI-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

System Configuration Migration · Branch Migration Data Export and Import · runs as scheduled job · risk high

## Introduction

A scheduled job for branch migration operators at the destination. It reads the migration file and writes each customer, account, card cross-reference, transaction and card record to its own target store, copied exactly as exported, then reports counts for each type. It must never alter a value, drop a recognised record or count a record it did not write. Its closing 'no validation errors' message checks nothing, so the team must not rely on it.

**User story:** As a branch migration operator at the destination, I want the migration file read and each record written to its normalized target file, so that the transferred customers, accounts, cards, cross-references and transactions are available at the destination branch.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **BMDEI-C03-N-01**: The system shall produce, from each import, separate new target stores for customers, accounts, card cross-references and transactions, plus an import error log. (restates BMDEI-REQ-F-018)
- **BMDEI-C03-N-02**: The system shall import as a scheduled job that reads the migration file produced by the export, without changing it, and fills the target stores and the error log. (restates BMDEI-REQ-F-019)
- **BMDEI-C03-N-03**: The system shall keep all the new target stores and the error log when the import completes normally. (restates BMDEI-REQ-F-020)
- **BMDEI-C03-N-04**: The system shall announce the start of each import with 'CBIMPORT: Starting Customer Data Import' followed by the import date as YYYY-MM-DD and time as HH:MM:SS from the system clock. (restates BMDEI-REQ-F-021)
- **BMDEI-C03-N-05**: The system shall read every record of the migration file in sequence order and count each one read in Total Records Read, without counting the end of the file. (restates BMDEI-REQ-F-022)
- **BMDEI-C03-N-06**: The system shall send each migration record to the import for its type ('C' customer, 'A' account, 'X' card cross-reference, 'T' transaction, 'D' card) and treat any other type as unknown. (restates BMDEI-REQ-F-023)
- **BMDEI-C03-N-07**: The system shall create one customer at the destination for each customer record, with its id, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government-issued id, date of birth, EFT account id, primary cardholder indicator and FICO score. (restates BMDEI-REQ-F-024)
- **BMDEI-C03-N-08**: The system shall create one account at the destination for each account record, with its id, active status, current balance, credit limit, cash credit limit, open, expiration and reissue dates, current cycle credit and debit, ZIP and group id. (restates BMDEI-REQ-F-025)
- **BMDEI-C03-N-09**: The system shall create one card cross-reference at the destination for each cross-reference record, linking the card number to its customer id and account id. (restates BMDEI-REQ-F-026)
- **BMDEI-C03-N-10**: The system shall create one transaction at the destination for each transaction record, with its id, type and category codes, source, description, amount, merchant id, name, city and ZIP, card number, and origination and processing timestamps. (restates BMDEI-REQ-F-027)
- **BMDEI-C03-N-11**: The system shall create one card at the destination for each card record, with its card number, account id, CVV, embossed name, expiration date and active status, unmasked. (restates BMDEI-REQ-N-002)
- **BMDEI-C03-N-12**: The system shall bring every value across exactly as it was exported, without checking or changing statuses, balances, limits, dates or identifiers. (restates BMDEI-REQ-F-028)
- **BMDEI-C03-N-13**: The system shall count, by type, only the customers, accounts, cross-references, transactions and cards that were actually written at the destination. (restates BMDEI-REQ-F-029)
- **BMDEI-C03-N-14**: The system shall end each import by reporting total records read, customers, accounts, cross-references, transactions and cards imported, error records written and unknown record types. (restates BMDEI-REQ-F-030)
- **BMDEI-C03-N-15**: The system shall close every import with 'CBIMPORT: Import validation completed' and 'CBIMPORT: No validation errors detected'. No check stands behind these messages, and they appear even when unknown record types were logged. (restates BMDEI-REQ-F-031)

## Requirements

### Requirement 1: BMDEI-REQ-F-018 (design note)

**Business need (BMDEI-C03-N-01):** The system shall produce, from each import, separate new target stores for customers, accounts, card cross-references and transactions, plus an import error log.

**As built today:** The system shall create new files for customers (AWS.M2.CARDDEMO.CUSTDATA.IMPORT, 500-byte records), accounts (AWS.M2.CARDDEMO.ACCTDATA.IMPORT, 300-byte), card cross-references (AWS.M2.CARDDEMO.CARDXREF.IMPORT, 50-byte), transactions (AWS.M2.CARDDEMO.TRANSACT.IMPORT, 350-byte) and an import error file (AWS.M2.CARDDEMO.IMPORT.ERRORS, 132-byte records).

#### Acceptance criteria

1. The system shall create new files for customers (AWS.M2.CARDDEMO.CUSTDATA.IMPORT, 500-byte records), accounts (AWS.M2.CARDDEMO.ACCTDATA.IMPORT, 300-byte), card cross-references (AWS.M2.CARDDEMO.CARDXREF.IMPORT, 50-byte), transactions (AWS.M2.CARDDEMO.TRANSACT.IMPORT, 350-byte) and an import error file (AWS.M2.CARDDEMO.IMPORT.ERRORS, 132-byte records). (rules BMDEI-BR-019, BMDEI-BR-020)
2. GIVEN job step: ends normally WHEN the card data import job processes these inputs THEN The four import files are catalogued with fixed records of 500, 300, 50 and 350 bytes. (BMDEI-C03-AC-01; BMDEI-BR-019)
3. GIVEN job step: ends normally WHEN the card data import job processes these inputs THEN AWS.M2.CARDDEMO.IMPORT.ERRORS is catalogued. (BMDEI-C03-AC-02; BMDEI-BR-020)

### Requirement 2: BMDEI-REQ-F-019 (design note)

**Business need (BMDEI-C03-N-02):** The system shall import as a scheduled job that reads the migration file produced by the export, without changing it, and fills the target stores and the error log.

**As built today:** The system shall run the import program (CBIMPORT) from AWS.M2.CARDDEMO.LOADLIB, reading the export file AWS.M2.CARDDEMO.EXPORT.DATA as shared input to produce the customer, account, cross-reference, transaction and error files.

#### Acceptance criteria

1. The system shall run the import program (CBIMPORT) from AWS.M2.CARDDEMO.LOADLIB, reading the export file AWS.M2.CARDDEMO.EXPORT.DATA as shared input to produce the customer, account, cross-reference, transaction and error files. (rules BMDEI-BR-021)
2. GIVEN export file: AWS.M2.CARDDEMO.EXPORT.DATA built by the export job WHEN the card data import job processes these inputs THEN CBIMPORT reads it and splits it into the import files. (BMDEI-C03-AC-03; BMDEI-BR-021)

### Requirement 3: BMDEI-REQ-F-020 (error handling)

**Business need (BMDEI-C03-N-03):** The system shall keep all the new target stores and the error log when the import completes normally.

**As built today:** When the import step ends normally, the system shall keep and catalogue all five new files.

#### Acceptance criteria

1. When the import step ends normally, the system shall keep and catalogue all five new files. (rules BMDEI-BR-022)
2. GIVEN job step: abends on a write error WHEN the card data import job processes these inputs THEN None of the import or error files is kept. (BMDEI-C03-AC-04; BMDEI-BR-022)

### Requirement 4: BMDEI-REQ-F-021 (formatting)

**Business need (BMDEI-C03-N-04):** The system shall announce the start of each import with 'CBIMPORT: Starting Customer Data Import' followed by the import date as YYYY-MM-DD and time as HH:MM:SS from the system clock.

**As built today:** When the import starts, the system shall print 'CBIMPORT: Starting Customer Data Import' and then the import date as YYYY-MM-DD and time as HH:MM:SS taken from the system clock.

#### Acceptance criteria

1. When the import starts, the system shall print 'CBIMPORT: Starting Customer Data Import' and then the import date as YYYY-MM-DD and time as HH:MM:SS taken from the system clock. (rules BMDEI-BR-023)
2. GIVEN The system clock reads 2026-03-16 06:05:09 when the import starts WHEN The import job begins THEN It prints 'CBIMPORT: Starting Customer Data Import', then the import date '2026-03-16' and time '06:05:09' (BMDEI-C03-AC-21; BMDEI-BR-023)

### Requirement 5: BMDEI-REQ-F-022 (side effect)

**Business need (BMDEI-C03-N-05):** The system shall read every record of the migration file in sequence order and count each one read in Total Records Read, without counting the end of the file.

**As built today:** The system shall read the export file record by record in key order until end of file (status '10'), adding 1 to Total Records Read for every record read before routing it, the end-of-file read not being counted.

#### Acceptance criteria

1. The system shall read the export file record by record in key order until end of file (status '10'), adding 1 to Total Records Read for every record read before routing it, the end-of-file read not being counted. (rules BMDEI-BR-024, BMDEI-BR-025)
2. GIVEN export file: 5 records of types C, A, X, T, D WHEN the branch-migration import processes these inputs THEN 'CBIMPORT: Total Records Read: ' shows 5 and each of the five imported counters shows 1. (BMDEI-C03-AC-05; BMDEI-BR-024)
3. GIVEN record type: 'D' WHEN the customer data import job processes these inputs THEN Total read goes up by 1 and Cards Imported goes up by 1 (BMDEI-C03-AC-06; BMDEI-BR-025)
4. GIVEN record type: 'Q' WHEN the customer data import job processes these inputs THEN Total read, Unknown Record Types and Errors Written each go up by 1 (BMDEI-C03-AC-07; BMDEI-BR-025)

### Requirement 6: BMDEI-REQ-F-023 (side effect)

**Business need (BMDEI-C03-N-06):** The system shall send each migration record to the import for its type ('C' customer, 'A' account, 'X' card cross-reference, 'T' transaction, 'D' card) and treat any other type as unknown.

**As built today:** When an export record is read, the system shall route it by its record type: 'C' to customer import, 'A' to account import, 'X' to card cross-reference import, 'T' to transaction import and 'D' to card import, handling any other code as an unknown record.

#### Acceptance criteria

1. When an export record is read, the system shall route it by its record type: 'C' to customer import, 'A' to account import, 'X' to card cross-reference import, 'T' to transaction import and 'D' to card import, handling any other code as an unknown record. (rules BMDEI-BR-026, BMDEI-BR-025)
2. GIVEN record type: 'D' WHEN the customer data import job processes these inputs THEN Total read goes up by 1 and Cards Imported goes up by 1 (BMDEI-C03-AC-06; BMDEI-BR-025)
3. GIVEN record type: 'Q' WHEN the customer data import job processes these inputs THEN Total read, Unknown Record Types and Errors Written each go up by 1 (BMDEI-C03-AC-07; BMDEI-BR-025)
4. GIVEN record type: 'X' WHEN the branch-migration import processes these inputs THEN The record is written as a card cross-reference record to the cross-reference import file (XREFOUT). (BMDEI-C03-AC-08; BMDEI-BR-026)
5. GIVEN record type: 'D' WHEN the branch-migration import processes these inputs THEN The record is written as a card record to the card output file (CARDOUT). (BMDEI-C03-AC-09; BMDEI-BR-026)

### Requirement 7: BMDEI-REQ-F-024 (design note)

**Business need (BMDEI-C03-N-07):** The system shall create one customer at the destination for each customer record, with its id, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government-issued id, date of birth, EFT account id, primary cardholder indicator and FICO score.

**As built today:** When a customer record ('C') is processed, the system shall copy the customer id, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government-issued id, date of birth, EFT account id, primary cardholder indicator and FICO score into a blank customer record and write it to the customer import file (CUSTOUT).

#### Acceptance criteria

1. When a customer record ('C') is processed, the system shall copy the customer id, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government-issued id, date of birth, EFT account id, primary cardholder indicator and FICO score into a blank customer record and write it to the customer import file (CUSTOUT). (rules BMDEI-BR-027)
2. GIVEN record type: 'C'; customer id: 000000123; FICO score: 720 WHEN the branch-migration import processes these inputs THEN A customer record with id 000000123 and FICO 720 is written to the customer import file. (BMDEI-C03-AC-10; BMDEI-BR-027)

### Requirement 8: BMDEI-REQ-F-025 (design note)

**Business need (BMDEI-C03-N-08):** The system shall create one account at the destination for each account record, with its id, active status, current balance, credit limit, cash credit limit, open, expiration and reissue dates, current cycle credit and debit, ZIP and group id.

**As built today:** When an account record ('A') is processed, the system shall copy the account id, active status, current balance, credit limit, cash credit limit, open, expiration and reissue dates, current cycle credit and debit, ZIP and group id into a blank account record and write it to the account import file (ACCTOUT).

#### Acceptance criteria

1. When an account record ('A') is processed, the system shall copy the account id, active status, current balance, credit limit, cash credit limit, open, expiration and reissue dates, current cycle credit and debit, ZIP and group id into a blank account record and write it to the account import file (ACCTOUT). (rules BMDEI-BR-028, BMDEI-BR-029)
2. GIVEN record type: 'A'; credit limit: 5000.00 WHEN the branch-migration import processes these inputs THEN An account record with credit limit 5000.00 is written and 'CBIMPORT: Accounts Imported: ' goes up by 1. (BMDEI-C03-AC-11; BMDEI-BR-028)
3. GIVEN record type: 'A' WHEN the branch-migration import processes these inputs THEN One account record is written to the account import file. (BMDEI-C03-AC-12; BMDEI-BR-029)

### Requirement 9: BMDEI-REQ-F-026 (design note)

**Business need (BMDEI-C03-N-09):** The system shall create one card cross-reference at the destination for each cross-reference record, linking the card number to its customer id and account id.

**As built today:** When a card cross-reference record ('X') is processed, the system shall copy the card number, customer id and account id into a blank cross-reference record and write it to the cross-reference import file (XREFOUT).

#### Acceptance criteria

1. When a card cross-reference record ('X') is processed, the system shall copy the card number, customer id and account id into a blank cross-reference record and write it to the cross-reference import file (XREFOUT). (rules BMDEI-BR-030)
2. GIVEN record type: 'X'; card number: 4111111111111111; account id: 00000000001 WHEN the branch-migration import processes these inputs THEN A cross-reference record linking card 4111111111111111 to account 00000000001 is written. (BMDEI-C03-AC-13; BMDEI-BR-030)

### Requirement 10: BMDEI-REQ-F-027 (design note)

**Business need (BMDEI-C03-N-10):** The system shall create one transaction at the destination for each transaction record, with its id, type and category codes, source, description, amount, merchant id, name, city and ZIP, card number, and origination and processing timestamps.

**As built today:** When a transaction record ('T') is processed, the system shall copy the transaction id, type code, category code, source, description, amount, merchant id, name, city and ZIP, card number, origination and processing timestamps into a blank transaction record and write it to the transaction import file (TRNXOUT).

#### Acceptance criteria

1. When a transaction record ('T') is processed, the system shall copy the transaction id, type code, category code, source, description, amount, merchant id, name, city and ZIP, card number, origination and processing timestamps into a blank transaction record and write it to the transaction import file (TRNXOUT). (rules BMDEI-BR-031)
2. GIVEN record type: 'T'; amount: 125.40 WHEN the branch-migration import processes these inputs THEN A transaction record with amount 125.40 is written to the transaction import file. (BMDEI-C03-AC-14; BMDEI-BR-031)

### Requirement 11: BMDEI-REQ-N-002 (business rule)

**Business need (BMDEI-C03-N-11):** The system shall create one card at the destination for each card record, with its card number, account id, CVV, embossed name, expiration date and active status, unmasked.

**As built today:** When a card record ('D') is processed, the system shall copy the card number, account id, card verification value (CVV), embossed name, expiration date and active status, unmasked, into a blank card record and write it to the card output file (CARDOUT).

#### Acceptance criteria

1. When a card record ('D') is processed, the system shall copy the card number, account id, card verification value (CVV), embossed name, expiration date and active status, unmasked, into a blank card record and write it to the card output file (CARDOUT). (rules BMDEI-BR-032)
2. GIVEN record type: 'D'; CVV: 123; active status: 'Y' WHEN the branch-migration import processes these inputs THEN A card record with CVV 123 and status 'Y' is written to the card output file. (BMDEI-C03-AC-15; BMDEI-BR-032)

### Requirement 12: BMDEI-REQ-F-028 (business rule)

**Business need (BMDEI-C03-N-12):** The system shall bring every value across exactly as it was exported, without checking or changing statuses, balances, limits, dates or identifiers.

**As built today:** The system shall copy every imported value exactly as exported, with no check of statuses, balances, limits, dates or identifiers for any record type.

#### Acceptance criteria

1. The system shall copy every imported value exactly as exported, with no check of statuses, balances, limits, dates or identifiers for any record type. (rules BMDEI-BR-033)
2. GIVEN account active status: 'Q'; current balance: -500.00; credit limit: 0 WHEN the branch-migration import processes these inputs THEN The account record is written with status 'Q', balance -500.00 and limit 0 unchanged. (BMDEI-C03-AC-16; BMDEI-BR-033)

### Requirement 13: BMDEI-REQ-F-029 (side effect)

**Business need (BMDEI-C03-N-13):** The system shall count, by type, only the customers, accounts, cross-references, transactions and cards that were actually written at the destination.

**As built today:** When a record is written successfully, the system shall add 1 to that type's counter (Customers, Accounts, XRefs, Transactions or Cards Imported).

#### Acceptance criteria

1. When a record is written successfully, the system shall add 1 to that type's counter (Customers, Accounts, XRefs, Transactions or Cards Imported). (rules BMDEI-BR-034, BMDEI-BR-028)
2. GIVEN record type: 'A'; credit limit: 5000.00 WHEN the branch-migration import processes these inputs THEN An account record with credit limit 5000.00 is written and 'CBIMPORT: Accounts Imported: ' goes up by 1. (BMDEI-C03-AC-11; BMDEI-BR-028)
3. GIVEN records written: 2 'C' and 1 'D' WHEN the branch-migration import processes these inputs THEN 'CBIMPORT: Customers Imported: ' shows 2 and 'CBIMPORT: Cards Imported: ' shows 1. (BMDEI-C03-AC-17; BMDEI-BR-034)

### Requirement 14: BMDEI-REQ-F-030 (side effect)

**Business need (BMDEI-C03-N-14):** The system shall end each import by reporting total records read, customers, accounts, cross-references, transactions and cards imported, error records written and unknown record types.

**As built today:** When the import finishes, the system shall print its totals: total records read, then customers, accounts, cross-references, transactions and cards imported, error records written, and unknown record types.

#### Acceptance criteria

1. When the import finishes, the system shall print its totals: total records read, then customers, accounts, cross-references, transactions and cards imported, error records written, and unknown record types. (rules BMDEI-BR-035, BMDEI-BR-034)
2. GIVEN records written: 2 'C' and 1 'D' WHEN the branch-migration import processes these inputs THEN 'CBIMPORT: Customers Imported: ' shows 2 and 'CBIMPORT: Cards Imported: ' shows 1. (BMDEI-C03-AC-17; BMDEI-BR-034)
3. GIVEN records in export file: 10: 2 'C', 3 'A', 2 'X', 1 'T', 1 'D', 1 'Z' WHEN the customer data import job processes these inputs THEN The job prints 'CBIMPORT: Import completed' and then Total Records Read 10, Customers Imported 2, Accounts Imported 3, XRefs Imported 2, Transactions Imported 1, Cards Imported 1, Errors Written 1, Unknown Record Types 1 (BMDEI-C03-AC-18; BMDEI-BR-035)

### Requirement 15: BMDEI-REQ-F-031 (historical artifact)

**Business need (BMDEI-C03-N-15):** The system shall close every import with 'CBIMPORT: Import validation completed' and 'CBIMPORT: No validation errors detected'. No check stands behind these messages, and they appear even when unknown record types were logged.

**As built today:** When all export records have been processed, the system shall always print 'CBIMPORT: Import validation completed' and 'CBIMPORT: No validation errors detected' without checking anything, even if unknown record types were logged.

#### Acceptance criteria

1. When all export records have been processed, the system shall always print 'CBIMPORT: Import validation completed' and 'CBIMPORT: No validation errors detected' without checking anything, even if unknown record types were logged. (rules BMDEI-BR-036)
2. GIVEN unknown-record-type errors logged: 3 WHEN the customer data import job processes these inputs THEN The job still prints 'CBIMPORT: Import validation completed' and 'CBIMPORT: No validation errors detected' (BMDEI-C03-AC-19; BMDEI-BR-036)
3. GIVEN unknown-record-type errors logged: 0 WHEN the customer data import job processes these inputs THEN The job prints the same two messages (BMDEI-C03-AC-20; BMDEI-BR-036)
