# Requirements: Export the full card portfolio to one migration file (BMDEI-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

System Configuration Migration · Branch Migration Data Export and Import · runs as scheduled job · risk high

## Introduction

A scheduled job for branch migration operators that writes the branch's whole card portfolio into one migration file: customers, then accounts, card cross-references, transactions and payment cards. Every record goes in with no filter, stamped with branch '0001' and region 'NORTH', one run timestamp and one running sequence number. It must never leave a record out, restart the numbering between record types or stamp records with different times. The file holds SSNs, full card numbers and CVVs unmasked, so it has to be handled as highly sensitive.

**User story:** As a branch migration operator, I want every customer, account, card cross-reference, transaction and payment card exported into a single migration file, so that the branch's data can be transferred to the destination.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **BMDEI-C01-N-01**: The system shall give every record in one export run the same run timestamp, taken once when the run starts, in the form 'YYYY-MM-DD HH:MM:SS.00'. (restates BMDEI-REQ-F-001, BMDEI-REQ-F-007)
- **BMDEI-C01-N-02**: The system shall start each export run with a new, empty migration file, so that no data from an earlier run is carried over. (restates BMDEI-REQ-F-002)
- **BMDEI-C01-N-03**: The system shall export the branch's data as a scheduled job that only reads the customer, account, card cross-reference, transaction and card records, without changing them or blocking their other users, and that reports its progress to the job log. (restates BMDEI-REQ-F-003)
- **BMDEI-C01-N-04**: The system shall put customers, accounts, card cross-references, transactions and payment cards into one migration file, in that order. (restates BMDEI-REQ-F-004)
- **BMDEI-C01-N-05**: The system shall export every customer, account, cross-reference, transaction and card, with no filter on status, expiry or eligibility, and copy account and card active status exactly as stored. (restates BMDEI-REQ-F-005)
- **BMDEI-C01-N-06**: The system shall number the records of the migration file with one sequence that starts at 1 and continues across all record types without restarting. (restates BMDEI-REQ-F-006)
- **BMDEI-C01-N-07**: The system shall mark every exported record, of every type, with branch '0001' and region 'NORTH', whatever the customer's address or account. (restates BMDEI-REQ-F-008)
- **BMDEI-C01-N-08**: The system shall export each customer with their id, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government-issued id, date of birth, EFT account id, primary card holder indicator and FICO score, as record type 'C'. (restates BMDEI-REQ-F-009)
- **BMDEI-C01-N-09**: The system shall export each account with its id, active status, current balance, credit limit, cash credit limit, open, expiry and reissue dates, current-cycle credit and debit, ZIP and group id, as record type 'A'. (restates BMDEI-REQ-F-010)
- **BMDEI-C01-N-10**: The system shall export each card cross-reference with its card number, customer id and account id, as record type 'X'. (restates BMDEI-REQ-F-011)
- **BMDEI-C01-N-11**: The system shall export each transaction with its id, type and category codes, source, description, amount, merchant id, name, city and ZIP, card number, and origination and processing timestamps, as record type 'T'. (restates BMDEI-REQ-F-012)
- **BMDEI-C01-N-12**: The system shall export each payment card with the run timestamp, its sequence number, branch '0001', region 'NORTH', card number, account id, CVV, embossed name, expiry date and active status, as record type 'D'. (restates BMDEI-REQ-F-013)
- **BMDEI-C01-N-13**: The system shall carry customer SSN, government-issued id, date of birth and EFT account id, and the full card number and CVV, in the migration file exactly as stored, with no masking or encryption. (restates BMDEI-REQ-N-001)
- **BMDEI-C01-N-14**: The system shall end a successful export by reporting 'CBEXPORT: Export completed' with the number of customers, accounts, cross-references, transactions and cards written and their total. (restates BMDEI-REQ-F-014)

## Requirements

### Requirement 1: BMDEI-REQ-F-001 (design note)

**Business need (BMDEI-C01-N-01):** The system shall give every record in one export run the same run timestamp, taken once when the run starts, in the form 'YYYY-MM-DD HH:MM:SS.00'.

**As built today:** The system shall, before exporting, capture the current date and time once and format a single run timestamp as 'YYYY-MM-DD HH:MM:SS' followed by '.00', then open the files.

#### Acceptance criteria

1. The system shall, before exporting, capture the current date and time once and format a single run timestamp as 'YYYY-MM-DD HH:MM:SS' followed by '.00', then open the files. (rules BMDEI-BR-001)
2. GIVEN An export run starts when the system clock reads 2026-03-15 08:30:45 WHEN The run prepares to export THEN The run timestamp is set once to '2026-03-15 08:30:45.00', and only after that are the files opened (BMDEI-C01-AC-18; BMDEI-BR-001)

### Requirement 2: BMDEI-REQ-F-002 (design note)

**Business need (BMDEI-C01-N-02):** The system shall start each export run with a new, empty migration file, so that no data from an earlier run is carried over.

**As built today:** The system shall first delete the export file (AWS.M2.CARDDEMO.EXPORT.DATA) if it exists and define it again as an empty indexed file of 500-byte records.

#### Acceptance criteria

1. The system shall first delete the export file (AWS.M2.CARDDEMO.EXPORT.DATA) if it exists and define it again as an empty indexed file of 500-byte records. (rules BMDEI-BR-002)
2. GIVEN export file from last run: exists with 5,670 records WHEN the Card Data Export Run processes these inputs THEN It is deleted and redefined empty before the export program runs. (BMDEI-C01-AC-01; BMDEI-BR-002)

### Requirement 3: BMDEI-REQ-F-003 (design note)

**Business need (BMDEI-C01-N-03):** The system shall export the branch's data as a scheduled job that only reads the customer, account, card cross-reference, transaction and card records, without changing them or blocking their other users, and that reports its progress to the job log.

**As built today:** The system shall run the export program (CBEXPORT) with shared read access to the customer, account, card cross-reference, transaction and card masters, writing to the export file and sending run messages to the job's system output.

#### Acceptance criteria

1. The system shall run the export program (CBEXPORT) with shared read access to the customer, account, card cross-reference, transaction and card masters, writing to the export file and sending run messages to the job's system output. (rules BMDEI-BR-003)
2. GIVEN job: CBEXPORT submitted WHEN the Card Data Export Run processes these inputs THEN Step STEP02 runs CBEXPORT against the five CardDemo VSAM masters and fills AWS.M2.CARDDEMO.EXPORT.DATA. (BMDEI-C01-AC-02; BMDEI-BR-003)

### Requirement 4: BMDEI-REQ-F-004 (design note)

**Business need (BMDEI-C01-N-04):** The system shall put customers, accounts, card cross-references, transactions and payment cards into one migration file, in that order.

**As built today:** The system shall export customers, accounts, card cross-references, transactions and payment cards in that order into one export file.

#### Acceptance criteria

1. The system shall export customers, accounts, card cross-references, transactions and payment cards in that order into one export file. (rules BMDEI-BR-004)
2. GIVEN customer records: 3; account records: 4; card cross-references: 5; transactions: 20; cards: 5 WHEN the Portfolio Export Run processes these inputs THEN The run prepares, then writes the 3 customers, 4 accounts, 5 cross-references, 20 transactions and 5 cards into the one export file in that order, and reports 'CBEXPORT: Export completed' (BMDEI-C01-AC-03; BMDEI-BR-004)
3. GIVEN customer records: 0; account records: 2 WHEN the Portfolio Export Run processes these inputs THEN The customer step exports nothing and the run goes on to export the 2 accounts and then cross-references, transactions and cards (BMDEI-C01-AC-04; BMDEI-BR-004)

### Requirement 5: BMDEI-REQ-F-005 (business rule)

**Business need (BMDEI-C01-N-05):** The system shall export every customer, account, cross-reference, transaction and card, with no filter on status, expiry or eligibility, and copy account and card active status exactly as stored.

**As built today:** The system shall export every record on each input file, with no filter on status, expiry or eligibility, copying account and card active status as they are.

#### Acceptance criteria

1. The system shall export every record on each input file, with no filter on status, expiry or eligibility, copying account and card active status as they are. (rules BMDEI-BR-005)
2. GIVEN account active status: N WHEN the Branch Migration Export processes these inputs THEN The account is exported with active status 'N'. (BMDEI-C01-AC-05; BMDEI-BR-005)
3. GIVEN card expiry date: 2020-01-31; card active status: N WHEN the Branch Migration Export processes these inputs THEN The expired card is exported with its expiry date and status 'N'. (BMDEI-C01-AC-06; BMDEI-BR-005)

### Requirement 6: BMDEI-REQ-F-006 (design note)

**Business need (BMDEI-C01-N-06):** The system shall number the records of the migration file with one sequence that starts at 1 and continues across all record types without restarting.

**As built today:** The system shall number export records with one counter that starts at 1 and runs across all record types in the order customers, accounts, cross-references, transactions, cards, never restarting between types.

#### Acceptance criteria

1. The system shall number export records with one counter that starts at 1 and runs across all record types in the order customers, accounts, cross-references, transactions, cards, never restarting between types. (rules BMDEI-BR-006, BMDEI-BR-007)
2. GIVEN customers: 3; accounts: 2 WHEN the Branch Migration Export processes these inputs THEN Customers get sequence numbers 1, 2, 3 and accounts get 4, 5. (BMDEI-C01-AC-07; BMDEI-BR-006)

### Requirement 7: BMDEI-REQ-F-007 (design note)

**Business need (BMDEI-C01-N-01):** The system shall give every record in one export run the same run timestamp, taken once when the run starts, in the form 'YYYY-MM-DD HH:MM:SS.00'.

**As built today:** The system shall give every record it writes in one run the same run timestamp, taken once at start in the form 'YYYY-MM-DD HH:MM:SS.00'.

#### Acceptance criteria

1. The system shall give every record it writes in one run the same run timestamp, taken once at start in the form 'YYYY-MM-DD HH:MM:SS.00'. (rules BMDEI-BR-007, BMDEI-BR-001)
2. GIVEN An export run that started at 2026-03-15 08:30:45 writes customer, account, cross-reference, transaction and card records, and the clock has moved past 08:31 before the last card is written WHEN The migration file is examined THEN Every record of every type has the timestamp '2026-03-15 08:30:45.00' (BMDEI-C01-AC-19; BMDEI-BR-007, BMDEI-BR-001)

### Requirement 8: BMDEI-REQ-F-008 (business rule)

**Business need (BMDEI-C01-N-07):** The system shall mark every exported record, of every type, with branch '0001' and region 'NORTH', whatever the customer's address or account.

**As built today:** The system shall stamp every export record of every type (customer, account, cross-reference, transaction, card) with branch '0001' and region 'NORTH', whatever the customer's address or account.

#### Acceptance criteria

1. The system shall stamp every export record of every type (customer, account, cross-reference, transaction, card) with branch '0001' and region 'NORTH', whatever the customer's address or account. (rules BMDEI-BR-008)
2. GIVEN customer address state: CA; record type: C WHEN the Branch Migration Export processes these inputs THEN The export record carries branch '0001' and region 'NORTH'. (BMDEI-C01-AC-08; BMDEI-BR-008)
3. GIVEN record type: T; merchant city: Boston WHEN the Branch Migration Export processes these inputs THEN The export record carries branch '0001' and region 'NORTH'. (BMDEI-C01-AC-09; BMDEI-BR-008)

### Requirement 9: BMDEI-REQ-F-009 (design note)

**Business need (BMDEI-C01-N-08):** The system shall export each customer with their id, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government-issued id, date of birth, EFT account id, primary card holder indicator and FICO score, as record type 'C'.

**As built today:** The system shall write one record of type 'C' for each customer on the customer file, with customer id, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government-issued id, date of birth, EFT account id, primary card holder indicator and FICO score.

#### Acceptance criteria

1. The system shall write one record of type 'C' for each customer on the customer file, with customer id, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government-issued id, date of birth, EFT account id, primary card holder indicator and FICO score. (rules BMDEI-BR-009)
2. GIVEN customers on file: 120 WHEN the Customer Export processes these inputs THEN 120 export records of type 'C' are written, one per customer. (BMDEI-C01-AC-10; BMDEI-BR-009)

### Requirement 10: BMDEI-REQ-F-010 (design note)

**Business need (BMDEI-C01-N-09):** The system shall export each account with its id, active status, current balance, credit limit, cash credit limit, open, expiry and reissue dates, current-cycle credit and debit, ZIP and group id, as record type 'A'.

**As built today:** The system shall write one record of type 'A' for each account on the account file, with account id, active status, current balance, credit limit, cash credit limit, open, expiry and reissue dates, current-cycle credit and debit, ZIP and group id.

#### Acceptance criteria

1. The system shall write one record of type 'A' for each account on the account file, with account id, active status, current balance, credit limit, cash credit limit, open, expiry and reissue dates, current-cycle credit and debit, ZIP and group id. (rules BMDEI-BR-010)
2. GIVEN account id: 00000000011; current balance: 1,250.00 WHEN the Account Export processes these inputs THEN A type 'A' record is written for account 00000000011 with balance 1,250.00. (BMDEI-C01-AC-11; BMDEI-BR-010)

### Requirement 11: BMDEI-REQ-F-011 (design note)

**Business need (BMDEI-C01-N-10):** The system shall export each card cross-reference with its card number, customer id and account id, as record type 'X'.

**As built today:** The system shall write one record of type 'X' for each card cross-reference, with card number, customer id and account id.

#### Acceptance criteria

1. The system shall write one record of type 'X' for each card cross-reference, with card number, customer id and account id. (rules BMDEI-BR-011)
2. GIVEN card number: 4111111111111111; customer id: 000000001; account id: 00000000011 WHEN the Card Cross-Reference Export processes these inputs THEN A type 'X' record is written linking that card, customer and account. (BMDEI-C01-AC-12; BMDEI-BR-011)

### Requirement 12: BMDEI-REQ-F-012 (design note)

**Business need (BMDEI-C01-N-11):** The system shall export each transaction with its id, type and category codes, source, description, amount, merchant id, name, city and ZIP, card number, and origination and processing timestamps, as record type 'T'.

**As built today:** The system shall write one record of type 'T' for each transaction, with transaction id, type and category codes, source, description, amount, merchant id, name, city and ZIP, card number, origination and processing timestamps.

#### Acceptance criteria

1. The system shall write one record of type 'T' for each transaction, with transaction id, type and category codes, source, description, amount, merchant id, name, city and ZIP, card number, origination and processing timestamps. (rules BMDEI-BR-012)
2. GIVEN transactions on file: 5,000 WHEN the Transaction Export processes these inputs THEN 5,000 export records of type 'T' are written. (BMDEI-C01-AC-13; BMDEI-BR-012)

### Requirement 13: BMDEI-REQ-F-013 (design note)

**Business need (BMDEI-C01-N-12):** The system shall export each payment card with the run timestamp, its sequence number, branch '0001', region 'NORTH', card number, account id, CVV, embossed name, expiry date and active status, as record type 'D'.

**As built today:** The system shall write one record of type 'D' for each card on the card file, with the run timestamp, next sequence number, branch '0001', region 'NORTH', card number, account id, CVV, embossed name, expiry date and active status.

#### Acceptance criteria

1. The system shall write one record of type 'D' for each card on the card file, with the run timestamp, next sequence number, branch '0001', region 'NORTH', card number, account id, CVV, embossed name, expiry date and active status. (rules BMDEI-BR-013)
2. GIVEN cards on file: 200 WHEN the Payment Card Export processes these inputs THEN 200 export records of type 'D' are written, one per card. (BMDEI-C01-AC-14; BMDEI-BR-013)

### Requirement 14: BMDEI-REQ-N-001 (business rule)

**Business need (BMDEI-C01-N-13):** The system shall carry customer SSN, government-issued id, date of birth and EFT account id, and the full card number and CVV, in the migration file exactly as stored, with no masking or encryption.

**As built today:** The system shall write customer SSN, government-issued id, date of birth and EFT account id, and the full card number and CVV, to the export file as they are stored, with no masking or encryption.

#### Acceptance criteria

1. The system shall write customer SSN, government-issued id, date of birth and EFT account id, and the full card number and CVV, to the export file as they are stored, with no masking or encryption. (rules BMDEI-BR-014)
2. GIVEN customer SSN: 123456789 WHEN the Branch Migration Export processes these inputs THEN The type 'C' record holds SSN 123456789 in full. (BMDEI-C01-AC-15; BMDEI-BR-014)
3. GIVEN card number: 4111111111111111; CVV: 123 WHEN the Branch Migration Export processes these inputs THEN The type 'D' record holds 4111111111111111 and CVV 123 in full. (BMDEI-C01-AC-16; BMDEI-BR-014)

### Requirement 15: BMDEI-REQ-F-014 (formatting)

**Business need (BMDEI-C01-N-14):** The system shall end a successful export by reporting 'CBEXPORT: Export completed' with the number of customers, accounts, cross-references, transactions and cards written and their total.

**As built today:** When all record types have been exported, the system shall close its files and report 'CBEXPORT: Export completed' with the counts of customers, accounts, cross-references, transactions and cards written and their total.

#### Acceptance criteria

1. When all record types have been exported, the system shall close its files and report 'CBEXPORT: Export completed' with the counts of customers, accounts, cross-references, transactions and cards written and their total. (rules BMDEI-BR-015)
2. GIVEN customers: 120; accounts: 150; cross-references: 200; transactions: 5,000; cards: 200 WHEN the Branch Migration Export processes these inputs THEN The run log shows each count and 'CBEXPORT: Total Records Exported: ' 5,670. (BMDEI-C01-AC-17; BMDEI-BR-015)
