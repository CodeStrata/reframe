# Implementation plan: Capture proposed changes to account and customer fields (ABTP-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Update account (S-ACCOUNT-EDIT)

Change an account's status, dates, limits and balances and its customer's personal and contact details; every field is checked, the changes are reviewed against the stored values in a dialog, and then saved as one unit.

Prototype: `ui-reference/index.html#/S-ACCOUNT-EDIT`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account group | text | Account group, up to 10 characters |  |  | ABTP-REQ-F-085 |
| SSN | text | Social Security number, one field shown as NNN-NN-NNNN | Each part required, numeric and not zero ('SSN must be supplied.', 'SSN must be all numeric.', 'SSN must not be zero.'); the first 3 digits cannot be 000, 666 or 900-999: 'SSN: should not be 000, 666, or between 900 and 999'. |  | ABTP-REQ-F-082 |
| First name | text | Up to 25 letters | Required: 'First Name must be supplied.' Letters and spaces only: 'First Name can have alphabets only.' |  | ABTP-REQ-F-083 |
| Address line 1 | text | Up to 50 characters | Required: 'Address Line 1 must be supplied.' |  | ABTP-REQ-F-078 |
| Address line 2 (optional) | text | Up to 50 characters |  |  | ABTP-REQ-F-078 |
| State | select | US state or territory code, chosen from the list (type to jump) | Required: 'State must be supplied.' Letters only: 'State can have alphabets only.' Must be a US state or territory code: 'State: is not a valid state code'. |  | ABTP-REQ-F-079 |
| Phone 1 (optional) | text | One field (nnn) nnn-nnnn | Optional: accepted blank when area code and prefix are empty. Otherwise each part is checked: 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'. The part in error is highlighted. |  | ABTP-REQ-F-080 |
| Phone 2 (optional) | text | One field (nnn) nnn-nnnn | The same checks as Phone 1, with messages naming Phone Number 2 (e.g. 'Phone Number 2: Area code must be supplied.'). |  | ABTP-REQ-F-080 |
| Government-issued ID | text | Up to 20 characters |  |  | ABTP-REQ-F-084 |
| EFT account ID | text | 10-digit EFT account ID | Required: 'EFT Account Id must be supplied.' Digits only: 'EFT Account Id must be all numeric.' Not zero: 'EFT Account Id must not be zero.' |  | ABTP-REQ-F-084 |
| Review changes | button | Compares the entries with the stored values; if nothing changed shows 'No change detected with respect to values fetched.'; otherwise checks every field and, when all pass, opens the review dialog |  |  | ABTP-REQ-F-078, ABTP-REQ-F-081 |


## Data model

#### CSMSG02Y

File record of COACTUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters |  |  |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters |  |  |  |
| ABEND-REASON |  | X(50) | text, 50 characters |  |  |  |
| ABEND-MSG |  | X(72) | text, 72 characters |  |  |  |

#### CVACT01Y

File record of COACTUPC. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of COACTUPC. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVCUS01Y

File record of COACTUPC. Source: `app/cpy/CVCUS01Y.cpy`.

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

- COCOM01Y (working storage of COACTUPC): see data-contracts.md.
- COTTL01Y (working storage of COACTUPC): see data-contracts.md.
- CSDAT01Y (working storage of COACTUPC): see data-contracts.md.
- CSLKPCDY (working storage of COACTUPC): see data-contracts.md.
- CSMSG01Y (working storage of COACTUPC): see data-contracts.md.
- CSSETATY (working storage of COACTUPC): see data-contracts.md.
- CSSTRPFY (working storage of COACTUPC): see data-contracts.md.
- CSUSR01Y (working storage of COACTUPC): see data-contracts.md.
- CSUTLDPY (working storage of COACTUPC): see data-contracts.md.
- CSUTLDWY (working storage of COACTUPC): see data-contracts.md.
- CVCRD01Y (working storage of COACTUPC): see data-contracts.md.

## Design notes

- ABTP-BR-092: Edit-form binding for address line 2: blank or '*' binds to 'no change' (null), and anything else binds to the proposed value.
- ABTP-BR-093: Edit-form binding for address line 1: blank or '*' binds to 'no change', and anything else binds to the proposed value.
- ABTP-BR-094: Edit-form binding for the city, which is stored as the customer's address line 3: blank or '*' means no change.
- ABTP-BR-095: Edit-form binding for the country code: blank or '*' means no change, and anything else is the proposed country code.
- ABTP-BR-096: Edit-form binding for the ZIP code: blank or '*' means no change, and anything else is the proposed ZIP.
- ABTP-BR-097: Edit-form binding for the state code: blank or '*' means no change, and anything else is the proposed state.
- ABTP-BR-098: Edit-form binding for the area code, prefix and line number of both phones, one part at a time: blank or '*' means that part is not supplied.
- ABTP-BR-099: Edit-form binding for the year, month and day parts of the expiry date: blank or '*' means that part is not supplied.
- ABTP-BR-100: Edit-form binding for the year, month and day parts of the card reissue date: blank or '*' means that part is not supplied.
- ABTP-BR-101: Edit-form binding for the year, month and day parts of the open date: blank or '*' means that part is not supplied.
- ABTP-BR-102: Edit-form binding for the three SSN parts: blank or '*' means that part is not supplied. Keep SSN handling within the application's controls for sensitive data.
- ABTP-BR-103: Edit-form binding for the first, middle and last name: blank or '*' means no change.
- ABTP-BR-104: Edit-form binding for the government-issued id: blank or '*' means no change.
- ABTP-BR-105: The same blank-or-'*' binding applies to both the government-issued id and the EFT account id. One shared input normaliser can serve all of these fields.
- ABTP-BR-106: Edit-form binding for the EFT account id: blank or '*' means no change.
- ABTP-BR-107: Edit-form binding for the primary card holder flag: blank or '*' means no change.
- ABTP-BR-108: Edit-form binding for the account group: blank or '*' means no change.

## Decision tables

None.
