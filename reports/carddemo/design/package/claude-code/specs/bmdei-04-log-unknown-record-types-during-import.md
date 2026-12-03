# Log unknown record types during import (BMDEI-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

System Configuration Migration · Branch Migration Data Export and Import · runs as scheduled job · risk high

## Introduction

During import, every migration record whose type is not customer, account, cross-reference, transaction or card is logged to the import error log and counted, so that operators can see which records were not brought across. A failure to write the error log entry is reported, but it does not stop the import.

**User story:** As a branch migration operator, I want export records with an unrecognised type logged to an error file, so that I can see which records were not imported.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **BMDEI-C04-N-01**: The system shall log each migration record of unrecognised type (not 'C', 'A', 'X', 'T' or 'D') with the current timestamp, the record type, its sequence number and the message 'Unknown record type encountered'. (restates BMDEI-REQ-F-032)
- **BMDEI-C04-N-02**: The system shall count each migration record of unrecognised type in the unknown record type total. (restates BMDEI-REQ-F-033)
- **BMDEI-C04-N-03**: The system shall report 'ERROR: Writing error record, Status: ' with the status and carry on importing when an error log entry cannot be written, still counting it as an error written. (restates BMDEI-REQ-F-034)

## Requirements

### Requirement 1: BMDEI-REQ-F-032 (error handling)

**Business need (BMDEI-C04-N-01):** The system shall log each migration record of unrecognised type (not 'C', 'A', 'X', 'T' or 'D') with the current timestamp, the record type, its sequence number and the message 'Unknown record type encountered'.

**As built today:** When an export record's type is not 'C', 'A', 'X', 'T' or 'D', the system shall write an error entry to the error output file (ERROR-OUTPUT) containing the current timestamp, the record type, the record sequence number and the message 'Unknown record type encountered'.

#### Acceptance criteria

1. When an export record's type is not 'C', 'A', 'X', 'T' or 'D', the system shall write an error entry to the error output file (ERROR-OUTPUT) containing the current timestamp, the record type, the record sequence number and the message 'Unknown record type encountered'. (rules BMDEI-BR-037, BMDEI-BR-026)
2. GIVEN EXPORT-REC-TYPE: 'Z'; EXPORT-SEQUENCE-NUM: 0000042 WHEN the Unknown Record Error Logging processes these inputs THEN No customer, account, xref, transaction or card record is written; an entry with the current timestamp, 'Z', 0000042 and 'Unknown record type encountered' is written to ERROUT and the unknown-record and error counters go up by 1 (BMDEI-C04-AC-01; BMDEI-BR-037)
3. GIVEN EXPORT-REC-TYPE: 'C' WHEN the Unknown Record Error Logging processes these inputs THEN The record is imported as a customer record; nothing is written to the error file (BMDEI-C04-AC-02; BMDEI-BR-037)
4. GIVEN EXPORT-REC-TYPE: 'Q'; ERROR-OUTPUT write status: not OK WHEN the Unknown Record Error Logging processes these inputs THEN 'ERROR: Writing error record, Status: ' is displayed and the import carries on with the next record (BMDEI-C04-AC-03; BMDEI-BR-037)
5. GIVEN record type: 'X' WHEN the branch-migration import processes these inputs THEN The record is written as a card cross-reference record to the cross-reference import file (XREFOUT). (BMDEI-C04-AC-04; BMDEI-BR-026)
6. GIVEN record type: 'D' WHEN the branch-migration import processes these inputs THEN The record is written as a card record to the card output file (CARDOUT). (BMDEI-C04-AC-05; BMDEI-BR-026)

### Requirement 2: BMDEI-REQ-F-033 (side effect)

**Business need (BMDEI-C04-N-02):** The system shall count each migration record of unrecognised type in the unknown record type total.

**As built today:** The system shall add one to the unknown record type count for each export record read whose type is not 'C', 'A', 'X', 'T' or 'D'.

#### Acceptance criteria

1. The system shall add one to the unknown record type count for each export record read whose type is not 'C', 'A', 'X', 'T' or 'D'. (rules BMDEI-BR-025)
2. GIVEN record type: 'D' WHEN the customer data import job processes these inputs THEN Total read goes up by 1 and Cards Imported goes up by 1 (BMDEI-C04-AC-06; BMDEI-BR-025)
3. GIVEN record type: 'Q' WHEN the customer data import job processes these inputs THEN Total read, Unknown Record Types and Errors Written each go up by 1 (BMDEI-C04-AC-07; BMDEI-BR-025)

### Requirement 3: BMDEI-REQ-F-034 (error handling)

**Business need (BMDEI-C04-N-03):** The system shall report 'ERROR: Writing error record, Status: ' with the status and carry on importing when an error log entry cannot be written, still counting it as an error written.

**As built today:** If writing a record to the error file fails, then the system shall print 'ERROR: Writing error record, Status: ' with the status and carry on importing, still counting the record as an error written.

#### Acceptance criteria

1. If writing a record to the error file fails, then the system shall print 'ERROR: Writing error record, Status: ' with the status and carry on importing, still counting the record as an error written. (rules BMDEI-BR-038)
2. GIVEN A migration record of unknown type is read and writing its entry to the error file fails with a non-zero status WHEN The import logs the unknown record THEN It prints 'ERROR: Writing error record, Status: ' with that status, adds 1 to error records written and goes on to read the next migration record without abending (BMDEI-C04-AC-08; BMDEI-BR-038)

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
| BMDEI-BR-037 | Log unknown record type to error file | error handling | WHEN an export record's type is not `'C'`, `'A'`, `'X'`, `'T'` or `'D'`, THE Unknown Record Error Logging SHALL write an error entry to the error output file (`ERROR-OUTPUT`) containing the current timestamp, the record type, the record sequence number and the message `'Unknown record type encountered'` | medium | app/cbl/CBIMPORT.cbl:284,425,429-432,434,437,439, app/jcl/CBIMPORT.jcl:284,425,429-432,434,437,439, app/cbl/CBIMPORT.cbl:425-446 |
| BMDEI-BR-026 | Route export record by record type | design note | WHEN an export record is read, THE branch-migration import SHALL route it by its record type: 'C' to customer import, 'A' to account import, 'X' to card cross-reference import, 'T' to transaction import and 'D' to card import; any other code is handled as an unknown record. | high | app/cbl/CBIMPORT.cbl:248-285, app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:341-349, app/cbl/CBIMPORT.cbl:352-422 |
| BMDEI-BR-025 | Import run statistics and timestamp | side effect | THE customer data import job SHALL count each export record it reads (the end-of-file read is not counted) and add one to the count for the record's type: 'C' customer, 'A' account, 'X' cross-reference, 'T' transaction, 'D' card, any other type unknown. | medium | app/cbl/CBIMPORT.cbl:176-193, app/cbl/CBIMPORT.cbl:248-285, app/cbl/CBIMPORT.cbl:320, app/cbl/CBIMPORT.cbl:349 |
| BMDEI-BR-038 | Any file open, read or target-write failure aborts the whole import | error handling | WHEN writing a record to the error file fails, THE customer data import job SHALL print 'ERROR: Writing error record, Status: ' with the status and carry on importing, still counting the record as an error written. | medium | app/cbl/CBIMPORT.cbl:196-245, app/cbl/CBIMPORT.cbl:259-267, app/cbl/CBIMPORT.cbl:312-318, app/cbl/CBIMPORT.cbl:341-347 |

### Worked examples

- BMDEI-BR-037: EXPORT-REC-TYPE = 'Z'; EXPORT-SEQUENCE-NUM = 0000042 → No customer, account, xref, transaction or card record is written; an entry with the current timestamp, 'Z', 0000042 and 'Unknown record type encountered' is written to ERROUT and the unknown-record and error counters go up by 1
- BMDEI-BR-037: EXPORT-REC-TYPE = 'C' → The record is imported as a customer record; nothing is written to the error file
- BMDEI-BR-037: EXPORT-REC-TYPE = 'Q'; ERROR-OUTPUT write status = not OK → 'ERROR: Writing error record, Status: ' is displayed and the import carries on with the next record
- BMDEI-BR-026: record type = 'X' → The record is written as a card cross-reference record to the cross-reference import file (XREFOUT).
- BMDEI-BR-026: record type = 'D' → The record is written as a card record to the card output file (CARDOUT).
- BMDEI-BR-025: record type = 'D' → Total read goes up by 1 and Cards Imported goes up by 1
- BMDEI-BR-025: record type = 'Q' → Total read, Unknown Record Types and Errors Written each go up by 1

## Decision tables

None.

## Design notes

- BMDEI-BR-026: The import's type dispatch sends any code other than 'C', 'A', 'X', 'T' or 'D' to the unknown-record handler, which writes the error log entry and updates the unknown and error counters.

## Open questions

- SME-020: The import writes card records to a card output file, but no card import file is among the files the run creates and keeps. Where should imported card data be kept for the target system? (Migration data team) On BMDEI-BR-037, BMDEI-BR-026.
- SME-021: The import's error file, which records unknown record types, is not among the files deleted when the run fails. Should error entries be kept after a failed import run? (Migration data team) On BMDEI-BR-037, BMDEI-BR-026.
- SME-022: The import logs records of an unknown type and carries on. Should the import stop once the number of unknown records passes a threshold? (Business analyst) On BMDEI-BR-037, BMDEI-BR-026.
- SME-024: How important is the rule that sends each imported record to its target file by its record-type code? Is it core to the system's purpose, or a rule that is costly if wrong and needs a specific check? (Branch migration business owner) On BMDEI-BR-026.
- SME-025: If the import fails partway, should a rerun start again from the beginning (recreating the target files), or does operations expect to restart from a checkpoint? (Batch operations) On BMDEI-BR-038.
- DEF-092: Is this intended? The import job has no CARDOUT DD, but the program opens the card output file at start and abends if that fails. Unless the runtime allocates the file dynamically, every run abends before any record is imported. (Subject-matter expert) On BMDEI-BR-026.
- DEF-172: Is this intended? The error-record counter goes up even when writing the error record fails, so 'Errors Written' can report records that were never written. Separately, the job card has no CARDOUT DD for the card output file, so opening it fails and the job abends before any totals are printed, unless the runtime allocates the file dynamically. (Subject-matter expert) On BMDEI-BR-025.
- DEF-188: Is this intended? The job card defines no CARDOUT DD for the card output file. Opening that file will normally fail, so every run abends during file opening before any record is imported, unless the runtime allocates the file dynamically. Also, a failed write to the error file is not fatal and is still counted. (Subject-matter expert) On BMDEI-BR-038.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).
