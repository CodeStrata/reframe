# Implementation plan: Browse and select transactions from the transaction list (TIRC-C06)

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
| Start at transaction ID | search | Optional transaction ID to start the list from (the next higher ID if it does not exist) | Digits only: 'Tran ID must be Numeric ...'. If no transaction is at or after it: 'You are at the top of the page...' |  |  |
| Go | button | Shows page 1 from the start ID, or from the first transaction when blank |  |  | TIRC-REQ-F-064, TIRC-REQ-F-065 |
| View | link | Row action on each transaction (the transaction ID is also a link); replaces typing S beside a row, so 'Invalid selection. Valid value is S' cannot occur |  | S-TRANSACTION-VIEW | TIRC-REQ-F-072 |
| Previous page / Next page | button | Table paging; Previous is disabled on page 1 and Next after the last transaction, with 'You have reached the top of the page' or 'You have reached the bottom of the page' as status text |  |  |  |
| Message | message | 'Unable to lookup transaction...' when the file cannot be read; keys other than the listed shortcuts do nothing instead of showing 'Invalid key pressed. Please see below...' |  |  | TIRC-REQ-F-071 |

### Application header and navigation (S-APP-SHELL)

New shared frame shown once around every screen: the application title, today's date and time, the signed-on user and the main navigation. Replaces the transaction, program, title, date and time fields every legacy screen repeated and the F3 return to the main menu.

Prototype: `ui-reference/index.html#/S-APP-SHELL`.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Signed in as | display | Signed-on user ID with a Sign out link; a screen opened without a session goes to sign-on |  |  | TIRC-REQ-F-063 |

Also in its journeys, with nothing of this capability: Transaction (S-TRANSACTION-VIEW).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- TIRC-BR-063 Screen navigation and session entry rules: a paging key, an exit key.
- TIRC-BR-065 Warn already at top of list: a paging key.
- TIRC-BR-066 Warn already at bottom of list: a paging key.
- TIRC-BR-067 Reject unsupported key with message: an unsupported key, a paging key.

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

- TIRC-BR-069: Hold the selected row and transaction ID only for the current request, and clear them from the screen state when no row is marked, so a stale selection never opens a transaction.
- TIRC-BR-071: Keep the list's paging state (page number, first and last IDs, next-page flag) in the user's session or the client between requests, so the screen stays stateful across interactions.

## Decision tables

#### Transaction list key handling

| Key pressed | Page position | Transaction list response | Rule |
|---|---|---|---|
| Enter | any | Process the row selection or Tran ID search | TIRC-BR-063 |
| PF3 | any | Return to the main menu (COMEN01C) | TIRC-BR-063 |
| PF7 | after page 1 | Page backward | TIRC-BR-063 |
| PF7 | on page 1 (or no page yet) | Show 'You are already at the top of the page...'; redisplay without clearing and without reading the file | TIRC-BR-065 |
| PF8 | further transactions exist | Page forward | TIRC-BR-063 |
| PF8 | last page found no further transactions (next page flag 'N') | Show 'You are already at the bottom of the page...'; redisplay without clearing and without reading the file | TIRC-BR-066 |
| any other key | any | Redisplay with 'Invalid key pressed. Please see below...', cursor on Tran ID | TIRC-BR-067 |

#### Transaction list row selection on Enter

| Rows marked | Selection code | Selected transaction ID | Selection result | Rule |
|---|---|---|---|---|
| none | n/a | n/a | Clear any previous selection code and selected transaction ID | TIRC-BR-069 |
| one or more | first marked row's code | first marked row's ID | Record the first marked row (rows 1 to 10) as the selection; ignore further marked rows | TIRC-BR-068 |
| one or more | 'S' or 's' | not blank | Open the transaction detail view (COTRN01C) with the selected transaction ID | TIRC-BR-070 |
| one or more | any code other than 'S' or 's' | not blank | **Gap:** No rule says what happens when a row is marked with a code other than 'S'/'s'. | |
| one or more | 'S' or 's' | blank | **Gap:** No rule says what happens when 'S' is recorded but the selected transaction ID is blank. | |

