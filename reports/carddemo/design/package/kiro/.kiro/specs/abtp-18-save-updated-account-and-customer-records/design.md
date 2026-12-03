# Design: Save updated account and customer records (ABTP-C18)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Turns the operator's confirmed entries into the updated account and customer records, in the formats the stored records use, provided nobody changed them since they were fetched. It serves account maintenance operators and everything downstream that reads the account and customer master data. It must never overwrite someone else's change or store dates, phones or SSN in a different format.

Runs as online. Journeys: J02.

## Screens and components

### Update account (S-ACCOUNT-EDIT)

Change an account's status, dates, limits and balances and its customer's personal and contact details; every field is checked, the changes are reviewed against the stored values in a dialog, and then saved as one unit.

Prototype: `ui-reference/index.html#/S-ACCOUNT-EDIT`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account group | text | Account group, up to 10 characters |  |  | ABTP-REQ-F-156 |
| Save changes | button | Saves the account and then the customer as one unit, after checking nobody else changed them since they were loaded |  |  | ABTP-REQ-F-152 |


## Data models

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

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-176 | Prepare account and customer update records | design note | WHEN the operator confirms a save and the locked account and customer records still match the values first fetched, THE account update SHALL build new account and customer records from the entered values. | high | app/cbl/COACTUPC.cbl:3940-3959, app/cbl/COACTUPC.cbl:3976-4002, app/cbl/COACTUPC.cbl:4027-4052, app/cbl/COACTUPC.cbl:418-433 |
| ABTP-BR-177 | Prepare account and customer update records | design note | THE account update SHALL store the account open, expiry and reissue dates and the customer date of birth as year-month-day separated by hyphens. | high | app/cbl/COACTUPC.cbl:3940-3959, app/cbl/COACTUPC.cbl:3976-4002, app/cbl/COACTUPC.cbl:4027-4052, app/cbl/COACTUPC.cbl:418-433 |
| ABTP-BR-178 | Prepare account and customer update records | design note | THE account update SHALL store each customer phone number as '(' area code ')' prefix '-' line number. | high | app/cbl/COACTUPC.cbl:3940-3959, app/cbl/COACTUPC.cbl:3976-4002, app/cbl/COACTUPC.cbl:4027-4052, app/cbl/COACTUPC.cbl:418-433 |
| ABTP-BR-179 | Formatting of updated account and customer records on save | design note | THE account update SHALL store the customer SSN as one 9-digit number without separators. | high | app/cbl/COACTUPC.cbl:3940-3959, app/cbl/COACTUPC.cbl:3976-4002, app/cbl/COACTUPC.cbl:4027-4052, app/cbl/COACTUPC.cbl:418-433 |
| ABTP-BR-180 | Formatting of updated account and customer records on save | design note | THE account update SHALL place the entered account group immediately after the current cycle debit in the record it writes, which is where the account master keeps the account ZIP code, leaving the master's group field blank. | high | app/cbl/COACTUPC.cbl:3940-3959, app/cbl/COACTUPC.cbl:3976-4002, app/cbl/COACTUPC.cbl:4027-4052, app/cbl/COACTUPC.cbl:418-433 |

### Worked examples

- ABTP-BR-176: locked account record = unchanged since fetch; entered credit limit = 5000.00 → The account record to be written carries credit limit 5000.00
- ABTP-BR-179: SSN entered = 123 / 45 / 6789 → SSN stored as 123456789

## Decision tables

None.

## Design notes

- ABTP-BR-176: Use optimistic concurrency: keep a snapshot (or version) of the account and customer as fetched, re-read both inside the save transaction with a lock, and build the updated rows from the entered values only if they still match.
- ABTP-BR-177: Persist the four dates as ISO 'YYYY-MM-DD' (or a native date type rendered that way to anything that reads the records).
- ABTP-BR-178: Persist each phone number in the single formatted string '(AAA)PPP-LLLL' assembled from the three entered parts.
- ABTP-BR-179: Persist the SSN as one 9-digit numeric value with no separators, joining the three entered parts.
- ABTP-BR-180: The legacy save writes the entered group into the account ZIP position and blanks the group field; the new data model should hold group and ZIP as separate columns and the owner must decide whether to reproduce the legacy placement before migration.

## Open questions

- SME-067: When an account update is saved, must the account and customer changes succeed or fail together? Today the account change can be saved even if the customer change then fails. (Architecture team) On ABTP-BR-178.
- SME-068: How should the account and customer records be locked while an update is saved, and when should the operator see 'Could not lock account record for update'? (Architecture team) On ABTP-BR-178.
- DEF-006: Is this intended? The account update record has no ZIP field, unlike the account master layout. Each save writes the group id into the master's ZIP position and blanks the master's group id field. (Subject-matter expert) On ABTP-BR-178, ABTP-BR-180.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (5 in all).