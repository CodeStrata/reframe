# Feature specification: Validate proposed account and customer changes

**Feature:** ABTP-C10 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C10)

As an account maintenance operator, I want every changed field checked before the change can be confirmed, so that only valid customer and account data is saved.

Every change the operator proposes to an account or customer is checked before it can be confirmed: lengths, numbers, dates, SSN, FICO range, state and ZIP, and phone numbers. It serves account maintenance operators and protects the quality of customer and account data. It must never offer a change for confirmation while any field fails a check.

**Acceptance scenarios:**

1. **Given** Details fetched: yes; Credit limit: changed from 5000.00 to 6000.00; All other fields: valid, **when** the Account Update screen processes these inputs, **then** The change is marked ready for confirmation (state 'N') (ABTP-C10-AC-01)
2. **Given** ZIP: 10001, **when** the Account Update validation processes these inputs, **then** Checked as a required 5-digit number (ABTP-C10-AC-02)
3. **Given** EFT account: 0123456789, **when** the Account Update validation processes these inputs, **then** Checked as a required 10-digit number (ABTP-C10-AC-03)
4. **Given** Date of birth: 1985-02-30, **when** the Account Update validation processes these inputs, **then** Calendar check fails; the future-date check is not applied (ABTP-C10-AC-04)
5. **Given** FICO score: ABC, **when** the Account Update validation processes these inputs, **then** Numeric check fails; the range check is not applied (ABTP-C10-AC-05)
6. **Given** State: N1, **when** the Account Update validation processes these inputs, **then** Alphabetic check fails; the state-code and state/ZIP checks are skipped (ABTP-C10-AC-06)
7. **Given** State: NY; ZIP: 10001, **when** the Account Update validation processes these inputs, **then** State code and state/ZIP agreement are both checked (ABTP-C10-AC-07)
8. **Given** SSN part 1: 123; SSN part 2: 45; SSN part 3: 6789, **when** the Social Security Number Validation processes these inputs, **then** SSN accepted; no SSN error (ABTP-C10-AC-08)
9. **Given** Phone 1 prefix: 555, **when** the Customer Phone Validation processes these inputs, **then** The prefix is accepted. (ABTP-C10-AC-09)
10. **Given** Phone Number 2: (212)555-1234, **when** the account update validation processes these inputs, **then** Line number accepted as valid (ABTP-C10-AC-10)
11. **Given** Phone 2 line number: 0100, **when** the Customer Phone Validation processes these inputs, **then** The line number is accepted. (ABTP-C10-AC-11)
12. **Given** A fetched account, no message pending, and phone 1 entered with prefix '000' and line number '12AB', **when** The operator submits the changes, **then** The input is rejected with '<field>: Prefix code cannot be zero' for phone 1, and the line number is still checked (ABTP-C10-AC-12)
13. **Given** A fetched account, no message pending, and phone 2 entered with line number '12AB', **when** The operator submits the changes, **then** The input is rejected with '<field>: Line number code must be A 4 digit number.' for phone 2, and no zero check is made on the line number (ABTP-C10-AC-13)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C10-N-01**: The system shall check every field of a proposed change and offer the change for confirmation only when no field fails. (restates ABTP-REQ-F-086)
- **ABTP-C10-N-02**: The system shall accept customer fields only within their lengths: FICO score 3 digits; first, middle and last name 25 characters; address line 1 50; state 2; ZIP 5 digits; city 50; country 3; and EFT account 10 digits. (restates ABTP-REQ-F-087)
- **ABTP-C10-N-03**: The system shall accept a date of birth only if it is a real calendar date that is not in the future, and a FICO score only if it is numeric and within range. (restates ABTP-REQ-F-088)
- **ABTP-C10-N-04**: The system shall accept a state only if it is a valid US state code that agrees with the ZIP code. (restates ABTP-REQ-F-089)
- **ABTP-C10-N-05**: The system shall refuse a social security number whose first three digits are missing, non-numeric, zero, 000, 666 or 900-999, or whose middle two or last four digits are missing, non-numeric or zero. (restates ABTP-REQ-F-090)
- **ABTP-C10-N-06**: The system shall accept a phone number's prefix and line number only when they are numeric and not zero, and otherwise tell the operator '<field>: Prefix code cannot be zero', '<field>: Line number code must be A 4 digit number.' or '<field>: Line number code cannot be zero'. (restates ABTP-REQ-F-091, ABTP-REQ-F-092, ABTP-REQ-F-093, ABTP-REQ-F-094, ABTP-REQ-F-095)

## Requirements

### Functional requirements

- **ABTP-REQ-F-086** (business rule): The system shall check every field of a proposed change and offer the change for confirmation only when no field fails. *As built today:* When the operator changes any value on a fetched account and the change has not yet been validated or confirmed, the system shall mark the change as having errors, then validate every field, and mark it ready for confirmation only if no field fails. Rules: ABTP-BR-109.
- **ABTP-REQ-F-087** (business rule): The system shall accept customer fields only within their lengths: FICO score 3 digits; first, middle and last name 25 characters; address line 1 50; state 2; ZIP 5 digits; city 50; country 3; and EFT account 10 digits. *As built today:* The system shall check customer fields at these lengths: FICO score 3 digits, first, middle and last name 25 characters, address line 1 50, state 2, ZIP 5 digits, city 50, country 3 and EFT account 10 digits. Rules: ABTP-BR-110.
- **ABTP-REQ-F-088** (business rule): The system shall accept a date of birth only if it is a real calendar date that is not in the future, and a FICO score only if it is numeric and within range. *As built today:* When the date of birth passes the calendar date check, the system shall also check that it is not in the future, and when the FICO score passes the numeric check, the system shall also check its range. Rules: ABTP-BR-111.
- **ABTP-REQ-F-089** (business rule): The system shall accept a state only if it is a valid US state code that agrees with the ZIP code. *As built today:* When the state passes the alphabetic check, the system shall also check it is a valid US state code, and when both state and ZIP are valid, the system shall check that they agree. Rules: ABTP-BR-112.
- **ABTP-REQ-F-090** (business rule): The system shall refuse a social security number whose first three digits are missing, non-numeric, zero, 000, 666 or 900-999, or whose middle two or last four digits are missing, non-numeric or zero. *As built today:* If the first three digits of the social security number are missing, non-numeric, zero, 000, 666 or 900-999, or the middle two or last four digits are missing, non-numeric or zero, then the system shall flag the social security number as in error. Rules: ABTP-BR-113, ABTP-BR-114.
- **ABTP-REQ-F-091** (business rule): The system shall accept a phone number's prefix and line number only when they are numeric and not zero, and otherwise tell the operator '<field>: Prefix code cannot be zero', '<field>: Line number code must be A 4 digit number.' or '<field>: Line number code cannot be zero'. *As built today:* If the prefix part of a phone number is numeric but zero, then the system shall reject the input with '<field>: Prefix code cannot be zero' (if no other message is pending) and go on to check the line number. Rules: ABTP-BR-115.
- **ABTP-REQ-F-092** (business rule): The system shall accept a phone number's prefix and line number only when they are numeric and not zero, and otherwise tell the operator '<field>: Prefix code cannot be zero', '<field>: Line number code must be A 4 digit number.' or '<field>: Line number code cannot be zero'. *As built today:* When changes have been entered and a phone number's prefix (middle 3 digits) is supplied, entirely numeric and not zero, the system shall accept the prefix as valid. Rules: ABTP-BR-116.
- **ABTP-REQ-F-093** (business rule): The system shall accept a phone number's prefix and line number only when they are numeric and not zero, and otherwise tell the operator '<field>: Prefix code cannot be zero', '<field>: Line number code must be A 4 digit number.' or '<field>: Line number code cannot be zero'. *As built today:* If the line-number part of a phone number is entered but is not numeric, then the system shall reject the input with '<field>: Line number code must be A 4 digit number.' (if no other message is pending) and skip the zero check. Rules: ABTP-BR-117.
- **ABTP-REQ-F-094** (business rule): The system shall accept a phone number's prefix and line number only when they are numeric and not zero, and otherwise tell the operator '<field>: Prefix code cannot be zero', '<field>: Line number code must be A 4 digit number.' or '<field>: Line number code cannot be zero'. *As built today:* If the 4-digit line number of a customer phone number is numeric but equals zero, then the system shall reject the input, mark the line number invalid and, if no other message is pending, show '<field name>: Line number code cannot be zero'. Rules: ABTP-BR-118.
- **ABTP-REQ-F-095** (business rule): The system shall accept a phone number's prefix and line number only when they are numeric and not zero, and otherwise tell the operator '<field>: Prefix code cannot be zero', '<field>: Line number code must be A 4 digit number.' or '<field>: Line number code cannot be zero'. *As built today:* When changes have been entered and a phone number's line number (last 4 digits) is supplied, entirely numeric and not zero, the system shall accept the line number as valid. Rules: ABTP-BR-119.

### Business rules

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

### Key entities

- CSMSG02Y (file record)
- CVACT01Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSLKPCDY (working storage)
- CSMSG01Y (working storage)
- CSSETATY (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CSUTLDPY (working storage)
- CSUTLDWY (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-061: Where is the complete official list of valid state and ZIP-code-prefix pairs? The old system's check is described as rough and gives only examples. Should the new system keep this check, or use a stricter ZIP-code check instead? (Data governance) On ABTP-BR-113, ABTP-BR-114.
- SME-062: Are customer phone numbers optional? Should a phone number count as 'not supplied' only when all three parts (area code, prefix and line number) are blank? Today, a number with a blank area code and prefix but a filled-in line number is accepted as empty. (Customer data owner) On ABTP-BR-113, ABTP-BR-117, ABTP-BR-115, ABTP-BR-116, ABTP-BR-119, ABTP-BR-118.
- SME-063: Where is the complete official list of valid North American area codes (about 400 codes, from 201 to 989) that phone numbers must be checked against? (Data governance) On ABTP-BR-113, ABTP-BR-117, ABTP-BR-115, ABTP-BR-116, ABTP-BR-119, ABTP-BR-118.
- SME-069: Should the second and third parts of a social security number be checked only when the first part passes its check, or always? (Business analyst) On ABTP-BR-113.
- DEF-109: Is this intended? The check that lets a phone number be left empty tests the area code twice instead of the line number, so a phone with a blank area code and prefix is accepted without the entered line number being checked. (Subject-matter expert) On ABTP-BR-119.
- DEF-119: Confirm this is deliberate: Address line 2 is never validated (a comment marks it optional), and the state-code check is gated on the shared alphabetic flag rather than the state's own saved flag; both behave as intended today. (Subject-matter expert) On ABTP-BR-112.

### Decision table gaps

- Phone number prefix and line number checks: No rule says what happens when the phone prefix is entered but not numeric.
- Phone number prefix and line number checks: No rule covers validation of the phone area code.
- Phone number prefix and line number checks: No rule says whether a phone part left blank or '*' is accepted or rejected.
