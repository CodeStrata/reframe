# Implementation plan: Browse the transaction list (TIRC-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Transactions (S-TRANSACTION-LIST)

Browse the transactions on file ten at a time, jump to a transaction ID, and open any row to see its details.

Prototype: `ui-reference/index.html#/S-TRANSACTION-LIST`. Replaces the legacy screens COTRN0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Start at transaction ID | search | Optional transaction ID to start the list from (the next higher ID if it does not exist) | Digits only: 'Tran ID must be Numeric ...'. If no transaction is at or after it: 'You are at the top of the page...' |  | TIRC-REQ-F-045, TIRC-REQ-F-046, TIRC-REQ-F-047 |
| Go | button | Shows page 1 from the start ID, or from the first transaction when blank |  |  | TIRC-REQ-F-044 |
| Transactions | table | Columns: Transaction ID, Date (from the original timestamp), Description, Amount (signed currency, right-aligned); 10 rows a page; arrow keys move between rows |  |  | TIRC-REQ-F-050, TIRC-REQ-F-051, TIRC-REQ-F-052 |
| View | link | Row action on each transaction (the transaction ID is also a link); replaces typing S beside a row, so 'Invalid selection. Valid value is S' cannot occur |  | S-TRANSACTION-VIEW | TIRC-REQ-F-048, TIRC-REQ-F-049 |
| Previous page / Next page | button | Table paging; Previous is disabled on page 1 and Next after the last transaction, with 'You have reached the top of the page' or 'You have reached the bottom of the page' as status text |  |  | TIRC-REQ-F-053, TIRC-REQ-F-054, TIRC-REQ-F-055 |
| Message | message | 'Unable to lookup transaction...' when the file cannot be read; keys other than the listed shortcuts do nothing instead of showing 'Invalid key pressed. Please see below...' |  |  | TIRC-REQ-F-062 |

Also in its journeys, with nothing of this capability: Transaction (S-TRANSACTION-VIEW).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TIRC-BR-048 Place last row and record page end: a paging key.
- TIRC-BR-051 Page forward from last shown transaction: a paging key.
- TIRC-BR-055 Page backward from first shown transaction: a paging key.
- TIRC-BR-056 Page backward from first shown transaction: a paging key.
- TIRC-BR-058 Report top of transaction list: a paging key.

## Data model

#### CVTRA05Y

File record of COTRN00C. Source: `app/cpy/CVTRA05Y.cpy`.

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

- COCOM01Y (working storage of COTRN00C): see data-contracts.md.
- COTTL01Y (working storage of COTRN00C): see data-contracts.md.
- CSDAT01Y (working storage of COTRN00C): see data-contracts.md.
- CSMSG01Y (working storage of COTRN00C): see data-contracts.md.

## Design notes

- TIRC-BR-050: Keep the first and last transaction IDs of the current page in the paging state (keyset or cursor pagination), so the previous page is read backward from the first ID and the next page forward from the last ID.

## Decision tables

#### Transaction list navigation

| Key pressed | Page number | Next page available | Page shown | Rule |
|---|---|---|---|---|
| Enter | Any | Any | Show page 1 from the typed transaction ID, or from the first transaction when none is typed | TIRC-BR-042 |
| PF8 | Any | 'Y' | Skip the last shown transaction, show the next up to 10 transactions, add 1 to the page number | TIRC-BR-051 |
| PF7 | Greater than 1 | Any | Skip the first shown transaction, show the up to 10 transactions before it, mark next page available | TIRC-BR-055 |
| PF8 | Any | 'N' | **Gap:** No rule says what the list shows or which message appears when PF8 is pressed and no next page is available. | |
| PF7 | 1 | Any | **Gap:** No rule says what the list shows or which message appears when PF7 is pressed on page 1. | |
| Any other key | Any | Any | **Gap:** No rule covers keys other than Enter, PF7 and PF8 on the transaction list (for example returning to the menu or an invalid key). | |

