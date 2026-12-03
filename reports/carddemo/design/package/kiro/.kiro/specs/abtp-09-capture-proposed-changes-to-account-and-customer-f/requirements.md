# Requirements: Capture proposed changes to account and customer fields (ABTP-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk medium

## Introduction

After an account is fetched, the operator types new values only into the fields they want to change, and a field left blank or entered as '*' keeps its current value. It serves account maintenance operators. It must never overwrite a value the operator did not change.

**User story:** As an account maintenance operator, I want to type new values only into the fields I want to change, so that fields I leave blank or mark with '*' keep their current value.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C09-N-01**: The system shall treat any account or customer field that the operator leaves blank or enters as '*' as unchanged, and take any other entry as the proposed new value. This covers the address lines, city, state, ZIP, country, each part of both phone numbers, each part of the open, expiry and reissue dates, each part of the SSN, the names, the government id, the EFT account, the primary holder flag and the account group. (restates ABTP-REQ-F-078, ABTP-REQ-F-079, ABTP-REQ-F-080, ABTP-REQ-F-081, ABTP-REQ-F-082, ABTP-REQ-F-083, ABTP-REQ-F-084, ABTP-REQ-F-085)

## Requirements

### Requirement 1: ABTP-REQ-F-078 (design note)

**Business need (ABTP-C09-N-01):** The system shall treat any account or customer field that the operator leaves blank or enters as '*' as unchanged, and take any other entry as the proposed new value. This covers the address lines, city, state, ZIP, country, each part of both phone numbers, each part of the open, expiry and reissue dates, each part of the SSN, the names, the government id, the EFT account, the primary holder flag and the account group.

**As built today:** When the operator submits the account update screen after the account details have been fetched, the system shall treat address line 1, address line 2 and the city entered as '*' or left blank as not supplied, and otherwise take the entered text as the proposed new address line 1, address line 2 and address line 3 respectively.

#### Acceptance criteria

1. When the operator submits the account update screen after the account details have been fetched, the system shall treat address line 1, address line 2 and the city entered as '*' or left blank as not supplied, and otherwise take the entered text as the proposed new address line 1, address line 2 and address line 3 respectively. (rules ABTP-BR-092, ABTP-BR-093, ABTP-BR-094)
2. GIVEN address line 2: * WHEN the account update processes these inputs THEN Address line 2 is treated as not supplied (ABTP-C09-AC-01; ABTP-BR-092)
3. GIVEN Address line 1 entered: (blank) WHEN the Account Update Input Capture processes these inputs THEN The proposed address line 1 is treated as not supplied (low-values). (ABTP-C09-AC-02; ABTP-BR-093)
4. GIVEN City entered: '*' WHEN the Account Update Input Capture processes these inputs THEN The proposed address line 3 is treated as not supplied (low-values). (ABTP-C09-AC-03; ABTP-BR-094)

### Requirement 2: ABTP-REQ-F-079 (design note)

**Business need (ABTP-C09-N-01):** The system shall treat any account or customer field that the operator leaves blank or enters as '*' as unchanged, and take any other entry as the proposed new value. This covers the address lines, city, state, ZIP, country, each part of both phone numbers, each part of the open, expiry and reissue dates, each part of the SSN, the names, the government id, the EFT account, the primary holder flag and the account group.

**As built today:** When the operator submits the account update screen after the account details have been fetched, the system shall treat a country code, state code or ZIP code entered as '*' or left blank as not supplied, and otherwise take the entered value as the proposed new country code, state code or ZIP code.

#### Acceptance criteria

1. When the operator submits the account update screen after the account details have been fetched, the system shall treat a country code, state code or ZIP code entered as '*' or left blank as not supplied, and otherwise take the entered value as the proposed new country code, state code or ZIP code. (rules ABTP-BR-095, ABTP-BR-096, ABTP-BR-097)
2. GIVEN Country code entered: '*' WHEN the Account Update Input Capture processes these inputs THEN The proposed country code is treated as not supplied (low-values). (ABTP-C09-AC-04; ABTP-BR-095)
3. GIVEN Country code entered: USA WHEN the Account Update Input Capture processes these inputs THEN The proposed country code becomes USA. (ABTP-C09-AC-05; ABTP-BR-095)
4. GIVEN ZIP code: '*' WHEN the account update input capture processes these inputs THEN ZIP code is marked not supplied (ABTP-C09-AC-06; ABTP-BR-096)
5. GIVEN state: 'NY' WHEN the account update input capture processes these inputs THEN Proposed state code is 'NY' (ABTP-C09-AC-07; ABTP-BR-097)
6. GIVEN state: '*' WHEN the account update input capture processes these inputs THEN State code is marked not supplied (ABTP-C09-AC-08; ABTP-BR-097)

### Requirement 3: ABTP-REQ-F-080 (design note)

**Business need (ABTP-C09-N-01):** The system shall treat any account or customer field that the operator leaves blank or enters as '*' as unchanged, and take any other entry as the proposed new value. This covers the address lines, city, state, ZIP, country, each part of both phone numbers, each part of the open, expiry and reissue dates, each part of the SSN, the names, the government id, the EFT account, the primary holder flag and the account group.

**As built today:** When the operator submits the area code, prefix and line number of phone 1 and phone 2, the system shall treat each part entered as '*' or blank as not supplied and otherwise take the entered part.

#### Acceptance criteria

1. When the operator submits the area code, prefix and line number of phone 1 and phone 2, the system shall treat each part entered as '*' or blank as not supplied and otherwise take the entered part. (rules ABTP-BR-098)
2. GIVEN A fetched account whose phone 1 is (212) 555-0100 WHEN The operator submits phone 1 with area code '*', prefix left blank and line number '0199' THEN The area code and prefix are treated as not supplied, and the line number 0199 is taken as the proposed new line number (ABTP-C09-AC-21; ABTP-BR-098)
3. GIVEN A fetched account WHEN The operator submits phone 2 with area code '646', prefix '555' and line number '0123' THEN All three parts, 646, 555 and 0123, are taken as the proposed phone 2 (ABTP-C09-AC-22; ABTP-BR-098)

### Requirement 4: ABTP-REQ-F-081 (design note)

**Business need (ABTP-C09-N-01):** The system shall treat any account or customer field that the operator leaves blank or enters as '*' as unchanged, and take any other entry as the proposed new value. This covers the address lines, city, state, ZIP, country, each part of both phone numbers, each part of the open, expiry and reissue dates, each part of the SSN, the names, the government id, the EFT account, the primary holder flag and the account group.

**As built today:** When the operator submits the account update screen after the account details have been fetched, the system shall treat each year, month and day part of the account open date, expiry date and card reissue date entered as '*' or left blank as not supplied, and otherwise take the entered part as the proposed new date part.

#### Acceptance criteria

1. When the operator submits the account update screen after the account details have been fetched, the system shall treat each year, month and day part of the account open date, expiry date and card reissue date entered as '*' or left blank as not supplied, and otherwise take the entered part as the proposed new date part. (rules ABTP-BR-099, ABTP-BR-100, ABTP-BR-101)
2. GIVEN Expiry year: 2028; Expiry month: '*'; Expiry day: 15 WHEN the Account Update Input Capture processes these inputs THEN The proposed expiry year is 2028, the month is not supplied (low-values) and the day is 15. (ABTP-C09-AC-09; ABTP-BR-099)
3. GIVEN Details fetched: yes; Open year: '*'; Open month: 03; Open day: (blank) WHEN the Account Update screen processes these inputs THEN Year and day are treated as not supplied; month 03 is taken as the proposed open month (ABTP-C09-AC-10; ABTP-BR-101)
4. GIVEN Details fetched: yes; Open date: 2015 / 06 / 21 WHEN the Account Update screen processes these inputs THEN The proposed open date is 2015-06-21 (ABTP-C09-AC-11; ABTP-BR-101)

### Requirement 5: ABTP-REQ-F-082 (design note)

**Business need (ABTP-C09-N-01):** The system shall treat any account or customer field that the operator leaves blank or enters as '*' as unchanged, and take any other entry as the proposed new value. This covers the address lines, city, state, ZIP, country, each part of both phone numbers, each part of the open, expiry and reissue dates, each part of the SSN, the names, the government id, the EFT account, the primary holder flag and the account group.

**As built today:** When the operator enters '*' or leaves blank any of the three parts of the customer's social security number, the system shall treat that part as not supplied, and otherwise take the entered part as the proposed social security number part.

#### Acceptance criteria

1. When the operator enters '*' or leaves blank any of the three parts of the customer's social security number, the system shall treat that part as not supplied, and otherwise take the entered part as the proposed social security number part. (rules ABTP-BR-102)
2. GIVEN SSN part 1: '123'; SSN part 2: '*'; SSN part 3: '6789' WHEN the account update input capture processes these inputs THEN Parts 1 and 3 are taken as entered; part 2 is marked not supplied (ABTP-C09-AC-12; ABTP-BR-102)

### Requirement 6: ABTP-REQ-F-083 (design note)

**Business need (ABTP-C09-N-01):** The system shall treat any account or customer field that the operator leaves blank or enters as '*' as unchanged, and take any other entry as the proposed new value. This covers the address lines, city, state, ZIP, country, each part of both phone numbers, each part of the open, expiry and reissue dates, each part of the SSN, the names, the government id, the EFT account, the primary holder flag and the account group.

**As built today:** When account details have already been fetched and the operator submits the customer's first, middle or last name, the system shall treat each name entered as '*' or left blank as not supplied, and otherwise take the entered name as the proposed new value.

#### Acceptance criteria

1. When account details have already been fetched and the operator submits the customer's first, middle or last name, the system shall treat each name entered as '*' or left blank as not supplied, and otherwise take the entered name as the proposed new value. (rules ABTP-BR-103)
2. GIVEN Details fetched: yes; First name: MARY; Middle name: '*'; Last name: SMITH WHEN the Account Update screen processes these inputs THEN Proposed first name MARY, last name SMITH; middle name treated as not supplied (ABTP-C09-AC-13; ABTP-BR-103)

### Requirement 7: ABTP-REQ-F-084 (design note)

**Business need (ABTP-C09-N-01):** The system shall treat any account or customer field that the operator leaves blank or enters as '*' as unchanged, and take any other entry as the proposed new value. This covers the address lines, city, state, ZIP, country, each part of both phone numbers, each part of the open, expiry and reissue dates, each part of the SSN, the names, the government id, the EFT account, the primary holder flag and the account group.

**As built today:** When account details have already been fetched and the operator submits the government-issued ID or the EFT account ID, the system shall treat each one entered as '*' or left blank as not supplied, and otherwise take the entered value as the proposed new value.

#### Acceptance criteria

1. When account details have already been fetched and the operator submits the government-issued ID or the EFT account ID, the system shall treat each one entered as '*' or left blank as not supplied, and otherwise take the entered value as the proposed new value. (rules ABTP-BR-104, ABTP-BR-105, ABTP-BR-106)
2. GIVEN government ID: '*' WHEN the account update input capture processes these inputs THEN Government ID is marked not supplied (ABTP-C09-AC-14; ABTP-BR-104)
3. GIVEN Details fetched: yes; Government ID: '*'; EFT account ID: 0123456789 WHEN the Account Update screen processes these inputs THEN Government ID is treated as not supplied; EFT account 0123456789 is proposed (ABTP-C09-AC-15; ABTP-BR-105)
4. GIVEN Details fetched: yes; EFT account ID: (blank) WHEN the Account Update screen processes these inputs THEN EFT account is treated as not supplied (ABTP-C09-AC-16; ABTP-BR-106)
5. GIVEN Details fetched: yes; EFT account ID: 0123456789 WHEN the Account Update screen processes these inputs THEN Proposed EFT account is 0123456789 (ABTP-C09-AC-17; ABTP-BR-106)

### Requirement 8: ABTP-REQ-F-085 (design note)

**Business need (ABTP-C09-N-01):** The system shall treat any account or customer field that the operator leaves blank or enters as '*' as unchanged, and take any other entry as the proposed new value. This covers the address lines, city, state, ZIP, country, each part of both phone numbers, each part of the open, expiry and reissue dates, each part of the SSN, the names, the government id, the EFT account, the primary holder flag and the account group.

**As built today:** When the operator enters '*' or leaves blank the primary card holder indicator or the account group, the system shall treat it as not supplied, and otherwise take the entered value as the proposed primary holder indicator or account group.

#### Acceptance criteria

1. When the operator enters '*' or leaves blank the primary card holder indicator or the account group, the system shall treat it as not supplied, and otherwise take the entered value as the proposed primary holder indicator or account group. (rules ABTP-BR-107, ABTP-BR-108)
2. GIVEN primary holder indicator: 'Y' WHEN the account update input capture processes these inputs THEN Proposed primary holder indicator is 'Y' (ABTP-C09-AC-18; ABTP-BR-107)
3. GIVEN primary holder indicator: blank WHEN the account update input capture processes these inputs THEN Indicator is marked not supplied (ABTP-C09-AC-19; ABTP-BR-107)
4. GIVEN account group: blank WHEN the account update input capture processes these inputs THEN Account group is marked not supplied (ABTP-C09-AC-20; ABTP-BR-108)
