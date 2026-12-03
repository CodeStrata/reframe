# Feature specification: Capture proposed changes to account and customer fields

**Feature:** ABTP-C09 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C09)

As an account maintenance operator, I want to type new values only into the fields I want to change, so that fields I leave blank or mark with '*' keep their current value.

After an account is fetched, the operator types new values only into the fields they want to change, and a field left blank or entered as '*' keeps its current value. It serves account maintenance operators. It must never overwrite a value the operator did not change.

**Acceptance scenarios:**

1. **Given** address line 2: *, **when** the account update processes these inputs, **then** Address line 2 is treated as not supplied (ABTP-C09-AC-01)
2. **Given** Address line 1 entered: (blank), **when** the Account Update Input Capture processes these inputs, **then** The proposed address line 1 is treated as not supplied (low-values). (ABTP-C09-AC-02)
3. **Given** City entered: '*', **when** the Account Update Input Capture processes these inputs, **then** The proposed address line 3 is treated as not supplied (low-values). (ABTP-C09-AC-03)
4. **Given** Country code entered: '*', **when** the Account Update Input Capture processes these inputs, **then** The proposed country code is treated as not supplied (low-values). (ABTP-C09-AC-04)
5. **Given** Country code entered: USA, **when** the Account Update Input Capture processes these inputs, **then** The proposed country code becomes USA. (ABTP-C09-AC-05)
6. **Given** ZIP code: '*', **when** the account update input capture processes these inputs, **then** ZIP code is marked not supplied (ABTP-C09-AC-06)
7. **Given** state: 'NY', **when** the account update input capture processes these inputs, **then** Proposed state code is 'NY' (ABTP-C09-AC-07)
8. **Given** state: '*', **when** the account update input capture processes these inputs, **then** State code is marked not supplied (ABTP-C09-AC-08)
9. **Given** Expiry year: 2028; Expiry month: '*'; Expiry day: 15, **when** the Account Update Input Capture processes these inputs, **then** The proposed expiry year is 2028, the month is not supplied (low-values) and the day is 15. (ABTP-C09-AC-09)
10. **Given** Details fetched: yes; Open year: '*'; Open month: 03; Open day: (blank), **when** the Account Update screen processes these inputs, **then** Year and day are treated as not supplied; month 03 is taken as the proposed open month (ABTP-C09-AC-10)
11. **Given** Details fetched: yes; Open date: 2015 / 06 / 21, **when** the Account Update screen processes these inputs, **then** The proposed open date is 2015-06-21 (ABTP-C09-AC-11)
12. **Given** SSN part 1: '123'; SSN part 2: '*'; SSN part 3: '6789', **when** the account update input capture processes these inputs, **then** Parts 1 and 3 are taken as entered; part 2 is marked not supplied (ABTP-C09-AC-12)
13. **Given** Details fetched: yes; First name: MARY; Middle name: '*'; Last name: SMITH, **when** the Account Update screen processes these inputs, **then** Proposed first name MARY, last name SMITH; middle name treated as not supplied (ABTP-C09-AC-13)
14. **Given** government ID: '*', **when** the account update input capture processes these inputs, **then** Government ID is marked not supplied (ABTP-C09-AC-14)
15. **Given** Details fetched: yes; Government ID: '*'; EFT account ID: 0123456789, **when** the Account Update screen processes these inputs, **then** Government ID is treated as not supplied; EFT account 0123456789 is proposed (ABTP-C09-AC-15)
16. **Given** Details fetched: yes; EFT account ID: (blank), **when** the Account Update screen processes these inputs, **then** EFT account is treated as not supplied (ABTP-C09-AC-16)
17. **Given** Details fetched: yes; EFT account ID: 0123456789, **when** the Account Update screen processes these inputs, **then** Proposed EFT account is 0123456789 (ABTP-C09-AC-17)
18. **Given** primary holder indicator: 'Y', **when** the account update input capture processes these inputs, **then** Proposed primary holder indicator is 'Y' (ABTP-C09-AC-18)
19. **Given** primary holder indicator: blank, **when** the account update input capture processes these inputs, **then** Indicator is marked not supplied (ABTP-C09-AC-19)
20. **Given** account group: blank, **when** the account update input capture processes these inputs, **then** Account group is marked not supplied (ABTP-C09-AC-20)
21. **Given** A fetched account whose phone 1 is (212) 555-0100, **when** The operator submits phone 1 with area code '*', prefix left blank and line number '0199', **then** The area code and prefix are treated as not supplied, and the line number 0199 is taken as the proposed new line number (ABTP-C09-AC-21)
22. **Given** A fetched account, **when** The operator submits phone 2 with area code '646', prefix '555' and line number '0123', **then** All three parts, 646, 555 and 0123, are taken as the proposed phone 2 (ABTP-C09-AC-22)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C09-N-01**: The system shall treat any account or customer field that the operator leaves blank or enters as '*' as unchanged, and take any other entry as the proposed new value. This covers the address lines, city, state, ZIP, country, each part of both phone numbers, each part of the open, expiry and reissue dates, each part of the SSN, the names, the government id, the EFT account, the primary holder flag and the account group. (restates ABTP-REQ-F-078, ABTP-REQ-F-079, ABTP-REQ-F-080, ABTP-REQ-F-081, ABTP-REQ-F-082, ABTP-REQ-F-083, ABTP-REQ-F-084, ABTP-REQ-F-085)

## Requirements

### Functional requirements

- **ABTP-REQ-F-078** (design note): The system shall treat any account or customer field that the operator leaves blank or enters as '*' as unchanged, and take any other entry as the proposed new value. This covers the address lines, city, state, ZIP, country, each part of both phone numbers, each part of the open, expiry and reissue dates, each part of the SSN, the names, the government id, the EFT account, the primary holder flag and the account group. *As built today:* When the operator submits the account update screen after the account details have been fetched, the system shall treat address line 1, address line 2 and the city entered as '*' or left blank as not supplied, and otherwise take the entered text as the proposed new address line 1, address line 2 and address line 3 respectively. Rules: ABTP-BR-092, ABTP-BR-093, ABTP-BR-094.
- **ABTP-REQ-F-079** (design note): The system shall treat any account or customer field that the operator leaves blank or enters as '*' as unchanged, and take any other entry as the proposed new value. This covers the address lines, city, state, ZIP, country, each part of both phone numbers, each part of the open, expiry and reissue dates, each part of the SSN, the names, the government id, the EFT account, the primary holder flag and the account group. *As built today:* When the operator submits the account update screen after the account details have been fetched, the system shall treat a country code, state code or ZIP code entered as '*' or left blank as not supplied, and otherwise take the entered value as the proposed new country code, state code or ZIP code. Rules: ABTP-BR-095, ABTP-BR-096, ABTP-BR-097.
- **ABTP-REQ-F-080** (design note): The system shall treat any account or customer field that the operator leaves blank or enters as '*' as unchanged, and take any other entry as the proposed new value. This covers the address lines, city, state, ZIP, country, each part of both phone numbers, each part of the open, expiry and reissue dates, each part of the SSN, the names, the government id, the EFT account, the primary holder flag and the account group. *As built today:* When the operator submits the area code, prefix and line number of phone 1 and phone 2, the system shall treat each part entered as '*' or blank as not supplied and otherwise take the entered part. Rules: ABTP-BR-098.
- **ABTP-REQ-F-081** (design note): The system shall treat any account or customer field that the operator leaves blank or enters as '*' as unchanged, and take any other entry as the proposed new value. This covers the address lines, city, state, ZIP, country, each part of both phone numbers, each part of the open, expiry and reissue dates, each part of the SSN, the names, the government id, the EFT account, the primary holder flag and the account group. *As built today:* When the operator submits the account update screen after the account details have been fetched, the system shall treat each year, month and day part of the account open date, expiry date and card reissue date entered as '*' or left blank as not supplied, and otherwise take the entered part as the proposed new date part. Rules: ABTP-BR-099, ABTP-BR-100, ABTP-BR-101.
- **ABTP-REQ-F-082** (design note): The system shall treat any account or customer field that the operator leaves blank or enters as '*' as unchanged, and take any other entry as the proposed new value. This covers the address lines, city, state, ZIP, country, each part of both phone numbers, each part of the open, expiry and reissue dates, each part of the SSN, the names, the government id, the EFT account, the primary holder flag and the account group. *As built today:* When the operator enters '*' or leaves blank any of the three parts of the customer's social security number, the system shall treat that part as not supplied, and otherwise take the entered part as the proposed social security number part. Rules: ABTP-BR-102.
- **ABTP-REQ-F-083** (design note): The system shall treat any account or customer field that the operator leaves blank or enters as '*' as unchanged, and take any other entry as the proposed new value. This covers the address lines, city, state, ZIP, country, each part of both phone numbers, each part of the open, expiry and reissue dates, each part of the SSN, the names, the government id, the EFT account, the primary holder flag and the account group. *As built today:* When account details have already been fetched and the operator submits the customer's first, middle or last name, the system shall treat each name entered as '*' or left blank as not supplied, and otherwise take the entered name as the proposed new value. Rules: ABTP-BR-103.
- **ABTP-REQ-F-084** (design note): The system shall treat any account or customer field that the operator leaves blank or enters as '*' as unchanged, and take any other entry as the proposed new value. This covers the address lines, city, state, ZIP, country, each part of both phone numbers, each part of the open, expiry and reissue dates, each part of the SSN, the names, the government id, the EFT account, the primary holder flag and the account group. *As built today:* When account details have already been fetched and the operator submits the government-issued ID or the EFT account ID, the system shall treat each one entered as '*' or left blank as not supplied, and otherwise take the entered value as the proposed new value. Rules: ABTP-BR-104, ABTP-BR-105, ABTP-BR-106.
- **ABTP-REQ-F-085** (design note): The system shall treat any account or customer field that the operator leaves blank or enters as '*' as unchanged, and take any other entry as the proposed new value. This covers the address lines, city, state, ZIP, country, each part of both phone numbers, each part of the open, expiry and reissue dates, each part of the SSN, the names, the government id, the EFT account, the primary holder flag and the account group. *As built today:* When the operator enters '*' or leaves blank the primary card holder indicator or the account group, the system shall treat it as not supplied, and otherwise take the entered value as the proposed primary holder indicator or account group. Rules: ABTP-BR-107, ABTP-BR-108.

### Business rules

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

- SME-060: Should operators be able to change the customer identifier on the account update screen? The old system describes it as not editable, but it still captures what is typed there and checks it for changes. (Product owner) On ABTP-BR-092, ABTP-BR-098, ABTP-BR-095, ABTP-BR-093, ABTP-BR-094, ABTP-BR-099, ABTP-BR-100, ABTP-BR-102, ABTP-BR-096, ABTP-BR-107, ABTP-BR-104, ABTP-BR-108, ABTP-BR-097, ABTP-BR-101, ABTP-BR-105, ABTP-BR-106, ABTP-BR-103.

### Decision table gaps

None.
