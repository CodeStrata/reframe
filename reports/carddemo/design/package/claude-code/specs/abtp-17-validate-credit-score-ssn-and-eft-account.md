# Validate credit score, SSN and EFT account (ABTP-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk high

## Introduction

Checks the customer's FICO score, Social Security number and EFT account entered on an account update. It serves account maintenance operators. It must never save a FICO score outside 300 to 850, a missing, non-numeric or zero SSN part, or an EFT account that is not a non-zero 10-digit number.

**User story:** As an account maintenance operator, I want the customer's FICO score, SSN and EFT account to be checked, so that credit and payment details on the customer profile are valid.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C17-N-01**: The system shall require FICO Score, ZIP and each part of the SSN to be supplied, all numeric and not zero, checked in that order and stopping at the first failure, with '<field name> must be supplied.', '<field name> must be all numeric.' or '<field name> must not be zero.' (restates ABTP-REQ-F-145, ABTP-REQ-F-146, ABTP-REQ-F-147)
- **ABTP-C17-N-02**: The system shall reject a FICO Score below 300 or above 850 with 'FICO Score: should be between 300 and 850'. (restates ABTP-REQ-F-148)
- **ABTP-C17-N-03**: The system shall require an EFT Account Id of 10 digits that is not zero, rejecting with 'EFT Account Id must be supplied.', 'EFT Account Id must be all numeric.' or 'EFT Account Id must not be zero.', and accept leading zeros. (restates ABTP-REQ-F-149, ABTP-REQ-F-150, ABTP-REQ-F-151)

## Requirements

### Requirement 1: ABTP-REQ-F-145 (business rule)

**Business need (ABTP-C17-N-01):** The system shall require FICO Score, ZIP and each part of the SSN to be supplied, all numeric and not zero, checked in that order and stopping at the first failure, with '<field name> must be supplied.', '<field name> must be all numeric.' or '<field name> must not be zero.'

**As built today:** The system shall apply the same blank, all-digits and not-zero checks, in that order and stopping at the first failure, to FICO Score, Zip and each part of the SSN, showing '<field name> must be supplied.', '<field name> must be all numeric.' or '<field name> must not be zero.' only if no earlier message is pending.

#### Acceptance criteria

1. The system shall apply the same blank, all-digits and not-zero checks, in that order and stopping at the first failure, to FICO Score, Zip and each part of the SSN, showing '<field name> must be supplied.', '<field name> must be all numeric.' or '<field name> must not be zero.' only if no earlier message is pending. (rules ABTP-BR-165)
2. GIVEN First Name: (blank); EFT Account Id: 0000000000 WHEN the account update screen processes these inputs THEN Only the earlier field's message is shown; the EFT Account Id is still marked in error (ABTP-C17-AC-01; ABTP-BR-165)

### Requirement 2: ABTP-REQ-F-146 (business rule)

**Business need (ABTP-C17-N-01):** The system shall require FICO Score, ZIP and each part of the SSN to be supplied, all numeric and not zero, checked in that order and stopping at the first failure, with '<field name> must be supplied.', '<field name> must be all numeric.' or '<field name> must not be zero.'

**As built today:** If the FICO Score on a changed account is left blank, then the system shall reject it with 'FICO Score must be supplied.'.

#### Acceptance criteria

1. If the FICO Score on a changed account is left blank, then the system shall reject it with 'FICO Score must be supplied.'. (rules ABTP-BR-170)
2. GIVEN A changed account whose FICO Score is blank and no earlier error WHEN The operator submits the change THEN The FICO Score is rejected with 'FICO Score must be supplied.' (ABTP-C17-AC-04; ABTP-BR-170)

### Requirement 3: ABTP-REQ-F-147 (business rule)

**Business need (ABTP-C17-N-01):** The system shall require FICO Score, ZIP and each part of the SSN to be supplied, all numeric and not zero, checked in that order and stopping at the first failure, with '<field name> must be supplied.', '<field name> must be all numeric.' or '<field name> must not be zero.'

**As built today:** If the FICO Score is not all digits, then the system shall reject it with 'FICO Score must be all numeric.', and if it is 000, reject it with 'FICO Score must not be zero.'.

#### Acceptance criteria

1. If the FICO Score is not all digits, then the system shall reject it with 'FICO Score must be all numeric.', and if it is 000, reject it with 'FICO Score must not be zero.'. (rules ABTP-BR-171)
2. GIVEN A changed account whose FICO Score is '7A0' and no earlier error WHEN The operator submits the change THEN The FICO Score is rejected with 'FICO Score must be all numeric.' (ABTP-C17-AC-05; ABTP-BR-171)
3. GIVEN A changed account whose FICO Score is 000 and no earlier error WHEN The operator submits the change THEN The FICO Score is rejected with 'FICO Score must not be zero.' (ABTP-C17-AC-06; ABTP-BR-171)

### Requirement 4: ABTP-REQ-F-148 (business rule)

**Business need (ABTP-C17-N-02):** The system shall reject a FICO Score below 300 or above 850 with 'FICO Score: should be between 300 and 850'.

**As built today:** If a numeric FICO Score is below 300 or above 850, then the system shall reject it with 'FICO Score: should be between 300 and 850'.

#### Acceptance criteria

1. If a numeric FICO Score is below 300 or above 850, then the system shall reject it with 'FICO Score: should be between 300 and 850'. (rules ABTP-BR-172)
2. GIVEN FICO Score: 720 WHEN the account update screen processes these inputs THEN Accepted (ABTP-C17-AC-02; ABTP-BR-172)

### Requirement 5: ABTP-REQ-F-149 (business rule)

**Business need (ABTP-C17-N-03):** The system shall require an EFT Account Id of 10 digits that is not zero, rejecting with 'EFT Account Id must be supplied.', 'EFT Account Id must be all numeric.' or 'EFT Account Id must not be zero.', and accept leading zeros.

**As built today:** If the user changes an account's details and the EFT Account Id is blank or '*', then the system shall reject the change with 'EFT Account Id must be supplied.'

#### Acceptance criteria

1. If the user changes an account's details and the EFT Account Id is blank or '*', then the system shall reject the change with 'EFT Account Id must be supplied.' (rules ABTP-BR-173)
2. GIVEN A changed account whose EFT Account Id is '*' and no earlier error WHEN The operator submits the change THEN The change is rejected with 'EFT Account Id must be supplied.' (ABTP-C17-AC-07; ABTP-BR-173)

### Requirement 6: ABTP-REQ-F-150 (business rule)

**Business need (ABTP-C17-N-03):** The system shall require an EFT Account Id of 10 digits that is not zero, rejecting with 'EFT Account Id must be supplied.', 'EFT Account Id must be all numeric.' or 'EFT Account Id must not be zero.', and accept leading zeros.

**As built today:** If the EFT Account Id is supplied but any of its 10 characters is not a digit, then the system shall reject the change with 'EFT Account Id must be all numeric.'

#### Acceptance criteria

1. If the EFT Account Id is supplied but any of its 10 characters is not a digit, then the system shall reject the change with 'EFT Account Id must be all numeric.' (rules ABTP-BR-174)
2. GIVEN A changed account whose EFT Account Id is '12345A7890' and no earlier error WHEN The operator submits the change THEN The change is rejected with 'EFT Account Id must be all numeric.' (ABTP-C17-AC-08; ABTP-BR-174)

### Requirement 7: ABTP-REQ-F-151 (business rule)

**Business need (ABTP-C17-N-03):** The system shall require an EFT Account Id of 10 digits that is not zero, rejecting with 'EFT Account Id must be supplied.', 'EFT Account Id must be all numeric.' or 'EFT Account Id must not be zero.', and accept leading zeros.

**As built today:** If the EFT Account Id is 10 digits whose value is zero, then the system shall reject the change with 'EFT Account Id must not be zero.', and accept any other 10-digit value, including one with leading zeros.

#### Acceptance criteria

1. If the EFT Account Id is 10 digits whose value is zero, then the system shall reject the change with 'EFT Account Id must not be zero.', and accept any other 10-digit value, including one with leading zeros. (rules ABTP-BR-175)
2. GIVEN EFT Account Id: 0123456789 WHEN the account update screen processes these inputs THEN EFT Account Id accepted (ABTP-C17-AC-03; ABTP-BR-175)

## Screens and components

### Update account (S-ACCOUNT-EDIT)

Change an account's status, dates, limits and balances and its customer's personal and contact details; every field is checked, the changes are reviewed against the stored values in a dialog, and then saved as one unit.

Prototype: `ui-reference/index.html#/S-ACCOUNT-EDIT`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| SSN | text | Social Security number, one field shown as NNN-NN-NNNN | Each part required, numeric and not zero ('SSN must be supplied.', 'SSN must be all numeric.', 'SSN must not be zero.'); the first 3 digits cannot be 000, 666 or 900-999: 'SSN: should not be 000, 666, or between 900 and 999'. |  | ABTP-REQ-F-145 |
| FICO score | number | 3-digit FICO score | Required: 'FICO Score must be supplied.' Digits only: 'FICO Score must be all numeric.' Not zero: 'FICO Score must not be zero.' Range: 'FICO Score: should be between 300 and 850'. |  | ABTP-REQ-F-146, ABTP-REQ-F-147 |
| ZIP code | text | 5-digit ZIP code | Required: 'Zip must be supplied.' Digits only: 'Zip must be all numeric.' Not zero: 'Zip must not be zero.' The state and the first two ZIP digits must agree, else both are flagged: 'Invalid zip code for state'. |  |  |
| EFT account ID | text | 10-digit EFT account ID | Required: 'EFT Account Id must be supplied.' Digits only: 'EFT Account Id must be all numeric.' Not zero: 'EFT Account Id must not be zero.' |  | ABTP-REQ-F-149, ABTP-REQ-F-150 |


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
| ABTP-BR-165 | Require non-zero numeric value | business rule | THE account update screen SHALL apply the same blank, all-digits and not-zero checks, in that order and stopping at the first failure, to FICO Score, Zip and each part of the SSN, showing '<field name> must be supplied.', '<field name> must be all numeric.' or '<field name> must not be zero.' only if no earlier message is pending. | high | app/cbl/COACTUPC.cbl:1410-1415, app/cbl/COACTUPC.cbl:1648-1655, app/cbl/COACTUPC.cbl:2109-2178, app/cbl/COACTUPC.cbl:1544-1551 |
| ABTP-BR-170 | FICO credit score must be between 300 and 850 | business rule | WHEN the FICO Score on a changed account is left blank, THE account update screen SHALL reject it with 'FICO Score must be supplied.'. | high | app/cbl/COACTUPC.cbl:845-849, app/cbl/COACTUPC.cbl:1545-1556, app/cbl/COACTUPC.cbl:2109-2175, app/cbl/COACTUPC.cbl:2514-2530 |
| ABTP-BR-171 | FICO credit score must be between 300 and 850 | business rule | WHEN the FICO Score is not all digits, THE account update screen SHALL reject it with 'FICO Score must be all numeric.'; WHEN it is 000, it SHALL reject it with 'FICO Score must not be zero.'. | high | app/cbl/COACTUPC.cbl:845-849, app/cbl/COACTUPC.cbl:1545-1556, app/cbl/COACTUPC.cbl:2109-2175, app/cbl/COACTUPC.cbl:2514-2530 |
| ABTP-BR-172 | Validate FICO score range | business rule | WHEN a numeric FICO Score is below 300 or above 850, THE account update screen SHALL reject it with 'FICO Score: should be between 300 and 850'. | high | app/cbl/COACTUPC.cbl:845-849, app/cbl/COACTUPC.cbl:1545-1556, app/cbl/COACTUPC.cbl:2109-2175, app/cbl/COACTUPC.cbl:2514-2530 |
| ABTP-BR-173 | Require non-zero numeric value | business rule | WHEN the user changes an account's details and the EFT Account Id is blank or '*', THE account update screen SHALL reject the change with 'EFT Account Id must be supplied.' | high | app/cbl/COACTUPC.cbl:1410-1415, app/cbl/COACTUPC.cbl:1648-1655, app/cbl/COACTUPC.cbl:2109-2178, app/cbl/COACTUPC.cbl:1544-1551 |
| ABTP-BR-174 | Require non-zero numeric value | business rule | WHEN the EFT Account Id is supplied but any of its 10 characters is not a digit, THE account update screen SHALL reject the change with 'EFT Account Id must be all numeric.' | high | app/cbl/COACTUPC.cbl:1410-1415, app/cbl/COACTUPC.cbl:1648-1655, app/cbl/COACTUPC.cbl:2109-2178, app/cbl/COACTUPC.cbl:1544-1551 |
| ABTP-BR-175 | Require non-zero numeric value | business rule | WHEN the EFT Account Id is 10 digits whose value is zero, THE account update screen SHALL reject the change with 'EFT Account Id must not be zero.'; any other 10-digit value, including one with leading zeros, SHALL be accepted. | high | app/cbl/COACTUPC.cbl:1410-1415, app/cbl/COACTUPC.cbl:1648-1655, app/cbl/COACTUPC.cbl:2109-2178, app/cbl/COACTUPC.cbl:1544-1551 |

### Worked examples

- ABTP-BR-165: First Name = (blank); EFT Account Id = 0000000000 → Only the earlier field's message is shown; the EFT Account Id is still marked in error
- ABTP-BR-172: FICO Score = 720 → Accepted
- ABTP-BR-175: EFT Account Id = 0123456789 → EFT Account Id accepted

## Decision tables

#### FICO Score checks

| Blank | All digits | Value | Result | Rule |
|---|---|---|---|---|
| Yes | - | - | Reject: 'FICO Score must be supplied.' | ABTP-BR-170 |
| No | No | - | Reject: 'FICO Score must be all numeric.' | ABTP-BR-171 |
| No | Yes | 000 | Reject: 'FICO Score must not be zero.' | ABTP-BR-171 |
| No | Yes | below 300 or above 850 | Reject: 'FICO Score: should be between 300 and 850' | ABTP-BR-172 |

#### EFT Account Id checks

| Blank or '*' | All 10 characters digits | Value zero | Result | Rule |
|---|---|---|---|---|
| Yes | - | - | Reject: 'EFT Account Id must be supplied.' | ABTP-BR-173 |
| No | No | - | Reject: 'EFT Account Id must be all numeric.' | ABTP-BR-174 |
| No | Yes | Yes | Reject: 'EFT Account Id must not be zero.' | ABTP-BR-175 |
| No | Yes | No | Accept (leading zeros allowed) | ABTP-BR-175 |


## Design notes

None.

## Open questions

- SME-061: Where is the complete official list of valid state and ZIP-code-prefix pairs? The old system's check is described as rough and gives only examples. Should the new system keep this check, or use a stricter ZIP-code check instead? (Data governance) On ABTP-BR-172, ABTP-BR-173, ABTP-BR-174, ABTP-BR-175.
- SME-062: Are customer phone numbers optional? Should a phone number count as 'not supplied' only when all three parts (area code, prefix and line number) are blank? Today, a number with a blank area code and prefix but a filled-in line number is accepted as empty. (Customer data owner) On ABTP-BR-172, ABTP-BR-175.
- SME-063: Where is the complete official list of valid North American area codes (about 400 codes, from 201 to 989) that phone numbers must be checked against? (Data governance) On ABTP-BR-172, ABTP-BR-175.
- SME-069: Should the second and third parts of a social security number be checked only when the first part passes its check, or always? (Business analyst) On ABTP-BR-172, ABTP-BR-175.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).
