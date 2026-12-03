# Validate customer names, address and phone numbers (ABTP-C16)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk medium

## Introduction

Checks the customer's names, address and phone numbers entered on an account update so the customer profile holds usable US contact details. It serves account maintenance operators. It must never save a missing first or last name, an address without line 1, city, a valid US state code or a non-zero numeric ZIP, or a malformed phone line number.

**User story:** As an account maintenance operator, I want the customer's names, address and phone numbers to be checked, so that the customer profile holds usable contact details.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C16-N-01**: The system shall require a first and last name made only of letters and spaces, and allow a blank middle name, rejecting with '<field> must be supplied.', '<field> can have alphabets only.' or 'Middle Name can have alphabets only.' (restates ABTP-REQ-F-133, ABTP-REQ-F-134, ABTP-REQ-F-135)
- **ABTP-C16-N-02**: The system shall require Address Line 1 ('Address Line 1 must be supplied.') and a City of letters and spaces ('City must be supplied.', 'City can have alphabets only.'). (restates ABTP-REQ-F-136, ABTP-REQ-F-139)
- **ABTP-C16-N-03**: The system shall require a State made of letters that is a listed US state or territory code, rejecting with 'State must be supplied.', 'State can have alphabets only.' or 'State: is not a valid state code'. (restates ABTP-REQ-F-137, ABTP-REQ-F-138)
- **ABTP-C16-N-04**: The system shall require the 5-digit ZIP code to be supplied, all numeric and not zero ('Zip must be supplied.', 'Zip must be all numeric.', 'Zip must not be zero.'). (restates ABTP-REQ-F-140)
- **ABTP-C16-N-05**: The system shall treat a phone number with blank area code and prefix as not supplied, and otherwise require a numeric 3-digit prefix and a 4-digit, non-zero line number, with messages naming the phone ('<phone field>: Prefix code must be A 3 digit number.', '<field>: Line number code must be supplied.', '<Phone Number 1 or 2>: Line number code must be A 4 digit number.', '<Phone Number 1 or 2>: Line number code cannot be zero'). (restates ABTP-REQ-F-141, ABTP-REQ-F-142, ABTP-REQ-F-143, ABTP-REQ-F-144)

## Requirements

### Requirement 1: ABTP-REQ-F-133 (business rule)

**Business need (ABTP-C16-N-01):** The system shall require a first and last name made only of letters and spaces, and allow a blank middle name, rejecting with '<field> must be supplied.', '<field> can have alphabets only.' or 'Middle Name can have alphabets only.'

**As built today:** If a customer's first name or last name is blank on an account update, then the system shall reject the input with '<field> must be supplied.' (for example 'First Name must be supplied.').

#### Acceptance criteria

1. If a customer's first name or last name is blank on an account update, then the system shall reject the input with '<field> must be supplied.' (for example 'First Name must be supplied.'). (rules ABTP-BR-157)
2. GIVEN An account update where the customer's First Name is blank and no earlier error WHEN The operator submits the change THEN The input is rejected with 'First Name must be supplied.' (ABTP-C16-AC-11; ABTP-BR-157)

### Requirement 2: ABTP-REQ-F-134 (business rule)

**Business need (ABTP-C16-N-01):** The system shall require a first and last name made only of letters and spaces, and allow a blank middle name, rejecting with '<field> must be supplied.', '<field> can have alphabets only.' or 'Middle Name can have alphabets only.'

**As built today:** If a customer's first or last name contains anything other than letters A-Z, a-z and spaces, then the system shall reject the input with '<field> can have alphabets only.'

#### Acceptance criteria

1. If a customer's first or last name contains anything other than letters A-Z, a-z and spaces, then the system shall reject the input with '<field> can have alphabets only.' (rules ABTP-BR-158)
2. GIVEN First Name: Mary Ann WHEN the Account Update processes these inputs THEN Accepted (ABTP-C16-AC-01; ABTP-BR-158)

### Requirement 3: ABTP-REQ-F-135 (business rule)

**Business need (ABTP-C16-N-01):** The system shall require a first and last name made only of letters and spaces, and allow a blank middle name, rejecting with '<field> must be supplied.', '<field> can have alphabets only.' or 'Middle Name can have alphabets only.'

**As built today:** The system shall accept a blank middle name, and reject a supplied middle name containing anything other than letters and spaces with 'Middle Name can have alphabets only.'

#### Acceptance criteria

1. The system shall accept a blank middle name, and reject a supplied middle name containing anything other than letters and spaces with 'Middle Name can have alphabets only.' (rules ABTP-BR-159)
2. GIVEN Middle Name: (blank) WHEN the Account Update processes these inputs THEN Accepted (ABTP-C16-AC-02; ABTP-BR-159)

### Requirement 4: ABTP-REQ-F-136 (business rule)

**Business need (ABTP-C16-N-02):** The system shall require Address Line 1 ('Address Line 1 must be supplied.') and a City of letters and spaces ('City must be supplied.', 'City can have alphabets only.').

**As built today:** If the user changes an account's details and Address Line 1 is empty or only spaces, then the system shall reject the change with 'Address Line 1 must be supplied.', shown only if no earlier field has already raised a message.

#### Acceptance criteria

1. If the user changes an account's details and Address Line 1 is empty or only spaces, then the system shall reject the change with 'Address Line 1 must be supplied.', shown only if no earlier field has already raised a message. (rules ABTP-BR-160)
2. GIVEN Address Line 1: 12 Main Street WHEN the account update screen processes these inputs THEN Address Line 1 accepted (ABTP-C16-AC-03; ABTP-BR-160)

### Requirement 5: ABTP-REQ-F-137 (business rule)

**Business need (ABTP-C16-N-03):** The system shall require a State made of letters that is a listed US state or territory code, rejecting with 'State must be supplied.', 'State can have alphabets only.' or 'State: is not a valid state code'.

**As built today:** If the State is blank or contains anything other than letters, then the system shall reject the change with 'State must be supplied.' or 'State can have alphabets only.' and not check it against the state code list.

#### Acceptance criteria

1. If the State is blank or contains anything other than letters, then the system shall reject the change with 'State must be supplied.' or 'State can have alphabets only.' and not check it against the state code list. (rules ABTP-BR-161)
2. GIVEN A changed account whose State is 'N1' and no earlier error WHEN The operator submits the change THEN The change is rejected with 'State can have alphabets only.' and the State is not checked against the state code list (ABTP-C16-AC-12; ABTP-BR-161)
3. GIVEN A changed account whose State is blank and no earlier error WHEN The operator submits the change THEN The change is rejected with 'State must be supplied.' (ABTP-C16-AC-13; ABTP-BR-161)

### Requirement 6: ABTP-REQ-F-138 (business rule)

**Business need (ABTP-C16-N-03):** The system shall require a State made of letters that is a listed US state or territory code, rejecting with 'State must be supplied.', 'State can have alphabets only.' or 'State: is not a valid state code'.

**As built today:** If the State contains only letters but is not one of the listed US state or territory codes, then the system shall reject the change with 'State: is not a valid state code'.

#### Acceptance criteria

1. If the State contains only letters but is not one of the listed US state or territory codes, then the system shall reject the change with 'State: is not a valid state code'. (rules ABTP-BR-162)
2. GIVEN State: MO WHEN the account update screen processes these inputs THEN State accepted (ABTP-C16-AC-04; ABTP-BR-162)

### Requirement 7: ABTP-REQ-F-139 (business rule)

**Business need (ABTP-C16-N-02):** The system shall require Address Line 1 ('Address Line 1 must be supplied.') and a City of letters and spaces ('City must be supplied.', 'City can have alphabets only.').

**As built today:** If the City is blank, then the system shall reject the change with 'City must be supplied.', and if it contains anything other than letters and spaces, reject it with 'City can have alphabets only.'

#### Acceptance criteria

1. If the City is blank, then the system shall reject the change with 'City must be supplied.', and if it contains anything other than letters and spaces, reject it with 'City can have alphabets only.' (rules ABTP-BR-163)
2. GIVEN City: Saint Louis WHEN the account update screen processes these inputs THEN City accepted (ABTP-C16-AC-05; ABTP-BR-163)

### Requirement 8: ABTP-REQ-F-140 (business rule)

**Business need (ABTP-C16-N-04):** The system shall require the 5-digit ZIP code to be supplied, all numeric and not zero ('Zip must be supplied.', 'Zip must be all numeric.', 'Zip must not be zero.').

**As built today:** If the first five characters of the ZIP code are blank, not all digits, or all zeros, then the system shall reject the change with 'Zip must be supplied.', 'Zip must be all numeric.' or 'Zip must not be zero.' respectively.

#### Acceptance criteria

1. If the first five characters of the ZIP code are blank, not all digits, or all zeros, then the system shall reject the change with 'Zip must be supplied.', 'Zip must be all numeric.' or 'Zip must not be zero.' respectively. (rules ABTP-BR-164, ABTP-BR-165)
2. GIVEN Zip: 63101 WHEN the account update screen processes these inputs THEN Zip accepted (ABTP-C16-AC-06; ABTP-BR-164)
3. GIVEN First Name: (blank); EFT Account Id: 0000000000 WHEN the account update screen processes these inputs THEN Only the earlier field's message is shown; the EFT Account Id is still marked in error (ABTP-C16-AC-07; ABTP-BR-165)

### Requirement 9: ABTP-REQ-F-141 (business rule)

**Business need (ABTP-C16-N-05):** The system shall treat a phone number with blank area code and prefix as not supplied, and otherwise require a numeric 3-digit prefix and a 4-digit, non-zero line number, with messages naming the phone ('<phone field>: Prefix code must be A 3 digit number.', '<field>: Line number code must be supplied.', '<Phone Number 1 or 2>: Line number code must be A 4 digit number.', '<Phone Number 1 or 2>: Line number code cannot be zero').

**As built today:** When a customer phone number's area code and prefix are both empty (spaces or low-values), the system shall treat the phone number as not supplied and accept it without further checks, whatever the line number holds.

#### Acceptance criteria

1. When a customer phone number's area code and prefix are both empty (spaces or low-values), the system shall treat the phone number as not supplied and accept it without further checks, whatever the line number holds. (rules ABTP-BR-166)
2. GIVEN Phone Number 1: "( ) - " WHEN the account update processes these inputs THEN Accepted as not supplied; no error (ABTP-C16-AC-08; ABTP-BR-166)
3. GIVEN Phone Number 1 area code: blank; Phone Number 1 prefix: blank; Phone Number 1 line number: 1234 WHEN the account update processes these inputs THEN Accepted as not supplied; the line number is not checked (ABTP-C16-AC-09; ABTP-BR-166)

### Requirement 10: ABTP-REQ-F-142 (business rule)

**Business need (ABTP-C16-N-05):** The system shall treat a phone number with blank area code and prefix as not supplied, and otherwise require a numeric 3-digit prefix and a 4-digit, non-zero line number, with messages naming the phone ('<phone field>: Prefix code must be A 3 digit number.', '<field>: Line number code must be supplied.', '<Phone Number 1 or 2>: Line number code must be A 4 digit number.', '<Phone Number 1 or 2>: Line number code cannot be zero').

**As built today:** If a phone number's prefix (middle 3 digits) is entered but is not all numeric, then the system shall flag an input error and, if no other message is already set, show '<phone field>: Prefix code must be A 3 digit number.', then go on to check the line number.

#### Acceptance criteria

1. If a phone number's prefix (middle 3 digits) is entered but is not all numeric, then the system shall flag an input error and, if no other message is already set, show '<phone field>: Prefix code must be A 3 digit number.', then go on to check the line number. (rules ABTP-BR-167)
2. GIVEN Phone Number 2: (212)ABC-1234; Earlier error: First name invalid WHEN the Account Update validation processes these inputs THEN Input error flagged; the earlier first-name message stays (ABTP-C16-AC-10; ABTP-BR-167)

### Requirement 11: ABTP-REQ-F-143 (business rule)

**Business need (ABTP-C16-N-05):** The system shall treat a phone number with blank area code and prefix as not supplied, and otherwise require a numeric 3-digit prefix and a 4-digit, non-zero line number, with messages naming the phone ('<phone field>: Prefix code must be A 3 digit number.', '<field>: Line number code must be supplied.', '<Phone Number 1 or 2>: Line number code must be A 4 digit number.', '<Phone Number 1 or 2>: Line number code cannot be zero').

**As built today:** If a customer phone number (Phone Number 1 or Phone Number 2) is not entirely blank but its 4-digit line number is blank, then the system shall mark the input in error, flag the line number as blank, show '<field>: Line number code must be supplied.' unless an earlier message is pending, and skip the other line-number checks.

#### Acceptance criteria

1. If a customer phone number (Phone Number 1 or Phone Number 2) is not entirely blank but its 4-digit line number is blank, then the system shall mark the input in error, flag the line number as blank, show '<field>: Line number code must be supplied.' unless an earlier message is pending, and skip the other line-number checks. (rules ABTP-BR-168)
2. GIVEN Phone Number 1 has area code 212, prefix 555 and a blank line number, and no earlier error WHEN The operator submits the change THEN The input is in error, the line number is flagged blank, 'Phone Number 1: Line number code must be supplied.' is shown and no other line-number check is made (ABTP-C16-AC-14; ABTP-BR-168)

### Requirement 12: ABTP-REQ-F-144 (business rule)

**Business need (ABTP-C16-N-05):** The system shall treat a phone number with blank area code and prefix as not supplied, and otherwise require a numeric 3-digit prefix and a 4-digit, non-zero line number, with messages naming the phone ('<phone field>: Prefix code must be A 3 digit number.', '<field>: Line number code must be supplied.', '<Phone Number 1 or 2>: Line number code must be A 4 digit number.', '<Phone Number 1 or 2>: Line number code cannot be zero').

**As built today:** If a phone line number is not a 4-digit number, then the system shall reject it with '<Phone Number 1 or 2>: Line number code must be A 4 digit number.', and if it is 0000, reject it with '<Phone Number 1 or 2>: Line number code cannot be zero'.

#### Acceptance criteria

1. If a phone line number is not a 4-digit number, then the system shall reject it with '<Phone Number 1 or 2>: Line number code must be A 4 digit number.', and if it is 0000, reject it with '<Phone Number 1 or 2>: Line number code cannot be zero'. (rules ABTP-BR-169)
2. GIVEN Phone Number 2 has area code 212, prefix 555 and line number '12A4', and no earlier error WHEN The operator submits the change THEN The change is rejected with 'Phone Number 2: Line number code must be A 4 digit number.' (ABTP-C16-AC-15; ABTP-BR-169)
3. GIVEN Phone Number 1 has area code 212, prefix 555 and line number 0000, and no earlier error WHEN The operator submits the change THEN The change is rejected with 'Phone Number 1: Line number code cannot be zero' (ABTP-C16-AC-16; ABTP-BR-169)

## Screens and components

### Update account (S-ACCOUNT-EDIT)

Change an account's status, dates, limits and balances and its customer's personal and contact details; every field is checked, the changes are reviewed against the stored values in a dialog, and then saved as one unit.

Prototype: `ui-reference/index.html#/S-ACCOUNT-EDIT`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| SSN | text | Social Security number, one field shown as NNN-NN-NNNN | Each part required, numeric and not zero ('SSN must be supplied.', 'SSN must be all numeric.', 'SSN must not be zero.'); the first 3 digits cannot be 000, 666 or 900-999: 'SSN: should not be 000, 666, or between 900 and 999'. |  |  |
| First name | text | Up to 25 letters | Required: 'First Name must be supplied.' Letters and spaces only: 'First Name can have alphabets only.' |  | ABTP-REQ-F-133 |
| Middle name (optional) | text | Up to 25 letters | Optional; letters and spaces only: 'Middle Name can have alphabets only.' |  | ABTP-REQ-F-135 |
| Last name | text | Up to 25 letters | Required: 'Last Name must be supplied.' Letters and spaces only: 'Last Name can have alphabets only.' |  | ABTP-REQ-F-133, ABTP-REQ-F-134 |
| Address line 1 | text | Up to 50 characters | Required: 'Address Line 1 must be supplied.' |  | ABTP-REQ-F-136 |
| City | text | Up to 50 letters | Required: 'City must be supplied.' Letters and spaces only: 'City can have alphabets only.' |  | ABTP-REQ-F-139 |
| State | select | US state or territory code, chosen from the list (type to jump) | Required: 'State must be supplied.' Letters only: 'State can have alphabets only.' Must be a US state or territory code: 'State: is not a valid state code'. |  | ABTP-REQ-F-137 |
| ZIP code | text | 5-digit ZIP code | Required: 'Zip must be supplied.' Digits only: 'Zip must be all numeric.' Not zero: 'Zip must not be zero.' The state and the first two ZIP digits must agree, else both are flagged: 'Invalid zip code for state'. |  | ABTP-REQ-F-140 |
| Phone 1 (optional) | text | One field (nnn) nnn-nnnn | Optional: accepted blank when area code and prefix are empty. Otherwise each part is checked: 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'. The part in error is highlighted. |  |  |
| Phone 2 (optional) | text | One field (nnn) nnn-nnnn | The same checks as Phone 1, with messages naming Phone Number 2 (e.g. 'Phone Number 2: Area code must be supplied.'). |  | ABTP-REQ-F-141, ABTP-REQ-F-142 |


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
| ABTP-BR-157 | Require alphabetic-only value | business rule | WHEN a customer's first name or last name is blank on an account update, THE Account Update SHALL reject the input with '<field> must be supplied.' (for example 'First Name must be supplied.'). | high | app/cbl/COACTUPC.cbl:1555-1578, app/cbl/COACTUPC.cbl:1898-1951, app/cbl/COACTUPC.cbl:2012-2056, app/cbl/COACTUPC.cbl:585-592 |
| ABTP-BR-158 | Require alphabetic-only value | business rule | WHEN a customer's first or last name contains anything other than letters A-Z, a-z and spaces, THE Account Update SHALL reject the input with '<field> can have alphabets only.' | high | app/cbl/COACTUPC.cbl:1555-1578, app/cbl/COACTUPC.cbl:1898-1951, app/cbl/COACTUPC.cbl:2012-2056, app/cbl/COACTUPC.cbl:585-592 |
| ABTP-BR-159 | Allow optional alphabetic value | business rule | THE Account Update SHALL accept a blank middle name, and WHEN a middle name is supplied with anything other than letters and spaces, SHALL reject it with 'Middle Name can have alphabets only.' | high | app/cbl/COACTUPC.cbl:1555-1578, app/cbl/COACTUPC.cbl:1898-1951, app/cbl/COACTUPC.cbl:2012-2056, app/cbl/COACTUPC.cbl:585-592 |
| ABTP-BR-160 | Require mandatory field value | business rule | WHEN the user changes an account's details and Address Line 1 is empty or only spaces, THE account update screen SHALL reject the change with 'Address Line 1 must be supplied.' (shown only if no earlier field has already raised a message). | high | app/cbl/COACTUPC.cbl:1584-1630, app/cbl/COACTUPC.cbl:1824-1854, app/cbl/COACTUPC.cbl:1898-1953, app/cbl/COACTUPC.cbl:2109-2178 |
| ABTP-BR-161 | Customer address requirements (US-centric) | business rule | WHEN the State is blank or contains anything other than letters, THE account update screen SHALL reject the change with 'State must be supplied.' or 'State can have alphabets only.' and SHALL NOT check it against the state code list. | high | app/cbl/COACTUPC.cbl:1584-1630, app/cbl/COACTUPC.cbl:1824-1854, app/cbl/COACTUPC.cbl:1898-1953, app/cbl/COACTUPC.cbl:2109-2178 |
| ABTP-BR-162 | Validate US state code | business rule | WHEN the State contains only letters but is not one of the listed US state or territory codes, THE account update screen SHALL reject the change with 'State: is not a valid state code'. | high | app/cbl/COACTUPC.cbl:1584-1630, app/cbl/COACTUPC.cbl:1824-1854, app/cbl/COACTUPC.cbl:1898-1953, app/cbl/COACTUPC.cbl:2109-2178 |
| ABTP-BR-163 | Customer address requirements (US-centric) | business rule | WHEN the City is blank, THE account update screen SHALL reject the change with 'City must be supplied.'; WHEN it contains anything other than letters and spaces, it SHALL reject it with 'City can have alphabets only.' | high | app/cbl/COACTUPC.cbl:1584-1630, app/cbl/COACTUPC.cbl:1824-1854, app/cbl/COACTUPC.cbl:1898-1953, app/cbl/COACTUPC.cbl:2109-2178 |
| ABTP-BR-164 | Customer address requirements (US-centric) | business rule | WHEN the first five characters of the ZIP code are blank, not all digits, or all zeros, THE account update screen SHALL reject the change with 'Zip must be supplied.', 'Zip must be all numeric.' or 'Zip must not be zero.' respectively. | high | app/cbl/COACTUPC.cbl:1584-1630, app/cbl/COACTUPC.cbl:1824-1854, app/cbl/COACTUPC.cbl:1898-1953, app/cbl/COACTUPC.cbl:2109-2178 |
| ABTP-BR-165 | Require non-zero numeric value | business rule | THE account update screen SHALL apply the same blank, all-digits and not-zero checks, in that order and stopping at the first failure, to FICO Score, Zip and each part of the SSN, showing '<field name> must be supplied.', '<field name> must be all numeric.' or '<field name> must not be zero.' only if no earlier message is pending. | high | app/cbl/COACTUPC.cbl:1410-1415, app/cbl/COACTUPC.cbl:1648-1655, app/cbl/COACTUPC.cbl:2109-2178, app/cbl/COACTUPC.cbl:1544-1551 |
| ABTP-BR-166 | Skip validation for blank phone number | business rule | WHEN a customer phone number's area code and prefix are both empty (spaces or low-values), THE account update SHALL treat the phone number as not supplied and accept it without further checks, whatever the line number holds. | high | app/cbl/COACTUPC.cbl:2225-2244, app/cbl/COACTUPC.cbl:2245-2316, app/cbl/COACTUPC.cbl:2317-2367, app/cbl/COACTUPC.cbl:2369-2429 |
| ABTP-BR-167 | Reject non-numeric phone prefix | business rule | WHEN a phone number's prefix (middle 3 digits) is entered but is not all numeric, THE Account Update validation SHALL flag an input error and, if no other message is already set, show '<phone field>: Prefix code must be A 3 digit number.', then go on to check the line number. | medium | app/cbl/COACTUPC.cbl:2316-2349, app/cbl/COACTUPC.cbl:1633-1644 |
| ABTP-BR-168 | Reject missing phone line number | business rule | WHEN a customer phone number (Phone Number 1 or Phone Number 2) is not entirely blank but its 4-digit line number is blank, THE account update SHALL mark the input in error, flag the line number as blank ('B'), show '<field>: Line number code must be supplied.' unless an earlier message is pending, and skip the other line-number checks. | medium | app/cbl/COACTUPC.cbl:2370-2386, app/cbl/COACTUPC.cbl:2232-2245, app/cbl/COACTUPC.cbl:1631-1645, app/cbl/COACTUPC.cbl:101-115 |
| ABTP-BR-169 | Validate phone line number | business rule | WHEN a phone line number is not a 4-digit number, THE account update SHALL reject it with the message '<Phone Number 1 or 2>: Line number code must be A 4 digit number.'; WHEN it is 0000, with '<Phone Number 1 or 2>: Line number code cannot be zero'. | high | app/cbl/COACTUPC.cbl:2225-2244, app/cbl/COACTUPC.cbl:2245-2316, app/cbl/COACTUPC.cbl:2317-2367, app/cbl/COACTUPC.cbl:2369-2429 |

### Worked examples

- ABTP-BR-158: First Name = Mary Ann → Accepted
- ABTP-BR-159: Middle Name = (blank) → Accepted
- ABTP-BR-160: Address Line 1 = 12 Main Street → Address Line 1 accepted
- ABTP-BR-162: State = MO → State accepted
- ABTP-BR-163: City = Saint Louis → City accepted
- ABTP-BR-164: Zip = 63101 → Zip accepted
- ABTP-BR-165: First Name = (blank); EFT Account Id = 0000000000 → Only the earlier field's message is shown; the EFT Account Id is still marked in error
- ABTP-BR-166: Phone Number 1 = ( ) - → Accepted as not supplied; no error
- ABTP-BR-166: Phone Number 1 area code = blank; Phone Number 1 prefix = blank; Phone Number 1 line number = 1234 → Accepted as not supplied; the line number is not checked
- ABTP-BR-167: Phone Number 2 = (212)ABC-1234; Earlier error = First name invalid → Input error flagged; the earlier first-name message stays

## Decision tables

#### Phone number checks (Phone Number 1 and 2)

| Area code and prefix both empty | Prefix all numeric | Line number | Result | Rule |
|---|---|---|---|---|
| Yes | - | any | Not supplied; accept without further checks | ABTP-BR-166 |
| No | No (prefix entered) | any | Input error; '<phone field>: Prefix code must be A 3 digit number.'; go on to check line number | ABTP-BR-167 |
| No | any | blank | Input error; '<field>: Line number code must be supplied.'; skip other line-number checks | ABTP-BR-168 |
| No | any | not a 4-digit number | Reject: '<Phone Number 1 or 2>: Line number code must be A 4 digit number.' | ABTP-BR-169 |
| No | any | 0000 | Reject: '<Phone Number 1 or 2>: Line number code cannot be zero' | ABTP-BR-169 |
| No (area code entered, prefix empty) | - | any | **Gap:** No rule says what happens when only the prefix is empty, or how the area code itself is checked. | |
| No | Yes | valid 4-digit, non-zero | **Gap:** No rule states whether a numeric prefix of 000 or any area code value is accepted. | |

#### State checks

| State blank | State letters only | State in US state or territory code list | Result | Rule |
|---|---|---|---|---|
| Yes | - | not checked | Reject: 'State must be supplied.' | ABTP-BR-161 |
| No | No | not checked | Reject: 'State can have alphabets only.' | ABTP-BR-161 |
| No | Yes | No | Reject: 'State: is not a valid state code' | ABTP-BR-162 |


## Design notes

None.

## Open questions

- SME-061: Where is the complete official list of valid state and ZIP-code-prefix pairs? The old system's check is described as rough and gives only examples. Should the new system keep this check, or use a stricter ZIP-code check instead? (Data governance) On ABTP-BR-158, ABTP-BR-159, ABTP-BR-160, ABTP-BR-162, ABTP-BR-165, ABTP-BR-166, ABTP-BR-169.
- SME-062: Are customer phone numbers optional? Should a phone number count as 'not supplied' only when all three parts (area code, prefix and line number) are blank? Today, a number with a blank area code and prefix but a filled-in line number is accepted as empty. (Customer data owner) On ABTP-BR-167, ABTP-BR-168, ABTP-BR-158, ABTP-BR-159, ABTP-BR-160, ABTP-BR-162, ABTP-BR-165, ABTP-BR-166, ABTP-BR-169.
- SME-063: Where is the complete official list of valid North American area codes (about 400 codes, from 201 to 989) that phone numbers must be checked against? (Data governance) On ABTP-BR-167, ABTP-BR-168, ABTP-BR-158, ABTP-BR-159, ABTP-BR-160, ABTP-BR-162, ABTP-BR-165, ABTP-BR-166, ABTP-BR-169.
- SME-069: Should the second and third parts of a social security number be checked only when the first part passes its check, or always? (Business analyst) On ABTP-BR-158, ABTP-BR-159, ABTP-BR-160, ABTP-BR-162, ABTP-BR-165, ABTP-BR-166, ABTP-BR-169.
- DEF-043: Confirm this is deliberate: City may contain only letters and spaces, so real city names with a period, hyphen or apostrophe (e.g. 'St. Louis', 'Winston-Salem') cannot be saved. (Subject-matter expert) On ABTP-BR-160, ABTP-BR-162, ABTP-BR-164.
- DEF-045: Is this intended? The 'not supplied' test checks the area code twice and never checks the line number for spaces. As a result, a phone number with an empty area code and prefix is accepted as not supplied even when a line number was keyed. The test probably meant to check the line number for spaces or low-values. (Subject-matter expert) On ABTP-BR-166, ABTP-BR-169.
- DEF-121: Is this intended? The 'phone not entered' test checks the area code for spaces where it should check the line number, so a phone with blank area code and prefix but a low-value line number may be treated as not entered; this does not change the prefix check. (Subject-matter expert) On ABTP-BR-167.
- DEF-122: Is this intended? The check that skips an entirely blank phone number tests the area code a second time where it should test the line number. When the area code and prefix are blank but a line number is entered, the phone is accepted as blank and valid, and the line number is not checked. (Subject-matter expert) On ABTP-BR-168.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (16 in all).
