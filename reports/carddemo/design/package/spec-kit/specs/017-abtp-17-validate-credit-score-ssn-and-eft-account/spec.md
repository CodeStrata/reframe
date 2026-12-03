# Feature specification: Validate credit score, SSN and EFT account

**Feature:** ABTP-C17 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C17)

As an account maintenance operator, I want the customer's FICO score, SSN and EFT account to be checked, so that credit and payment details on the customer profile are valid.

Checks the customer's FICO score, Social Security number and EFT account entered on an account update. It serves account maintenance operators. It must never save a FICO score outside 300 to 850, a missing, non-numeric or zero SSN part, or an EFT account that is not a non-zero 10-digit number.

**Acceptance scenarios:**

1. **Given** First Name: (blank); EFT Account Id: 0000000000, **when** the account update screen processes these inputs, **then** Only the earlier field's message is shown; the EFT Account Id is still marked in error (ABTP-C17-AC-01)
2. **Given** FICO Score: 720, **when** the account update screen processes these inputs, **then** Accepted (ABTP-C17-AC-02)
3. **Given** EFT Account Id: 0123456789, **when** the account update screen processes these inputs, **then** EFT Account Id accepted (ABTP-C17-AC-03)
4. **Given** A changed account whose FICO Score is blank and no earlier error, **when** The operator submits the change, **then** The FICO Score is rejected with 'FICO Score must be supplied.' (ABTP-C17-AC-04)
5. **Given** A changed account whose FICO Score is '7A0' and no earlier error, **when** The operator submits the change, **then** The FICO Score is rejected with 'FICO Score must be all numeric.' (ABTP-C17-AC-05)
6. **Given** A changed account whose FICO Score is 000 and no earlier error, **when** The operator submits the change, **then** The FICO Score is rejected with 'FICO Score must not be zero.' (ABTP-C17-AC-06)
7. **Given** A changed account whose EFT Account Id is '*' and no earlier error, **when** The operator submits the change, **then** The change is rejected with 'EFT Account Id must be supplied.' (ABTP-C17-AC-07)
8. **Given** A changed account whose EFT Account Id is '12345A7890' and no earlier error, **when** The operator submits the change, **then** The change is rejected with 'EFT Account Id must be all numeric.' (ABTP-C17-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C17-N-01**: The system shall require FICO Score, ZIP and each part of the SSN to be supplied, all numeric and not zero, checked in that order and stopping at the first failure, with '<field name> must be supplied.', '<field name> must be all numeric.' or '<field name> must not be zero.' (restates ABTP-REQ-F-145, ABTP-REQ-F-146, ABTP-REQ-F-147)
- **ABTP-C17-N-02**: The system shall reject a FICO Score below 300 or above 850 with 'FICO Score: should be between 300 and 850'. (restates ABTP-REQ-F-148)
- **ABTP-C17-N-03**: The system shall require an EFT Account Id of 10 digits that is not zero, rejecting with 'EFT Account Id must be supplied.', 'EFT Account Id must be all numeric.' or 'EFT Account Id must not be zero.', and accept leading zeros. (restates ABTP-REQ-F-149, ABTP-REQ-F-150, ABTP-REQ-F-151)

## Requirements

### Functional requirements

- **ABTP-REQ-F-145** (business rule): The system shall require FICO Score, ZIP and each part of the SSN to be supplied, all numeric and not zero, checked in that order and stopping at the first failure, with '<field name> must be supplied.', '<field name> must be all numeric.' or '<field name> must not be zero.' *As built today:* The system shall apply the same blank, all-digits and not-zero checks, in that order and stopping at the first failure, to FICO Score, Zip and each part of the SSN, showing '<field name> must be supplied.', '<field name> must be all numeric.' or '<field name> must not be zero.' only if no earlier message is pending. Rules: ABTP-BR-165.
- **ABTP-REQ-F-146** (business rule): The system shall require FICO Score, ZIP and each part of the SSN to be supplied, all numeric and not zero, checked in that order and stopping at the first failure, with '<field name> must be supplied.', '<field name> must be all numeric.' or '<field name> must not be zero.' *As built today:* If the FICO Score on a changed account is left blank, then the system shall reject it with 'FICO Score must be supplied.'. Rules: ABTP-BR-170.
- **ABTP-REQ-F-147** (business rule): The system shall require FICO Score, ZIP and each part of the SSN to be supplied, all numeric and not zero, checked in that order and stopping at the first failure, with '<field name> must be supplied.', '<field name> must be all numeric.' or '<field name> must not be zero.' *As built today:* If the FICO Score is not all digits, then the system shall reject it with 'FICO Score must be all numeric.', and if it is 000, reject it with 'FICO Score must not be zero.'. Rules: ABTP-BR-171.
- **ABTP-REQ-F-148** (business rule): The system shall reject a FICO Score below 300 or above 850 with 'FICO Score: should be between 300 and 850'. *As built today:* If a numeric FICO Score is below 300 or above 850, then the system shall reject it with 'FICO Score: should be between 300 and 850'. Rules: ABTP-BR-172.
- **ABTP-REQ-F-149** (business rule): The system shall require an EFT Account Id of 10 digits that is not zero, rejecting with 'EFT Account Id must be supplied.', 'EFT Account Id must be all numeric.' or 'EFT Account Id must not be zero.', and accept leading zeros. *As built today:* If the user changes an account's details and the EFT Account Id is blank or '*', then the system shall reject the change with 'EFT Account Id must be supplied.' Rules: ABTP-BR-173.
- **ABTP-REQ-F-150** (business rule): The system shall require an EFT Account Id of 10 digits that is not zero, rejecting with 'EFT Account Id must be supplied.', 'EFT Account Id must be all numeric.' or 'EFT Account Id must not be zero.', and accept leading zeros. *As built today:* If the EFT Account Id is supplied but any of its 10 characters is not a digit, then the system shall reject the change with 'EFT Account Id must be all numeric.' Rules: ABTP-BR-174.
- **ABTP-REQ-F-151** (business rule): The system shall require an EFT Account Id of 10 digits that is not zero, rejecting with 'EFT Account Id must be supplied.', 'EFT Account Id must be all numeric.' or 'EFT Account Id must not be zero.', and accept leading zeros. *As built today:* If the EFT Account Id is 10 digits whose value is zero, then the system shall reject the change with 'EFT Account Id must not be zero.', and accept any other 10-digit value, including one with leading zeros. Rules: ABTP-BR-175.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-165 | Require non-zero numeric value | business rule | THE account update screen SHALL apply the same blank, all-digits and not-zero checks, in that order and stopping at the first failure, to FICO Score, Zip and each part of the SSN, showing '<field name> must be supplied.', '<field name> must be all numeric.' or '<field name> must not be zero.' only if no earlier message is pending. | high | app/cbl/COACTUPC.cbl:1410-1415, app/cbl/COACTUPC.cbl:1648-1655, app/cbl/COACTUPC.cbl:2109-2178, app/cbl/COACTUPC.cbl:1544-1551 |
| ABTP-BR-170 | FICO credit score must be between 300 and 850 | business rule | WHEN the FICO Score on a changed account is left blank, THE account update screen SHALL reject it with 'FICO Score must be supplied.'. | high | app/cbl/COACTUPC.cbl:845-849, app/cbl/COACTUPC.cbl:1545-1556, app/cbl/COACTUPC.cbl:2109-2175, app/cbl/COACTUPC.cbl:2514-2530 |
| ABTP-BR-171 | FICO credit score must be between 300 and 850 | business rule | WHEN the FICO Score is not all digits, THE account update screen SHALL reject it with 'FICO Score must be all numeric.'; WHEN it is 000, it SHALL reject it with 'FICO Score must not be zero.'. | high | app/cbl/COACTUPC.cbl:845-849, app/cbl/COACTUPC.cbl:1545-1556, app/cbl/COACTUPC.cbl:2109-2175, app/cbl/COACTUPC.cbl:2514-2530 |
| ABTP-BR-172 | Validate FICO score range | business rule | WHEN a numeric FICO Score is below 300 or above 850, THE account update screen SHALL reject it with 'FICO Score: should be between 300 and 850'. | high | app/cbl/COACTUPC.cbl:845-849, app/cbl/COACTUPC.cbl:1545-1556, app/cbl/COACTUPC.cbl:2109-2175, app/cbl/COACTUPC.cbl:2514-2530 |
| ABTP-BR-173 | Require non-zero numeric value | business rule | WHEN the user changes an account's details and the EFT Account Id is blank or '*', THE account update screen SHALL reject the change with 'EFT Account Id must be supplied.' | high | app/cbl/COACTUPC.cbl:1410-1415, app/cbl/COACTUPC.cbl:1648-1655, app/cbl/COACTUPC.cbl:2109-2178, app/cbl/COACTUPC.cbl:1544-1551 |
| ABTP-BR-174 | Require non-zero numeric value | business rule | WHEN the EFT Account Id is supplied but any of its 10 characters is not a digit, THE account update screen SHALL reject the change with 'EFT Account Id must be all numeric.' | high | app/cbl/COACTUPC.cbl:1410-1415, app/cbl/COACTUPC.cbl:1648-1655, app/cbl/COACTUPC.cbl:2109-2178, app/cbl/COACTUPC.cbl:1544-1551 |
| ABTP-BR-175 | Require non-zero numeric value | business rule | WHEN the EFT Account Id is 10 digits whose value is zero, THE account update screen SHALL reject the change with 'EFT Account Id must not be zero.'; any other 10-digit value, including one with leading zeros, SHALL be accepted. | high | app/cbl/COACTUPC.cbl:1410-1415, app/cbl/COACTUPC.cbl:1648-1655, app/cbl/COACTUPC.cbl:2109-2178, app/cbl/COACTUPC.cbl:1544-1551 |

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

- SME-061: Where is the complete official list of valid state and ZIP-code-prefix pairs? The old system's check is described as rough and gives only examples. Should the new system keep this check, or use a stricter ZIP-code check instead? (Data governance) On ABTP-BR-172, ABTP-BR-173, ABTP-BR-174, ABTP-BR-175.
- SME-062: Are customer phone numbers optional? Should a phone number count as 'not supplied' only when all three parts (area code, prefix and line number) are blank? Today, a number with a blank area code and prefix but a filled-in line number is accepted as empty. (Customer data owner) On ABTP-BR-172, ABTP-BR-175.
- SME-063: Where is the complete official list of valid North American area codes (about 400 codes, from 201 to 989) that phone numbers must be checked against? (Data governance) On ABTP-BR-172, ABTP-BR-175.
- SME-069: Should the second and third parts of a social security number be checked only when the first part passes its check, or always? (Business analyst) On ABTP-BR-172, ABTP-BR-175.

### Decision table gaps

None.
