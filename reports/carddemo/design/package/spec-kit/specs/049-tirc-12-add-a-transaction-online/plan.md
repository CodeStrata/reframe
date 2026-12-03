# Implementation plan: Add a transaction online (TIRC-C12)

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
| Copy last transaction | button | Fills the transaction and merchant fields from the last transaction on the given account or card |  |  | TIRC-REQ-F-139 |
| Type code | text | 2-digit transaction type code | Required: 'Type CD can NOT be empty...' Digits only: 'Type CD must be Numeric...' |  | TIRC-REQ-F-124 |
| Category code | text | 4-digit transaction category code | Required: 'Category CD can NOT be empty...' Digits only: 'Category CD must be Numeric...' |  | TIRC-REQ-F-125 |
| Original date | date | YYYY-MM-DD | Required: 'Orig Date can NOT be empty...' Format: 'Orig Date should be in format YYYY-MM-DD'. Real date: 'Orig Date - Not a valid date...' (dates outside the checker's supported range are accepted) |  | TIRC-REQ-F-126, TIRC-REQ-F-128 |
| Processed date | date | YYYY-MM-DD | Required: 'Proc Date can NOT be empty...' Format: 'Proc Date should be in format YYYY-MM-DD'. Real date: 'Proc Date - Not a valid date...' |  | TIRC-REQ-F-127, TIRC-REQ-F-129 |
| Merchant ID | text | Up to 9 digits | Required: 'Merchant ID can NOT be empty...' Digits only: 'Merchant ID must be Numeric...' |  | TIRC-REQ-F-123, TIRC-REQ-F-131 |
| Add transaction | button | Checks every field (errors listed in an error summary and beside each field) and, when all pass, opens the confirmation dialog |  |  | TIRC-REQ-F-122 |
| Clear | button | Clears every field and returns focus to Account ID |  |  | TIRC-REQ-F-138 |
| Result | message | Success (green, icon and text): 'Transaction added successfully. Your Tran ID is <id>.' Failure: 'Unable to lookup Acct in XREF AIX file...', 'Tran ID already exist...' or 'Unable to Add Transaction...'. Other keys do nothing (no 'Invalid key pressed' message) |  |  |  |
| Add this transaction? | dialog | Summary of the transaction. 'Add transaction' (Enter) or 'Back to editing' (Esc). Replaces typing Y/N, so 'Invalid value. Valid values are (Y/N)...' cannot occur and 'Confirm to add this transaction...' becomes the dialog itself |  |  | TIRC-REQ-F-133, TIRC-REQ-F-134 |
| Add transaction | button | Records the transaction with the next transaction ID |  |  |  |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TIRC-BR-137 Route operator action on re-entry: session plumbing.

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

- TIRC-BR-121: Handle the add request in one server-side step that validates the whole entry and then either asks for confirmation or saves the transaction.

## Decision tables

#### Confirmation of a transaction entry

| Entry passes all key and data checks | Confirmation value | What the Transaction Add screen does | Rule |
|---|---|---|---|
| Yes | 'Y' or 'y' | Add the transaction to the transaction file | TIRC-BR-131 |
| Yes | 'N', 'n' or blank | Write nothing; redisplay with 'Confirm to add this transaction...' and cursor on confirmation field | TIRC-BR-132 |
| Yes | Any other value | Write nothing; show 'Invalid value. Valid values are (Y/N)...' with cursor on confirmation field | TIRC-BR-133 |

#### Orig Date and Proc Date checks

| Date field | Layout is YYYY-MM-DD | Date check severity | Date check message number | Whether the date is accepted | Rule |
|---|---|---|---|---|---|
| Orig Date | No | - | - | Reject with 'Orig Date should be in format YYYY-MM-DD'; transaction not added | TIRC-BR-125 |
| Proc Date | No | - | - | Reject with 'Proc Date should be in format YYYY-MM-DD'; transaction not added | TIRC-BR-126 |
| Orig Date | Yes | Other than '0000' | Other than '2513' | Reject with 'Orig Date - Not a valid date...'; transaction not added | TIRC-BR-127 |
| Proc Date | Yes | Other than '0000' | Other than '2513' | Reject with 'Proc Date - Not a valid date...'; transaction not added | TIRC-BR-128 |
| Orig Date or Proc Date | Yes | Non-zero | '2513' | Accept the date as valid | TIRC-BR-129 |
| Orig Date or Proc Date | Yes | '0000' | Any | **Gap:** No rule states the outcome when the date check returns severity '0000'; the rules only imply the date is then accepted. Please confirm. | |

