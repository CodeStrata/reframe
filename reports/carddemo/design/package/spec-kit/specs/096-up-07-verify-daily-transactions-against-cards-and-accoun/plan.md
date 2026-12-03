# Implementation plan: Verify daily transactions against cards and accounts (UP-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as service.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as service.

## Data model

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

## Design notes

- UP-BR-024: A run over the day's transactions that handles one at a time, with read-only access to the card cross-reference (keyed by card number) and the account store (keyed by account ID). The customer, card and transaction stores that the legacy opens but never reads need not be accessed.
- UP-BR-032: When the day's transactions are exhausted, the run releases its data sources and ends successfully. Running out of input is normal completion, not an error.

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

