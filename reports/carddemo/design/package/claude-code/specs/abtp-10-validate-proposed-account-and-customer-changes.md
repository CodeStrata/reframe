# Validate proposed account and customer changes (ABTP-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk medium

## Introduction

Every change the operator proposes to an account or customer is checked before it can be confirmed: lengths, numbers, dates, SSN, FICO range, state and ZIP, and phone numbers. It serves account maintenance operators and protects the quality of customer and account data. It must never offer a change for confirmation while any field fails a check.

**User story:** As an account maintenance operator, I want every changed field checked before the change can be confirmed, so that only valid customer and account data is saved.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C10-N-01**: The system shall check every field of a proposed change and offer the change for confirmation only when no field fails. (restates ABTP-REQ-F-086)
- **ABTP-C10-N-02**: The system shall accept customer fields only within their lengths: FICO score 3 digits; first, middle and last name 25 characters; address line 1 50; state 2; ZIP 5 digits; city 50; country 3; and EFT account 10 digits. (restates ABTP-REQ-F-087)
- **ABTP-C10-N-03**: The system shall accept a date of birth only if it is a real calendar date that is not in the future, and a FICO score only if it is numeric and within range. (restates ABTP-REQ-F-088)
- **ABTP-C10-N-04**: The system shall accept a state only if it is a valid US state code that agrees with the ZIP code. (restates ABTP-REQ-F-089)
- **ABTP-C10-N-05**: The system shall refuse a social security number whose first three digits are missing, non-numeric, zero, 000, 666 or 900-999, or whose middle two or last four digits are missing, non-numeric or zero. (restates ABTP-REQ-F-090)
- **ABTP-C10-N-06**: The system shall accept a phone number's prefix and line number only when they are numeric and not zero, and otherwise tell the operator '<field>: Prefix code cannot be zero', '<field>: Line number code must be A 4 digit number.' or '<field>: Line number code cannot be zero'. (restates ABTP-REQ-F-091, ABTP-REQ-F-092, ABTP-REQ-F-093, ABTP-REQ-F-094, ABTP-REQ-F-095)

## Requirements

### Requirement 1: ABTP-REQ-F-086 (business rule)

**Business need (ABTP-C10-N-01):** The system shall check every field of a proposed change and offer the change for confirmation only when no field fails.

**As built today:** When the operator changes any value on a fetched account and the change has not yet been validated or confirmed, the system shall mark the change as having errors, then validate every field, and mark it ready for confirmation only if no field fails.

#### Acceptance criteria

1. When the operator changes any value on a fetched account and the change has not yet been validated or confirmed, the system shall mark the change as having errors, then validate every field, and mark it ready for confirmation only if no field fails. (rules ABTP-BR-109)
2. GIVEN Details fetched: yes; Credit limit: changed from 5000.00 to 6000.00; All other fields: valid WHEN the Account Update screen processes these inputs THEN The change is marked ready for confirmation (state 'N') (ABTP-C10-AC-01; ABTP-BR-109)

### Requirement 2: ABTP-REQ-F-087 (business rule)

**Business need (ABTP-C10-N-02):** The system shall accept customer fields only within their lengths: FICO score 3 digits; first, middle and last name 25 characters; address line 1 50; state 2; ZIP 5 digits; city 50; country 3; and EFT account 10 digits.

**As built today:** The system shall check customer fields at these lengths: FICO score 3 digits, first, middle and last name 25 characters, address line 1 50, state 2, ZIP 5 digits, city 50, country 3 and EFT account 10 digits.

#### Acceptance criteria

1. The system shall check customer fields at these lengths: FICO score 3 digits, first, middle and last name 25 characters, address line 1 50, state 2, ZIP 5 digits, city 50, country 3 and EFT account 10 digits. (rules ABTP-BR-110)
2. GIVEN ZIP: 10001 WHEN the Account Update validation processes these inputs THEN Checked as a required 5-digit number (ABTP-C10-AC-02; ABTP-BR-110)
3. GIVEN EFT account: 0123456789 WHEN the Account Update validation processes these inputs THEN Checked as a required 10-digit number (ABTP-C10-AC-03; ABTP-BR-110)

### Requirement 3: ABTP-REQ-F-088 (business rule)

**Business need (ABTP-C10-N-03):** The system shall accept a date of birth only if it is a real calendar date that is not in the future, and a FICO score only if it is numeric and within range.

**As built today:** When the date of birth passes the calendar date check, the system shall also check that it is not in the future, and when the FICO score passes the numeric check, the system shall also check its range.

#### Acceptance criteria

1. When the date of birth passes the calendar date check, the system shall also check that it is not in the future, and when the FICO score passes the numeric check, the system shall also check its range. (rules ABTP-BR-111)
2. GIVEN Date of birth: 1985-02-30 WHEN the Account Update validation processes these inputs THEN Calendar check fails; the future-date check is not applied (ABTP-C10-AC-04; ABTP-BR-111)
3. GIVEN FICO score: ABC WHEN the Account Update validation processes these inputs THEN Numeric check fails; the range check is not applied (ABTP-C10-AC-05; ABTP-BR-111)

### Requirement 4: ABTP-REQ-F-089 (business rule)

**Business need (ABTP-C10-N-04):** The system shall accept a state only if it is a valid US state code that agrees with the ZIP code.

**As built today:** When the state passes the alphabetic check, the system shall also check it is a valid US state code, and when both state and ZIP are valid, the system shall check that they agree.

#### Acceptance criteria

1. When the state passes the alphabetic check, the system shall also check it is a valid US state code, and when both state and ZIP are valid, the system shall check that they agree. (rules ABTP-BR-112)
2. GIVEN State: N1 WHEN the Account Update validation processes these inputs THEN Alphabetic check fails; the state-code and state/ZIP checks are skipped (ABTP-C10-AC-06; ABTP-BR-112)
3. GIVEN State: NY; ZIP: 10001 WHEN the Account Update validation processes these inputs THEN State code and state/ZIP agreement are both checked (ABTP-C10-AC-07; ABTP-BR-112)

### Requirement 5: ABTP-REQ-F-090 (business rule)

**Business need (ABTP-C10-N-05):** The system shall refuse a social security number whose first three digits are missing, non-numeric, zero, 000, 666 or 900-999, or whose middle two or last four digits are missing, non-numeric or zero.

**As built today:** If the first three digits of the social security number are missing, non-numeric, zero, 000, 666 or 900-999, or the middle two or last four digits are missing, non-numeric or zero, then the system shall flag the social security number as in error.

#### Acceptance criteria

1. If the first three digits of the social security number are missing, non-numeric, zero, 000, 666 or 900-999, or the middle two or last four digits are missing, non-numeric or zero, then the system shall flag the social security number as in error. (rules ABTP-BR-113, ABTP-BR-114)
2. GIVEN SSN part 1: 123; SSN part 2: 45; SSN part 3: 6789 WHEN the Social Security Number Validation processes these inputs THEN SSN accepted; no SSN error (ABTP-C10-AC-08; ABTP-BR-114)

### Requirement 6: ABTP-REQ-F-091 (business rule)

**Business need (ABTP-C10-N-06):** The system shall accept a phone number's prefix and line number only when they are numeric and not zero, and otherwise tell the operator '<field>: Prefix code cannot be zero', '<field>: Line number code must be A 4 digit number.' or '<field>: Line number code cannot be zero'.

**As built today:** If the prefix part of a phone number is numeric but zero, then the system shall reject the input with '<field>: Prefix code cannot be zero' (if no other message is pending) and go on to check the line number.

#### Acceptance criteria

1. If the prefix part of a phone number is numeric but zero, then the system shall reject the input with '<field>: Prefix code cannot be zero' (if no other message is pending) and go on to check the line number. (rules ABTP-BR-115)
2. GIVEN A fetched account, no message pending, and phone 1 entered with prefix '000' and line number '12AB' WHEN The operator submits the changes THEN The input is rejected with '<field>: Prefix code cannot be zero' for phone 1, and the line number is still checked (ABTP-C10-AC-12; ABTP-BR-115)

### Requirement 7: ABTP-REQ-F-092 (business rule)

**Business need (ABTP-C10-N-06):** The system shall accept a phone number's prefix and line number only when they are numeric and not zero, and otherwise tell the operator '<field>: Prefix code cannot be zero', '<field>: Line number code must be A 4 digit number.' or '<field>: Line number code cannot be zero'.

**As built today:** When changes have been entered and a phone number's prefix (middle 3 digits) is supplied, entirely numeric and not zero, the system shall accept the prefix as valid.

#### Acceptance criteria

1. When changes have been entered and a phone number's prefix (middle 3 digits) is supplied, entirely numeric and not zero, the system shall accept the prefix as valid. (rules ABTP-BR-116)
2. GIVEN Phone 1 prefix: 555 WHEN the Customer Phone Validation processes these inputs THEN The prefix is accepted. (ABTP-C10-AC-09; ABTP-BR-116)

### Requirement 8: ABTP-REQ-F-093 (business rule)

**Business need (ABTP-C10-N-06):** The system shall accept a phone number's prefix and line number only when they are numeric and not zero, and otherwise tell the operator '<field>: Prefix code cannot be zero', '<field>: Line number code must be A 4 digit number.' or '<field>: Line number code cannot be zero'.

**As built today:** If the line-number part of a phone number is entered but is not numeric, then the system shall reject the input with '<field>: Line number code must be A 4 digit number.' (if no other message is pending) and skip the zero check.

#### Acceptance criteria

1. If the line-number part of a phone number is entered but is not numeric, then the system shall reject the input with '<field>: Line number code must be A 4 digit number.' (if no other message is pending) and skip the zero check. (rules ABTP-BR-117)
2. GIVEN A fetched account, no message pending, and phone 2 entered with line number '12AB' WHEN The operator submits the changes THEN The input is rejected with '<field>: Line number code must be A 4 digit number.' for phone 2, and no zero check is made on the line number (ABTP-C10-AC-13; ABTP-BR-117)

### Requirement 9: ABTP-REQ-F-094 (business rule)

**Business need (ABTP-C10-N-06):** The system shall accept a phone number's prefix and line number only when they are numeric and not zero, and otherwise tell the operator '<field>: Prefix code cannot be zero', '<field>: Line number code must be A 4 digit number.' or '<field>: Line number code cannot be zero'.

**As built today:** If the 4-digit line number of a customer phone number is numeric but equals zero, then the system shall reject the input, mark the line number invalid and, if no other message is pending, show '<field name>: Line number code cannot be zero'.

#### Acceptance criteria

1. If the 4-digit line number of a customer phone number is numeric but equals zero, then the system shall reject the input, mark the line number invalid and, if no other message is pending, show '<field name>: Line number code cannot be zero'. (rules ABTP-BR-118)
2. GIVEN Phone Number 2: (212)555-1234 WHEN the account update validation processes these inputs THEN Line number accepted as valid (ABTP-C10-AC-10; ABTP-BR-118)

### Requirement 10: ABTP-REQ-F-095 (business rule)

**Business need (ABTP-C10-N-06):** The system shall accept a phone number's prefix and line number only when they are numeric and not zero, and otherwise tell the operator '<field>: Prefix code cannot be zero', '<field>: Line number code must be A 4 digit number.' or '<field>: Line number code cannot be zero'.

**As built today:** When changes have been entered and a phone number's line number (last 4 digits) is supplied, entirely numeric and not zero, the system shall accept the line number as valid.

#### Acceptance criteria

1. When changes have been entered and a phone number's line number (last 4 digits) is supplied, entirely numeric and not zero, the system shall accept the line number as valid. (rules ABTP-BR-119)
2. GIVEN Phone 2 line number: 0100 WHEN the Customer Phone Validation processes these inputs THEN The line number is accepted. (ABTP-C10-AC-11; ABTP-BR-119)

## Screens and components

### Update account (S-ACCOUNT-EDIT)

Change an account's status, dates, limits and balances and its customer's personal and contact details; every field is checked, the changes are reviewed against the stored values in a dialog, and then saved as one unit.

Prototype: `ui-reference/index.html#/S-ACCOUNT-EDIT`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Fix these fields | message | Error summary at the top of the form after Review: every failing field listed in screen order, each a link that moves focus to the field, first error first; each field also shows its own message beside it |  |  | ABTP-REQ-F-086 |
| SSN | text | Social Security number, one field shown as NNN-NN-NNNN | Each part required, numeric and not zero ('SSN must be supplied.', 'SSN must be all numeric.', 'SSN must not be zero.'); the first 3 digits cannot be 000, 666 or 900-999: 'SSN: should not be 000, 666, or between 900 and 999'. |  | ABTP-REQ-F-090 |
| Date of birth | date | Date of birth (one date input, YYYY-MM-DD) | The same calendar-date checks as Open date, with messages naming Date of Birth (e.g. 'Date of Birth : Year must be supplied.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'). Must be earlier than today, otherwise day, month and year are flagged: the date cannot be in the future. |  |  |
| First name | text | Up to 25 letters | Required: 'First Name must be supplied.' Letters and spaces only: 'First Name can have alphabets only.' |  | ABTP-REQ-F-087 |
| State | select | US state or territory code, chosen from the list (type to jump) | Required: 'State must be supplied.' Letters only: 'State can have alphabets only.' Must be a US state or territory code: 'State: is not a valid state code'. |  | ABTP-REQ-F-089 |
| Phone 1 (optional) | text | One field (nnn) nnn-nnnn | Optional: accepted blank when area code and prefix are empty. Otherwise each part is checked: 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'. The part in error is highlighted. |  | ABTP-REQ-F-091, ABTP-REQ-F-092 |
| Review changes | button | Compares the entries with the stored values; if nothing changed shows 'No change detected with respect to values fetched.'; otherwise checks every field and, when all pass, opens the review dialog |  |  | ABTP-REQ-F-086 |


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
| ABTP-BR-109 | Validate every changed account field | business rule | WHEN the operator changes any value on a fetched account and the change has not yet been validated or confirmed, THE Account Update screen SHALL mark the change as having errors and then validate every field, marking it ready for confirmation only if no field fails. | medium | app/cbl/COACTUPC.cbl:1460-1470, app/cbl/COACTUPC.cbl:1530-1543, app/cbl/COACTUPC.cbl:1545-1556, app/cbl/COACTUPC.cbl:1561-1628 |
| ABTP-BR-110 | Validate every changed account field | business rule | THE Account Update validation SHALL check customer fields at these lengths: FICO score 3 digits, first, middle and last name 25 characters, address line 1 50, state 2, ZIP 5 digits, city 50, country 3 and EFT account 10 digits. | medium | app/cbl/COACTUPC.cbl:1460-1470, app/cbl/COACTUPC.cbl:1530-1543, app/cbl/COACTUPC.cbl:1545-1556, app/cbl/COACTUPC.cbl:1561-1628 |
| ABTP-BR-111 | Validate every changed account field | business rule | WHEN the date of birth passes the calendar date check, THE Account Update validation SHALL also check that it is not in the future; WHEN the FICO score passes the numeric check, THE validation SHALL also check its range. | medium | app/cbl/COACTUPC.cbl:1460-1470, app/cbl/COACTUPC.cbl:1530-1543, app/cbl/COACTUPC.cbl:1545-1556, app/cbl/COACTUPC.cbl:1561-1628 |
| ABTP-BR-112 | Validate every changed account field | business rule | WHEN the state passes the alphabetic check, THE Account Update validation SHALL also check it is a valid US state code, and WHEN both state and ZIP are valid, SHALL check that they agree. | medium | app/cbl/COACTUPC.cbl:1460-1470, app/cbl/COACTUPC.cbl:1530-1543, app/cbl/COACTUPC.cbl:1545-1556, app/cbl/COACTUPC.cbl:1561-1628 |
| ABTP-BR-113 | Validate social security number parts | business rule | IF SSN part 1 is missing, non-numeric, zero, 666 or 900-999, or part 2/part 3 is missing, non-numeric or zero, THEN THE SSN Validation SHALL flag the input as in error | medium | app/cbl/COACTUPC.cbl:2431,2440-2445,2448-2451,2464,2470-2473,2482-2485, app/cbl/COACTUPC.cbl:2431-2491 |
| ABTP-BR-114 | Validate social security number | business rule | WHEN the customer's social security number is validated, THE Social Security Number Validation SHALL require the first three digits to be a non-zero number and, when they are, reject prefixes 000, 666 and 900-999, then require the middle two and last four digits to be non-zero numbers | medium | app/cbl/COACTUPC.cbl:2431,2439-2445,2448-2464,2469-2475,2481-2488, app/cbl/COACTUPC.cbl:2431-2491 |
| ABTP-BR-115 | Reject zero phone prefix | business rule | WHEN the prefix part of a phone number is numeric but zero, THE account update SHALL reject the input with '<field>: Prefix code cannot be zero' (if no other message is pending) and go on to check the line number. | medium | app/cbl/COACTUPC.cbl:2351-2365, app/cbl/COACTUPC.cbl:1640-1644 |
| ABTP-BR-116 | Accept valid phone prefix | business rule | WHEN changes have been entered and a phone number's prefix (middle 3 digits) is supplied, entirely numeric and not zero, THE Customer Phone Validation SHALL accept the prefix as valid. | medium | app/cbl/COACTUPC.cbl:2316-2368, app/cbl/COACTUPC.cbl:1631-1644 |
| ABTP-BR-117 | Reject non-numeric phone line number | business rule | WHEN the line-number part of a phone number is entered but is not numeric, THE account update SHALL reject the input with '<field>: Line number code must be A 4 digit number.' (if no other message is pending) and skip the zero check. | medium | app/cbl/COACTUPC.cbl:2388-2402, app/cbl/COACTUPC.cbl:1632-1645 |
| ABTP-BR-118 | Reject zero phone line number | business rule | WHEN the 4-digit line number of a customer phone number is numeric but equals zero, THE account update validation SHALL reject the input, mark the line number invalid and, if no other message is pending, show '<field name>: Line number code cannot be zero'. | medium | app/cbl/COACTUPC.cbl:2404-2421, app/cbl/COACTUPC.cbl:1632-1646 |
| ABTP-BR-119 | Accept valid phone line number | business rule | WHEN changes have been entered and a phone number's line number (last 4 digits) is supplied, entirely numeric and not zero, THE Customer Phone Validation SHALL accept the line number as valid. | medium | app/cbl/COACTUPC.cbl:2370-2422, app/cbl/COACTUPC.cbl:1631-1644 |

### Worked examples

- ABTP-BR-109: Details fetched = yes; Credit limit = changed from 5000.00 to 6000.00; All other fields = valid → The change is marked ready for confirmation (state 'N')
- ABTP-BR-110: ZIP = 10001 → Checked as a required 5-digit number
- ABTP-BR-110: EFT account = 0123456789 → Checked as a required 10-digit number
- ABTP-BR-111: Date of birth = 1985-02-30 → Calendar check fails; the future-date check is not applied
- ABTP-BR-111: FICO score = ABC → Numeric check fails; the range check is not applied
- ABTP-BR-112: State = N1 → Alphabetic check fails; the state-code and state/ZIP checks are skipped
- ABTP-BR-112: State = NY; ZIP = 10001 → State code and state/ZIP agreement are both checked
- ABTP-BR-114: SSN part 1 = 123; SSN part 2 = 45; SSN part 3 = 6789 → SSN accepted; no SSN error
- ABTP-BR-116: Phone 1 prefix = 555 → The prefix is accepted.
- ABTP-BR-118: Phone Number 2 = (212)555-1234 → Line number accepted as valid
- ABTP-BR-119: Phone 2 line number = 0100 → The line number is accepted.

## Decision tables

#### Phone number prefix and line number checks

| Phone part | Part numeric | Part zero | Validation result | Rule |
|---|---|---|---|---|
| Prefix | Yes | Yes | Reject with '<field>: Prefix code cannot be zero' (if no other message pending); go on to check line number | ABTP-BR-115 |
| Prefix | Yes | No | Accept prefix as valid | ABTP-BR-116 |
| Line number | No | - | Reject with '<field>: Line number code must be A 4 digit number.' (if no other message pending); skip zero check | ABTP-BR-117 |
| Line number | Yes | Yes | Reject, mark line number invalid, show '<field name>: Line number code cannot be zero' (if no other message pending) | ABTP-BR-118 |
| Line number | Yes | No | Accept line number as valid | ABTP-BR-119 |
| Prefix | No | - | **Gap:** No rule says what happens when the phone prefix is entered but not numeric. | |
| Area code | - | - | **Gap:** No rule covers validation of the phone area code. | |
| Prefix or line number not supplied | - | - | **Gap:** No rule says whether a phone part left blank or '*' is accepted or rejected. | |


## Design notes

None.

## Open questions

- SME-061: Where is the complete official list of valid state and ZIP-code-prefix pairs? The old system's check is described as rough and gives only examples. Should the new system keep this check, or use a stricter ZIP-code check instead? (Data governance) On ABTP-BR-113, ABTP-BR-114.
- SME-062: Are customer phone numbers optional? Should a phone number count as 'not supplied' only when all three parts (area code, prefix and line number) are blank? Today, a number with a blank area code and prefix but a filled-in line number is accepted as empty. (Customer data owner) On ABTP-BR-113, ABTP-BR-117, ABTP-BR-115, ABTP-BR-116, ABTP-BR-119, ABTP-BR-118.
- SME-063: Where is the complete official list of valid North American area codes (about 400 codes, from 201 to 989) that phone numbers must be checked against? (Data governance) On ABTP-BR-113, ABTP-BR-117, ABTP-BR-115, ABTP-BR-116, ABTP-BR-119, ABTP-BR-118.
- SME-069: Should the second and third parts of a social security number be checked only when the first part passes its check, or always? (Business analyst) On ABTP-BR-113.
- DEF-109: Is this intended? The check that lets a phone number be left empty tests the area code twice instead of the line number, so a phone with a blank area code and prefix is accepted without the entered line number being checked. (Subject-matter expert) On ABTP-BR-119.
- DEF-119: Confirm this is deliberate: Address line 2 is never validated (a comment marks it optional), and the state-code check is gated on the shared alphabetic flag rather than the state's own saved flag; both behave as intended today. (Subject-matter expert) On ABTP-BR-112.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (13 in all).
