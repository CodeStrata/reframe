# Implementation plan: Confirm and record a new transaction (TIRC-C10)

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
| Result | message | Success (green, icon and text): 'Transaction added successfully. Your Tran ID is <id>.' Failure: 'Unable to lookup Acct in XREF AIX file...', 'Tran ID already exist...' or 'Unable to Add Transaction...'. Other keys do nothing (no 'Invalid key pressed' message) |  |  | TIRC-REQ-F-115, TIRC-REQ-F-116, TIRC-REQ-F-117 |
| Add this transaction? | dialog | Summary of the transaction. 'Add transaction' (Enter) or 'Back to editing' (Esc). Replaces typing Y/N, so 'Invalid value. Valid values are (Y/N)...' cannot occur and 'Confirm to add this transaction...' becomes the dialog itself |  |  | TIRC-REQ-F-111 |
| Add transaction | button | Records the transaction with the next transaction ID |  |  | TIRC-REQ-F-112, TIRC-REQ-F-113, TIRC-REQ-F-114 |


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

- TIRC-BR-113: Insert the new transaction as one record keyed by the assigned ID, so a duplicate key is detected by the store. Assign the next ID with a sequence or a max-plus-one inside the same transaction.

## Decision tables

#### Confirmation and write outcome

| Confirmation value | Transaction file write result | Transaction Add result | Rule |
|---|---|---|---|
| 'Y' or 'y' | success | Clear input fields; show in green 'Transaction added successfully. Your Tran ID is <new ID>.' | TIRC-BR-114 |
| 'Y' or 'y' | ID already exists | Show 'Tran ID already exist...', cursor on account ID, add nothing | TIRC-BR-115 |
| 'Y' or 'y' | other failure | Show 'Unable to Add Transaction...', log response codes, add nothing | TIRC-BR-116 |
| any value other than 'Y', 'y', 'N', 'n' or blank | not written | Reject with 'Invalid value. Valid values are (Y/N)...', cursor on confirmation, add nothing | TIRC-BR-110 |
| 'N' or 'n' | not written | **Gap:** No rule says what the screen does when the operator declines with 'N'/'n'. | |
| blank | not written | **Gap:** No rule says what the screen does when the confirmation is left blank after validation passes. | |

