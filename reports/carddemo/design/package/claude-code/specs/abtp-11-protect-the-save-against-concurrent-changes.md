# Protect the save against concurrent changes (ABTP-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk high

## Introduction

When the operator saves changes to an account and customer, the save is stopped if anyone else has changed either record since it was fetched. It serves account maintenance operators. It must never overwrite someone else's change before the operator has reviewed it.

**User story:** As an account maintenance operator, I want the save stopped when someone else has changed the account or customer since I fetched it, so that I do not overwrite their changes.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C11-N-01**: The system shall stop a save and tell the operator 'Record changed by some one else. Please review' when the account or customer has changed since it was fetched, and otherwise go ahead with the save. (restates ABTP-REQ-F-096, ABTP-REQ-F-097)

## Requirements

### Requirement 1: ABTP-REQ-F-096 (error handling)

**Business need (ABTP-C11-N-01):** The system shall stop a save and tell the operator 'Record changed by some one else. Please review' when the account or customer has changed since it was fetched, and otherwise go ahead with the save.

**As built today:** If any locked account or customer value differs from the value originally fetched for editing, then the system shall record 'Record changed by some one else. Please review' and stop the save.

#### Acceptance criteria

1. If any locked account or customer value differs from the value originally fetched for editing, then the system shall record 'Record changed by some one else. Please review' and stop the save. (rules ABTP-BR-120)
2. GIVEN Current balance when fetched: 1500.00; Current balance on file at save (PF5): 1650.00 WHEN the Account Update Concurrency Check processes these inputs THEN Save stopped; message 'Record changed by some one else. Please review'; details shown again (ABTP-C11-AC-01; ABTP-BR-120)
3. GIVEN Customer last name when fetched: SMITH; Customer last name on file at save (PF5): Smyth WHEN the Account Update Concurrency Check processes these inputs THEN Save stopped; message 'Record changed by some one else. Please review' (ABTP-C11-AC-02; ABTP-BR-120)

### Requirement 2: ABTP-REQ-F-097 (error handling)

**Business need (ABTP-C11-N-01):** The system shall stop a save and tell the operator 'Record changed by some one else. Please review' when the account or customer has changed since it was fetched, and otherwise go ahead with the save.

**As built today:** When all locked account and customer values match the values originally fetched for editing, the system shall continue to prepare the update.

#### Acceptance criteria

1. When all locked account and customer values match the values originally fetched for editing, the system shall continue to prepare the update. (rules ABTP-BR-120)
2. GIVEN All account and customer values on file at save (PF5): same as when fetched WHEN the Account Update Concurrency Check processes these inputs THEN Update is prepared and the save continues (ABTP-C11-AC-03; ABTP-BR-120)

## Screens and components

### Update account (S-ACCOUNT-EDIT)

Change an account's status, dates, limits and balances and its customer's personal and contact details; every field is checked, the changes are reviewed against the stored values in a dialog, and then saved as one unit.

Prototype: `ui-reference/index.html#/S-ACCOUNT-EDIT`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Save changes | button | Saves the account and then the customer as one unit, after checking nobody else changed them since they were loaded |  |  | ABTP-REQ-F-096, ABTP-REQ-F-097 |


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
| ABTP-BR-120 | Reject save when records changed concurrently | error handling | IF any locked account or customer value differs from the value originally fetched for editing, THEN THE Account Update Concurrency Check SHALL record 'Record changed by some one else. Please review' and stop the save; continue to prepare the update when all values match | medium | app/cbl/COACTUPC.cbl:3947-3948,3950-3952,4109,4115,4117,4119,4121,4123,4125,4127-4129,4131-4133,4135-4137,4139-4145,4152-4179,4181-4191, app/cbl/COACTUPC.cbl:4109-4195 |

### Worked examples

- ABTP-BR-120: Current balance when fetched = 1500.00; Current balance on file at save (PF5) = 1650.00 → Save stopped; message 'Record changed by some one else. Please review'; details shown again
- ABTP-BR-120: Customer last name when fetched = SMITH; Customer last name on file at save (PF5) = Smyth → Save stopped; message 'Record changed by some one else. Please review'
- ABTP-BR-120: All account and customer values on file at save (PF5) = same as when fetched → Update is prepared and the save continues

## Decision tables

None.

## Design notes

None.

## Open questions

- SME-067: When an account update is saved, must the account and customer changes succeed or fail together? Today the account change can be saved even if the customer change then fails. (Architecture team) On ABTP-BR-120.
- SME-068: How should the account and customer records be locked while an update is saved, and when should the operator see 'Could not lock account record for update'? (Architecture team) On ABTP-BR-120.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (3 in all).
