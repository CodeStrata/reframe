# Export the full card portfolio to one migration file (BMDEI-C01)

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

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVACT01Y

File record of CBEXPORT. Source: `app/cpy/CVACT01Y.cpy`.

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

#### CVACT02Y

File record of CBEXPORT. Source: `app/cpy/CVACT02Y.cpy`.

Record `CARD-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| CARD-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| CARD-CVV-CD |  | 9(03) | unsigned integer, 3 digits (zoned decimal) |  |  |  |
| CARD-EMBOSSED-NAME |  | X(50) | text, 50 characters |  |  |  |
| CARD-EXPIRAION-DATE |  | X(10) | text, 10 characters |  |  |  |
| CARD-ACTIVE-STATUS |  | X(01) | text, 1 character |  |  |  |
| FILLER |  | X(59) | text, 59 characters |  |  |  |

#### CVACT03Y

File record of CBEXPORT. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVCUS01Y

File record of CBEXPORT. Source: `app/cpy/CVCUS01Y.cpy`.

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

#### CVEXPORT

File record of CBEXPORT. Source: `app/cpy/CVEXPORT.cpy`.

Record `EXPORT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| EXPORT-REC-TYPE |  | X(1) | text, 1 character |  |  |  |
| EXPORT-TIMESTAMP |  | X(26) | text, 26 characters |  |  |  |
| EXPORT-TIMESTAMP-R |  |  | group |  |  | redefines EXPORT-TIMESTAMP |
| EXPORT-DATE | EXPORT-TIMESTAMP-R | X(10) | text, 10 characters |  |  |  |
| EXPORT-DATE-TIME-SEP | EXPORT-TIMESTAMP-R | X(1) | text, 1 character |  |  |  |
| EXPORT-TIME | EXPORT-TIMESTAMP-R | X(15) | text, 15 characters |  |  |  |
| EXPORT-SEQUENCE-NUM |  | 9(9) COMP | unsigned integer, 9 digits (binary) |  |  |  |
| EXPORT-BRANCH-ID |  | X(4) | text, 4 characters |  |  |  |
| EXPORT-REGION-CODE |  | X(5) | text, 5 characters |  |  |  |
| EXPORT-RECORD-DATA |  | X(460) | text, 460 characters |  |  |  |
| EXPORT-CUSTOMER-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-CUST-ID | EXPORT-CUSTOMER-DATA | 9(09) COMP | unsigned integer, 9 digits (binary) |  |  |  |
| EXP-CUST-FIRST-NAME | EXPORT-CUSTOMER-DATA | X(25) | text, 25 characters |  |  |  |
| EXP-CUST-MIDDLE-NAME | EXPORT-CUSTOMER-DATA | X(25) | text, 25 characters |  |  |  |
| EXP-CUST-LAST-NAME | EXPORT-CUSTOMER-DATA | X(25) | text, 25 characters |  |  |  |
| EXP-CUST-ADDR-LINES | EXPORT-CUSTOMER-DATA |  | group |  |  | occurs 3 |
| EXP-CUST-ADDR-LINE | EXPORT-CUSTOMER-DATA/EXP-CUST-ADDR-LINES | X(50) | text, 50 characters |  |  |  |
| EXP-CUST-ADDR-STATE-CD | EXPORT-CUSTOMER-DATA | X(02) | text, 2 characters |  |  |  |
| EXP-CUST-ADDR-COUNTRY-CD | EXPORT-CUSTOMER-DATA | X(03) | text, 3 characters |  |  |  |
| EXP-CUST-ADDR-ZIP | EXPORT-CUSTOMER-DATA | X(10) | text, 10 characters |  |  |  |
| EXP-CUST-PHONE-NUMS | EXPORT-CUSTOMER-DATA |  | group |  |  | occurs 2 |
| EXP-CUST-PHONE-NUM | EXPORT-CUSTOMER-DATA/EXP-CUST-PHONE-NUMS | X(15) | text, 15 characters |  |  |  |
| EXP-CUST-SSN | EXPORT-CUSTOMER-DATA | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| EXP-CUST-GOVT-ISSUED-ID | EXPORT-CUSTOMER-DATA | X(20) | text, 20 characters |  |  |  |
| EXP-CUST-DOB-YYYY-MM-DD | EXPORT-CUSTOMER-DATA | X(10) | text, 10 characters |  |  |  |
| EXP-CUST-EFT-ACCOUNT-ID | EXPORT-CUSTOMER-DATA | X(10) | text, 10 characters |  |  |  |
| EXP-CUST-PRI-CARD-HOLDER-IND | EXPORT-CUSTOMER-DATA | X(01) | text, 1 character |  |  |  |
| EXP-CUST-FICO-CREDIT-SCORE | EXPORT-CUSTOMER-DATA | 9(03) COMP-3 | unsigned integer, 3 digits (packed decimal) |  |  |  |
| FILLER | EXPORT-CUSTOMER-DATA | X(134) | text, 134 characters |  |  |  |
| EXPORT-ACCOUNT-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-ACCT-ID | EXPORT-ACCOUNT-DATA | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| EXP-ACCT-ACTIVE-STATUS | EXPORT-ACCOUNT-DATA | X(01) | text, 1 character |  |  |  |
| EXP-ACCT-CURR-BAL | EXPORT-ACCOUNT-DATA | S9(10)V99 COMP-3 | signed decimal, 10 integer and 2 fraction digits (packed decimal) |  |  |  |
| EXP-ACCT-CREDIT-LIMIT | EXPORT-ACCOUNT-DATA | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| EXP-ACCT-CASH-CREDIT-LIMIT | EXPORT-ACCOUNT-DATA | S9(10)V99 COMP-3 | signed decimal, 10 integer and 2 fraction digits (packed decimal) |  |  |  |
| EXP-ACCT-OPEN-DATE | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters |  |  |  |
| EXP-ACCT-EXPIRAION-DATE | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters |  |  |  |
| EXP-ACCT-REISSUE-DATE | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters |  |  |  |
| EXP-ACCT-CURR-CYC-CREDIT | EXPORT-ACCOUNT-DATA | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| EXP-ACCT-CURR-CYC-DEBIT | EXPORT-ACCOUNT-DATA | S9(10)V99 COMP | signed decimal, 10 integer and 2 fraction digits (binary) |  |  |  |
| EXP-ACCT-ADDR-ZIP | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters |  |  |  |
| EXP-ACCT-GROUP-ID | EXPORT-ACCOUNT-DATA | X(10) | text, 10 characters |  |  |  |
| FILLER | EXPORT-ACCOUNT-DATA | X(352) | text, 352 characters |  |  |  |
| EXPORT-TRANSACTION-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-TRAN-ID | EXPORT-TRANSACTION-DATA | X(16) | text, 16 characters |  |  |  |
| EXP-TRAN-TYPE-CD | EXPORT-TRANSACTION-DATA | X(02) | text, 2 characters |  |  |  |
| EXP-TRAN-CAT-CD | EXPORT-TRANSACTION-DATA | 9(04) | unsigned integer, 4 digits (zoned decimal) |  |  |  |
| EXP-TRAN-SOURCE | EXPORT-TRANSACTION-DATA | X(10) | text, 10 characters |  |  |  |
| EXP-TRAN-DESC | EXPORT-TRANSACTION-DATA | X(100) | text, 100 characters |  |  |  |
| EXP-TRAN-AMT | EXPORT-TRANSACTION-DATA | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) |  |  |  |
| EXP-TRAN-MERCHANT-ID | EXPORT-TRANSACTION-DATA | 9(09) COMP | unsigned integer, 9 digits (binary) |  |  |  |
| EXP-TRAN-MERCHANT-NAME | EXPORT-TRANSACTION-DATA | X(50) | text, 50 characters |  |  |  |
| EXP-TRAN-MERCHANT-CITY | EXPORT-TRANSACTION-DATA | X(50) | text, 50 characters |  |  |  |
| EXP-TRAN-MERCHANT-ZIP | EXPORT-TRANSACTION-DATA | X(10) | text, 10 characters |  |  |  |
| EXP-TRAN-CARD-NUM | EXPORT-TRANSACTION-DATA | X(16) | text, 16 characters |  |  |  |
| EXP-TRAN-ORIG-TS | EXPORT-TRANSACTION-DATA | X(26) | text, 26 characters |  |  |  |
| EXP-TRAN-PROC-TS | EXPORT-TRANSACTION-DATA | X(26) | text, 26 characters |  |  |  |
| FILLER | EXPORT-TRANSACTION-DATA | X(140) | text, 140 characters |  |  |  |
| EXPORT-CARD-XREF-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-XREF-CARD-NUM | EXPORT-CARD-XREF-DATA | X(16) | text, 16 characters |  |  |  |
| EXP-XREF-CUST-ID | EXPORT-CARD-XREF-DATA | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| EXP-XREF-ACCT-ID | EXPORT-CARD-XREF-DATA | 9(11) COMP | unsigned integer, 11 digits (binary) |  |  |  |
| FILLER | EXPORT-CARD-XREF-DATA | X(427) | text, 427 characters |  |  |  |
| EXPORT-CARD-DATA |  |  | group |  |  | redefines EXPORT-RECORD-DATA |
| EXP-CARD-NUM | EXPORT-CARD-DATA | X(16) | text, 16 characters |  |  |  |
| EXP-CARD-ACCT-ID | EXPORT-CARD-DATA | 9(11) COMP | unsigned integer, 11 digits (binary) |  |  |  |
| EXP-CARD-CVV-CD | EXPORT-CARD-DATA | 9(03) COMP | unsigned integer, 3 digits (binary) |  |  |  |
| EXP-CARD-EMBOSSED-NAME | EXPORT-CARD-DATA | X(50) | text, 50 characters |  |  |  |
| EXP-CARD-EXPIRAION-DATE | EXPORT-CARD-DATA | X(10) | text, 10 characters |  |  |  |
| EXP-CARD-ACTIVE-STATUS | EXPORT-CARD-DATA | X(01) | text, 1 character |  |  |  |
| FILLER | EXPORT-CARD-DATA | X(373) | text, 373 characters |  |  |  |

#### CVTRA05Y

File record of CBEXPORT. Source: `app/cpy/CVTRA05Y.cpy`.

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
| BMDEI-BR-001 | Build the run export timestamp | design note | THE Export Run Preparation SHALL capture the current date and time and format a single run timestamp as 'YYYY-MM-DD HH:MM:SS' followed by '.00', then open the files | medium | app/cbl/CBEXPORT.cbl:161,165-166,172,175-176,179-182,185-188,191-195, app/jcl/CBEXPORT.jcl:161,165-166,172,175-176,179-182,185-188,191-195, app/cbl/CBEXPORT.cbl:172-195 |
| BMDEI-BR-002 | Export card management data to export file | design note | THE Card Data Export Run SHALL first delete the export file (AWS.M2.CARDDEMO.EXPORT.DATA) if it exists and define it again as an empty indexed file of 500-byte records. | medium | app/jcl/CBEXPORT.jcl:24-39, app/jcl/CBEXPORT.jcl:43-68, app/cbl/CBEXPORT.cbl:35-69 |
| BMDEI-BR-003 | Export card management data to export file | design note | THE Card Data Export Run SHALL then run the export program (CBEXPORT) with shared read access to the customer, account, card cross-reference, transaction and card masters, writing to the export file and sending run messages to the job's system output. | medium | app/jcl/CBEXPORT.jcl:24-39, app/jcl/CBEXPORT.jcl:43-68, app/cbl/CBEXPORT.cbl:35-69 |
| BMDEI-BR-004 | Sequence the full portfolio export | design note | THE Portfolio Export Run SHALL prepare the run, then export customers, accounts, card cross-references, transactions and payment cards in that order into one export file | medium | app/cbl/CBEXPORT.cbl:149,151-156, app/jcl/CBEXPORT.jcl:149,151-156, app/cbl/CBEXPORT.cbl:149-158 |
| BMDEI-BR-005 | Unfiltered full-population export (no status or eligibility filter) | business rule | THE Branch Migration Export SHALL export every record on each input file, with no filter on status, expiry or eligibility, copying account and card active status as they are. | medium | app/cbl/CBEXPORT.cbl:318-321, app/cbl/CBEXPORT.cbl:338-362, app/cbl/CBEXPORT.cbl:502-505, app/cbl/CBEXPORT.cbl:535-540 |
| BMDEI-BR-006 | Global export sequence number across all record types | design note | THE Branch Migration Export SHALL number export records with one counter that starts at 1 and runs across all record types in the order customers, accounts, cross-references, transactions, cards, never restarting between types. | medium | app/cbl/CBEXPORT.cbl:123, app/cbl/CBEXPORT.cbl:151-156, app/cbl/CBEXPORT.cbl:276-277, app/cbl/CBEXPORT.cbl:345-346 |
| BMDEI-BR-007 | Export each customer record | design note | THE Branch Migration Export SHALL give every record it writes in one run the same run timestamp, taken once at start in the form 'YYYY-MM-DD HH:MM:SS.00', and the next number of a sequence shared by all record types. | high | app/cbl/CBEXPORT.cbl:149-158, app/cbl/CBEXPORT.cbl:172-195, app/cbl/CBEXPORT.cbl:243-310, app/cbl/CBEXPORT.cbl:312-373 |
| BMDEI-BR-008 | Export each customer record | business rule | THE Branch Migration Export SHALL stamp every export record of every type (customer, account, cross-reference, transaction, card) with branch '0001' and region 'NORTH', whatever the customer's address or account. | high | app/cbl/CBEXPORT.cbl:149-158, app/cbl/CBEXPORT.cbl:172-195, app/cbl/CBEXPORT.cbl:243-310, app/cbl/CBEXPORT.cbl:312-373 |
| BMDEI-BR-009 | Export each customer record | design note | THE Customer Export SHALL write one record of type 'C' for each customer on the customer file, with customer id, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government-issued id, date of birth, EFT account id, primary card holder indicator and FICO score. | high | app/cbl/CBEXPORT.cbl:149-158, app/cbl/CBEXPORT.cbl:172-195, app/cbl/CBEXPORT.cbl:243-310, app/cbl/CBEXPORT.cbl:312-373 |
| BMDEI-BR-010 | Export each account record | design note | THE Account Export SHALL write one record of type 'A' for each account on the account file, with account id, active status, current balance, credit limit, cash credit limit, open, expiry and reissue dates, current-cycle credit and debit, ZIP and group id. | high | app/cbl/CBEXPORT.cbl:149-158, app/cbl/CBEXPORT.cbl:172-195, app/cbl/CBEXPORT.cbl:243-310, app/cbl/CBEXPORT.cbl:312-373 |
| BMDEI-BR-011 | Export each card cross-reference record | design note | THE Card Cross-Reference Export SHALL write one record of type 'X' for each card cross-reference, with card number, customer id and account id. | high | app/cbl/CBEXPORT.cbl:149-158, app/cbl/CBEXPORT.cbl:172-195, app/cbl/CBEXPORT.cbl:243-310, app/cbl/CBEXPORT.cbl:312-373 |
| BMDEI-BR-012 | Export each transaction record | design note | THE Transaction Export SHALL write one record of type 'T' for each transaction, with transaction id, type and category codes, source, description, amount, merchant id, name, city and ZIP, card number, origination and processing timestamps. | high | app/cbl/CBEXPORT.cbl:149-158, app/cbl/CBEXPORT.cbl:172-195, app/cbl/CBEXPORT.cbl:243-310, app/cbl/CBEXPORT.cbl:312-373 |
| BMDEI-BR-013 | Export each payment card record | design note | THE Payment Card Export SHALL write one record of type 'D' for each card on the card file, with the run timestamp, next sequence number, branch '0001', region 'NORTH', card number, account id, CVV, embossed name, expiry date and active status. | high | app/cbl/CBEXPORT.cbl:294-297, app/cbl/CBEXPORT.cbl:496-551, app/cpy/CVEXPORT.cpy:36-39 |
| BMDEI-BR-014 | Export each payment card record | business rule | THE Branch Migration Export SHALL write customer SSN, government-issued id, date of birth and EFT account id, and the full card number and CVV, to the export file as they are stored, with no masking or encryption. | high | app/cbl/CBEXPORT.cbl:294-297, app/cbl/CBEXPORT.cbl:496-551, app/cpy/CVEXPORT.cpy:36-39 |
| BMDEI-BR-015 | Export statistics: per-type counts and grand total | formatting | WHEN all record types have been exported, THE Branch Migration Export SHALL close its files and report 'CBEXPORT: Export completed' with the counts of customers, accounts, cross-references, transactions and cards written and their total. | medium | app/cbl/CBEXPORT.cbl:138-144, app/cbl/CBEXPORT.cbl:309-310, app/cbl/CBEXPORT.cbl:554-573 |

### Worked examples

- BMDEI-BR-002: export file from last run = exists with 5,670 records → It is deleted and redefined empty before the export program runs.
- BMDEI-BR-003: job = CBEXPORT submitted → Step STEP02 runs CBEXPORT against the five CardDemo VSAM masters and fills AWS.M2.CARDDEMO.EXPORT.DATA.
- BMDEI-BR-004: customer records = 3; account records = 4; card cross-references = 5; transactions = 20; cards = 5 → The run prepares, then writes the 3 customers, 4 accounts, 5 cross-references, 20 transactions and 5 cards into the one export file in that order, and reports 'CBEXPORT: Export completed'
- BMDEI-BR-004: customer records = 0; account records = 2 → The customer step exports nothing and the run goes on to export the 2 accounts and then cross-references, transactions and cards
- BMDEI-BR-005: account active status = N → The account is exported with active status 'N'.
- BMDEI-BR-005: card expiry date = 2020-01-31; card active status = N → The expired card is exported with its expiry date and status 'N'.
- BMDEI-BR-006: customers = 3; accounts = 2 → Customers get sequence numbers 1, 2, 3 and accounts get 4, 5.
- BMDEI-BR-008: customer address state = CA; record type = C → The export record carries branch '0001' and region 'NORTH'.
- BMDEI-BR-008: record type = T; merchant city = Boston → The export record carries branch '0001' and region 'NORTH'.
- BMDEI-BR-009: customers on file = 120 → 120 export records of type 'C' are written, one per customer.
- BMDEI-BR-010: account id = 00000000011; current balance = 1,250.00 → A type 'A' record is written for account 00000000011 with balance 1,250.00.
- BMDEI-BR-011: card number = 4111111111111111; customer id = 000000001; account id = 00000000011 → A type 'X' record is written linking that card, customer and account.
- BMDEI-BR-012: transactions on file = 5,000 → 5,000 export records of type 'T' are written.
- BMDEI-BR-013: cards on file = 200 → 200 export records of type 'D' are written, one per card.
- BMDEI-BR-014: customer SSN = 123456789 → The type 'C' record holds SSN 123456789 in full.
- BMDEI-BR-014: card number = 4111111111111111; CVV = 123 → The type 'D' record holds 4111111111111111 and CVV 123 in full.
- BMDEI-BR-015: customers = 120; accounts = 150; cross-references = 200; transactions = 5,000; cards = 200 → The run log shows each count and 'CBEXPORT: Total Records Exported: ' 5,670.

## Decision tables

None.

## Design notes

- BMDEI-BR-001: Read the clock once at job start, format it as 'YYYY-MM-DD HH:MM:SS.00' and pass that value to every record writer. Do not read the clock again for each record.
- BMDEI-BR-002: Each run writes to a new, empty migration target, either by replacing any earlier file or by writing a new versioned object. Nothing from an earlier run may be appended to or mixed into it.
- BMDEI-BR-003: A scheduled batch job with read-only access to the customer, account, cross-reference, transaction and card stores. It must not lock out online users while it runs, and it writes its run messages to the job log.
- BMDEI-BR-004: The job runs in fixed steps (prepare, then customers, accounts, cross-references, transactions, cards) into one output, so record types appear in that order in the file.
- BMDEI-BR-006: One run-wide counter, starting at 1, held by the job and shared by all record-type writers. It is never reset between record types.
- BMDEI-BR-007: Each output record carries a common header: the run timestamp taken at start and the next value of the shared sequence counter.
- BMDEI-BR-009: Read every customer in full and map it to a type 'C' migration record with the listed fields, one output record per customer.
- BMDEI-BR-010: Read every account in full and map it to a type 'A' migration record with the listed fields, one output record per account.
- BMDEI-BR-011: Read every card cross-reference in full and map it to a type 'X' migration record (card number, customer id, account id).
- BMDEI-BR-012: Read every transaction in full and map it to a type 'T' migration record with the listed fields, one output record per transaction.
- BMDEI-BR-013: Read every card in full and map it to a type 'D' migration record with the common header (run timestamp, sequence, branch '0001', region 'NORTH') and the card fields.

## Open questions

- SME-015: The export run timestamp field holds 26 characters, but its stated content (date, space, time, '.00') fills only 22. What goes in the remaining 4 positions, and must the new format match exactly for the import side? (Data migration team) On BMDEI-BR-001, BMDEI-BR-004, BMDEI-BR-003, BMDEI-BR-014, BMDEI-BR-009, BMDEI-BR-010, BMDEI-BR-011, BMDEI-BR-012.
- SME-016: Should the sequence numbers on exported records start at 1 on every export run? (Data migration team) On BMDEI-BR-001, BMDEI-BR-004, BMDEI-BR-003, BMDEI-BR-014, BMDEI-BR-009, BMDEI-BR-010, BMDEI-BR-011, BMDEI-BR-012.
- SME-017: Every exported record carries branch '0001' and region 'NORTH'. Should the branch and region instead be supplied for each run, or derived for each record (for example from the account group or the customer's address), so the export can serve other branch migrations? (Branch migration business owner) On BMDEI-BR-001, BMDEI-BR-004, BMDEI-BR-003, BMDEI-BR-014, BMDEI-BR-008, BMDEI-BR-009, BMDEI-BR-010, BMDEI-BR-011, BMDEI-BR-012.
- SME-018: The export file contains customer SSNs, FICO scores and card CVV codes. Should the new export protect these values, or leave them out? (Security team) On BMDEI-BR-001, BMDEI-BR-004, BMDEI-BR-003, BMDEI-BR-014, BMDEI-BR-009, BMDEI-BR-010, BMDEI-BR-011, BMDEI-BR-012.
- SME-019: The export file must already exist before the export run. When a new run writes to it, should the earlier contents be replaced or kept? (Batch operations) On BMDEI-BR-001, BMDEI-BR-004, BMDEI-BR-003, BMDEI-BR-014, BMDEI-BR-009, BMDEI-BR-010, BMDEI-BR-011, BMDEI-BR-012.
- DEF-085: Confirm this is deliberate: CVV and full card numbers, with SSN and date of birth, are written in clear to a migration file; keeping CVV after authorisation conflicts with PCI DSS. (Subject-matter expert) On BMDEI-BR-014.
- DEF-171: Is this intended? The export file's key is defined as 4 bytes at offset 28, but the 4-byte binary sequence number sits at offset 27 in the record, so the key is the low 3 bytes of the sequence plus the first byte of the branch id; keys stop being unique after 16,777,215 records. (Subject-matter expert) On BMDEI-BR-006.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (19 in all).
