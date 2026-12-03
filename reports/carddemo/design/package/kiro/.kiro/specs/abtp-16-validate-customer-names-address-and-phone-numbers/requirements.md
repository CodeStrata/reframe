# Requirements: Validate customer names, address and phone numbers (ABTP-C16)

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
