# Design: Export account master extracts (ABTP-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

A scheduled job exports every account on the account master to the extracts that downstream processes use: account status, balances, limits and key dates. Operations relies on it to hand over each account complete and unchanged. When it cannot read or write, it must stop the run with a clear error rather than produce partial extracts.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVACT01Y

File record of CBACT01C. Source: `app/cpy/CVACT01Y.cpy`.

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

- CODATECN (working storage of CBACT01C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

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

### Worked examples

- ABTP-BR-001: accounts on master = 00000000001, 00000000002 → OUTFILE gets 2 records, ARRYFILE gets 2 records and VBRCFILE gets 4 records.
- ABTP-BR-005: ACCT-CURR-CYC-DEBIT = 0.00 → Output current-cycle debit is 2525.00
- ABTP-BR-005: ACCT-CURR-CYC-DEBIT = 310.00 → Output current-cycle debit is not set to 2525.00
- ABTP-BR-006: current cycle debit = 0.00 → The extract record's cycle debit is 2525.00.
- ABTP-BR-006: current cycle debit = 150.00 → The extract record's cycle debit is not set from the account; it keeps whatever the previous record left there.
- ABTP-BR-008: account master read status = 10 → Displays 'END OF EXECUTION OF PROGRAM CBACT01C' and ends without an abend.
- ABTP-BR-009: variable extract write status = 00 → Processing continues with the next account.

## Decision tables

#### Account master read outcome

| Account master read status | Export action | Rule |
|---|---|---|
| Read successfully | Write the fixed-format, array-format and two variable-length extract records for the account | ABTP-BR-001 |
| '10' (end of file) | Stop reading, close the account master and end normally | ABTP-BR-008 |
| Any other failure | Display 'ERROR READING ACCOUNT FILE' with the file status and abend with code 999 | ABTP-BR-010 |


## Design notes

- ABTP-BR-001: A scheduled export that reads every account in turn and writes, for each account, one full account extract row, one cycle-balance row and two short rows (id and status; id, balance, credit limit and reissue year) for downstream consumers. The downstream format contract decides the record shapes.
- ABTP-BR-002: Map each successfully read account straight to the status extract (id, active status) and the balance extract (id, current balance, credit limit, reissue year). The only transformation is taking the year from the reissue date.
- ABTP-BR-003: A field-for-field mapping from the account record to the full extract row. Values are copied unchanged, so the mapping can be checked by comparing the source with the extract.
- ABTP-BR-008: The export iterates over the whole account master and finishes normally when no accounts remain, closing its source. No end-of-file status handling is needed beyond the end of the iteration.

## Open questions

- SME-006: The account extract run uses fixed amounts: a current-cycle debit of 2,525.00 when the account's debit is zero, and 1,005.00, 1,525.00, -1,025.00 and -2,500.00 for the cycle debits and balances in the balance-array extract. Are these real business values or leftover test data that the new system can drop? And when an account's current-cycle debit is not zero, should the extract carry the account's actual debit? (Today that field is left unset.) (Finance / account data owner) On ABTP-BR-002, ABTP-BR-007, ABTP-BR-005, ABTP-BR-006.
- SME-007: In the account balance extract, which part of the card reissue date supplies the reissue year, and should the year be taken before or after the date is reformatted? (Business analyst, account processing) On ABTP-BR-002, ABTP-BR-007, ABTP-BR-005, ABTP-BR-006.
- SME-008: The account extract reformats the reissue date using date format type '2' for both input and output. What date layout does format type '2' mean? (Application architecture team) On ABTP-BR-002, ABTP-BR-007, ABTP-BR-005, ABTP-BR-006.
- DEF-015: Is this intended? The cycle debit goes into the extract only when it is zero (as the constant 2525.00); a non-zero debit is never copied, so the extract carries a stale or undefined value. The date conversion also leaves the last two characters of the 10-byte reissue date unset, and the hyphen check on the input is commented out. (Subject-matter expert) On ABTP-BR-004, ABTP-BR-006.
- DEF-174: Is this intended? A write status of '10' (end of file, which means nothing on a write) is accepted as success alongside '00'. (Subject-matter expert) On ABTP-BR-010.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (14 in all).