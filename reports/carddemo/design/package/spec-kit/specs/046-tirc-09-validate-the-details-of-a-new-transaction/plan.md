# Implementation plan: Validate the details of a new transaction (TIRC-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Add transaction (S-TRANSACTION-ADD)

Key in a new transaction for an account or card, have every field checked, confirm it and record it; can start from a copy of the last transaction.

Prototype: `ui-reference/index.html#/S-TRANSACTION-ADD`. Replaces the legacy screens COTRN2A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Type code | text | 2-digit transaction type code | Required: 'Type CD can NOT be empty...' Digits only: 'Type CD must be Numeric...' |  | TIRC-REQ-F-098 |
| Category code | text | 4-digit transaction category code | Required: 'Category CD can NOT be empty...' Digits only: 'Category CD must be Numeric...' |  | TIRC-REQ-F-099 |
| Source | text | Up to 10 characters | Required: 'Source can NOT be empty...' |  | TIRC-REQ-F-100 |
| Description | text | Up to 60 characters | Required: 'Description can NOT be empty...' |  | TIRC-REQ-F-101 |
| Amount | money | Signed amount, e.g. -00000012.50; shown back as +99999999.99 | Required: 'Amount can NOT be empty...' Format: 'Amount should be in format -99999999.99' |  | TIRC-REQ-F-102, TIRC-REQ-F-109, TIRC-REQ-F-110 |
| Original date | date | YYYY-MM-DD | Required: 'Orig Date can NOT be empty...' Format: 'Orig Date should be in format YYYY-MM-DD'. Real date: 'Orig Date - Not a valid date...' (dates outside the checker's supported range are accepted) |  | TIRC-REQ-F-103 |
| Processed date | date | YYYY-MM-DD | Required: 'Proc Date can NOT be empty...' Format: 'Proc Date should be in format YYYY-MM-DD'. Real date: 'Proc Date - Not a valid date...' |  | TIRC-REQ-F-104 |
| Merchant name | text | Up to 30 characters | Required: 'Merchant Name can NOT be empty...' |  | TIRC-REQ-F-105 |
| Merchant city | text | Up to 25 characters | Required: 'Merchant City can NOT be empty...' |  | TIRC-REQ-F-106 |
| Merchant ZIP | text | Up to 10 characters | Required: 'Merchant Zip can NOT be empty...' |  | TIRC-REQ-F-107 |
| Add transaction | button | Checks every field (errors listed in an error summary and beside each field) and, when all pass, opens the confirmation dialog |  |  | TIRC-REQ-F-097, TIRC-REQ-F-108 |


## Data model

#### CVACT03Y

File record of COTRN02C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVTRA05Y

File record of COTRN02C. Source: `app/cpy/CVTRA05Y.cpy`.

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

- COCOM01Y (working storage of COTRN02C): see data-contracts.md.
- COTTL01Y (working storage of COTRN02C): see data-contracts.md.
- CSDAT01Y (working storage of COTRN02C): see data-contracts.md.
- CSMSG01Y (working storage of COTRN02C): see data-contracts.md.
- CVACT01Y (working storage of COTRN02C): see data-contracts.md.

## Design notes

- TIRC-BR-109: Parse the validated amount into a fixed-point decimal with 2 places (never a float), store that value, and format it back as +99999999.99 for display.

## Decision tables

#### First empty transaction detail field

| First blank field in check order | Transaction Add result (transaction not added unless no field is blank) | Rule |
|---|---|---|
| type code | 'Type CD can NOT be empty...', cursor on type code | TIRC-BR-097 |
| category code | 'Category CD can NOT be empty...', cursor on category code | TIRC-BR-098 |
| source | 'Source can NOT be empty...', cursor on source | TIRC-BR-099 |
| description | 'Description can NOT be empty...', cursor on description | TIRC-BR-100 |
| amount | 'Amount can NOT be empty...', cursor on amount | TIRC-BR-101 |
| origination date | 'Orig Date can NOT be empty...', cursor on origination date | TIRC-BR-102 |
| processing date | 'Proc Date can NOT be empty...', cursor on processing date | TIRC-BR-103 |
| merchant ID | Report merchant ID as the first empty field; not added | TIRC-BR-096 |
| merchant name | 'Merchant Name can NOT be empty...', cursor on merchant name | TIRC-BR-104 |
| merchant city | 'Merchant City can NOT be empty...', cursor on merchant city | TIRC-BR-105 |
| merchant ZIP | 'Merchant Zip can NOT be empty...', cursor on ZIP | TIRC-BR-106 |
| none (all eleven filled) | Pass the empty-field check; go on to numeric and format checks | TIRC-BR-107 |

