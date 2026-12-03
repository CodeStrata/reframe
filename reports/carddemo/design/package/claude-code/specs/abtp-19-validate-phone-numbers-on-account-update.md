# Validate phone numbers on account update (ABTP-C19)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk medium

## Introduction

Checks the area code, prefix and line number of each customer phone number on an account update, so only well-formed North American numbers are saved. It serves account maintenance operators. It must never accept an area code outside the NANPA general-purpose list, or a missing, non-numeric or zero part.

**User story:** As an account maintenance operator, I want each phone number I enter on account update checked part by part, so that only well-formed North American phone numbers are saved to the customer profile.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C19-N-01**: The system shall check the area code, prefix and line number of Phone Number 1 and Phone Number 2 separately, flag the input in error when any part fails, and show only the first error message. (restates ABTP-REQ-F-157)
- **ABTP-C19-N-02**: The system shall require a supplied phone's area code to be a non-zero 3-digit North American general-purpose area code (201 to 989, as published by NANPA), with '<Phone Number 1 or 2>: Area code must be supplied.', '...Area code must be A 3 digit number.', '...Area code cannot be zero' or '...Not valid North America general purpose area code'. (restates ABTP-REQ-F-158, ABTP-REQ-F-159, ABTP-REQ-F-160, ABTP-REQ-F-161)
- **ABTP-C19-N-03**: The system shall require a supplied phone's prefix to be a non-zero 3-digit number, with '<Phone Number 1 or 2>: Prefix code must be supplied.', '...Prefix code must be A 3 digit number.' or '...Prefix code cannot be zero'. (restates ABTP-REQ-F-162, ABTP-REQ-F-163, ABTP-REQ-F-164)
- **ABTP-C19-N-04**: The system shall require a supplied phone's line number, rejecting a missing one with '<Phone Number 1 or 2>: Line number code must be supplied.' (restates ABTP-REQ-F-165)

## Requirements

### Requirement 1: ABTP-REQ-F-157 (business rule)

**Business need (ABTP-C19-N-01):** The system shall check the area code, prefix and line number of Phone Number 1 and Phone Number 2 separately, flag the input in error when any part fails, and show only the first error message.

**As built today:** The system shall check the area code, prefix and line number of Phone Number 1 and Phone Number 2 separately, mark the input as in error when any part fails, and show only the first error message found on the screen.

#### Acceptance criteria

1. The system shall check the area code, prefix and line number of Phone Number 1 and Phone Number 2 separately, mark the input as in error when any part fails, and show only the first error message found on the screen. (rules ABTP-BR-181)
2. GIVEN Phone Number 1 has area code 'AB1' and Phone Number 2 has prefix 000, and no earlier error WHEN The operator submits the change THEN The input is in error, both failing parts are flagged, and only 'Phone Number 1: Area code must be A 3 digit number.' is shown (ABTP-C19-AC-02; ABTP-BR-181)

### Requirement 2: ABTP-REQ-F-158 (business rule)

**Business need (ABTP-C19-N-02):** The system shall require a supplied phone's area code to be a non-zero 3-digit North American general-purpose area code (201 to 989, as published by NANPA), with '<Phone Number 1 or 2>: Area code must be supplied.', '...Area code must be A 3 digit number.', '...Area code cannot be zero' or '...Not valid North America general purpose area code'.

**As built today:** If a phone number is supplied but its area code is empty, then the system shall reject it with the message '<Phone Number 1 or 2>: Area code must be supplied.' and go on to check the prefix.

#### Acceptance criteria

1. If a phone number is supplied but its area code is empty, then the system shall reject it with the message '<Phone Number 1 or 2>: Area code must be supplied.' and go on to check the prefix. (rules ABTP-BR-182)
2. GIVEN Phone Number 1 has a blank area code, prefix 'AB1' and line number 1234, and no earlier error WHEN The operator submits the change THEN 'Phone Number 1: Area code must be supplied.' is shown and the prefix is still checked and flagged in error (ABTP-C19-AC-03; ABTP-BR-182)

### Requirement 3: ABTP-REQ-F-159 (business rule)

**Business need (ABTP-C19-N-02):** The system shall require a supplied phone's area code to be a non-zero 3-digit North American general-purpose area code (201 to 989, as published by NANPA), with '<Phone Number 1 or 2>: Area code must be supplied.', '...Area code must be A 3 digit number.', '...Area code cannot be zero' or '...Not valid North America general purpose area code'.

**As built today:** If a phone area code is not a 3-digit number, then the system shall reject it with the message '<Phone Number 1 or 2>: Area code must be A 3 digit number.' and go on to check the prefix.

#### Acceptance criteria

1. If a phone area code is not a 3-digit number, then the system shall reject it with the message '<Phone Number 1 or 2>: Area code must be A 3 digit number.' and go on to check the prefix. (rules ABTP-BR-183)
2. GIVEN Phone Number 2 has area code '2A1', prefix 555 and line number 1234, and no earlier error WHEN The operator submits the change THEN 'Phone Number 2: Area code must be A 3 digit number.' is shown and the prefix is still checked (ABTP-C19-AC-04; ABTP-BR-183)

### Requirement 4: ABTP-REQ-F-160 (business rule)

**Business need (ABTP-C19-N-02):** The system shall require a supplied phone's area code to be a non-zero 3-digit North American general-purpose area code (201 to 989, as published by NANPA), with '<Phone Number 1 or 2>: Area code must be supplied.', '...Area code must be A 3 digit number.', '...Area code cannot be zero' or '...Not valid North America general purpose area code'.

**As built today:** If a phone area code is 000, then the system shall reject it with the message '<Phone Number 1 or 2>: Area code cannot be zero' and go on to check the prefix.

#### Acceptance criteria

1. If a phone area code is 000, then the system shall reject it with the message '<Phone Number 1 or 2>: Area code cannot be zero' and go on to check the prefix. (rules ABTP-BR-184)
2. GIVEN Phone Number 1 has area code 000, prefix 'X55' and line number 1234, and no earlier error WHEN The operator submits the change THEN 'Phone Number 1: Area code cannot be zero' is shown and the prefix is also flagged in error (ABTP-C19-AC-05; ABTP-BR-184)

### Requirement 5: ABTP-REQ-F-161 (business rule)

**Business need (ABTP-C19-N-02):** The system shall require a supplied phone's area code to be a non-zero 3-digit North American general-purpose area code (201 to 989, as published by NANPA), with '<Phone Number 1 or 2>: Area code must be supplied.', '...Area code must be A 3 digit number.', '...Area code cannot be zero' or '...Not valid North America general purpose area code'.

**As built today:** If a phone area code is not in the list of North American general-purpose area codes (201 to 989, as published by NANPA), then the system shall reject it with the message '<Phone Number 1 or 2>: Not valid North America general purpose area code'.

#### Acceptance criteria

1. If a phone area code is not in the list of North American general-purpose area codes (201 to 989, as published by NANPA), then the system shall reject it with the message '<Phone Number 1 or 2>: Not valid North America general purpose area code'. (rules ABTP-BR-185)
2. GIVEN Phone Number 1: 212-555-1234 WHEN the account update processes these inputs THEN Area code accepted (ABTP-C19-AC-01; ABTP-BR-185)

### Requirement 6: ABTP-REQ-F-162 (business rule)

**Business need (ABTP-C19-N-03):** The system shall require a supplied phone's prefix to be a non-zero 3-digit number, with '<Phone Number 1 or 2>: Prefix code must be supplied.', '...Prefix code must be A 3 digit number.' or '...Prefix code cannot be zero'.

**As built today:** If a phone prefix is empty, then the system shall reject it with the message '<Phone Number 1 or 2>: Prefix code must be supplied.' and go on to check the line number.

#### Acceptance criteria

1. If a phone prefix is empty, then the system shall reject it with the message '<Phone Number 1 or 2>: Prefix code must be supplied.' and go on to check the line number. (rules ABTP-BR-186)
2. GIVEN Phone Number 1 has area code 212, a blank prefix and line number '12A4', and no earlier error WHEN The operator submits the change THEN 'Phone Number 1: Prefix code must be supplied.' is shown and the line number is still checked and flagged in error (ABTP-C19-AC-06; ABTP-BR-186)

### Requirement 7: ABTP-REQ-F-163 (business rule)

**Business need (ABTP-C19-N-03):** The system shall require a supplied phone's prefix to be a non-zero 3-digit number, with '<Phone Number 1 or 2>: Prefix code must be supplied.', '...Prefix code must be A 3 digit number.' or '...Prefix code cannot be zero'.

**As built today:** If a phone prefix is not a 3-digit number, then the system shall reject it with the message '<Phone Number 1 or 2>: Prefix code must be A 3 digit number.'.

#### Acceptance criteria

1. If a phone prefix is not a 3-digit number, then the system shall reject it with the message '<Phone Number 1 or 2>: Prefix code must be A 3 digit number.'. (rules ABTP-BR-187)
2. GIVEN Phone Number 2 has area code 212, prefix '5X5' and line number 1234, and no earlier error WHEN The operator submits the change THEN The change is rejected with 'Phone Number 2: Prefix code must be A 3 digit number.' (ABTP-C19-AC-07; ABTP-BR-187)

### Requirement 8: ABTP-REQ-F-164 (business rule)

**Business need (ABTP-C19-N-03):** The system shall require a supplied phone's prefix to be a non-zero 3-digit number, with '<Phone Number 1 or 2>: Prefix code must be supplied.', '...Prefix code must be A 3 digit number.' or '...Prefix code cannot be zero'.

**As built today:** If a phone prefix is 000, then the system shall reject it with the message '<Phone Number 1 or 2>: Prefix code cannot be zero'.

#### Acceptance criteria

1. If a phone prefix is 000, then the system shall reject it with the message '<Phone Number 1 or 2>: Prefix code cannot be zero'. (rules ABTP-BR-187)
2. GIVEN Phone Number 1 has area code 212, prefix 000 and line number 1234, and no earlier error WHEN The operator submits the change THEN The change is rejected with 'Phone Number 1: Prefix code cannot be zero' (ABTP-C19-AC-08; ABTP-BR-187)

### Requirement 9: ABTP-REQ-F-165 (business rule)

**Business need (ABTP-C19-N-04):** The system shall require a supplied phone's line number, rejecting a missing one with '<Phone Number 1 or 2>: Line number code must be supplied.'

**As built today:** If a phone line number is empty, then the system shall reject it with the message '<Phone Number 1 or 2>: Line number code must be supplied.'.

#### Acceptance criteria

1. If a phone line number is empty, then the system shall reject it with the message '<Phone Number 1 or 2>: Line number code must be supplied.'. (rules ABTP-BR-188)
2. GIVEN Phone Number 2 has area code 212, prefix 555 and an empty line number, and no earlier error WHEN The operator submits the change THEN The change is rejected with 'Phone Number 2: Line number code must be supplied.' (ABTP-C19-AC-09; ABTP-BR-188)

## Screens and components

### Update account (S-ACCOUNT-EDIT)

Change an account's status, dates, limits and balances and its customer's personal and contact details; every field is checked, the changes are reviewed against the stored values in a dialog, and then saved as one unit.

Prototype: `ui-reference/index.html#/S-ACCOUNT-EDIT`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Phone 1 (optional) | text | One field (nnn) nnn-nnnn | Optional: accepted blank when area code and prefix are empty. Otherwise each part is checked: 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'. The part in error is highlighted. |  |  |
| Phone 2 (optional) | text | One field (nnn) nnn-nnnn | The same checks as Phone 1, with messages naming Phone Number 2 (e.g. 'Phone Number 2: Area code must be supplied.'). |  |  |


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
| ABTP-BR-181 | Validate phone area code | business rule | THE account update SHALL check the area code, prefix and line number of Phone Number 1 and Phone Number 2 separately, mark the input as in error when any part fails, and show only the first error message found on the screen. | high | app/cbl/COACTUPC.cbl:2225-2244, app/cbl/COACTUPC.cbl:2245-2316, app/cbl/COACTUPC.cbl:2317-2367, app/cbl/COACTUPC.cbl:2369-2429 |
| ABTP-BR-182 | Reject missing phone area code | business rule | WHEN a phone number is supplied but its area code is empty, THE account update SHALL reject it with the message '<Phone Number 1 or 2>: Area code must be supplied.' and go on to check the prefix. | high | app/cbl/COACTUPC.cbl:2225-2244, app/cbl/COACTUPC.cbl:2245-2316, app/cbl/COACTUPC.cbl:2317-2367, app/cbl/COACTUPC.cbl:2369-2429 |
| ABTP-BR-183 | Reject non-numeric phone area code | business rule | WHEN a phone area code is not a 3-digit number, THE account update SHALL reject it with the message '<Phone Number 1 or 2>: Area code must be A 3 digit number.' and go on to check the prefix. | high | app/cbl/COACTUPC.cbl:2225-2244, app/cbl/COACTUPC.cbl:2245-2316, app/cbl/COACTUPC.cbl:2317-2367, app/cbl/COACTUPC.cbl:2369-2429 |
| ABTP-BR-184 | Reject zero phone area code | business rule | WHEN a phone area code is 000, THE account update SHALL reject it with the message '<Phone Number 1 or 2>: Area code cannot be zero' and go on to check the prefix. | high | app/cbl/COACTUPC.cbl:2225-2244, app/cbl/COACTUPC.cbl:2245-2316, app/cbl/COACTUPC.cbl:2317-2367, app/cbl/COACTUPC.cbl:2369-2429 |
| ABTP-BR-185 | Require recognised North America area code | business rule | WHEN a phone area code is not in the list of North American general-purpose area codes (201 to 989, as published by NANPA), THE account update SHALL reject it with the message '<Phone Number 1 or 2>: Not valid North America general purpose area code'. | high | app/cbl/COACTUPC.cbl:2225-2244, app/cbl/COACTUPC.cbl:2245-2316, app/cbl/COACTUPC.cbl:2317-2367, app/cbl/COACTUPC.cbl:2369-2429 |
| ABTP-BR-186 | Reject missing phone prefix | business rule | WHEN a phone prefix is empty, THE account update SHALL reject it with the message '<Phone Number 1 or 2>: Prefix code must be supplied.' and go on to check the line number. | high | app/cbl/COACTUPC.cbl:2225-2244, app/cbl/COACTUPC.cbl:2245-2316, app/cbl/COACTUPC.cbl:2317-2367, app/cbl/COACTUPC.cbl:2369-2429 |
| ABTP-BR-187 | Validate phone prefix | business rule | WHEN a phone prefix is not a 3-digit number, THE account update SHALL reject it with the message '<Phone Number 1 or 2>: Prefix code must be A 3 digit number.'; WHEN it is 000, with '<Phone Number 1 or 2>: Prefix code cannot be zero'. | high | app/cbl/COACTUPC.cbl:2225-2244, app/cbl/COACTUPC.cbl:2245-2316, app/cbl/COACTUPC.cbl:2317-2367, app/cbl/COACTUPC.cbl:2369-2429 |
| ABTP-BR-188 | Validate phone line number | business rule | WHEN a phone line number is empty, THE account update SHALL reject it with the message '<Phone Number 1 or 2>: Line number code must be supplied.' | high | app/cbl/COACTUPC.cbl:2225-2244, app/cbl/COACTUPC.cbl:2245-2316, app/cbl/COACTUPC.cbl:2317-2367, app/cbl/COACTUPC.cbl:2369-2429 |

### Worked examples

- ABTP-BR-185: Phone Number 1 = 212-555-1234 → Area code accepted

## Decision tables

#### Phone number part checks

| Phone part | Value entered | Result and message | Rule |
|---|---|---|---|
| Area code | Empty (phone number supplied) | Reject: '<Phone Number 1 or 2>: Area code must be supplied.'; go on to check prefix | ABTP-BR-182 |
| Area code | Not a 3-digit number | Reject: '<Phone Number 1 or 2>: Area code must be A 3 digit number.'; go on to check prefix | ABTP-BR-183 |
| Area code | 000 | Reject: '<Phone Number 1 or 2>: Area code cannot be zero'; go on to check prefix | ABTP-BR-184 |
| Area code | Not in NANPA general-purpose list (201 to 989) | Reject: '<Phone Number 1 or 2>: Not valid North America general purpose area code' | ABTP-BR-185 |
| Prefix | Empty | Reject: '<Phone Number 1 or 2>: Prefix code must be supplied.'; go on to check line number | ABTP-BR-186 |
| Prefix | Not a 3-digit number | Reject: '<Phone Number 1 or 2>: Prefix code must be A 3 digit number.' | ABTP-BR-187 |
| Prefix | 000 | Reject: '<Phone Number 1 or 2>: Prefix code cannot be zero' | ABTP-BR-187 |
| Line number | Empty | Reject: '<Phone Number 1 or 2>: Line number code must be supplied.' | ABTP-BR-188 |
| Line number | Not numeric or wrong length | **Gap:** No rule says whether a non-numeric or short line number is rejected or with what message. | |
| Line number | All zeros | **Gap:** No rule says whether a zero line number is rejected. | |
| Any part | Whole phone number left empty | **Gap:** R2 applies only when a phone number is supplied; no rule says whether an entirely empty phone number is allowed. | |


## Design notes

None.

## Open questions

- SME-061: Where is the complete official list of valid state and ZIP-code-prefix pairs? The old system's check is described as rough and gives only examples. Should the new system keep this check, or use a stricter ZIP-code check instead? (Data governance) On ABTP-BR-185, ABTP-BR-187, ABTP-BR-188.
- SME-062: Are customer phone numbers optional? Should a phone number count as 'not supplied' only when all three parts (area code, prefix and line number) are blank? Today, a number with a blank area code and prefix but a filled-in line number is accepted as empty. (Customer data owner) On ABTP-BR-182, ABTP-BR-183, ABTP-BR-184, ABTP-BR-185, ABTP-BR-186, ABTP-BR-187, ABTP-BR-188.
- SME-063: Where is the complete official list of valid North American area codes (about 400 codes, from 201 to 989) that phone numbers must be checked against? (Data governance) On ABTP-BR-182, ABTP-BR-183, ABTP-BR-184, ABTP-BR-185, ABTP-BR-186, ABTP-BR-187, ABTP-BR-188.
- SME-069: Should the second and third parts of a social security number be checked only when the first part passes its check, or always? (Business analyst) On ABTP-BR-185, ABTP-BR-187, ABTP-BR-188.
- DEF-045: Is this intended? The 'not supplied' test checks the area code twice and never checks the line number for spaces. As a result, a phone number with an empty area code and prefix is accepted as not supplied even when a line number was keyed. The test probably meant to check the line number for spaces or low-values. (Subject-matter expert) On ABTP-BR-182, ABTP-BR-183, ABTP-BR-184, ABTP-BR-185, ABTP-BR-186, ABTP-BR-187, ABTP-BR-188.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).
