# Requirements: Export account master extracts (ABTP-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as scheduled job · risk high

## Introduction

A scheduled job exports every account on the account master to the extracts that downstream processes use: account status, balances, limits and key dates. Operations relies on it to hand over each account complete and unchanged. When it cannot read or write, it must stop the run with a clear error rather than produce partial extracts.

**User story:** As an operations analyst, I want every account on the account master exported to status, balance, fixed-format, array and variable-length extracts, so that downstream processes receive each account's status, balances and limits.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C01-N-01**: The system shall export every account to the downstream extracts, giving each account's identifier and active status, and its current balance, credit limit and reissue year. (restates ABTP-REQ-F-001, ABTP-REQ-F-002)
- **ABTP-C01-N-02**: The system shall pass the account's identifier, active status, current balance, credit limit, cash credit limit, open date, expiration date, current cycle credit and group unchanged into the full account extract. (restates ABTP-REQ-F-003)
- **ABTP-C01-N-03**: The system shall give the reissue date in the extract as YYYYMMDD. (restates ABTP-REQ-F-004)
- **ABTP-C01-N-04**: The system shall show a cycle debit of 2525.00 in the full account extract when the account's current-cycle debit is zero. (restates ABTP-REQ-F-005)
- **ABTP-C01-N-05**: The system shall give each account's cycle balance figures in the extract: cycles 1 and 2 at the current balance with debits of 1005.00 and 1525.00, and cycle 3 at -1025.00 with a debit of -2500.00. (restates ABTP-REQ-F-006)
- **ABTP-C01-N-06**: The system shall export all accounts and end normally once the last account has been exported. (restates ABTP-REQ-F-007)
- **ABTP-C01-N-07**: The system shall stop the export with error code 999 and a message naming the failure ('ERROR OPENING ACCTFILE', 'ERROR OPENING OUTFILE', 'ERROR OPENING ARRAYFILE', 'ERROR OPENING VBRC FILE', 'ERROR READING ACCOUNT FILE', 'ERROR CLOSING ACCOUNT FILE', or 'ACCOUNT FILE WRITE STATUS IS:' followed by 'ABENDING PROGRAM') whenever an account cannot be read or an extract cannot be written, exporting no further accounts. (restates ABTP-REQ-F-008, ABTP-REQ-F-009)

## Requirements

### Requirement 1: ABTP-REQ-F-001 (design note)

**Business need (ABTP-C01-N-01):** The system shall export every account to the downstream extracts, giving each account's identifier and active status, and its current balance, credit limit and reissue year.

**As built today:** The system shall, for each account read from the account master, write one fixed-format record, one array-format record and two variable-length records: a 12-byte record with the account ID and status, and a 39-byte record with the account ID, balance, credit limit and reissue year.

#### Acceptance criteria

1. The system shall, for each account read from the account master, write one fixed-format record, one array-format record and two variable-length records: a 12-byte record with the account ID and status, and a 39-byte record with the account ID, balance, credit limit and reissue year. (rules ABTP-BR-001)
2. GIVEN accounts on master: 00000000001, 00000000002 WHEN the account export processes these inputs THEN OUTFILE gets 2 records, ARRYFILE gets 2 records and VBRCFILE gets 4 records. (ABTP-C01-AC-01; ABTP-BR-001)

### Requirement 2: ABTP-REQ-F-002 (design note)

**Business need (ABTP-C01-N-01):** The system shall export every account to the downstream extracts, giving each account's identifier and active status, and its current balance, credit limit and reissue year.

**As built today:** When an account record has been read successfully, the system shall fill the status extract with the account id and active status, and fill the balance extract with the account id, current balance, credit limit and reissue year.

#### Acceptance criteria

1. When an account record has been read successfully, the system shall fill the status extract with the account id and active status, and fill the balance extract with the account id, current balance, credit limit and reissue year. (rules ABTP-BR-002)
2. GIVEN An account on the master with id 00000000011, active status 'Y', current balance 1500.00, credit limit 5000.00 and reissue date 2025-03-15 WHEN The account export runs and reads the account successfully THEN The status extract holds account id 00000000011 with status 'Y', and the balance extract holds account id 00000000011, current balance 1500.00, credit limit 5000.00 and reissue year 2025 (ABTP-C01-AC-08; ABTP-BR-002)

### Requirement 3: ABTP-REQ-F-003 (design note)

**Business need (ABTP-C01-N-02):** The system shall pass the account's identifier, active status, current balance, credit limit, cash credit limit, open date, expiration date, current cycle credit and group unchanged into the full account extract.

**As built today:** When an account record is read successfully, the system shall copy the account ID, active status, current balance, credit limit, cash credit limit, open date, expiration date, current cycle credit and group ID unchanged into the fixed-format account extract record.

#### Acceptance criteria

1. When an account record is read successfully, the system shall copy the account ID, active status, current balance, credit limit, cash credit limit, open date, expiration date, current cycle credit and group ID unchanged into the fixed-format account extract record. (rules ABTP-BR-003)
2. GIVEN An account with an id, active status, current balance, credit limit, cash credit limit, open date, expiration date, current cycle credit and group id 'GOLD' WHEN The account export reads the account successfully THEN The full account extract record carries each of those nine values exactly as they are on the account master, including group id 'GOLD' (ABTP-C01-AC-09; ABTP-BR-003)

### Requirement 4: ABTP-REQ-F-004 (business rule)

**Business need (ABTP-C01-N-03):** The system shall give the reissue date in the extract as YYYYMMDD.

**As built today:** The system shall convert the reissue date from YYYY-MM-DD to YYYYMMDD using the shared date routine (input type '2', output type '2') and write the result as the extract's reissue date, without checking the hyphens.

#### Acceptance criteria

1. The system shall convert the reissue date from YYYY-MM-DD to YYYYMMDD using the shared date routine (input type '2', output type '2') and write the result as the extract's reissue date, without checking the hyphens. (rules ABTP-BR-004)
2. GIVEN An account whose reissue date is 2025-03-15 WHEN The account export writes the full account extract THEN The extract's reissue date is 20250315 (ABTP-C01-AC-10; ABTP-BR-004)

### Requirement 5: ABTP-REQ-F-005 (business rule)

**Business need (ABTP-C01-N-04):** The system shall show a cycle debit of 2525.00 in the full account extract when the account's current-cycle debit is zero.

**As built today:** When the account's current-cycle debit is zero, the system shall write 2525.00 as the cycle debit in the fixed-format extract record, and shall not copy a non-zero cycle debit.

#### Acceptance criteria

1. When the account's current-cycle debit is zero, the system shall write 2525.00 as the cycle debit in the fixed-format extract record, and shall not copy a non-zero cycle debit. (rules ABTP-BR-005, ABTP-BR-006)
2. GIVEN ACCT-CURR-CYC-DEBIT: 0.00 WHEN the Account Output Population processes these inputs THEN Output current-cycle debit is 2525.00 (ABTP-C01-AC-02; ABTP-BR-005)
3. GIVEN ACCT-CURR-CYC-DEBIT: 310.00 WHEN the Account Output Population processes these inputs THEN Output current-cycle debit is not set to 2525.00 (ABTP-C01-AC-03; ABTP-BR-005)
4. GIVEN current cycle debit: 0.00 WHEN the account export processes these inputs THEN The extract record's cycle debit is 2525.00. (ABTP-C01-AC-04; ABTP-BR-006)
5. GIVEN current cycle debit: 150.00 WHEN the account export processes these inputs THEN The extract record's cycle debit is not set from the account; it keeps whatever the previous record left there. (ABTP-C01-AC-05; ABTP-BR-006)

### Requirement 6: ABTP-REQ-F-006 (historical artifact)

**Business need (ABTP-C01-N-05):** The system shall give each account's cycle balance figures in the extract: cycles 1 and 2 at the current balance with debits of 1005.00 and 1525.00, and cycle 3 at -1025.00 with a debit of -2500.00.

**As built today:** When an account has been read successfully, the system shall set the array record's account identifier from the account, set the cycle 1 and cycle 2 balances to the current balance, set the debits to 1005.00 (cycle 1) and 1525.00 (cycle 2), set the cycle 3 balance to -1025.00 and the cycle 3 debit to -2500.00.

#### Acceptance criteria

1. When an account has been read successfully, the system shall set the array record's account identifier from the account, set the cycle 1 and cycle 2 balances to the current balance, set the debits to 1005.00 (cycle 1) and 1525.00 (cycle 2), set the cycle 3 balance to -1025.00 and the cycle 3 debit to -2500.00. (rules ABTP-BR-007)
2. GIVEN An account with id 00000000011 and current balance 800.00 WHEN The account export reads the account successfully THEN The array record has account id 00000000011, cycle 1 and cycle 2 balances of 800.00, cycle 1 debit 1005.00, cycle 2 debit 1525.00, cycle 3 balance -1025.00 and cycle 3 debit -2500.00 (ABTP-C01-AC-11; ABTP-BR-007)

### Requirement 7: ABTP-REQ-F-007 (design note)

**Business need (ABTP-C01-N-06):** The system shall export all accounts and end normally once the last account has been exported.

**As built today:** When reading the account master returns status '10' (end of file), the system shall stop reading, close the account master and end normally.

#### Acceptance criteria

1. When reading the account master returns status '10' (end of file), the system shall stop reading, close the account master and end normally. (rules ABTP-BR-008)
2. GIVEN account master read status: 10 WHEN the account export processes these inputs THEN Displays 'END OF EXECUTION OF PROGRAM CBACT01C' and ends without an abend. (ABTP-C01-AC-06; ABTP-BR-008)

### Requirement 8: ABTP-REQ-F-008 (error handling)

**Business need (ABTP-C01-N-07):** The system shall stop the export with error code 999 and a message naming the failure ('ERROR OPENING ACCTFILE', 'ERROR OPENING OUTFILE', 'ERROR OPENING ARRAYFILE', 'ERROR OPENING VBRC FILE', 'ERROR READING ACCOUNT FILE', 'ERROR CLOSING ACCOUNT FILE', or 'ACCOUNT FILE WRITE STATUS IS:' followed by 'ABENDING PROGRAM') whenever an account cannot be read or an extract cannot be written, exporting no further accounts.

**As built today:** If writing an account extract record returns a file status other than '00' or '10', then the system shall display 'ACCOUNT FILE WRITE STATUS IS:' with the status, 'FILE STATUS IS: NNNN' with the four-digit status and 'ABENDING PROGRAM', and abend with code 999, processing no further accounts.

#### Acceptance criteria

1. If writing an account extract record returns a file status other than '00' or '10', then the system shall display 'ACCOUNT FILE WRITE STATUS IS:' with the status, 'FILE STATUS IS: NNNN' with the four-digit status and 'ABENDING PROGRAM', and abend with code 999, processing no further accounts. (rules ABTP-BR-009)
2. GIVEN variable extract write status: 00 WHEN the account export processes these inputs THEN Processing continues with the next account. (ABTP-C01-AC-07; ABTP-BR-009)

### Requirement 9: ABTP-REQ-F-009 (error handling)

**Business need (ABTP-C01-N-07):** The system shall stop the export with error code 999 and a message naming the failure ('ERROR OPENING ACCTFILE', 'ERROR OPENING OUTFILE', 'ERROR OPENING ARRAYFILE', 'ERROR OPENING VBRC FILE', 'ERROR READING ACCOUNT FILE', 'ERROR CLOSING ACCOUNT FILE', or 'ACCOUNT FILE WRITE STATUS IS:' followed by 'ABENDING PROGRAM') whenever an account cannot be read or an extract cannot be written, exporting no further accounts.

**As built today:** If opening any of the four files, reading the account master (other than end of file) or closing it fails, then the system shall display the matching error message ('ERROR OPENING ACCTFILE', 'ERROR OPENING OUTFILE', 'ERROR OPENING ARRAYFILE', 'ERROR OPENING VBRC FILE', 'ERROR READING ACCOUNT FILE' or 'ERROR CLOSING ACCOUNT FILE') with the file status and abend with code 999.

#### Acceptance criteria

1. If opening any of the four files, reading the account master (other than end of file) or closing it fails, then the system shall display the matching error message ('ERROR OPENING ACCTFILE', 'ERROR OPENING OUTFILE', 'ERROR OPENING ARRAYFILE', 'ERROR OPENING VBRC FILE', 'ERROR READING ACCOUNT FILE' or 'ERROR CLOSING ACCOUNT FILE') with the file status and abend with code 999. (rules ABTP-BR-010)
2. GIVEN The account master cannot be opened WHEN The account export starts THEN It displays 'ERROR OPENING ACCTFILE' with the file status and ends abnormally with code 999 (ABTP-C01-AC-12; ABTP-BR-010)
3. GIVEN Reading the account master fails with a status other than end of file WHEN The account export reads the next account THEN It displays 'ERROR READING ACCOUNT FILE' with the file status and ends abnormally with code 999 (ABTP-C01-AC-13; ABTP-BR-010)
4. GIVEN The variable-length extract cannot be opened WHEN The account export starts THEN It displays 'ERROR OPENING VBRC FILE' with the file status and ends abnormally with code 999 (ABTP-C01-AC-14; ABTP-BR-010)
