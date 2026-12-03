# Feature specification: Export account master extracts

**Feature:** ABTP-C01 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C01)

As an operations analyst, I want every account on the account master exported to status, balance, fixed-format, array and variable-length extracts, so that downstream processes receive each account's status, balances and limits.

A scheduled job exports every account on the account master to the extracts that downstream processes use: account status, balances, limits and key dates. Operations relies on it to hand over each account complete and unchanged. When it cannot read or write, it must stop the run with a clear error rather than produce partial extracts.

**Acceptance scenarios:**

1. **Given** accounts on master: 00000000001, 00000000002, **when** the account export processes these inputs, **then** OUTFILE gets 2 records, ARRYFILE gets 2 records and VBRCFILE gets 4 records. (ABTP-C01-AC-01)
2. **Given** ACCT-CURR-CYC-DEBIT: 0.00, **when** the Account Output Population processes these inputs, **then** Output current-cycle debit is 2525.00 (ABTP-C01-AC-02)
3. **Given** ACCT-CURR-CYC-DEBIT: 310.00, **when** the Account Output Population processes these inputs, **then** Output current-cycle debit is not set to 2525.00 (ABTP-C01-AC-03)
4. **Given** current cycle debit: 0.00, **when** the account export processes these inputs, **then** The extract record's cycle debit is 2525.00. (ABTP-C01-AC-04)
5. **Given** current cycle debit: 150.00, **when** the account export processes these inputs, **then** The extract record's cycle debit is not set from the account; it keeps whatever the previous record left there. (ABTP-C01-AC-05)
6. **Given** account master read status: 10, **when** the account export processes these inputs, **then** Displays 'END OF EXECUTION OF PROGRAM CBACT01C' and ends without an abend. (ABTP-C01-AC-06)
7. **Given** variable extract write status: 00, **when** the account export processes these inputs, **then** Processing continues with the next account. (ABTP-C01-AC-07)
8. **Given** An account on the master with id 00000000011, active status 'Y', current balance 1500.00, credit limit 5000.00 and reissue date 2025-03-15, **when** The account export runs and reads the account successfully, **then** The status extract holds account id 00000000011 with status 'Y', and the balance extract holds account id 00000000011, current balance 1500.00, credit limit 5000.00 and reissue year 2025 (ABTP-C01-AC-08)
9. **Given** An account with an id, active status, current balance, credit limit, cash credit limit, open date, expiration date, current cycle credit and group id 'GOLD', **when** The account export reads the account successfully, **then** The full account extract record carries each of those nine values exactly as they are on the account master, including group id 'GOLD' (ABTP-C01-AC-09)
10. **Given** An account whose reissue date is 2025-03-15, **when** The account export writes the full account extract, **then** The extract's reissue date is 20250315 (ABTP-C01-AC-10)
11. **Given** An account with id 00000000011 and current balance 800.00, **when** The account export reads the account successfully, **then** The array record has account id 00000000011, cycle 1 and cycle 2 balances of 800.00, cycle 1 debit 1005.00, cycle 2 debit 1525.00, cycle 3 balance -1025.00 and cycle 3 debit -2500.00 (ABTP-C01-AC-11)
12. **Given** The account master cannot be opened, **when** The account export starts, **then** It displays 'ERROR OPENING ACCTFILE' with the file status and ends abnormally with code 999 (ABTP-C01-AC-12)
13. **Given** Reading the account master fails with a status other than end of file, **when** The account export reads the next account, **then** It displays 'ERROR READING ACCOUNT FILE' with the file status and ends abnormally with code 999 (ABTP-C01-AC-13)
14. **Given** The variable-length extract cannot be opened, **when** The account export starts, **then** It displays 'ERROR OPENING VBRC FILE' with the file status and ends abnormally with code 999 (ABTP-C01-AC-14)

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

### Functional requirements

- **ABTP-REQ-F-001** (design note): The system shall export every account to the downstream extracts, giving each account's identifier and active status, and its current balance, credit limit and reissue year. *As built today:* The system shall, for each account read from the account master, write one fixed-format record, one array-format record and two variable-length records: a 12-byte record with the account ID and status, and a 39-byte record with the account ID, balance, credit limit and reissue year. Rules: ABTP-BR-001.
- **ABTP-REQ-F-002** (design note): The system shall export every account to the downstream extracts, giving each account's identifier and active status, and its current balance, credit limit and reissue year. *As built today:* When an account record has been read successfully, the system shall fill the status extract with the account id and active status, and fill the balance extract with the account id, current balance, credit limit and reissue year. Rules: ABTP-BR-002.
- **ABTP-REQ-F-003** (design note): The system shall pass the account's identifier, active status, current balance, credit limit, cash credit limit, open date, expiration date, current cycle credit and group unchanged into the full account extract. *As built today:* When an account record is read successfully, the system shall copy the account ID, active status, current balance, credit limit, cash credit limit, open date, expiration date, current cycle credit and group ID unchanged into the fixed-format account extract record. Rules: ABTP-BR-003.
- **ABTP-REQ-F-004** (business rule): The system shall give the reissue date in the extract as YYYYMMDD. *As built today:* The system shall convert the reissue date from YYYY-MM-DD to YYYYMMDD using the shared date routine (input type '2', output type '2') and write the result as the extract's reissue date, without checking the hyphens. Rules: ABTP-BR-004.
- **ABTP-REQ-F-005** (business rule): The system shall show a cycle debit of 2525.00 in the full account extract when the account's current-cycle debit is zero. *As built today:* When the account's current-cycle debit is zero, the system shall write 2525.00 as the cycle debit in the fixed-format extract record, and shall not copy a non-zero cycle debit. Rules: ABTP-BR-005, ABTP-BR-006.
- **ABTP-REQ-F-006** (historical artifact): The system shall give each account's cycle balance figures in the extract: cycles 1 and 2 at the current balance with debits of 1005.00 and 1525.00, and cycle 3 at -1025.00 with a debit of -2500.00. *As built today:* When an account has been read successfully, the system shall set the array record's account identifier from the account, set the cycle 1 and cycle 2 balances to the current balance, set the debits to 1005.00 (cycle 1) and 1525.00 (cycle 2), set the cycle 3 balance to -1025.00 and the cycle 3 debit to -2500.00. Rules: ABTP-BR-007.
- **ABTP-REQ-F-007** (design note): The system shall export all accounts and end normally once the last account has been exported. *As built today:* When reading the account master returns status '10' (end of file), the system shall stop reading, close the account master and end normally. Rules: ABTP-BR-008.
- **ABTP-REQ-F-008** (error handling): The system shall stop the export with error code 999 and a message naming the failure ('ERROR OPENING ACCTFILE', 'ERROR OPENING OUTFILE', 'ERROR OPENING ARRAYFILE', 'ERROR OPENING VBRC FILE', 'ERROR READING ACCOUNT FILE', 'ERROR CLOSING ACCOUNT FILE', or 'ACCOUNT FILE WRITE STATUS IS:' followed by 'ABENDING PROGRAM') whenever an account cannot be read or an extract cannot be written, exporting no further accounts. *As built today:* If writing an account extract record returns a file status other than '00' or '10', then the system shall display 'ACCOUNT FILE WRITE STATUS IS:' with the status, 'FILE STATUS IS: NNNN' with the four-digit status and 'ABENDING PROGRAM', and abend with code 999, processing no further accounts. Rules: ABTP-BR-009.
- **ABTP-REQ-F-009** (error handling): The system shall stop the export with error code 999 and a message naming the failure ('ERROR OPENING ACCTFILE', 'ERROR OPENING OUTFILE', 'ERROR OPENING ARRAYFILE', 'ERROR OPENING VBRC FILE', 'ERROR READING ACCOUNT FILE', 'ERROR CLOSING ACCOUNT FILE', or 'ACCOUNT FILE WRITE STATUS IS:' followed by 'ABENDING PROGRAM') whenever an account cannot be read or an extract cannot be written, exporting no further accounts. *As built today:* If opening any of the four files, reading the account master (other than end of file) or closing it fails, then the system shall display the matching error message ('ERROR OPENING ACCTFILE', 'ERROR OPENING OUTFILE', 'ERROR OPENING ARRAYFILE', 'ERROR OPENING VBRC FILE', 'ERROR READING ACCOUNT FILE' or 'ERROR CLOSING ACCOUNT FILE') with the file status and abend with code 999. Rules: ABTP-BR-010.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-001 | Account master export produces three extracts per account | design note | FOR each account read from the account master, THE account export SHALL write one fixed-format record (OUTFILE), one array-format record (ARRYFILE) and two variable-length records (VBRCFILE): a 12-byte record with the ID and status, and a 39-byte record with the ID, balance, credit limit and reissue year. | medium | app/cbl/CBACT01C.cbl:147-198, app/cbl/CBACT01C.cbl:276-315 |
| ABTP-BR-002 | Populate account status and balance extracts | design note | WHEN an account record has been read successfully, THE Account Extract Preparation SHALL fill the status extract with the account id and active status, and fill the balance extract with the account id, current balance, credit limit and reissue year | medium | app/cbl/CBACT01C.cbl:276-282, app/cbl/CBACT01C.cbl:276-315 |
| ABTP-BR-003 | Build output account with formatted reissue date | design note | WHEN an account record is read successfully, THE account export SHALL copy the account ID, active status, current balance, credit limit, cash credit limit, open date, expiration date, current cycle credit and group ID unchanged into the fixed-format account extract record. | high | app/cbl/CBACT01C.cbl:215-240, app/cpy/CODATECN.cpy:18-51, app/asm/COBDATFT.asm:30-54 |
| ABTP-BR-004 | Build output account with formatted reissue date | business rule | THE account export SHALL convert the reissue date from YYYY-MM-DD to YYYYMMDD by calling the shared date routine (COBDATFT, input type '2', output type '2') and write the result as the extract's reissue date; the routine does not check the hyphens. | high | app/cbl/CBACT01C.cbl:215-240, app/cpy/CODATECN.cpy:18-51, app/asm/COBDATFT.asm:30-54 |
| ABTP-BR-005 | Default zero current-cycle debit | historical artifact | WHEN the account's current-cycle debit (`ACCT-CURR-CYC-DEBIT`) is zero, THE Account Output Population SHALL set the output current-cycle debit to 2525.00 | medium | app/cbl/CBACT01C.cbl:236-238, app/cbl/CBACT01C.cbl:235-239 |
| ABTP-BR-006 | Build output account with formatted reissue date | business rule | WHEN the account's current cycle debit is zero, THE account export SHALL write 2525.00 as the cycle debit in the fixed-format extract record; a non-zero cycle debit is not copied. | high | app/cbl/CBACT01C.cbl:215-240, app/cpy/CODATECN.cpy:18-51, app/asm/COBDATFT.asm:30-54 |
| ABTP-BR-007 | Populate account balance array record | historical artifact | WHEN an account has been read successfully, THE Account Balance Array Builder SHALL set the array account identifier from the account; set cycle 1 and cycle 2 balances to the current balance; set debits to `1005.00` (cycle 1) and `1525.00` (cycle 2); set the cycle 3 balance to `-1025.00` and the cycle 3 debit to `-2500.00` | medium | app/cbl/CBACT01C.cbl:253-260, app/cbl/CBACT01C.cbl:253-261 |
| ABTP-BR-008 | Account master export produces three extracts per account | design note | WHEN reading the account master returns status '10' (end of file), THE account export SHALL stop reading, close the account master and end normally. | medium | app/cbl/CBACT01C.cbl:147-198, app/cbl/CBACT01C.cbl:276-315 |
| ABTP-BR-009 | File I/O status checks abend the run with code 999 | error handling | WHEN writing an account extract record returns a file status other than '00' or '10', THE account export SHALL display 'ACCOUNT FILE WRITE STATUS IS:' with the status, display 'FILE STATUS IS: NNNN' with the four-digit status, display 'ABENDING PROGRAM' and abend with code 999, processing no further accounts. | medium | app/cbl/CBACT01C.cbl:242-250, app/cbl/CBACT01C.cbl:263-315, app/cbl/CBACT01C.cbl:186-197, app/cbl/CBACT01C.cbl:317-410 |
| ABTP-BR-010 | File I/O status checks abend the run with code 999 | error handling | WHEN opening any of the four files, reading the account master (other than end of file) or closing it fails, THE account export SHALL display the matching error message ('ERROR OPENING ACCTFILE', 'ERROR OPENING OUTFILE', 'ERROR OPENING ARRAYFILE', 'ERROR OPENING VBRC FILE', 'ERROR READING ACCOUNT FILE' or 'ERROR CLOSING ACCOUNT FILE') with the file status and abend with code 999. | medium | app/cbl/CBACT01C.cbl:242-250, app/cbl/CBACT01C.cbl:263-315, app/cbl/CBACT01C.cbl:186-197, app/cbl/CBACT01C.cbl:317-410 |

### Key entities

- CVACT01Y (file record)
- CODATECN (working storage)

### Needs clarification

- SME-006: The account extract run uses fixed amounts: a current-cycle debit of 2,525.00 when the account's debit is zero, and 1,005.00, 1,525.00, -1,025.00 and -2,500.00 for the cycle debits and balances in the balance-array extract. Are these real business values or leftover test data that the new system can drop? And when an account's current-cycle debit is not zero, should the extract carry the account's actual debit? (Today that field is left unset.) (Finance / account data owner) On ABTP-BR-002, ABTP-BR-007, ABTP-BR-005, ABTP-BR-006.
- SME-007: In the account balance extract, which part of the card reissue date supplies the reissue year, and should the year be taken before or after the date is reformatted? (Business analyst, account processing) On ABTP-BR-002, ABTP-BR-007, ABTP-BR-005, ABTP-BR-006.
- SME-008: The account extract reformats the reissue date using date format type '2' for both input and output. What date layout does format type '2' mean? (Application architecture team) On ABTP-BR-002, ABTP-BR-007, ABTP-BR-005, ABTP-BR-006.
- DEF-015: Is this intended? The cycle debit goes into the extract only when it is zero (as the constant 2525.00); a non-zero debit is never copied, so the extract carries a stale or undefined value. The date conversion also leaves the last two characters of the 10-byte reissue date unset, and the hyphen check on the input is commented out. (Subject-matter expert) On ABTP-BR-004, ABTP-BR-006.
- DEF-174: Is this intended? A write status of '10' (end of file, which means nothing on a write) is accepted as success alongside '00'. (Subject-matter expert) On ABTP-BR-010.

### Decision table gaps

None.
