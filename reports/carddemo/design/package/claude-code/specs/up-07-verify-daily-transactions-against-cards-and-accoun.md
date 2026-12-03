# Verify daily transactions against cards and accounts (UP-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as service · risk medium

## Introduction

Checks each of the day's transactions before posting: is its card known, and does the card's account exist? Each result is reported so operations staff can see which transactions could not be verified. It only reports. It must never post a transaction, change a balance or reject a record, and it must keep going past an unverifiable transaction instead of stopping the run.

**User story:** As an operations user, I want each daily transaction's card and account checked and reported, so that I can see which transactions could not be verified before posting.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C07-N-01**: The system shall check every daily transaction before posting and report the outcome, without recording any transaction, changing any account balance or producing any output file. (restates UP-REQ-F-024, UP-REQ-F-025, UP-REQ-F-026, UP-REQ-F-032)
- **UP-C07-N-02**: The system shall report, for each daily transaction, whether its card number is known and, if so, the card's account and customer. (restates UP-REQ-F-027, UP-REQ-F-028)
- **UP-C07-N-03**: The system shall report a transaction whose card number is not known as 'CARD NUMBER <card> COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-<transaction id>' and carry on with the next transaction, without stopping the run or rejecting the record. (restates UP-REQ-F-029)
- **UP-C07-N-04**: The system shall confirm that the account linked to each known card exists, and report 'ACCOUNT <account id> NOT FOUND' and carry on with the next transaction when it does not. (restates UP-REQ-F-030, UP-REQ-F-031)
- **UP-C07-N-05**: The system shall stop the verification run with abend code 999 and report the error and its file status, shown as 'FILE STATUS IS: NNNN' followed by four digits, whenever any of the data it needs cannot be opened, read or closed. (restates UP-REQ-F-033, UP-REQ-F-034, UP-REQ-F-035, UP-REQ-F-036)

## Requirements

### Requirement 1: UP-REQ-F-024 (business rule)

**Business need (UP-C07-N-01):** The system shall check every daily transaction before posting and report the outcome, without recording any transaction, changing any account balance or producing any output file.

**As built today:** The system shall only verify and display daily transactions and shall not write any transaction record, update any account balance or produce any output file.

#### Acceptance criteria

1. The system shall only verify and display daily transactions and shall not write any transaction record, update any account balance or produce any output file. (rules UP-BR-023)
2. GIVEN card known: yes; account exists: yes; amount: 125.50 WHEN the daily transaction verification batch processes these inputs THEN Only console messages are produced; the transaction file and the account balance are unchanged. (UP-C07-AC-01; UP-BR-023)

### Requirement 2: UP-REQ-F-025 (design note)

**Business need (UP-C07-N-01):** The system shall check every daily transaction before posting and report the outcome, without recording any transaction, changing any account balance or producing any output file.

**As built today:** The system shall open the daily transaction, customer, card cross-reference, card, account and transaction files for reading, then process the daily transaction records one at a time until the end of the daily file.

#### Acceptance criteria

1. The system shall open the daily transaction, customer, card cross-reference, card, account and transaction files for reading, then process the daily transaction records one at a time until the end of the daily file. (rules UP-BR-024)
2. GIVEN daily transaction records: 3 WHEN the daily transaction verification batch processes these inputs THEN Each of the 3 records is read and verified, then the files are closed and 'END OF EXECUTION OF PROGRAM CBTRN01C' is displayed. (UP-C07-AC-02; UP-BR-024)

### Requirement 3: UP-REQ-F-026 (historical artifact)

**Business need (UP-C07-N-01):** The system shall check every daily transaction before posting and report the outcome, without recording any transaction, changing any account balance or producing any output file.

**As built today:** The system shall open the customer, card and transaction files for reading and close them at the end without ever reading them.

#### Acceptance criteria

1. The system shall open the customer, card and transaction files for reading and close them at the end without ever reading them. (rules UP-BR-025)
2. GIVEN daily transaction records: 1 WHEN the daily transaction verification batch processes these inputs THEN The customer, card and transaction files are opened and closed; no record is read from them. (UP-C07-AC-03; UP-BR-025)

### Requirement 4: UP-REQ-F-027 (business rule)

**Business need (UP-C07-N-02):** The system shall report, for each daily transaction, whether its card number is known and, if so, the card's account and customer.

**As built today:** When a daily transaction record is read successfully (file status '00'), the system shall display the full record and then look up its 16-character card number in the card cross-reference file to find the card's account and customer.

#### Acceptance criteria

1. When a daily transaction record is read successfully (file status '00'), the system shall display the full record and then look up its 16-character card number in the card cross-reference file to find the card's account and customer. (rules UP-BR-026, UP-BR-027)
2. GIVEN daily file status: 00; transaction id: T000000000000001 WHEN the daily transaction verification batch processes these inputs THEN The record for T000000000000001 is displayed and its card is looked up. (UP-C07-AC-04; UP-BR-026)
3. GIVEN transaction id: T000000000000001; card number: 4111111111111111 WHEN the daily transaction verification batch processes these inputs THEN The card cross-reference file is read using card number 4111111111111111. (UP-C07-AC-05; UP-BR-027)

### Requirement 5: UP-REQ-F-028 (formatting)

**Business need (UP-C07-N-02):** The system shall report, for each daily transaction, whether its card number is known and, if so, the card's account and customer.

**As built today:** When the card number is found in the cross-reference, the system shall display 'SUCCESSFUL READ OF XREF' followed by the card number, account ID and customer ID, and go on to check the account.

#### Acceptance criteria

1. When the card number is found in the cross-reference, the system shall display 'SUCCESSFUL READ OF XREF' followed by the card number, account ID and customer ID, and go on to check the account. (rules UP-BR-028)
2. GIVEN A daily transaction whose card number is on the card cross-reference, linked to an account ID and a customer ID WHEN The transaction is verified THEN The output shows 'SUCCESSFUL READ OF XREF' followed by the card number, account ID and customer ID from the cross-reference, and the account check follows for that transaction. (UP-C07-AC-09; UP-BR-028)

### Requirement 6: UP-REQ-F-029 (business rule)

**Business need (UP-C07-N-03):** The system shall report a transaction whose card number is not known as 'CARD NUMBER <card> COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-<transaction id>' and carry on with the next transaction, without stopping the run or rejecting the record.

**As built today:** If the card number is not in the cross-reference, then the system shall display 'INVALID CARD NUMBER FOR XREF' and 'CARD NUMBER <card> COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-<transaction id>', skip the account check and continue with the next transaction, without stopping the job or writing a reject record.

#### Acceptance criteria

1. If the card number is not in the cross-reference, then the system shall display 'INVALID CARD NUMBER FOR XREF' and 'CARD NUMBER <card> COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-<transaction id>', skip the account check and continue with the next transaction, without stopping the job or writing a reject record. (rules UP-BR-029)
2. GIVEN A daily transaction with card number 4000000000000099 and transaction ID T000000000000001, where that card number is not on the card cross-reference, followed by another daily transaction WHEN The transaction is verified THEN The output shows 'INVALID CARD NUMBER FOR XREF' and 'CARD NUMBER 4000000000000099 COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-T000000000000001'. No account check is made for it, no reject record is written, the job does not stop, and the next transaction is processed. (UP-C07-AC-10; UP-BR-029)

### Requirement 7: UP-REQ-F-030 (business rule)

**Business need (UP-C07-N-04):** The system shall confirm that the account linked to each known card exists, and report 'ACCOUNT <account id> NOT FOUND' and carry on with the next transaction when it does not.

**As built today:** When a transaction's card is found in the cross-reference, the system shall read the account master by the cross-referenced 11-digit account ID and, when found, display 'SUCCESSFUL READ OF ACCOUNT FILE'.

#### Acceptance criteria

1. When a transaction's card is found in the cross-reference, the system shall read the account master by the cross-referenced 11-digit account ID and, when found, display 'SUCCESSFUL READ OF ACCOUNT FILE'. (rules UP-BR-030)
2. GIVEN cross-reference account ID: 00000000123; account on master: yes WHEN the daily transaction verification batch processes these inputs THEN Displays 'SUCCESSFUL READ OF ACCOUNT FILE'; the next transaction is read. (UP-C07-AC-06; UP-BR-030)

### Requirement 8: UP-REQ-F-031 (business rule)

**Business need (UP-C07-N-04):** The system shall confirm that the account linked to each known card exists, and report 'ACCOUNT <account id> NOT FOUND' and carry on with the next transaction when it does not.

**As built today:** If the cross-referenced account is not on the account master, then the system shall display 'INVALID ACCOUNT NUMBER FOUND' and 'ACCOUNT <account id> NOT FOUND', and continue with the next transaction.

#### Acceptance criteria

1. If the cross-referenced account is not on the account master, then the system shall display 'INVALID ACCOUNT NUMBER FOUND' and 'ACCOUNT <account id> NOT FOUND', and continue with the next transaction. (rules UP-BR-031)
2. GIVEN A daily transaction whose card is on the cross-reference, linked to account ID 00000000099, which is not on the account master, followed by another daily transaction WHEN The transaction's account is checked THEN The output shows 'INVALID ACCOUNT NUMBER FOUND' and 'ACCOUNT 00000000099 NOT FOUND', and the next transaction is processed. (UP-C07-AC-11; UP-BR-031)

### Requirement 9: UP-REQ-F-032 (design note)

**Business need (UP-C07-N-01):** The system shall check every daily transaction before posting and report the outcome, without recording any transaction, changing any account balance or producing any output file.

**As built today:** When reading the daily transaction file returns end of file (status '10'), the system shall stop the processing loop, close all files and end normally.

#### Acceptance criteria

1. When reading the daily transaction file returns end of file (status '10'), the system shall stop the processing loop, close all files and end normally. (rules UP-BR-032)
2. GIVEN daily file status: 10 WHEN the daily transaction verification batch processes these inputs THEN The loop ends and 'END OF EXECUTION OF PROGRAM CBTRN01C' is displayed. (UP-C07-AC-07; UP-BR-032)

### Requirement 10: UP-REQ-F-033 (error handling)

**Business need (UP-C07-N-05):** The system shall stop the verification run with abend code 999 and report the error and its file status, shown as 'FILE STATUS IS: NNNN' followed by four digits, whenever any of the data it needs cannot be opened, read or closed.

**As built today:** If reading the daily transaction file returns any status other than '00' or '10', then the system shall display 'ERROR READING DAILY TRANSACTION FILE' and the file status, display 'ABENDING PROGRAM', and abend with code 999.

#### Acceptance criteria

1. If reading the daily transaction file returns any status other than '00' or '10', then the system shall display 'ERROR READING DAILY TRANSACTION FILE' and the file status, display 'ABENDING PROGRAM', and abend with code 999. (rules UP-BR-033)
2. GIVEN Reading the daily transaction file returns a status other than '00' or '10' WHEN The verification run reads the next daily transaction THEN The output shows 'ERROR READING DAILY TRANSACTION FILE' and the file status, then 'ABENDING PROGRAM', and the job abends with code 999. (UP-C07-AC-12; UP-BR-033)

### Requirement 11: UP-REQ-F-034 (error handling)

**Business need (UP-C07-N-05):** The system shall stop the verification run with abend code 999 and report the error and its file status, shown as 'FILE STATUS IS: NNNN' followed by four digits, whenever any of the data it needs cannot be opened, read or closed.

**As built today:** If any of the six files (daily transactions, customer, card cross-reference, card, account, transaction) does not open with status '00', then the system shall display that file's 'ERROR OPENING ...' message and its file status, then abend with code 999 before reading any transaction.

#### Acceptance criteria

1. If any of the six files (daily transactions, customer, card cross-reference, card, account, transaction) does not open with status '00', then the system shall display that file's 'ERROR OPENING ...' message and its file status, then abend with code 999 before reading any transaction. (rules UP-BR-034)
2. GIVEN The account file does not open with status '00', while the other files open normally WHEN The verification run starts THEN The output shows the account file's 'ERROR OPENING ...' message and its file status. The job abends with code 999 and no daily transaction is read. (UP-C07-AC-13; UP-BR-034)

### Requirement 12: UP-REQ-F-035 (error handling)

**Business need (UP-C07-N-05):** The system shall stop the verification run with abend code 999 and report the error and its file status, shown as 'FILE STATUS IS: NNNN' followed by four digits, whenever any of the data it needs cannot be opened, read or closed.

**As built today:** If any of the six files does not close with status '00' at the end of the run, then the system shall display an 'ERROR CLOSING ...' message and the file status, then abend with code 999.

#### Acceptance criteria

1. If any of the six files does not close with status '00' at the end of the run, then the system shall display an 'ERROR CLOSING ...' message and the file status, then abend with code 999. (rules UP-BR-035)
2. GIVEN Close status of every file: '00' WHEN the daily transaction verification batch job processes these inputs THEN No error is shown and the job ends with 'END OF EXECUTION OF PROGRAM CBTRN01C'. (UP-C07-AC-08; UP-BR-035)

### Requirement 13: UP-REQ-F-036 (formatting)

**Business need (UP-C07-N-05):** The system shall stop the verification run with abend code 999 and report the error and its file status, shown as 'FILE STATUS IS: NNNN' followed by four digits, whenever any of the data it needs cannot be opened, read or closed.

**As built today:** The system shall show a failing file status as 'FILE STATUS IS: NNNN' followed by four digits, the two-character status padded with leading zeros (for example '0035').

#### Acceptance criteria

1. The system shall show a failing file status as 'FILE STATUS IS: NNNN' followed by four digits, the two-character status padded with leading zeros (for example '0035'). (rules UP-BR-036)
2. GIVEN A file operation in the verification run fails with the two-character status '35' WHEN The failing status is shown THEN It is shown as 'FILE STATUS IS: NNNN' followed by the four digits '0035'. (UP-C07-AC-14; UP-BR-036)

## Screens and components

No screens: it runs as service.

## Data models

#### CVACT01Y

File record of CBTRN01C. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of CBTRN01C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVTRA06Y

File record of CBTRN01C. Source: `app/cpy/CVTRA06Y.cpy`.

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

- CVACT02Y (working storage of CBTRN01C): see data-contracts.md.
- CVCUS01Y (working storage of CBTRN01C): see data-contracts.md.
- CVTRA05Y (working storage of CBTRN01C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-023 | Program verifies but does not actually post daily transactions | business rule | THE daily transaction verification batch SHALL only verify and display daily transactions; it SHALL NOT write any transaction record, update any account balance or produce any output file. | medium | app/cbl/CBTRN01C.cbl:155-197, app/cbl/CBTRN01C.cbl:271-323, app/cbl/CBTRN01C.cbl:343-359, app/cbl/CBTRN01C.cbl:327 |
| UP-BR-024 | Process daily transactions until exhausted | design note | THE daily transaction verification batch SHALL open the daily transaction, customer, card cross-reference, card, account and transaction files for reading, then process the daily transaction records one at a time until the end of the daily file. | medium | app/cbl/CBTRN01C.cbl:155-197, app/cbl/CBTRN01C.cbl:202-225, app/cbl/CBTRN01C.cbl:469-489 |
| UP-BR-025 | Program verifies but does not actually post daily transactions | historical artifact | THE daily transaction verification batch SHALL open the customer, card and transaction files for reading and close them at the end without ever reading them. | medium | app/cbl/CBTRN01C.cbl:155-197, app/cbl/CBTRN01C.cbl:271-323, app/cbl/CBTRN01C.cbl:343-359, app/cbl/CBTRN01C.cbl:327 |
| UP-BR-026 | Process and display each daily transaction | formatting | WHEN a daily transaction record is read successfully (file status '00'), THE daily transaction verification batch SHALL display the full record, then look up its card number in the card cross-reference. | medium | app/cbl/CBTRN01C.cbl:155-197, app/cbl/CBTRN01C.cbl:202-225, app/cbl/CBTRN01C.cbl:469-489 |
| UP-BR-027 | Look up card cross-reference | business rule | WHEN a daily transaction is read, THE daily transaction verification batch SHALL look up the transaction's 16-character card number in the card cross-reference file to find the card's account and customer. | medium | app/cbl/CBTRN01C.cbl:170-184, app/cbl/CBTRN01C.cbl:227-239, app/cpy/CVACT03Y.cpy:4-8, app/cpy/CVTRA06Y.cpy:5 |
| UP-BR-028 | Show card cross-reference details | formatting | WHEN the card number is found in the cross-reference, THE daily transaction verification batch SHALL display 'SUCCESSFUL READ OF XREF' followed by the card number, account ID and customer ID from the cross-reference, and go on to check the account. | medium | app/cbl/CBTRN01C.cbl:170-184, app/cbl/CBTRN01C.cbl:227-239, app/cpy/CVACT03Y.cpy:4-8, app/cpy/CVTRA06Y.cpy:5 |
| UP-BR-029 | Look up card cross-reference | business rule | WHEN the card number is not in the cross-reference, THE daily transaction verification batch SHALL display 'INVALID CARD NUMBER FOR XREF' and 'CARD NUMBER <card> COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-<transaction id>', skip the account check and continue with the next transaction, without stopping the job or writing a reject record. | medium | app/cbl/CBTRN01C.cbl:170-184, app/cbl/CBTRN01C.cbl:227-239, app/cpy/CVACT03Y.cpy:4-8, app/cpy/CVTRA06Y.cpy:5 |
| UP-BR-030 | Look up linked account | business rule | WHEN a transaction's card is found in the cross-reference, THE daily transaction verification batch SHALL read the account master by the cross-referenced 11-digit account ID and, when found, display 'SUCCESSFUL READ OF ACCOUNT FILE'. | medium | app/cbl/CBTRN01C.cbl:173-179, app/cbl/CBTRN01C.cbl:241-250, app/cpy/CVACT03Y.cpy:7 |
| UP-BR-031 | Report account not found for transaction | business rule | WHEN the cross-referenced account is not on the account master, THE daily transaction verification batch SHALL display 'INVALID ACCOUNT NUMBER FOUND' and 'ACCOUNT <account id> NOT FOUND', and continue with the next transaction. | medium | app/cbl/CBTRN01C.cbl:173-179, app/cbl/CBTRN01C.cbl:241-250, app/cpy/CVACT03Y.cpy:7 |
| UP-BR-032 | Process daily transactions until exhausted | design note | WHEN reading the daily transaction file returns end of file (status '10'), THE daily transaction verification batch SHALL stop the processing loop, close all files and end normally. | medium | app/cbl/CBTRN01C.cbl:155-197, app/cbl/CBTRN01C.cbl:202-225, app/cbl/CBTRN01C.cbl:469-489 |
| UP-BR-033 | Daily transaction batch runs to end-of-file; any other read failure abends the job | error handling | WHEN reading the daily transaction file returns any status other than '00' or '10', THE daily transaction verification batch SHALL display 'ERROR READING DAILY TRANSACTION FILE' and the file status, display 'ABENDING PROGRAM', and abend with code 999. | medium | app/cbl/CBTRN01C.cbl:155-197, app/cbl/CBTRN01C.cbl:202-225, app/cbl/CBTRN01C.cbl:469-489 |
| UP-BR-034 | All master and transaction files must open and close cleanly or the job abends | error handling | WHEN any of the six files (daily transactions, customer, card cross-reference, card, account, transaction) does not open with status '00', THE daily transaction verification batch job SHALL display that file's 'ERROR OPENING ...' message and its file status, then abend with code 999 before reading any transaction. | medium | app/cbl/CBTRN01C.cbl:155-197, app/cbl/CBTRN01C.cbl:252-359, app/cbl/CBTRN01C.cbl:361-467, app/cbl/CBTRN01C.cbl:469-489 |
| UP-BR-035 | All master and transaction files must open and close cleanly or the job abends | error handling | WHEN any of the six files does not close with status '00' at the end of the run, THE daily transaction verification batch job SHALL display an 'ERROR CLOSING ...' message and the file status, then abend with code 999. | medium | app/cbl/CBTRN01C.cbl:155-197, app/cbl/CBTRN01C.cbl:252-359, app/cbl/CBTRN01C.cbl:361-467, app/cbl/CBTRN01C.cbl:469-489 |
| UP-BR-036 | All master and transaction files must open and close cleanly or the job abends | formatting | THE daily transaction verification batch job SHALL show a failing file status as 'FILE STATUS IS: NNNN' followed by four digits, the two-character status padded with leading zeros (for example '0035'). | medium | app/cbl/CBTRN01C.cbl:155-197, app/cbl/CBTRN01C.cbl:252-359, app/cbl/CBTRN01C.cbl:361-467, app/cbl/CBTRN01C.cbl:469-489 |

### Worked examples

- UP-BR-023: card known = yes; account exists = yes; amount = 125.50 → Only console messages are produced; the transaction file and the account balance are unchanged.
- UP-BR-024: daily transaction records = 3 → Each of the 3 records is read and verified, then the files are closed and 'END OF EXECUTION OF PROGRAM CBTRN01C' is displayed.
- UP-BR-025: daily transaction records = 1 → The customer, card and transaction files are opened and closed; no record is read from them.
- UP-BR-026: daily file status = 00; transaction id = T000000000000001 → The record for T000000000000001 is displayed and its card is looked up.
- UP-BR-027: transaction id = T000000000000001; card number = 4111111111111111 → The card cross-reference file is read using card number 4111111111111111.
- UP-BR-030: cross-reference account ID = 00000000123; account on master = yes → Displays 'SUCCESSFUL READ OF ACCOUNT FILE'; the next transaction is read.
- UP-BR-032: daily file status = 10 → The loop ends and 'END OF EXECUTION OF PROGRAM CBTRN01C' is displayed.
- UP-BR-035: Close status of every file = '00' → No error is shown and the job ends with 'END OF EXECUTION OF PROGRAM CBTRN01C'.

## Decision tables

#### Daily transaction verification outcome

| Daily transaction read status | Card number in cross-reference | Account on account master | Verification action | Rule |
|---|---|---|---|---|
| '00' | found | found | Display record, 'SUCCESSFUL READ OF XREF' with card/account/customer, 'SUCCESSFUL READ OF ACCOUNT FILE'; next transaction | UP-BR-030 |
| '00' | found | not found | Display 'INVALID ACCOUNT NUMBER FOUND' and 'ACCOUNT <account id> NOT FOUND'; next transaction | UP-BR-031 |
| '00' | not found | not checked | Display 'INVALID CARD NUMBER FOR XREF' and skip message; skip account check; next transaction | UP-BR-029 |
| '10' | n/a | n/a | Stop loop, close all files, end normally | UP-BR-032 |
| other than '00' or '10' | n/a | n/a | Display 'ERROR READING DAILY TRANSACTION FILE', status, 'ABENDING PROGRAM'; abend 999 | UP-BR-033 |
| '00' | lookup error other than not found | any | **Gap:** No rule says what happens when the cross-reference read fails for a reason other than the card not being found. | |
| '00' | found | read error other than not found | **Gap:** No rule says what happens when the account master read fails for a reason other than the account not being found. | |


## Design notes

- UP-BR-024: A run over the day's transactions that handles one at a time, with read-only access to the card cross-reference (keyed by card number) and the account store (keyed by account ID). The customer, card and transaction stores that the legacy opens but never reads need not be accessed.
- UP-BR-032: When the day's transactions are exhausted, the run releases its data sources and ends successfully. Running out of input is normal completion, not an error.

## Open questions

- SME-039: In the daily transaction verification run (CBTRN01C), what should happen to a transaction whose card number is not in the card cross-reference file? (Application owner) On UP-BR-028, UP-BR-029, UP-BR-031, UP-BR-032.
- SME-040: What is CBTRN01C for? Is it only a check run before another program (such as CBTRN02C) posts the transactions, or is it an unfinished posting program that should also post transactions whose card is verified? Is it still run in production, since nothing that calls it was found? (Application owner / batch operations lead) On UP-BR-025, UP-BR-029, UP-BR-032.
- SME-041: Reviewers disagreed on priority. Is the rule that every daily transaction's card number must be found in the card-to-account cross-reference (in CBTRN01C) critical to the system's core purpose, or costly if it is wrong? (Card operations SME) On UP-BR-029.
- DEF-041: Is this intended? When the end of the daily file is reached, the loop still runs the cross-reference lookup (and possibly the account read) once more using the last transaction's card number. The last transaction's verification messages are therefore displayed twice. (Subject-matter expert) On UP-BR-028, UP-BR-029.
- DEF-075: Is this intended? After end of file is reached, the loop body still goes on to the cross-reference lookup, using the last transaction's card number before the loop ends. Because the display is guarded by the end-of-file flag but the lookup is not, the last transaction is verified twice. (Subject-matter expert) On UP-BR-032, UP-BR-033.
- DEF-190: Confirm this is deliberate: The program header says it posts the daily transaction records, but it only reads and displays them, and it opens three files it never uses. The real posting is done by CBTRN02C in the POSTTRAN job, so this looks like an unfinished or superseded program left as it is. (Subject-matter expert) On UP-BR-025.
- DEF-191: Is this intended? When the daily transaction file fails to close, the job reports 'ERROR CLOSING CUSTOMER FILE' (and shows the daily file's status), so the log names the wrong file. (Subject-matter expert) On UP-BR-036.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (14 in all).
