# Validate customer date of birth (ABTP-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk medium

## Introduction

When a customer service representative maintains a customer profile on the account update screen, the system refuses a date of birth of today or later. This keeps impossible birth dates out of customer records, and the check must never let a future or same-day birth date through.

**User story:** As a customer service representative, I want a date of birth that is today or in the future rejected when maintaining a customer profile, so that only valid birth dates are recorded.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C05-N-01**: The system shall refuse a customer date of birth that is not earlier than today, flagging the date and telling the operator it cannot be in the future. (restates ABTP-REQ-F-050)

## Requirements

### Requirement 1: ABTP-REQ-F-050 (business rule)

**Business need (ABTP-C05-N-01):** The system shall refuse a customer date of birth that is not earlier than today, flagging the date and telling the operator it cannot be in the future.

**As built today:** If the entered date of birth is not earlier than today, then the system shall flag the day, month and year as in error and report that the date cannot be in the future.

#### Acceptance criteria

1. If the entered date of birth is not earlier than today, then the system shall flag the day, month and year as in error and report that the date cannot be in the future. (rules ABTP-BR-059, ABTP-BR-060)
2. GIVEN Today: 2026-12-02; Date of birth: 1980-05-14 WHEN the Date of Birth Validation processes these inputs THEN Date of birth accepted (ABTP-C05-AC-01; ABTP-BR-059)
3. GIVEN Today: 2026-12-02; Date of birth: 2026-12-01 WHEN the Date of Birth Validation processes these inputs THEN Date of birth accepted (ABTP-C05-AC-02; ABTP-BR-060)

## Screens and components

### Update account (S-ACCOUNT-EDIT)

Change an account's status, dates, limits and balances and its customer's personal and contact details; every field is checked, the changes are reviewed against the stored values in a dialog, and then saved as one unit.

Prototype: `ui-reference/index.html#/S-ACCOUNT-EDIT`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Date of birth | date | Date of birth (one date input, YYYY-MM-DD) | The same calendar-date checks as Open date, with messages naming Date of Birth (e.g. 'Date of Birth : Year must be supplied.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'). Must be earlier than today, otherwise day, month and year are flagged: the date cannot be in the future. |  |  |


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
| ABTP-BR-059 | Reject future date of birth | business rule | IF the date of birth is today or later, THEN THE Date of Birth Validation SHALL flag the input as in error | medium | app/cpy/CSUTLDPY.cpy:341,343,345-348,350,354-356,367-368, app/cbl/COACTUPC.cbl:1533-1543 |
| ABTP-BR-060 | Reject future date of birth | business rule | IF the entered date of birth is not earlier than today, THEN THE Date of Birth Validation SHALL raise an input error flagging day, month and year and report that the date cannot be in the future | medium | app/cpy/CSUTLDPY.cpy:341,343,345-348,350,354-368, app/cbl/COACTUPC.cbl:1533-1543 |

### Worked examples

- ABTP-BR-059: Today = 2026-12-02; Date of birth = 1980-05-14 → Date of birth accepted
- ABTP-BR-060: Today = 2026-12-02; Date of birth = 2026-12-01 → Date of birth accepted

## Decision tables

None.

## Design notes

None.

## Open questions

- SME-061: Where is the complete official list of valid state and ZIP-code-prefix pairs? The old system's check is described as rough and gives only examples. Should the new system keep this check, or use a stricter ZIP-code check instead? (Data governance) On ABTP-BR-059.
- SME-062: Are customer phone numbers optional? Should a phone number count as 'not supplied' only when all three parts (area code, prefix and line number) are blank? Today, a number with a blank area code and prefix but a filled-in line number is accepted as empty. (Customer data owner) On ABTP-BR-059.
- SME-063: Where is the complete official list of valid North American area codes (about 400 codes, from 201 to 989) that phone numbers must be checked against? (Data governance) On ABTP-BR-059.
- SME-064: When the date-checking service reports that an entered date is wrong, should the date count as invalid? Today the old system flags an input error but still marks the date valid, and this decides whether the 'date of birth is not in the future' check runs. (Product owner) On ABTP-BR-060.
- SME-065: Should the system accept dates outside 1900–2099? Today only years starting with 19 or 20 are accepted. (Product owner) On ABTP-BR-060.
- SME-066: When a month is entered, should the system first check that it is a number and only then check that it is between 1 and 12? Today the range check runs first. (Product owner) On ABTP-BR-060.
- SME-069: Should the second and third parts of a social security number be checked only when the first part passes its check, or always? (Business analyst) On ABTP-BR-059.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (2 in all).
