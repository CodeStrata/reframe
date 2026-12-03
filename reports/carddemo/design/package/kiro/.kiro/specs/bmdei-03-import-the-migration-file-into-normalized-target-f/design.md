# Design: Import the migration file into normalized target files (BMDEI-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

A scheduled job for branch migration operators at the destination. It reads the migration file and writes each customer, account, card cross-reference, transaction and card record to its own target store, copied exactly as exported, then reports counts for each type. It must never alter a value, drop a recognised record or count a record it did not write. Its closing 'no validation errors' message checks nothing, so the team must not rely on it.

Runs as scheduled job.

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
| BMDEI-BR-019 | Create the normalized import files | design note | THE card data import job SHALL create new files for customers (AWS.M2.CARDDEMO.CUSTDATA.IMPORT, 500-byte records), accounts (AWS.M2.CARDDEMO.ACCTDATA.IMPORT, 300-byte), card cross-references (AWS.M2.CARDDEMO.CARDXREF.IMPORT, 50-byte) and transactions (AWS.M2.CARDDEMO.TRANSACT.IMPORT, 350-byte). | medium | app/jcl/CBIMPORT.jcl:33-60 |
| BMDEI-BR-020 | Create the normalized import files | design note | THE card data import job SHALL also create an import error file (AWS.M2.CARDDEMO.IMPORT.ERRORS, 132-byte records). | medium | app/jcl/CBIMPORT.jcl:33-60 |
| BMDEI-BR-021 | Run import of the multi-record export | design note | THE card data import job SHALL run the import program (CBIMPORT) from AWS.M2.CARDDEMO.LOADLIB, reading the export file AWS.M2.CARDDEMO.EXPORT.DATA (the indexed file built by the export job) as shared input to produce the customer, account, cross-reference, transaction and error files. | medium | app/jcl/CBIMPORT.jcl:22-29, app/jcl/CBIMPORT.jcl:33-60, app/jcl/CBEXPORT.jcl:30-38, app/cbl/CBIMPORT.cbl:37-41 |
| BMDEI-BR-022 | Create the normalized import files | error handling | WHEN the import step ends normally, THE card data import job SHALL keep and catalogue all five new files; WHEN the step abends, it SHALL delete them. | medium | app/jcl/CBIMPORT.jcl:33-60 |
| BMDEI-BR-023 | Import run statistics and timestamp | formatting | WHEN the import starts, THE customer data import job SHALL print 'CBIMPORT: Starting Customer Data Import' and then the import date as YYYY-MM-DD and time as HH:MM:SS taken from the system clock. | medium | app/cbl/CBIMPORT.cbl:176-193, app/cbl/CBIMPORT.cbl:248-285, app/cbl/CBIMPORT.cbl:320, app/cbl/CBIMPORT.cbl:349 |
| BMDEI-BR-024 | Route export records by record type | design note | THE branch-migration import SHALL read the export file record by record in key order until end of file (status '10'), adding 1 to Total Records Read for every record read before routing it. | high | app/cbl/CBIMPORT.cbl:248-285, app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:341-349, app/cbl/CBIMPORT.cbl:352-422 |
| BMDEI-BR-025 | Import run statistics and timestamp | side effect | THE customer data import job SHALL count each export record it reads (the end-of-file read is not counted) and add one to the count for the record's type: 'C' customer, 'A' account, 'X' cross-reference, 'T' transaction, 'D' card, any other type unknown. | medium | app/cbl/CBIMPORT.cbl:176-193, app/cbl/CBIMPORT.cbl:248-285, app/cbl/CBIMPORT.cbl:320, app/cbl/CBIMPORT.cbl:349 |
| BMDEI-BR-026 | Route export record by record type | design note | WHEN an export record is read, THE branch-migration import SHALL route it by its record type: 'C' to customer import, 'A' to account import, 'X' to card cross-reference import, 'T' to transaction import and 'D' to card import; any other code is handled as an unknown record. | high | app/cbl/CBIMPORT.cbl:248-285, app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:341-349, app/cbl/CBIMPORT.cbl:352-422 |
| BMDEI-BR-027 | Import customer record to customer file | design note | WHEN a customer record ('C') is processed, THE branch-migration import SHALL copy the customer id, first, middle and last name, three address lines, state, country, ZIP, two phone numbers, SSN, government-issued id, date of birth, EFT account id, primary cardholder indicator and FICO score into a blank customer record and write it to the customer import file (CUSTOUT). | high | app/cbl/CBIMPORT.cbl:248-285, app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:341-349, app/cbl/CBIMPORT.cbl:352-422 |
| BMDEI-BR-028 | Build and write imported account record | design note | WHEN an account record ('A') is processed, THE branch-migration import SHALL copy the account id, active status, current balance, credit limit, cash credit limit, open, expiration and reissue dates, current cycle credit and debit, ZIP and group id into a blank account record, write it to the account import file (ACCTOUT) and add 1 to Accounts Imported. | high | app/cbl/CBIMPORT.cbl:323-349, app/cbl/CBIMPORT.cbl:288-422, app/cbl/CBIMPORT.cbl:449-452 |
| BMDEI-BR-029 | Route each export record to its target file by record-type code | design note | WHEN an account record ('A') is processed, THE branch-migration import SHALL write it to the account import file (ACCTOUT); the fields copied are set out in the account import unit. | high | app/cbl/CBIMPORT.cbl:248-285, app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:341-349, app/cbl/CBIMPORT.cbl:352-422 |
| BMDEI-BR-030 | Write card cross-reference record | design note | WHEN a card cross-reference record ('X') is processed, THE branch-migration import SHALL copy the card number, customer id and account id into a blank cross-reference record and write it to the cross-reference import file (XREFOUT). | high | app/cbl/CBIMPORT.cbl:248-285, app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:341-349, app/cbl/CBIMPORT.cbl:352-422 |
| BMDEI-BR-031 | Import transaction record to output | design note | WHEN a transaction record ('T') is processed, THE branch-migration import SHALL copy the transaction id, type code, category code, source, description, amount, merchant id, name, city and ZIP, card number, origination and processing timestamps into a blank transaction record and write it to the transaction import file (TRNXOUT). | high | app/cbl/CBIMPORT.cbl:248-285, app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:341-349, app/cbl/CBIMPORT.cbl:352-422 |
| BMDEI-BR-032 | Write imported card record | business rule | WHEN a card record ('D') is processed, THE branch-migration import SHALL copy the card number, account id, card verification value (CVV), embossed name, expiration date and active status, unmasked, into a blank card record and write it to the card output file (CARDOUT). | high | app/cbl/CBIMPORT.cbl:248-285, app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:341-349, app/cbl/CBIMPORT.cbl:352-422 |
| BMDEI-BR-033 | Imported records are copied as-is with no business validation | business rule | THE branch-migration import SHALL copy every imported value exactly as exported, with no check of statuses, balances, limits, dates or identifiers for any record type. | high | app/cbl/CBIMPORT.cbl:323-349, app/cbl/CBIMPORT.cbl:288-422, app/cbl/CBIMPORT.cbl:449-452 |
| BMDEI-BR-034 | Route each export record to its target file by record-type code | side effect | WHEN a record is written successfully, THE branch-migration import SHALL add 1 to that type's counter and at the end display Customers, Accounts, XRefs, Transactions and Cards Imported. | high | app/cbl/CBIMPORT.cbl:248-285, app/cbl/CBIMPORT.cbl:288-320, app/cbl/CBIMPORT.cbl:341-349, app/cbl/CBIMPORT.cbl:352-422 |
| BMDEI-BR-035 | Import run statistics and timestamp | formatting | WHEN the import finishes, THE customer data import job SHALL print its totals: total records read, then customers, accounts, cross-references, transactions and cards imported, error records written, and unknown record types. | medium | app/cbl/CBIMPORT.cbl:176-193, app/cbl/CBIMPORT.cbl:248-285, app/cbl/CBIMPORT.cbl:320, app/cbl/CBIMPORT.cbl:349 |
| BMDEI-BR-036 | Post-import validation step is a stub that always reports success | historical artifact | WHEN all export records have been processed, THE customer data import job SHALL always print 'CBIMPORT: Import validation completed' and 'CBIMPORT: No validation errors detected' without checking anything, even if unknown record types were logged. | medium | app/cbl/CBIMPORT.cbl:169, app/cbl/CBIMPORT.cbl:448-452, app/cbl/CBIMPORT.cbl:28-32 |

### Worked examples

- BMDEI-BR-019: job step = ends normally → The four import files are catalogued with fixed records of 500, 300, 50 and 350 bytes.
- BMDEI-BR-020: job step = ends normally → AWS.M2.CARDDEMO.IMPORT.ERRORS is catalogued.
- BMDEI-BR-021: export file = AWS.M2.CARDDEMO.EXPORT.DATA built by the export job → CBIMPORT reads it and splits it into the import files.
- BMDEI-BR-022: job step = abends on a write error → None of the import or error files is kept.
- BMDEI-BR-024: export file = 5 records of types C, A, X, T, D → 'CBIMPORT: Total Records Read: ' shows 5 and each of the five imported counters shows 1.
- BMDEI-BR-025: record type = 'D' → Total read goes up by 1 and Cards Imported goes up by 1
- BMDEI-BR-025: record type = 'Q' → Total read, Unknown Record Types and Errors Written each go up by 1
- BMDEI-BR-026: record type = 'X' → The record is written as a card cross-reference record to the cross-reference import file (XREFOUT).
- BMDEI-BR-026: record type = 'D' → The record is written as a card record to the card output file (CARDOUT).
- BMDEI-BR-027: record type = 'C'; customer id = 000000123; FICO score = 720 → A customer record with id 000000123 and FICO 720 is written to the customer import file.
- BMDEI-BR-028: record type = 'A'; credit limit = 5000.00 → An account record with credit limit 5000.00 is written and 'CBIMPORT: Accounts Imported: ' goes up by 1.
- BMDEI-BR-029: record type = 'A' → One account record is written to the account import file.
- BMDEI-BR-030: record type = 'X'; card number = 4111111111111111; account id = 00000000001 → A cross-reference record linking card 4111111111111111 to account 00000000001 is written.
- BMDEI-BR-031: record type = 'T'; amount = 125.40 → A transaction record with amount 125.40 is written to the transaction import file.
- BMDEI-BR-032: record type = 'D'; CVV = 123; active status = 'Y' → A card record with CVV 123 and status 'Y' is written to the card output file.
- BMDEI-BR-033: account active status = 'Q'; current balance = -500.00; credit limit = 0 → The account record is written with status 'Q', balance -500.00 and limit 0 unchanged.
- BMDEI-BR-034: records written = 2 'C' and 1 'D' → 'CBIMPORT: Customers Imported: ' shows 2 and 'CBIMPORT: Cards Imported: ' shows 1.
- BMDEI-BR-035: records in export file = 10: 2 'C', 3 'A', 2 'X', 1 'T', 1 'D', 1 'Z' → The job prints 'CBIMPORT: Import completed' and then Total Records Read 10, Customers Imported 2, Accounts Imported 3, XRefs Imported 2, Transactions Imported 1, Cards Imported 1, Errors Written 1, Unknown Record Types 1
- BMDEI-BR-036: unknown-record-type errors logged = 3 → The job still prints 'CBIMPORT: Import validation completed' and 'CBIMPORT: No validation errors detected'
- BMDEI-BR-036: unknown-record-type errors logged = 0 → The job prints the same two messages

## Decision tables

#### Import routing by record type

| Record type | Where the record goes | Rule |
|---|---|---|
| 'C' | Copy into blank customer record, write to customer import file (CUSTOUT) | BMDEI-BR-027 |
| 'A' | Copy into blank account record, write to account import file (ACCTOUT), add 1 to Accounts Imported | BMDEI-BR-028 |
| 'X' | Copy into blank cross-reference record, write to cross-reference import file (XREFOUT) | BMDEI-BR-030 |
| 'T' | Copy into blank transaction record, write to transaction import file (TRNXOUT) | BMDEI-BR-031 |
| 'D' | Copy unmasked into blank card record, write to card output file (CARDOUT) | BMDEI-BR-032 |
| any other code | Handle as unknown record: write entry to error output file |  |


## Design notes

- BMDEI-BR-019: Before loading, create new, empty target stores for customers, accounts, card cross-references and transactions, dedicated to this import run (for example, staging tables or files per run).
- BMDEI-BR-020: Also create a new import error log for the run, holding one entry per rejected record.
- BMDEI-BR-021: A scheduled batch job that takes the migration file produced by the export job as read-only input and writes to the target stores and error log.
- BMDEI-BR-024: Read the migration file sequentially in sequence-number order until end of data, adding 1 to a run-level 'total read' counter for each record before dispatching it.
- BMDEI-BR-026: Dispatch on the record-type code: 'C', 'A', 'X', 'T', 'D' go to their mappers and any other code goes to the unknown-record handler.
- BMDEI-BR-027: Map a type 'C' record field by field onto a newly initialised customer and insert it into the customer target store.
- BMDEI-BR-028: Map a type 'A' record field by field onto a newly initialised account, insert it into the account target store and add 1 to Accounts Imported once the insert succeeds.
- BMDEI-BR-029: Type 'A' records are written to the account target store, using the field mapping of the account mapper.
- BMDEI-BR-030: Map a type 'X' record onto a newly initialised cross-reference (card number, customer id, account id) and insert it into the cross-reference target store.
- BMDEI-BR-031: Map a type 'T' record field by field onto a newly initialised transaction and insert it into the transaction target store.

## Open questions

- SME-020: The import writes card records to a card output file, but no card import file is among the files the run creates and keeps. Where should imported card data be kept for the target system? (Migration data team) On BMDEI-BR-022, BMDEI-BR-021, BMDEI-BR-028, BMDEI-BR-026, BMDEI-BR-027, BMDEI-BR-030, BMDEI-BR-031, BMDEI-BR-032.
- SME-021: The import's error file, which records unknown record types, is not among the files deleted when the run fails. Should error entries be kept after a failed import run? (Migration data team) On BMDEI-BR-022, BMDEI-BR-021, BMDEI-BR-028, BMDEI-BR-026, BMDEI-BR-027, BMDEI-BR-030, BMDEI-BR-031, BMDEI-BR-032.
- SME-022: The import logs records of an unknown type and carries on. Should the import stop once the number of unknown records passes a threshold? (Business analyst) On BMDEI-BR-022, BMDEI-BR-021, BMDEI-BR-028, BMDEI-BR-026, BMDEI-BR-027, BMDEI-BR-030, BMDEI-BR-031, BMDEI-BR-032.
- SME-023: Should the new system validate data during the branch-migration import (valid status codes, consistent links between card, cross-reference, account and customer records, checksums)? Or is copying records as they are intended, because the export side is trusted? (Branch migration business owner) On BMDEI-BR-033.
- SME-024: How important is the rule that sends each imported record to its target file by its record-type code? Is it core to the system's purpose, or a rule that is costly if wrong and needs a specific check? (Branch migration business owner) On BMDEI-BR-034.
- DEF-040: Is this intended? The program header promises validation and checksum integrity checks, but the validation step only displays 'No validation errors detected' without checking anything. (Subject-matter expert) On BMDEI-BR-028, BMDEI-BR-033.
- DEF-092: Is this intended? The import job has no CARDOUT DD, but the program opens the card output file at start and abends if that fails. Unless the runtime allocates the file dynamically, every run abends before any record is imported. (Subject-matter expert) On BMDEI-BR-026, BMDEI-BR-034, BMDEI-BR-027, BMDEI-BR-030, BMDEI-BR-031, BMDEI-BR-032.
- DEF-148: Is this intended? The job creates no card output file: the program writes card records to CARDOUT, but the job has no DD for it. (Subject-matter expert) On BMDEI-BR-022.
- DEF-172: Is this intended? The error-record counter goes up even when writing the error record fails, so 'Errors Written' can report records that were never written. Separately, the job card has no CARDOUT DD for the card output file, so opening it fails and the job abends before any totals are printed, unless the runtime allocates the file dynamically. (Subject-matter expert) On BMDEI-BR-035.
- DEF-176: Is this intended? The import validation step checks nothing and always reports no validation errors. The program header promises checksum validation of data integrity, but none is done, so even a run with errors is reported as clean. (Subject-matter expert) On BMDEI-BR-036.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (21 in all).