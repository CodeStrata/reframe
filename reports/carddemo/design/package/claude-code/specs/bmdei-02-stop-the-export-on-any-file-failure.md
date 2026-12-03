# Stop the export on any file failure (BMDEI-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

System Configuration Migration · Branch Migration Data Export and Import · runs as scheduled job · risk medium

## Introduction

Stops the branch migration export at the first failure to open, read or write a file, so that an incomplete migration file is never reported as complete. Operators see the error and its status, the job ends abnormally, no further record types are exported and no completion statistics are reported.

**User story:** As a branch migration operator, I want the export to stop at the first file open, read or write failure, so that an incomplete migration file is not reported as complete.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **BMDEI-C02-N-01**: The system shall stop the export, show the error and its status, and not report completion or statistics if any source or the migration file cannot be opened (for example status '35', file missing). (restates BMDEI-REQ-F-015)
- **BMDEI-C02-N-02**: The system shall stop the export and show the error and its status if reading any customer, account, cross-reference, transaction or card record fails for any reason other than reaching the end of the data. (restates BMDEI-REQ-F-016)
- **BMDEI-C02-N-03**: The system shall stop the export and show the error and its status if any record cannot be written to the migration file. (restates BMDEI-REQ-F-017)

## Requirements

### Requirement 1: BMDEI-REQ-F-015 (error handling)

**Business need (BMDEI-C02-N-01):** The system shall stop the export, show the error and its status, and not report completion or statistics if any source or the migration file cannot be opened (for example status '35', file missing).

**As built today:** If any input file or the export file fails to open with a status other than '00' (such as '35' file missing), then the system shall display the error and status and abend, exporting no further record types and reporting no final statistics.

#### Acceptance criteria

1. If any input file or the export file fails to open with a status other than '00' (such as '35' file missing), then the system shall display the error and status and abend, exporting no further record types and reporting no final statistics. (rules BMDEI-BR-016)
2. GIVEN The account file is missing, so opening it returns status '35' WHEN The export run opens its files THEN The error is displayed with status '35', the run abends, no record types are exported and 'CBEXPORT: Export completed' and the counts are not reported (BMDEI-C02-AC-01; BMDEI-BR-016)

### Requirement 2: BMDEI-REQ-F-016 (error handling)

**Business need (BMDEI-C02-N-02):** The system shall stop the export and show the error and its status if reading any customer, account, cross-reference, transaction or card record fails for any reason other than reaching the end of the data.

**As built today:** If reading the customer, account, cross-reference, transaction or card file returns a status other than '00' or '10' (end of file), then the system shall display the error with the status and abend.

#### Acceptance criteria

1. If reading the customer, account, cross-reference, transaction or card file returns a status other than '00' or '10' (end of file), then the system shall display the error with the status and abend. (rules BMDEI-BR-016, BMDEI-BR-017, BMDEI-BR-018)
2. GIVEN The export is reading the transaction file and a read returns a status other than '00' or '10' WHEN The export processes that read THEN The error is displayed with that status, the run abends, payment cards are not exported and no final statistics are reported (BMDEI-C02-AC-02; BMDEI-BR-016, BMDEI-BR-018)
3. GIVEN The export is reading the card file and a read returns a status other than '00' or '10' WHEN The export processes that read THEN The error is displayed with that status and the run abends (BMDEI-C02-AC-03; BMDEI-BR-017)
4. GIVEN Reading the customer file returns status '10' (end of file) WHEN The export processes that read THEN No error is displayed, the run does not abend and the export continues with accounts (BMDEI-C02-AC-04; BMDEI-BR-016, BMDEI-BR-018)

### Requirement 3: BMDEI-REQ-F-017 (error handling)

**Business need (BMDEI-C02-N-03):** The system shall stop the export and show the error and its status if any record cannot be written to the migration file.

**As built today:** If writing an export record of any type returns a status other than '00', then the system shall display the error with the status and abend.

#### Acceptance criteria

1. If writing an export record of any type returns a status other than '00', then the system shall display the error with the status and abend. (rules BMDEI-BR-016, BMDEI-BR-017, BMDEI-BR-018)
2. GIVEN Writing an account export record returns a status other than '00' WHEN The export writes that record THEN The error is displayed with that status, the run abends, cross-references, transactions and cards are not exported and no final statistics are reported (BMDEI-C02-AC-05; BMDEI-BR-016, BMDEI-BR-018)
3. GIVEN Writing a card export record returns a status other than '00' WHEN The export writes that record THEN The error is displayed with that status and the run abends (BMDEI-C02-AC-06; BMDEI-BR-017)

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
| BMDEI-BR-016 | All-or-nothing abend on any file open, read or write failure | error handling | WHEN any input file or the export file fails to open (status other than '00', such as '35' file missing), or a read returns a status other than '00' or '10', or an export write returns a status other than '00', THE Branch Migration Export SHALL display the error and status and abend, exporting no further record types and reporting no final statistics. | medium | app/cbl/CBEXPORT.cbl:198-240, app/cbl/CBEXPORT.cbl:258-266, app/cbl/CBEXPORT.cbl:301-307, app/cbl/CBEXPORT.cbl:576-579 |
| BMDEI-BR-017 | Export each payment card record | error handling | WHEN reading the card file returns a status other than '00' or '10' (end of file), or writing a card export record returns a status other than '00', THE Payment Card Export SHALL display the error with the status and abend. | high | app/cbl/CBEXPORT.cbl:294-297, app/cbl/CBEXPORT.cbl:496-551, app/cpy/CVEXPORT.cpy:36-39 |
| BMDEI-BR-018 | Export each customer record | error handling | WHEN reading the customer, account, cross-reference or transaction file returns a status other than '00' or '10' (end of file), or writing an export record returns a status other than '00', THE Branch Migration Export SHALL display the error with the status and abend. | high | app/cbl/CBEXPORT.cbl:149-158, app/cbl/CBEXPORT.cbl:172-195, app/cbl/CBEXPORT.cbl:243-310, app/cbl/CBEXPORT.cbl:312-373 |

### Worked examples

None.

## Decision tables

#### Export file failure handling

| Operation | File | Status | Export run action | Rule |
|---|---|---|---|---|
| open | any input file or the export file | other than '00' (e.g. '35') | Display error and status, abend; no further record types, no final statistics | BMDEI-BR-016 |
| read | customer, account, cross-reference or transaction file | other than '00' or '10' | Display error with status and abend | BMDEI-BR-018 |
| read | card file | other than '00' or '10' | Display error with status and abend | BMDEI-BR-017 |
| write | export file (customer, account, cross-reference or transaction record) | other than '00' | Display error with status and abend | BMDEI-BR-018 |
| write | export file (card record) | other than '00' | Display error with status and abend | BMDEI-BR-017 |


## Design notes

None.

## Open questions

- SME-015: The export run timestamp field holds 26 characters, but its stated content (date, space, time, '.00') fills only 22. What goes in the remaining 4 positions, and must the new format match exactly for the import side? (Data migration team) On BMDEI-BR-017, BMDEI-BR-018.
- SME-016: Should the sequence numbers on exported records start at 1 on every export run? (Data migration team) On BMDEI-BR-017, BMDEI-BR-018.
- SME-017: Every exported record carries branch '0001' and region 'NORTH'. Should the branch and region instead be supplied for each run, or derived for each record (for example from the account group or the customer's address), so the export can serve other branch migrations? (Branch migration business owner) On BMDEI-BR-017, BMDEI-BR-018.
- SME-018: The export file contains customer SSNs, FICO scores and card CVV codes. Should the new export protect these values, or leave them out? (Security team) On BMDEI-BR-017, BMDEI-BR-018.
- SME-019: The export file must already exist before the export run. When a new run writes to it, should the earlier contents be replaced or kept? (Batch operations) On BMDEI-BR-017, BMDEI-BR-018.
- DEF-085: Confirm this is deliberate: CVV and full card numbers, with SSN and date of birth, are written in clear to a migration file; keeping CVV after authorisation conflicts with PCI DSS. (Subject-matter expert) On BMDEI-BR-017.
- DEF-175: Is this intended? The abend paragraph calls CEE3ABD with no abend code or timing parameters, which Language Environment requires, so how the abend completes is not defined by the code. (Subject-matter expert) On BMDEI-BR-016.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (6 in all).
