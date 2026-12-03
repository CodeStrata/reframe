# Capture proposed changes to account and customer fields (ABTP-C09)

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

## Screens and components

### Update account (S-ACCOUNT-EDIT)

Change an account's status, dates, limits and balances and its customer's personal and contact details; every field is checked, the changes are reviewed against the stored values in a dialog, and then saved as one unit.

Prototype: `ui-reference/index.html#/S-ACCOUNT-EDIT`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account group | text | Account group, up to 10 characters |  |  | ABTP-REQ-F-085 |
| SSN | text | Social Security number, one field shown as NNN-NN-NNNN | Each part required, numeric and not zero ('SSN must be supplied.', 'SSN must be all numeric.', 'SSN must not be zero.'); the first 3 digits cannot be 000, 666 or 900-999: 'SSN: should not be 000, 666, or between 900 and 999'. |  | ABTP-REQ-F-082 |
| First name | text | Up to 25 letters | Required: 'First Name must be supplied.' Letters and spaces only: 'First Name can have alphabets only.' |  | ABTP-REQ-F-083 |
| Address line 1 | text | Up to 50 characters | Required: 'Address Line 1 must be supplied.' |  | ABTP-REQ-F-078 |
| Address line 2 (optional) | text | Up to 50 characters |  |  | ABTP-REQ-F-078 |
| State | select | US state or territory code, chosen from the list (type to jump) | Required: 'State must be supplied.' Letters only: 'State can have alphabets only.' Must be a US state or territory code: 'State: is not a valid state code'. |  | ABTP-REQ-F-079 |
| Phone 1 (optional) | text | One field (nnn) nnn-nnnn | Optional: accepted blank when area code and prefix are empty. Otherwise each part is checked: 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'. The part in error is highlighted. |  | ABTP-REQ-F-080 |
| Phone 2 (optional) | text | One field (nnn) nnn-nnnn | The same checks as Phone 1, with messages naming Phone Number 2 (e.g. 'Phone Number 2: Area code must be supplied.'). |  | ABTP-REQ-F-080 |
| Government-issued ID | text | Up to 20 characters |  |  | ABTP-REQ-F-084 |
| EFT account ID | text | 10-digit EFT account ID | Required: 'EFT Account Id must be supplied.' Digits only: 'EFT Account Id must be all numeric.' Not zero: 'EFT Account Id must not be zero.' |  | ABTP-REQ-F-084 |
| Review changes | button | Compares the entries with the stored values; if nothing changed shows 'No change detected with respect to values fetched.'; otherwise checks every field and, when all pass, opens the review dialog |  |  | ABTP-REQ-F-078, ABTP-REQ-F-081 |


## Data models

#### CSMSG02Y

File record of COACTUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters |  |  |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters |  |  |  |
| ABEND-REASON |  | X(50) | text, 50 characters |  |  |  |
| ABEND-MSG |  | X(72) | text, 72 characters |  |  |  |

#### CVACT01Y

File record of COACTUPC. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character |  |  |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters |  |  |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters |  |  |  |
| FILLER |  | X(178) | text, 178 characters |  |  |  |

#### CVACT03Y

File record of COACTUPC. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVCUS01Y

File record of COACTUPC. Source: `app/cpy/CVCUS01Y.cpy`.

Record `CUSTOMER-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| CUST-FIRST-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-MIDDLE-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-LAST-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-ADDR-LINE-1 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-LINE-2 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-LINE-3 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-STATE-CD |  | X(02) | text, 2 characters |  |  |  |
| CUST-ADDR-COUNTRY-CD |  | X(03) | text, 3 characters |  |  |  |
| CUST-ADDR-ZIP |  | X(10) | text, 10 characters |  |  |  |
| CUST-PHONE-NUM-1 |  | X(15) | text, 15 characters |  |  |  |
| CUST-PHONE-NUM-2 |  | X(15) | text, 15 characters |  |  |  |
| CUST-SSN |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| CUST-GOVT-ISSUED-ID |  | X(20) | text, 20 characters |  |  |  |
| CUST-DOB-YYYY-MM-DD |  | X(10) | text, 10 characters |  |  |  |
| CUST-EFT-ACCOUNT-ID |  | X(10) | text, 10 characters |  |  |  |
| CUST-PRI-CARD-HOLDER-IND |  | X(01) | text, 1 character |  |  |  |
| CUST-FICO-CREDIT-SCORE |  | 9(03) | unsigned integer, 3 digits (zoned decimal) |  |  |  |
| FILLER |  | X(168) | text, 168 characters |  |  |  |

- COCOM01Y (working storage of COACTUPC): see data-contracts.md.
- COTTL01Y (working storage of COACTUPC): see data-contracts.md.
- CSDAT01Y (working storage of COACTUPC): see data-contracts.md.
- CSLKPCDY (working storage of COACTUPC): see data-contracts.md.
- CSMSG01Y (working storage of COACTUPC): see data-contracts.md.
- CSSETATY (working storage of COACTUPC): see data-contracts.md.
- CSSTRPFY (working storage of COACTUPC): see data-contracts.md.
- CSUSR01Y (working storage of COACTUPC): see data-contracts.md.
- CSUTLDPY (working storage of COACTUPC): see data-contracts.md.
- CSUTLDWY (working storage of COACTUPC): see data-contracts.md.
- CVCRD01Y (working storage of COACTUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-092 | Stage entered address line two | design note | WHEN the operator submits address line 2 on the account update screen after details are shown, THE account update SHALL treat '*' or blank as not supplied and otherwise take the entered text as the new address line 2. | medium | app/cbl/COACTUPC.cbl:1322-1327, app/cbl/COACTUPC.cbl:1060-1062 |
| ABTP-BR-093 | Stage entered address line one | design note | WHEN the operator submits the account update screen after the account details have been fetched, THE Account Update Input Capture SHALL treat address line 1 entered as '*' or left blank as not supplied, and otherwise take the entered text as the proposed new address line 1. | medium | app/cbl/COACTUPC.cbl:1315-1320, app/cbl/COACTUPC.cbl:1060-1062 |
| ABTP-BR-094 | Stage entered city as address line three | design note | WHEN the operator submits the account update screen after the account details have been fetched, THE Account Update Input Capture SHALL treat a city entered as '*' or left blank as not supplied, and otherwise take the entered city as the proposed new address line 3. | medium | app/cbl/COACTUPC.cbl:1329-1334, app/cbl/COACTUPC.cbl:2844 |
| ABTP-BR-095 | Stage entered country code | design note | WHEN the operator submits the account update screen after the account details have been fetched, THE Account Update Input Capture SHALL treat a country code entered as '*' or left blank as not supplied, and otherwise take the entered code as the proposed new country code (ACUP-NEW-CUST-ADDR-COUNTRY-CD). | medium | app/cbl/COACTUPC.cbl:1343-1348, app/cbl/COACTUPC.cbl:1060-1062 |
| ABTP-BR-096 | Stage entered ZIP code | design note | WHEN the operator enters '*' or leaves blank the customer ZIP code, THE account update input capture SHALL treat the ZIP code as not supplied (low-values); otherwise it SHALL take the entered value as the proposed ZIP code. | medium | app/cbl/COACTUPC.cbl:1350-1355 |
| ABTP-BR-097 | Stage entered state code | design note | WHEN the operator enters '*' or leaves blank the customer's state code, THE account update input capture SHALL treat it as not supplied (low-values); otherwise it SHALL take the entered value as the proposed state code. | medium | app/cbl/COACTUPC.cbl:1336-1341 |
| ABTP-BR-098 | Stage entered customer phone numbers | design note | WHEN the operator submits the area code, prefix and line number of phone 1 and phone 2, THE account update SHALL treat each part entered as '*' or blank as not supplied and otherwise take the entered part. | medium | app/cbl/COACTUPC.cbl:1357-1397 |
| ABTP-BR-099 | Stage entered account expiry date parts | design note | WHEN the operator submits the account update screen after the account details have been fetched, THE Account Update Input Capture SHALL treat each part of the expiry date (year, month, day) entered as '*' or left blank as not supplied, and otherwise take the entered part as the proposed new expiry date part. | medium | app/cbl/COACTUPC.cbl:1165-1186 |
| ABTP-BR-100 | Stage entered card reissue date parts | design note | WHEN the operator enters '*' or leaves blank the year, month or day of the card reissue date, THE account update input capture SHALL treat that part as not supplied (low-values); otherwise it SHALL take the entered part as the proposed reissue date part. | medium | app/cbl/COACTUPC.cbl:1188-1209 |
| ABTP-BR-101 | Stage entered account open date parts | design note | WHEN account details have already been fetched and the operator submits the account open date, THE Account Update screen SHALL treat each open date part (year, month, day) entered as '*' or left blank as not supplied, and otherwise take the entered part as the proposed new value. | medium | app/cbl/COACTUPC.cbl:1047, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1144-1163 |
| ABTP-BR-102 | Stage entered social security number parts | design note | WHEN the operator enters '*' or leaves blank any of the three parts of the customer's social security number, THE account update input capture SHALL treat that part as not supplied (low-values); otherwise it SHALL take the entered part as the proposed social security number part. | medium | app/cbl/COACTUPC.cbl:1231-1252 |
| ABTP-BR-103 | Stage entered customer names | design note | WHEN account details have already been fetched and the operator submits the customer's first, middle or last name, THE Account Update screen SHALL treat each name entered as '*' or left blank as not supplied, and otherwise take the entered name as the proposed new value. | medium | app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1288-1311 |
| ABTP-BR-104 | Stage entered government identifier | design note | WHEN the operator enters '*' or leaves blank the customer's government-issued ID, THE account update input capture SHALL treat it as not supplied (low-values); otherwise it SHALL take the entered value as the proposed government-issued ID. | medium | app/cbl/COACTUPC.cbl:1399-1406 |
| ABTP-BR-105 | Stage entered government and payment identifiers | design note | WHEN account details have already been fetched and the operator submits the government-issued ID or the EFT account ID, THE Account Update screen SHALL treat each one entered as '*' or left blank as not supplied, and otherwise take the entered value as the proposed new value. | medium | app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1401-1415 |
| ABTP-BR-106 | Stage entered funds transfer account | design note | WHEN account details have already been fetched and the operator submits the EFT account ID as '*' or blank, THE Account Update screen SHALL treat it as not supplied, and otherwise take the entered value as the proposed EFT account. | medium | app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1410-1415 |
| ABTP-BR-107 | Stage entered primary holder indicator | design note | WHEN the operator enters '*' or leaves blank the primary card holder indicator, THE account update input capture SHALL treat it as not supplied (low-values); otherwise it SHALL take the entered value as the proposed primary holder indicator. | medium | app/cbl/COACTUPC.cbl:1417-1424 |
| ABTP-BR-108 | Stage entered account group | design note | WHEN the operator enters '*' or leaves blank the account group, THE account update input capture SHALL treat it as not supplied (low-values); otherwise it SHALL take the entered value as the proposed account group. | medium | app/cbl/COACTUPC.cbl:1211-1218 |

### Worked examples

- ABTP-BR-092: address line 2 = * → Address line 2 is treated as not supplied
- ABTP-BR-093: Address line 1 entered = (blank) → The proposed address line 1 is treated as not supplied (low-values).
- ABTP-BR-094: City entered = '*' → The proposed address line 3 is treated as not supplied (low-values).
- ABTP-BR-095: Country code entered = '*' → The proposed country code is treated as not supplied (low-values).
- ABTP-BR-095: Country code entered = USA → The proposed country code becomes USA.
- ABTP-BR-096: ZIP code = '*' → ZIP code is marked not supplied
- ABTP-BR-097: state = 'NY' → Proposed state code is 'NY'
- ABTP-BR-097: state = '*' → State code is marked not supplied
- ABTP-BR-099: Expiry year = 2028; Expiry month = '*'; Expiry day = 15 → The proposed expiry year is 2028, the month is not supplied (low-values) and the day is 15.
- ABTP-BR-101: Details fetched = yes; Open year = '*'; Open month = 03; Open day = (blank) → Year and day are treated as not supplied; month 03 is taken as the proposed open month
- ABTP-BR-101: Details fetched = yes; Open date = 2015 / 06 / 21 → The proposed open date is 2015-06-21
- ABTP-BR-102: SSN part 1 = '123'; SSN part 2 = '*'; SSN part 3 = '6789' → Parts 1 and 3 are taken as entered; part 2 is marked not supplied
- ABTP-BR-103: Details fetched = yes; First name = MARY; Middle name = '*'; Last name = SMITH → Proposed first name MARY, last name SMITH; middle name treated as not supplied
- ABTP-BR-104: government ID = '*' → Government ID is marked not supplied
- ABTP-BR-105: Details fetched = yes; Government ID = '*'; EFT account ID = 0123456789 → Government ID is treated as not supplied; EFT account 0123456789 is proposed
- ABTP-BR-106: Details fetched = yes; EFT account ID = (blank) → EFT account is treated as not supplied
- ABTP-BR-106: Details fetched = yes; EFT account ID = 0123456789 → Proposed EFT account is 0123456789
- ABTP-BR-107: primary holder indicator = 'Y' → Proposed primary holder indicator is 'Y'
- ABTP-BR-107: primary holder indicator = blank → Indicator is marked not supplied
- ABTP-BR-108: account group = blank → Account group is marked not supplied

## Decision tables

None.

## Design notes

- ABTP-BR-092: Edit-form binding for address line 2: blank or '*' binds to 'no change' (null), and anything else binds to the proposed value.
- ABTP-BR-093: Edit-form binding for address line 1: blank or '*' binds to 'no change', and anything else binds to the proposed value.
- ABTP-BR-094: Edit-form binding for the city, which is stored as the customer's address line 3: blank or '*' means no change.
- ABTP-BR-095: Edit-form binding for the country code: blank or '*' means no change, and anything else is the proposed country code.
- ABTP-BR-096: Edit-form binding for the ZIP code: blank or '*' means no change, and anything else is the proposed ZIP.
- ABTP-BR-097: Edit-form binding for the state code: blank or '*' means no change, and anything else is the proposed state.
- ABTP-BR-098: Edit-form binding for the area code, prefix and line number of both phones, one part at a time: blank or '*' means that part is not supplied.
- ABTP-BR-099: Edit-form binding for the year, month and day parts of the expiry date: blank or '*' means that part is not supplied.
- ABTP-BR-100: Edit-form binding for the year, month and day parts of the card reissue date: blank or '*' means that part is not supplied.
- ABTP-BR-101: Edit-form binding for the year, month and day parts of the open date: blank or '*' means that part is not supplied.
- ABTP-BR-102: Edit-form binding for the three SSN parts: blank or '*' means that part is not supplied. Keep SSN handling within the application's controls for sensitive data.
- ABTP-BR-103: Edit-form binding for the first, middle and last name: blank or '*' means no change.
- ABTP-BR-104: Edit-form binding for the government-issued id: blank or '*' means no change.
- ABTP-BR-105: The same blank-or-'*' binding applies to both the government-issued id and the EFT account id. One shared input normaliser can serve all of these fields.
- ABTP-BR-106: Edit-form binding for the EFT account id: blank or '*' means no change.
- ABTP-BR-107: Edit-form binding for the primary card holder flag: blank or '*' means no change.
- ABTP-BR-108: Edit-form binding for the account group: blank or '*' means no change.

## Open questions

- SME-060: Should operators be able to change the customer identifier on the account update screen? The old system describes it as not editable, but it still captures what is typed there and checks it for changes. (Product owner) On ABTP-BR-092, ABTP-BR-098, ABTP-BR-095, ABTP-BR-093, ABTP-BR-094, ABTP-BR-099, ABTP-BR-100, ABTP-BR-102, ABTP-BR-096, ABTP-BR-107, ABTP-BR-104, ABTP-BR-108, ABTP-BR-097, ABTP-BR-101, ABTP-BR-105, ABTP-BR-106, ABTP-BR-103.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (22 in all).
