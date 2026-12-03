# Requirements: Verify daily transactions against cards and accounts (UP-C07)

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
