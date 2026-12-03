# Feature specification: Validate customer names, address and phone numbers

**Feature:** ABTP-C16 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C16)

As an account maintenance operator, I want the customer's names, address and phone numbers to be checked, so that the customer profile holds usable contact details.

Checks the customer's names, address and phone numbers entered on an account update so the customer profile holds usable US contact details. It serves account maintenance operators. It must never save a missing first or last name, an address without line 1, city, a valid US state code or a non-zero numeric ZIP, or a malformed phone line number.

**Acceptance scenarios:**

1. **Given** First Name: Mary Ann, **when** the Account Update processes these inputs, **then** Accepted (ABTP-C16-AC-01)
2. **Given** Middle Name: (blank), **when** the Account Update processes these inputs, **then** Accepted (ABTP-C16-AC-02)
3. **Given** Address Line 1: 12 Main Street, **when** the account update screen processes these inputs, **then** Address Line 1 accepted (ABTP-C16-AC-03)
4. **Given** State: MO, **when** the account update screen processes these inputs, **then** State accepted (ABTP-C16-AC-04)
5. **Given** City: Saint Louis, **when** the account update screen processes these inputs, **then** City accepted (ABTP-C16-AC-05)
6. **Given** Zip: 63101, **when** the account update screen processes these inputs, **then** Zip accepted (ABTP-C16-AC-06)
7. **Given** First Name: (blank); EFT Account Id: 0000000000, **when** the account update screen processes these inputs, **then** Only the earlier field's message is shown; the EFT Account Id is still marked in error (ABTP-C16-AC-07)
8. **Given** Phone Number 1: "( ) - ", **when** the account update processes these inputs, **then** Accepted as not supplied; no error (ABTP-C16-AC-08)
9. **Given** Phone Number 1 area code: blank; Phone Number 1 prefix: blank; Phone Number 1 line number: 1234, **when** the account update processes these inputs, **then** Accepted as not supplied; the line number is not checked (ABTP-C16-AC-09)
10. **Given** Phone Number 2: (212)ABC-1234; Earlier error: First name invalid, **when** the Account Update validation processes these inputs, **then** Input error flagged; the earlier first-name message stays (ABTP-C16-AC-10)
11. **Given** An account update where the customer's First Name is blank and no earlier error, **when** The operator submits the change, **then** The input is rejected with 'First Name must be supplied.' (ABTP-C16-AC-11)
12. **Given** A changed account whose State is 'N1' and no earlier error, **when** The operator submits the change, **then** The change is rejected with 'State can have alphabets only.' and the State is not checked against the state code list (ABTP-C16-AC-12)
13. **Given** A changed account whose State is blank and no earlier error, **when** The operator submits the change, **then** The change is rejected with 'State must be supplied.' (ABTP-C16-AC-13)
14. **Given** Phone Number 1 has area code 212, prefix 555 and a blank line number, and no earlier error, **when** The operator submits the change, **then** The input is in error, the line number is flagged blank, 'Phone Number 1: Line number code must be supplied.' is shown and no other line-number check is made (ABTP-C16-AC-14)
15. **Given** Phone Number 2 has area code 212, prefix 555 and line number '12A4', and no earlier error, **when** The operator submits the change, **then** The change is rejected with 'Phone Number 2: Line number code must be A 4 digit number.' (ABTP-C16-AC-15)
16. **Given** Phone Number 1 has area code 212, prefix 555 and line number 0000, and no earlier error, **when** The operator submits the change, **then** The change is rejected with 'Phone Number 1: Line number code cannot be zero' (ABTP-C16-AC-16)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C16-N-01**: The system shall require a first and last name made only of letters and spaces, and allow a blank middle name, rejecting with '<field> must be supplied.', '<field> can have alphabets only.' or 'Middle Name can have alphabets only.' (restates ABTP-REQ-F-133, ABTP-REQ-F-134, ABTP-REQ-F-135)
- **ABTP-C16-N-02**: The system shall require Address Line 1 ('Address Line 1 must be supplied.') and a City of letters and spaces ('City must be supplied.', 'City can have alphabets only.'). (restates ABTP-REQ-F-136, ABTP-REQ-F-139)
- **ABTP-C16-N-03**: The system shall require a State made of letters that is a listed US state or territory code, rejecting with 'State must be supplied.', 'State can have alphabets only.' or 'State: is not a valid state code'. (restates ABTP-REQ-F-137, ABTP-REQ-F-138)
- **ABTP-C16-N-04**: The system shall require the 5-digit ZIP code to be supplied, all numeric and not zero ('Zip must be supplied.', 'Zip must be all numeric.', 'Zip must not be zero.'). (restates ABTP-REQ-F-140)
- **ABTP-C16-N-05**: The system shall treat a phone number with blank area code and prefix as not supplied, and otherwise require a numeric 3-digit prefix and a 4-digit, non-zero line number, with messages naming the phone ('<phone field>: Prefix code must be A 3 digit number.', '<field>: Line number code must be supplied.', '<Phone Number 1 or 2>: Line number code must be A 4 digit number.', '<Phone Number 1 or 2>: Line number code cannot be zero'). (restates ABTP-REQ-F-141, ABTP-REQ-F-142, ABTP-REQ-F-143, ABTP-REQ-F-144)

## Requirements

### Functional requirements

- **ABTP-REQ-F-133** (business rule): The system shall require a first and last name made only of letters and spaces, and allow a blank middle name, rejecting with '<field> must be supplied.', '<field> can have alphabets only.' or 'Middle Name can have alphabets only.' *As built today:* If a customer's first name or last name is blank on an account update, then the system shall reject the input with '<field> must be supplied.' (for example 'First Name must be supplied.'). Rules: ABTP-BR-157.
- **ABTP-REQ-F-134** (business rule): The system shall require a first and last name made only of letters and spaces, and allow a blank middle name, rejecting with '<field> must be supplied.', '<field> can have alphabets only.' or 'Middle Name can have alphabets only.' *As built today:* If a customer's first or last name contains anything other than letters A-Z, a-z and spaces, then the system shall reject the input with '<field> can have alphabets only.' Rules: ABTP-BR-158.
- **ABTP-REQ-F-135** (business rule): The system shall require a first and last name made only of letters and spaces, and allow a blank middle name, rejecting with '<field> must be supplied.', '<field> can have alphabets only.' or 'Middle Name can have alphabets only.' *As built today:* The system shall accept a blank middle name, and reject a supplied middle name containing anything other than letters and spaces with 'Middle Name can have alphabets only.' Rules: ABTP-BR-159.
- **ABTP-REQ-F-136** (business rule): The system shall require Address Line 1 ('Address Line 1 must be supplied.') and a City of letters and spaces ('City must be supplied.', 'City can have alphabets only.'). *As built today:* If the user changes an account's details and Address Line 1 is empty or only spaces, then the system shall reject the change with 'Address Line 1 must be supplied.', shown only if no earlier field has already raised a message. Rules: ABTP-BR-160.
- **ABTP-REQ-F-137** (business rule): The system shall require a State made of letters that is a listed US state or territory code, rejecting with 'State must be supplied.', 'State can have alphabets only.' or 'State: is not a valid state code'. *As built today:* If the State is blank or contains anything other than letters, then the system shall reject the change with 'State must be supplied.' or 'State can have alphabets only.' and not check it against the state code list. Rules: ABTP-BR-161.
- **ABTP-REQ-F-138** (business rule): The system shall require a State made of letters that is a listed US state or territory code, rejecting with 'State must be supplied.', 'State can have alphabets only.' or 'State: is not a valid state code'. *As built today:* If the State contains only letters but is not one of the listed US state or territory codes, then the system shall reject the change with 'State: is not a valid state code'. Rules: ABTP-BR-162.
- **ABTP-REQ-F-139** (business rule): The system shall require Address Line 1 ('Address Line 1 must be supplied.') and a City of letters and spaces ('City must be supplied.', 'City can have alphabets only.'). *As built today:* If the City is blank, then the system shall reject the change with 'City must be supplied.', and if it contains anything other than letters and spaces, reject it with 'City can have alphabets only.' Rules: ABTP-BR-163.
- **ABTP-REQ-F-140** (business rule): The system shall require the 5-digit ZIP code to be supplied, all numeric and not zero ('Zip must be supplied.', 'Zip must be all numeric.', 'Zip must not be zero.'). *As built today:* If the first five characters of the ZIP code are blank, not all digits, or all zeros, then the system shall reject the change with 'Zip must be supplied.', 'Zip must be all numeric.' or 'Zip must not be zero.' respectively. Rules: ABTP-BR-164, ABTP-BR-165.
- **ABTP-REQ-F-141** (business rule): The system shall treat a phone number with blank area code and prefix as not supplied, and otherwise require a numeric 3-digit prefix and a 4-digit, non-zero line number, with messages naming the phone ('<phone field>: Prefix code must be A 3 digit number.', '<field>: Line number code must be supplied.', '<Phone Number 1 or 2>: Line number code must be A 4 digit number.', '<Phone Number 1 or 2>: Line number code cannot be zero'). *As built today:* When a customer phone number's area code and prefix are both empty (spaces or low-values), the system shall treat the phone number as not supplied and accept it without further checks, whatever the line number holds. Rules: ABTP-BR-166.
- **ABTP-REQ-F-142** (business rule): The system shall treat a phone number with blank area code and prefix as not supplied, and otherwise require a numeric 3-digit prefix and a 4-digit, non-zero line number, with messages naming the phone ('<phone field>: Prefix code must be A 3 digit number.', '<field>: Line number code must be supplied.', '<Phone Number 1 or 2>: Line number code must be A 4 digit number.', '<Phone Number 1 or 2>: Line number code cannot be zero'). *As built today:* If a phone number's prefix (middle 3 digits) is entered but is not all numeric, then the system shall flag an input error and, if no other message is already set, show '<phone field>: Prefix code must be A 3 digit number.', then go on to check the line number. Rules: ABTP-BR-167.
- **ABTP-REQ-F-143** (business rule): The system shall treat a phone number with blank area code and prefix as not supplied, and otherwise require a numeric 3-digit prefix and a 4-digit, non-zero line number, with messages naming the phone ('<phone field>: Prefix code must be A 3 digit number.', '<field>: Line number code must be supplied.', '<Phone Number 1 or 2>: Line number code must be A 4 digit number.', '<Phone Number 1 or 2>: Line number code cannot be zero'). *As built today:* If a customer phone number (Phone Number 1 or Phone Number 2) is not entirely blank but its 4-digit line number is blank, then the system shall mark the input in error, flag the line number as blank, show '<field>: Line number code must be supplied.' unless an earlier message is pending, and skip the other line-number checks. Rules: ABTP-BR-168.
- **ABTP-REQ-F-144** (business rule): The system shall treat a phone number with blank area code and prefix as not supplied, and otherwise require a numeric 3-digit prefix and a 4-digit, non-zero line number, with messages naming the phone ('<phone field>: Prefix code must be A 3 digit number.', '<field>: Line number code must be supplied.', '<Phone Number 1 or 2>: Line number code must be A 4 digit number.', '<Phone Number 1 or 2>: Line number code cannot be zero'). *As built today:* If a phone line number is not a 4-digit number, then the system shall reject it with '<Phone Number 1 or 2>: Line number code must be A 4 digit number.', and if it is 0000, reject it with '<Phone Number 1 or 2>: Line number code cannot be zero'. Rules: ABTP-BR-169.

### Business rules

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

- SME-061: Where is the complete official list of valid state and ZIP-code-prefix pairs? The old system's check is described as rough and gives only examples. Should the new system keep this check, or use a stricter ZIP-code check instead? (Data governance) On ABTP-BR-158, ABTP-BR-159, ABTP-BR-160, ABTP-BR-162, ABTP-BR-165, ABTP-BR-166, ABTP-BR-169.
- SME-062: Are customer phone numbers optional? Should a phone number count as 'not supplied' only when all three parts (area code, prefix and line number) are blank? Today, a number with a blank area code and prefix but a filled-in line number is accepted as empty. (Customer data owner) On ABTP-BR-167, ABTP-BR-168, ABTP-BR-158, ABTP-BR-159, ABTP-BR-160, ABTP-BR-162, ABTP-BR-165, ABTP-BR-166, ABTP-BR-169.
- SME-063: Where is the complete official list of valid North American area codes (about 400 codes, from 201 to 989) that phone numbers must be checked against? (Data governance) On ABTP-BR-167, ABTP-BR-168, ABTP-BR-158, ABTP-BR-159, ABTP-BR-160, ABTP-BR-162, ABTP-BR-165, ABTP-BR-166, ABTP-BR-169.
- SME-069: Should the second and third parts of a social security number be checked only when the first part passes its check, or always? (Business analyst) On ABTP-BR-158, ABTP-BR-159, ABTP-BR-160, ABTP-BR-162, ABTP-BR-165, ABTP-BR-166, ABTP-BR-169.
- DEF-043: Confirm this is deliberate: City may contain only letters and spaces, so real city names with a period, hyphen or apostrophe (e.g. 'St. Louis', 'Winston-Salem') cannot be saved. (Subject-matter expert) On ABTP-BR-160, ABTP-BR-162, ABTP-BR-164.
- DEF-045: Is this intended? The 'not supplied' test checks the area code twice and never checks the line number for spaces. As a result, a phone number with an empty area code and prefix is accepted as not supplied even when a line number was keyed. The test probably meant to check the line number for spaces or low-values. (Subject-matter expert) On ABTP-BR-166, ABTP-BR-169.
- DEF-121: Is this intended? The 'phone not entered' test checks the area code for spaces where it should check the line number, so a phone with blank area code and prefix but a low-value line number may be treated as not entered; this does not change the prefix check. (Subject-matter expert) On ABTP-BR-167.
- DEF-122: Is this intended? The check that skips an entirely blank phone number tests the area code a second time where it should test the line number. When the area code and prefix are blank but a line number is entered, the phone is accepted as blank and valid, and the line number is not checked. (Subject-matter expert) On ABTP-BR-168.

### Decision table gaps

- Phone number checks (Phone Number 1 and 2): No rule says what happens when only the prefix is empty, or how the area code itself is checked.
- Phone number checks (Phone Number 1 and 2): No rule states whether a numeric prefix of 000 or any area code value is accepted.
