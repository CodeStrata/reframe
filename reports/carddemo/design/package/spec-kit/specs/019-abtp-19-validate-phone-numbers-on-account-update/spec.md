# Feature specification: Validate phone numbers on account update

**Feature:** ABTP-C19 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C19)

As an account maintenance operator, I want each phone number I enter on account update checked part by part, so that only well-formed North American phone numbers are saved to the customer profile.

Checks the area code, prefix and line number of each customer phone number on an account update, so only well-formed North American numbers are saved. It serves account maintenance operators. It must never accept an area code outside the NANPA general-purpose list, or a missing, non-numeric or zero part.

**Acceptance scenarios:**

1. **Given** Phone Number 1: 212-555-1234, **when** the account update processes these inputs, **then** Area code accepted (ABTP-C19-AC-01)
2. **Given** Phone Number 1 has area code 'AB1' and Phone Number 2 has prefix 000, and no earlier error, **when** The operator submits the change, **then** The input is in error, both failing parts are flagged, and only 'Phone Number 1: Area code must be A 3 digit number.' is shown (ABTP-C19-AC-02)
3. **Given** Phone Number 1 has a blank area code, prefix 'AB1' and line number 1234, and no earlier error, **when** The operator submits the change, **then** 'Phone Number 1: Area code must be supplied.' is shown and the prefix is still checked and flagged in error (ABTP-C19-AC-03)
4. **Given** Phone Number 2 has area code '2A1', prefix 555 and line number 1234, and no earlier error, **when** The operator submits the change, **then** 'Phone Number 2: Area code must be A 3 digit number.' is shown and the prefix is still checked (ABTP-C19-AC-04)
5. **Given** Phone Number 1 has area code 000, prefix 'X55' and line number 1234, and no earlier error, **when** The operator submits the change, **then** 'Phone Number 1: Area code cannot be zero' is shown and the prefix is also flagged in error (ABTP-C19-AC-05)
6. **Given** Phone Number 1 has area code 212, a blank prefix and line number '12A4', and no earlier error, **when** The operator submits the change, **then** 'Phone Number 1: Prefix code must be supplied.' is shown and the line number is still checked and flagged in error (ABTP-C19-AC-06)
7. **Given** Phone Number 2 has area code 212, prefix '5X5' and line number 1234, and no earlier error, **when** The operator submits the change, **then** The change is rejected with 'Phone Number 2: Prefix code must be A 3 digit number.' (ABTP-C19-AC-07)
8. **Given** Phone Number 1 has area code 212, prefix 000 and line number 1234, and no earlier error, **when** The operator submits the change, **then** The change is rejected with 'Phone Number 1: Prefix code cannot be zero' (ABTP-C19-AC-08)
9. **Given** Phone Number 2 has area code 212, prefix 555 and an empty line number, and no earlier error, **when** The operator submits the change, **then** The change is rejected with 'Phone Number 2: Line number code must be supplied.' (ABTP-C19-AC-09)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C19-N-01**: The system shall check the area code, prefix and line number of Phone Number 1 and Phone Number 2 separately, flag the input in error when any part fails, and show only the first error message. (restates ABTP-REQ-F-157)
- **ABTP-C19-N-02**: The system shall require a supplied phone's area code to be a non-zero 3-digit North American general-purpose area code (201 to 989, as published by NANPA), with '<Phone Number 1 or 2>: Area code must be supplied.', '...Area code must be A 3 digit number.', '...Area code cannot be zero' or '...Not valid North America general purpose area code'. (restates ABTP-REQ-F-158, ABTP-REQ-F-159, ABTP-REQ-F-160, ABTP-REQ-F-161)
- **ABTP-C19-N-03**: The system shall require a supplied phone's prefix to be a non-zero 3-digit number, with '<Phone Number 1 or 2>: Prefix code must be supplied.', '...Prefix code must be A 3 digit number.' or '...Prefix code cannot be zero'. (restates ABTP-REQ-F-162, ABTP-REQ-F-163, ABTP-REQ-F-164)
- **ABTP-C19-N-04**: The system shall require a supplied phone's line number, rejecting a missing one with '<Phone Number 1 or 2>: Line number code must be supplied.' (restates ABTP-REQ-F-165)

## Requirements

### Functional requirements

- **ABTP-REQ-F-157** (business rule): The system shall check the area code, prefix and line number of Phone Number 1 and Phone Number 2 separately, flag the input in error when any part fails, and show only the first error message. *As built today:* The system shall check the area code, prefix and line number of Phone Number 1 and Phone Number 2 separately, mark the input as in error when any part fails, and show only the first error message found on the screen. Rules: ABTP-BR-181.
- **ABTP-REQ-F-158** (business rule): The system shall require a supplied phone's area code to be a non-zero 3-digit North American general-purpose area code (201 to 989, as published by NANPA), with '<Phone Number 1 or 2>: Area code must be supplied.', '...Area code must be A 3 digit number.', '...Area code cannot be zero' or '...Not valid North America general purpose area code'. *As built today:* If a phone number is supplied but its area code is empty, then the system shall reject it with the message '<Phone Number 1 or 2>: Area code must be supplied.' and go on to check the prefix. Rules: ABTP-BR-182.
- **ABTP-REQ-F-159** (business rule): The system shall require a supplied phone's area code to be a non-zero 3-digit North American general-purpose area code (201 to 989, as published by NANPA), with '<Phone Number 1 or 2>: Area code must be supplied.', '...Area code must be A 3 digit number.', '...Area code cannot be zero' or '...Not valid North America general purpose area code'. *As built today:* If a phone area code is not a 3-digit number, then the system shall reject it with the message '<Phone Number 1 or 2>: Area code must be A 3 digit number.' and go on to check the prefix. Rules: ABTP-BR-183.
- **ABTP-REQ-F-160** (business rule): The system shall require a supplied phone's area code to be a non-zero 3-digit North American general-purpose area code (201 to 989, as published by NANPA), with '<Phone Number 1 or 2>: Area code must be supplied.', '...Area code must be A 3 digit number.', '...Area code cannot be zero' or '...Not valid North America general purpose area code'. *As built today:* If a phone area code is 000, then the system shall reject it with the message '<Phone Number 1 or 2>: Area code cannot be zero' and go on to check the prefix. Rules: ABTP-BR-184.
- **ABTP-REQ-F-161** (business rule): The system shall require a supplied phone's area code to be a non-zero 3-digit North American general-purpose area code (201 to 989, as published by NANPA), with '<Phone Number 1 or 2>: Area code must be supplied.', '...Area code must be A 3 digit number.', '...Area code cannot be zero' or '...Not valid North America general purpose area code'. *As built today:* If a phone area code is not in the list of North American general-purpose area codes (201 to 989, as published by NANPA), then the system shall reject it with the message '<Phone Number 1 or 2>: Not valid North America general purpose area code'. Rules: ABTP-BR-185.
- **ABTP-REQ-F-162** (business rule): The system shall require a supplied phone's prefix to be a non-zero 3-digit number, with '<Phone Number 1 or 2>: Prefix code must be supplied.', '...Prefix code must be A 3 digit number.' or '...Prefix code cannot be zero'. *As built today:* If a phone prefix is empty, then the system shall reject it with the message '<Phone Number 1 or 2>: Prefix code must be supplied.' and go on to check the line number. Rules: ABTP-BR-186.
- **ABTP-REQ-F-163** (business rule): The system shall require a supplied phone's prefix to be a non-zero 3-digit number, with '<Phone Number 1 or 2>: Prefix code must be supplied.', '...Prefix code must be A 3 digit number.' or '...Prefix code cannot be zero'. *As built today:* If a phone prefix is not a 3-digit number, then the system shall reject it with the message '<Phone Number 1 or 2>: Prefix code must be A 3 digit number.'. Rules: ABTP-BR-187.
- **ABTP-REQ-F-164** (business rule): The system shall require a supplied phone's prefix to be a non-zero 3-digit number, with '<Phone Number 1 or 2>: Prefix code must be supplied.', '...Prefix code must be A 3 digit number.' or '...Prefix code cannot be zero'. *As built today:* If a phone prefix is 000, then the system shall reject it with the message '<Phone Number 1 or 2>: Prefix code cannot be zero'. Rules: ABTP-BR-187.
- **ABTP-REQ-F-165** (business rule): The system shall require a supplied phone's line number, rejecting a missing one with '<Phone Number 1 or 2>: Line number code must be supplied.' *As built today:* If a phone line number is empty, then the system shall reject it with the message '<Phone Number 1 or 2>: Line number code must be supplied.'. Rules: ABTP-BR-188.

### Business rules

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

- SME-061: Where is the complete official list of valid state and ZIP-code-prefix pairs? The old system's check is described as rough and gives only examples. Should the new system keep this check, or use a stricter ZIP-code check instead? (Data governance) On ABTP-BR-185, ABTP-BR-187, ABTP-BR-188.
- SME-062: Are customer phone numbers optional? Should a phone number count as 'not supplied' only when all three parts (area code, prefix and line number) are blank? Today, a number with a blank area code and prefix but a filled-in line number is accepted as empty. (Customer data owner) On ABTP-BR-182, ABTP-BR-183, ABTP-BR-184, ABTP-BR-185, ABTP-BR-186, ABTP-BR-187, ABTP-BR-188.
- SME-063: Where is the complete official list of valid North American area codes (about 400 codes, from 201 to 989) that phone numbers must be checked against? (Data governance) On ABTP-BR-182, ABTP-BR-183, ABTP-BR-184, ABTP-BR-185, ABTP-BR-186, ABTP-BR-187, ABTP-BR-188.
- SME-069: Should the second and third parts of a social security number be checked only when the first part passes its check, or always? (Business analyst) On ABTP-BR-185, ABTP-BR-187, ABTP-BR-188.
- DEF-045: Is this intended? The 'not supplied' test checks the area code twice and never checks the line number for spaces. As a result, a phone number with an empty area code and prefix is accepted as not supplied even when a line number was keyed. The test probably meant to check the line number for spaces or low-values. (Subject-matter expert) On ABTP-BR-182, ABTP-BR-183, ABTP-BR-184, ABTP-BR-185, ABTP-BR-186, ABTP-BR-187, ABTP-BR-188.

### Decision table gaps

- Phone number part checks: No rule says whether a non-numeric or short line number is rejected or with what message.
- Phone number part checks: No rule says whether a zero line number is rejected.
- Phone number part checks: R2 applies only when a phone number is supplied; no rule says whether an entirely empty phone number is allowed.
