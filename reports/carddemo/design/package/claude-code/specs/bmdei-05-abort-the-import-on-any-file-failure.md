# Abort the import on any file failure (BMDEI-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

System Configuration Migration · Branch Migration Data Export and Import · runs as scheduled job · risk medium

## Introduction

Stops the branch migration import when the migration file or any target store cannot be opened, the migration file cannot be read, or a customer, account, cross-reference, transaction or card cannot be written. The failure is reported with its status, so that a failed import is never mistaken for a complete one. Inside the import nothing already written is rolled back, and when the job ends abnormally all the new import stores are discarded.

**User story:** As a branch migration operator, I want the import to stop when a file cannot be opened, read or written, so that a failed import is clearly flagged rather than silently incomplete.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **BMDEI-C05-N-01**: The system shall stop the import, reporting 'ERROR: Cannot open <file>, Status: ' with the status and then 'CBIMPORT: ABENDING PROGRAM', if the migration file or any target store or the error log cannot be opened. (restates BMDEI-REQ-F-035)
- **BMDEI-C05-N-02**: The system shall stop the import, reporting 'ERROR: Reading EXPORT-INPUT, Status: ' with the status and then 'CBIMPORT: ABENDING PROGRAM', if reading the migration file fails for any reason other than reaching its end. (restates BMDEI-REQ-F-036)
- **BMDEI-C05-N-03**: The system shall stop the import, reporting 'ERROR: Writing account record, Status: ' with the status, if an account cannot be written. (restates BMDEI-REQ-F-037)
- **BMDEI-C05-N-04**: The system shall stop the import, reporting 'ERROR: Writing customer record, Status: ' (or xref, transaction, card record) with the status and without counting the record, if a customer, cross-reference, transaction or card cannot be written. (restates BMDEI-REQ-F-038)
- **BMDEI-C05-N-05**: The system shall not undo, inside the import, the records already written when a later write fails. (restates BMDEI-REQ-F-039)
- **BMDEI-C05-N-06**: The system shall discard all the new import stores when the import job ends abnormally, so that no partial import is kept. (restates BMDEI-REQ-F-040)

## Requirements

### Requirement 1: BMDEI-REQ-F-035 (error handling)

**Business need (BMDEI-C05-N-01):** The system shall stop the import, reporting 'ERROR: Cannot open <file>, Status: ' with the status and then 'CBIMPORT: ABENDING PROGRAM', if the migration file or any target store or the error log cannot be opened.

**As built today:** If the export file or any of the customer, account, cross-reference, transaction, card or error output files cannot be opened, then the system shall print 'ERROR: Cannot open <file>, Status: ' with the file status, print 'CBIMPORT: ABENDING PROGRAM' and abend (CEE3ABD).

#### Acceptance criteria

1. If the export file or any of the customer, account, cross-reference, transaction, card or error output files cannot be opened, then the system shall print 'ERROR: Cannot open <file>, Status: ' with the file status, print 'CBIMPORT: ABENDING PROGRAM' and abend (CEE3ABD). (rules BMDEI-BR-039)
2. GIVEN The transaction output file cannot be opened and returns a non-zero file status WHEN The import job opens its files THEN It prints 'ERROR: Cannot open' naming the transaction output file, followed by 'Status: ' and the file status, then prints 'CBIMPORT: ABENDING PROGRAM' and abends, and no migration records are imported (BMDEI-C05-AC-03; BMDEI-BR-039)
3. GIVEN The migration (export) file does not exist WHEN The import job opens its files THEN It prints 'ERROR: Cannot open' naming the export file, followed by 'Status: ' and the file status, then prints 'CBIMPORT: ABENDING PROGRAM' and abends (BMDEI-C05-AC-04; BMDEI-BR-039)

### Requirement 2: BMDEI-REQ-F-036 (error handling)

**Business need (BMDEI-C05-N-02):** The system shall stop the import, reporting 'ERROR: Reading EXPORT-INPUT, Status: ' with the status and then 'CBIMPORT: ABENDING PROGRAM', if reading the migration file fails for any reason other than reaching its end.

**As built today:** If reading the export file returns a status other than '00' (record read) or '10' (end of file), then the system shall print 'ERROR: Reading EXPORT-INPUT, Status: ' with the status, print 'CBIMPORT: ABENDING PROGRAM' and abend.

#### Acceptance criteria

1. If reading the export file returns a status other than '00' (record read) or '10' (end of file), then the system shall print 'ERROR: Reading EXPORT-INPUT, Status: ' with the status, print 'CBIMPORT: ABENDING PROGRAM' and abend. (rules BMDEI-BR-040, BMDEI-BR-041)
2. GIVEN export read status: '10' WHEN the customer data import job processes these inputs THEN There is no error and the import moves on to its finishing steps (BMDEI-C05-AC-01; BMDEI-BR-040)

### Requirement 3: BMDEI-REQ-F-037 (error handling)

**Business need (BMDEI-C05-N-03):** The system shall stop the import, reporting 'ERROR: Writing account record, Status: ' with the status, if an account cannot be written.

**As built today:** If writing an account record returns a status other than '00', then the system shall display 'ERROR: Writing account record, Status: ' with the status and abend the run.

#### Acceptance criteria

1. If writing an account record returns a status other than '00', then the system shall display 'ERROR: Writing account record, Status: ' with the status and abend the run. (rules BMDEI-BR-042, BMDEI-BR-043)
2. GIVEN An account record ('A') is processed and writing it to the account import file returns a status other than '00' WHEN The import writes the account THEN It displays 'ERROR: Writing account record, Status: ' with that status and the run abends without processing further migration records (BMDEI-C05-AC-05; BMDEI-BR-042, BMDEI-BR-043)

### Requirement 4: BMDEI-REQ-F-038 (error handling)

**Business need (BMDEI-C05-N-04):** The system shall stop the import, reporting 'ERROR: Writing customer record, Status: ' (or xref, transaction, card record) with the status and without counting the record, if a customer, cross-reference, transaction or card cannot be written.

**As built today:** If writing a customer, cross-reference, transaction or card record returns a status other than '00', then the system shall display 'ERROR: Writing customer record, Status: ' (or xref, transaction, card record) with the status and abend the run without counting the record.

#### Acceptance criteria

1. If writing a customer, cross-reference, transaction or card record returns a status other than '00', then the system shall display 'ERROR: Writing customer record, Status: ' (or xref, transaction, card record) with the status and abend the run without counting the record. (rules BMDEI-BR-044, BMDEI-BR-043)
2. GIVEN Customers Imported is 4 and writing the next customer record ('C') returns a status other than '00' WHEN The import writes the customer THEN It displays 'ERROR: Writing customer record, Status: ' with that status, Customers Imported stays at 4 and the run abends (BMDEI-C05-AC-06; BMDEI-BR-044, BMDEI-BR-043)
3. GIVEN Writing a card record ('D') returns a status other than '00' WHEN The import writes the card THEN It displays 'ERROR: Writing card record, Status: ' with that status, Cards Imported is not increased and the run abends (BMDEI-C05-AC-07; BMDEI-BR-044, BMDEI-BR-043)

### Requirement 5: BMDEI-REQ-F-039 (error handling)

**Business need (BMDEI-C05-N-05):** The system shall not undo, inside the import, the records already written when a later write fails.

**As built today:** If a target record write fails, then the system shall leave the records already written in place within the import program.

#### Acceptance criteria

1. If a target record write fails, then the system shall leave the records already written in place within the import program. (rules BMDEI-BR-043)
2. GIVEN Three customer records have already been written and writing the following transaction record returns a status other than '00' WHEN The import abends on the failed write THEN The import program does not remove the three customer records already written (BMDEI-C05-AC-08; BMDEI-BR-043)

### Requirement 6: BMDEI-REQ-F-040 (error handling)

**Business need (BMDEI-C05-N-06):** The system shall discard all the new import stores when the import job ends abnormally, so that no partial import is kept.

**As built today:** When the import step abends, the system shall delete the five new import files.

#### Acceptance criteria

1. When the import step abends, the system shall delete the five new import files. (rules BMDEI-BR-022)
2. GIVEN job step: abends on a write error WHEN the card data import job processes these inputs THEN None of the import or error files is kept. (BMDEI-C05-AC-02; BMDEI-BR-022)

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVACT01Y

File record of CBIMPORT. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of CBIMPORT. Source: `app/cpy/CVACT02Y.cpy`.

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

File record of CBIMPORT. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVCUS01Y

File record of CBIMPORT. Source: `app/cpy/CVCUS01Y.cpy`.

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

File record of CBIMPORT. Source: `app/cpy/CVEXPORT.cpy`.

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

File record of CBIMPORT. Source: `app/cpy/CVTRA05Y.cpy`.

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
| BMDEI-BR-039 | Any file open, read or target-write failure aborts the whole import | error handling | WHEN the export file or any of the customer, account, cross-reference, transaction, card or error output files cannot be opened, THE customer data import job SHALL print 'ERROR: Cannot open <file>, Status: ' with the file status, print 'CBIMPORT: ABENDING PROGRAM' and abend (CEE3ABD). | medium | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| BMDEI-BR-040 | Any file open, read or target-write failure aborts the whole import | error handling | WHEN reading the export file returns a status other than '00' (record read) or '10' (end of file), THE customer data import job SHALL print 'ERROR: Reading EXPORT-INPUT, Status: ' with the status, print 'CBIMPORT: ABENDING PROGRAM' and abend. | medium | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| BMDEI-BR-041 | Route export records by record type | error handling | WHEN reading the export file returns a status other than '00' or '10', THE branch-migration import SHALL display 'ERROR: Reading EXPORT-INPUT, Status: ' with the status and abend the run. | high | app/cbl/CBIMPORT.cbl:248-285, app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:341-349, app/cbl/CBIMPORT.cbl:352-422 |
| BMDEI-BR-042 | Build and write imported account record | error handling | WHEN writing an account record fails (status not '00'), THE branch-migration import SHALL display 'ERROR: Writing account record, Status: ' with the status and abend the run. | high | app/cbl/CBIMPORT.cbl:323-349, app/cbl/CBIMPORT.cbl:288-422, app/cbl/CBIMPORT.cbl:449-452 |
| BMDEI-BR-043 | Any file open, read or target-write failure aborts the whole import | error handling | WHEN writing a customer, account, cross-reference, transaction or card record returns a status other than '00', THE customer data import job SHALL print the error (for example 'ERROR: Writing account record, Status: ') with the status and abend; records already written are not removed. | medium | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |
| BMDEI-BR-044 | Import customer record to customer file | error handling | WHEN writing a customer, cross-reference, transaction or card record fails (status not '00'), THE branch-migration import SHALL display 'ERROR: Writing customer record, Status: ' (or xref, transaction, card record) with the status and abend the run without counting the record. | high | app/cbl/CBIMPORT.cbl:248-285, app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:341-349, app/cbl/CBIMPORT.cbl:352-422 |
| BMDEI-BR-022 | Create the normalized import files | error handling | WHEN the import step ends normally, THE card data import job SHALL keep and catalogue all five new files; WHEN the step abends, it SHALL delete them. | medium | app/jcl/CBIMPORT.jcl:33-60 |

### Worked examples

- BMDEI-BR-040: export read status = '10' → There is no error and the import moves on to its finishing steps
- BMDEI-BR-022: job step = abends on a write error → None of the import or error files is kept.

## Decision tables

#### Import file failure handling

| Operation | File | Status | Import run action | Rule |
|---|---|---|---|---|
| open | export file or any customer, account, cross-reference, transaction, card or error output file | cannot be opened | Print 'ERROR: Cannot open <file>, Status: ', print 'CBIMPORT: ABENDING PROGRAM', abend (CEE3ABD) | BMDEI-BR-039 |
| read | export file | '00' | Add 1 to Total Records Read and route the record |  |
| read | export file | '10' | End of file; stop reading (not counted) |  |
| read | export file | other than '00' or '10' | Print 'ERROR: Reading EXPORT-INPUT, Status: ', print 'CBIMPORT: ABENDING PROGRAM', abend | BMDEI-BR-040 |
| write | customer, account, cross-reference, transaction or card file | '00' | Add 1 to that type's imported counter |  |
| write | account file | other than '00' | Display 'ERROR: Writing account record, Status: ' and abend | BMDEI-BR-042 |
| write | customer, cross-reference, transaction or card file | other than '00' | Display write error with status and abend without counting the record | BMDEI-BR-044 |
| write | error file | fails | Print 'ERROR: Writing error record, Status: ', carry on importing, still count as error written |  |
| write | any target file | other than '00' | **Gap:** R30 says records already written are not removed, while R22 says the job deletes all five new files when the step abends; an expert should confirm the net effect on partially written target files. | |


## Design notes

None.

## Open questions

- SME-020: The import writes card records to a card output file, but no card import file is among the files the run creates and keeps. Where should imported card data be kept for the target system? (Migration data team) On BMDEI-BR-022, BMDEI-BR-042, BMDEI-BR-041, BMDEI-BR-044.
- SME-021: The import's error file, which records unknown record types, is not among the files deleted when the run fails. Should error entries be kept after a failed import run? (Migration data team) On BMDEI-BR-022, BMDEI-BR-042, BMDEI-BR-041, BMDEI-BR-044.
- SME-022: The import logs records of an unknown type and carries on. Should the import stop once the number of unknown records passes a threshold? (Business analyst) On BMDEI-BR-022, BMDEI-BR-042, BMDEI-BR-041, BMDEI-BR-044.
- SME-025: If the import fails partway, should a rerun start again from the beginning (recreating the target files), or does operations expect to restart from a checkpoint? (Batch operations) On BMDEI-BR-043.
- DEF-040: Is this intended? The program header promises validation and checksum integrity checks, but the validation step only displays 'No validation errors detected' without checking anything. (Subject-matter expert) On BMDEI-BR-042.
- DEF-092: Is this intended? The import job has no CARDOUT DD, but the program opens the card output file at start and abends if that fails. Unless the runtime allocates the file dynamically, every run abends before any record is imported. (Subject-matter expert) On BMDEI-BR-041, BMDEI-BR-044.
- DEF-148: Is this intended? The job creates no card output file: the program writes card records to CARDOUT, but the job has no DD for it. (Subject-matter expert) On BMDEI-BR-022.
- DEF-188: Is this intended? The job card defines no CARDOUT DD for the card output file. Opening that file will normally fail, so every run abends during file opening before any record is imported, unless the runtime allocates the file dynamically. Also, a failed write to the error file is not fatal and is still counted. (Subject-matter expert) On BMDEI-BR-043.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).
