# Requirements: Save updated account and customer records (ABTP-C18)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk high

## Introduction

Turns the operator's confirmed entries into the updated account and customer records, in the formats the stored records use, provided nobody changed them since they were fetched. It serves account maintenance operators and everything downstream that reads the account and customer master data. It must never overwrite someone else's change or store dates, phones or SSN in a different format.

**User story:** As an account maintenance operator, I want my confirmed changes written to the account and customer records in the stored formats, provided nobody else changed them meanwhile, so that the master data is updated correctly.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C18-N-01**: The system shall build the updated account and customer from the operator's entered values only when the stored account and customer still match what was first fetched. (restates ABTP-REQ-F-152)
- **ABTP-C18-N-02**: The system shall store account open, expiry and reissue dates and the customer date of birth as YYYY-MM-DD, phone numbers as '(area code)prefix-line number', and the SSN as one 9-digit number without separators. (restates ABTP-REQ-F-153, ABTP-REQ-F-154, ABTP-REQ-F-155)
- **ABTP-C18-N-03**: The system shall save the account group the operator enters with the account; the legacy save writes it where the account keeps its ZIP code and leaves the group blank, which the owner must confirm or correct. (restates ABTP-REQ-F-156)

## Requirements

### Requirement 1: ABTP-REQ-F-152 (design note)

**Business need (ABTP-C18-N-01):** The system shall build the updated account and customer from the operator's entered values only when the stored account and customer still match what was first fetched.

**As built today:** When the operator confirms a save and the locked account and customer records still match the values first fetched, the system shall build new account and customer records from the entered values.

#### Acceptance criteria

1. When the operator confirms a save and the locked account and customer records still match the values first fetched, the system shall build new account and customer records from the entered values. (rules ABTP-BR-176)
2. GIVEN locked account record: unchanged since fetch; entered credit limit: 5000.00 WHEN the account update processes these inputs THEN The account record to be written carries credit limit 5000.00 (ABTP-C18-AC-01; ABTP-BR-176)

### Requirement 2: ABTP-REQ-F-153 (design note)

**Business need (ABTP-C18-N-02):** The system shall store account open, expiry and reissue dates and the customer date of birth as YYYY-MM-DD, phone numbers as '(area code)prefix-line number', and the SSN as one 9-digit number without separators.

**As built today:** The system shall store the account open, expiry and reissue dates and the customer date of birth as year-month-day separated by hyphens.

#### Acceptance criteria

1. The system shall store the account open, expiry and reissue dates and the customer date of birth as year-month-day separated by hyphens. (rules ABTP-BR-177)
2. GIVEN A confirmed update with Open Date year 2020, month 01, day 05 and Date of Birth 1985 / 11 / 30 WHEN The account and customer are saved THEN The account open date is stored as '2020-01-05' and the customer date of birth as '1985-11-30' (ABTP-C18-AC-03; ABTP-BR-177)

### Requirement 3: ABTP-REQ-F-154 (design note)

**Business need (ABTP-C18-N-02):** The system shall store account open, expiry and reissue dates and the customer date of birth as YYYY-MM-DD, phone numbers as '(area code)prefix-line number', and the SSN as one 9-digit number without separators.

**As built today:** The system shall store each customer phone number as '(' area code ')' prefix '-' line number.

#### Acceptance criteria

1. The system shall store each customer phone number as '(' area code ')' prefix '-' line number. (rules ABTP-BR-178)
2. GIVEN A confirmed update with Phone Number 1 area code 212, prefix 555, line number 1234 WHEN The customer is saved THEN Phone Number 1 is stored as '(212)555-1234' (ABTP-C18-AC-04; ABTP-BR-178)

### Requirement 4: ABTP-REQ-F-155 (design note)

**Business need (ABTP-C18-N-02):** The system shall store account open, expiry and reissue dates and the customer date of birth as YYYY-MM-DD, phone numbers as '(area code)prefix-line number', and the SSN as one 9-digit number without separators.

**As built today:** The system shall store the customer SSN as one 9-digit number without separators.

#### Acceptance criteria

1. The system shall store the customer SSN as one 9-digit number without separators. (rules ABTP-BR-179)
2. GIVEN SSN entered: 123 / 45 / 6789 WHEN the account update processes these inputs THEN SSN stored as 123456789 (ABTP-C18-AC-02; ABTP-BR-179)

### Requirement 5: ABTP-REQ-F-156 (design note)

**Business need (ABTP-C18-N-03):** The system shall save the account group the operator enters with the account; the legacy save writes it where the account keeps its ZIP code and leaves the group blank, which the owner must confirm or correct.

**As built today:** The system shall place the entered account group immediately after the current cycle debit in the record it writes, which is where the account master keeps the account ZIP code, leaving the master's group field blank.

#### Acceptance criteria

1. The system shall place the entered account group immediately after the current cycle debit in the record it writes, which is where the account master keeps the account ZIP code, leaving the master's group field blank. (rules ABTP-BR-180)
2. GIVEN A confirmed update where the operator entered account group 'GOLD' WHEN The account is saved THEN 'GOLD' is written immediately after the current cycle debit, where the account master keeps the account ZIP code, and the account master's group field is left blank (ABTP-C18-AC-05; ABTP-BR-180)
