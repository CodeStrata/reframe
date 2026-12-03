# Implementation plan: Validate and confirm a bill payment request (ABTP-C26)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Pay bill (S-BILL-PAY)

Look up an account's current balance and pay it in full, confirmed in a dialog, with the resulting payment transaction shown and linked.

Prototype: `ui-reference/index.html#/S-BILL-PAY`. Replaces the legacy screens COBIL0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account ID | text | 11-digit account ID (prefilled when opened from Account view, and the balance is then shown at once) | Required: 'Acct ID can NOT be empty...' Must exist: 'Account ID NOT found...' |  | ABTP-REQ-F-214 |
| Show balance | button | Reads the account and shows its current balance |  |  | ABTP-REQ-F-216, ABTP-REQ-F-219 |
| Current balance | display | Current balance to pay, in currency | Payment allowed only when the balance is more than zero: 'You have nothing to pay...' |  | ABTP-REQ-F-218 |
| Pay the full balance now? | dialog | Account ID and amount to pay. 'Pay <amount>' (Enter) or 'Cancel' (Esc); Cancel clears the screen and pays nothing. Replaces typing Y or N, so 'Invalid value. Valid values are (Y/N)...' cannot occur. |  |  | ABTP-REQ-F-215, ABTP-REQ-F-221 |
| Pay <amount> | button | Records a bill-payment transaction for the full balance on the account's card, then sets the balance to zero |  |  | ABTP-REQ-F-220 |

Also in its journeys, with nothing of this capability: Transaction (S-TRANSACTION-VIEW).

## Data model

#### CVACT01Y

File record of COBIL00C. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of COBIL00C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVTRA05Y

File record of COBIL00C. Source: `app/cpy/CVTRA05Y.cpy`.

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

- COCOM01Y (working storage of COBIL00C): see data-contracts.md.
- COTTL01Y (working storage of COBIL00C): see data-contracts.md.
- CSDAT01Y (working storage of COBIL00C): see data-contracts.md.
- CSMSG01Y (working storage of COBIL00C): see data-contracts.md.

## Design notes

- ABTP-BR-248: Look up the account by its account ID with a lock held for the update, either a row lock or an optimistic version check. The lock must last from the balance check through posting the payment, so that a concurrent change cannot alter the amount being paid.

## Decision tables

#### Bill payment request handling on Enter

| Account ID | Confirm value | Account found | Current balance | Result shown to the operator | Rule |
|---|---|---|---|---|---|
| blank or low-values | any | - | - | Error 'Acct ID can NOT be empty...' | ABTP-BR-246 |
| any | other than Y, y, N, n or blank | - | - | Reject with 'Invalid value. Valid values are (Y/N)...', cursor on Confirm | ABTP-BR-247 |
| entered | N or n | - | - | No payment; account ID, balance, confirmation and message cleared | ABTP-BR-253 |
| any | N or n | - | - | All fields cleared, nothing posted | ABTP-BR-254 |
| entered | Y, y or blank | no | - | 'Account ID NOT found...', cursor on account ID | ABTP-BR-249 |
| entered | Y, y or blank | yes | zero or less | Error 'You have nothing to pay...' | ABTP-BR-250 |
| entered | blank | yes | greater than zero | Show balance and ask 'Confirm to make a bill payment...' | ABTP-BR-251 |
| entered | Y or y | yes | greater than zero | Payment confirmed and posted | ABTP-BR-252 |
| blank or low-values | other than Y, y, N, n or blank | - | - | **Gap:** Both R1 and R3 apply; the rules do not say which check wins and which message is shown. | |
| blank or low-values | N or n | - | - | **Gap:** R1 gives an error while R21 clears all fields; the rules do not settle which happens when no account ID is entered. | |
| entered | Y, y or blank | read fails for another reason | - | **Gap:** R7 shows 'Unable to lookup Account...'; whether the cursor is placed on the account ID is not stated. | |

