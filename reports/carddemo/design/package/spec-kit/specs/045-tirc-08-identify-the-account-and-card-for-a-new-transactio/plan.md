# Implementation plan: Identify the account and card for a new transaction (TIRC-C08)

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
| Account ID | text | 11-digit account ID; the card number is filled in from it | Enter an account ID or a card number: 'Account or Card Number must be entered...'. Digits only: 'Account ID must be Numeric...'. Must exist: 'Account ID NOT found...' |  | TIRC-REQ-F-089, TIRC-REQ-F-090, TIRC-REQ-F-092 |
| Card number | text | 16-digit card number, used when no account ID is given; the account ID is filled in from it | Digits only: 'Card Number must be Numeric...'. Must exist: 'Card Number NOT found...' |  | TIRC-REQ-F-091, TIRC-REQ-F-093, TIRC-REQ-F-095 |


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

None.

## Decision tables

#### Account and card resolution on Transaction Add

| Account ID | Card Number | Cross-reference lookup result | Transaction Add result | Rule |
|---|---|---|---|---|
| blank | blank | not read | Reject with 'Account or Card Number must be entered...', cursor on account ID | TIRC-BR-088 |
| entered, not numeric | any (not checked) | not read | Reject with 'Account ID must be Numeric...', cursor on account ID, add nothing | TIRC-BR-089 |
| entered, numeric | any | not found | Show 'Account ID NOT found...', cursor on Account ID, not added | TIRC-BR-093 |
| entered, numeric | any | other failure | Log response codes; show 'Unable to lookup Acct in XREF AIX file...', not added | TIRC-BR-095 |
| entered, numeric | any | found | Fill Card Number with the account's card, replacing any card typed | TIRC-BR-091 |
| blank | entered, not numeric | not read | Reject with 'Card Number must be Numeric...', cursor on card number | TIRC-BR-090 |
| blank | entered, numeric | not found | Show 'Card Number NOT found...', cursor on Card Number, not added | TIRC-BR-094 |
| blank | entered, numeric | other failure | Log response codes; show 'Unable to lookup Card # in XREF file...', not added | TIRC-BR-095 |
| blank | entered, numeric | found | Fill Account ID with the account linked to the card | TIRC-BR-092 |

