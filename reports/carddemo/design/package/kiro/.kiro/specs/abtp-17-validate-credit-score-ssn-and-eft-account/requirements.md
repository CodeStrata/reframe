# Requirements: Validate credit score, SSN and EFT account (ABTP-C17)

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
