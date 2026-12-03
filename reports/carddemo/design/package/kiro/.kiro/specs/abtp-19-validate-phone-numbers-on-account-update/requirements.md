# Requirements: Validate phone numbers on account update (ABTP-C19)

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
