# Requirements: Validate proposed account and customer changes (ABTP-C10)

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
