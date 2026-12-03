# Feature specification: Edit account and customer details on the update screen

**Feature:** ABTP-C12 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C12)

As an account maintenance operator, I want the update screen to let me edit only the right fields at each step and to read my entries correctly, so that I can propose changes to an account and its customer without touching fields that must not change.

The account update screen lets the operator edit only the fields that may change at each step, and reads their entries so that blank or '*' means no change. It serves account maintenance operators. It must never let anyone change the account id, customer number or country, and must allow no edits while a change awaits confirmation or after it has been saved.

**Acceptance scenarios:**

1. **Given** Screen state: details shown ('S'), **when** the account update processes these inputs, **then** Credit limit, names, address lines and phone numbers can be typed over. (ABTP-C12-AC-01)
2. **Given** Screen state: changes not OK ('E'), **when** the account update processes these inputs, **then** Account id, customer number and country cannot be changed. (ABTP-C12-AC-02)
3. **Given** Screen state: details not fetched, **when** the account update processes these inputs, **then** Only the account id can be entered. (ABTP-C12-AC-03)
4. **Given** Screen state: changes validated, awaiting F5 confirmation, **when** the account update processes these inputs, **then** No field can be edited. (ABTP-C12-AC-04)
5. **Given** Details fetched: yes; Customer ID shown: 000000001, **when** the Account Update screen processes these inputs, **then** The proposed customer ID is 000000001, unchanged from the one shown (ABTP-C12-AC-05)
6. **Given** FICO score entry: '*', **when** the account update processes these inputs, **then** Proposed FICO score is empty (low-values); it is checked later against the 300-850 range. (ABTP-C12-AC-06)
7. **Given** FICO score entry: 720, **when** the account update processes these inputs, **then** Proposed FICO score is 720. (ABTP-C12-AC-07)
8. **Given** Active status entry: blank, **when** the account update processes these inputs, **then** Proposed active status is empty (low-values); the later Y/N check flags it. (ABTP-C12-AC-08)
9. **Given** Active status entry: 'N', **when** the account update processes these inputs, **then** Proposed active status is 'N'. (ABTP-C12-AC-09)
10. **Given** Birth year: 1980; Birth month: '*'; Birth day: 15, **when** the account update processes these inputs, **then** Proposed birth year 1980, birth month empty (low-values), birth day 15. (ABTP-C12-AC-10)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C12-N-01**: The system shall let the operator edit the account status, limits, balances, cycle amounts and open, expiry and reissue dates, and the customer's SSN, date of birth, FICO score, names, address except country, both phone numbers, government id, EFT account and primary holder flag, once details are shown or after a failed validation. (restates ABTP-REQ-F-098)
- **ABTP-C12-N-02**: The system shall never let the operator change the account id, customer number or country of an account being updated. (restates ABTP-REQ-F-099, ABTP-REQ-F-102)
- **ABTP-C12-N-03**: The system shall allow only the account number to be entered until account details are fetched, and allow no edits while a change awaits confirmation or once it has been saved. (restates ABTP-REQ-F-100, ABTP-REQ-F-101)
- **ABTP-C12-N-04**: The system shall treat a FICO score, account active status or date-of-birth part that is left blank or entered as '*' as unchanged, and take any other entry as the proposed new value. (restates ABTP-REQ-F-103, ABTP-REQ-F-104, ABTP-REQ-F-105)

## Requirements

### Functional requirements

- **ABTP-REQ-F-098** (formatting): The system shall let the operator edit the account status, limits, balances, cycle amounts and open, expiry and reissue dates, and the customer's SSN, date of birth, FICO score, names, address except country, both phone numbers, government id, EFT account and primary holder flag, once details are shown or after a failed validation. *As built today:* While the account update screen is sent with the details shown or with changes that have failed validation, the system shall let the operator edit the account status, limits, balances, cycle amounts, open/expiry/reissue dates, customer SSN, date of birth, FICO score, names, address (except country), both phone numbers, government id, EFT account and primary holder flag. Rules: ABTP-BR-121.
- **ABTP-REQ-F-099** (formatting): The system shall never let the operator change the account id, customer number or country of an account being updated. *As built today:* While the account update screen is sent with the details shown or with changes that have failed validation, the system shall protect the account id, customer number and country (country because most edits are USA-specific). Rules: ABTP-BR-122.
- **ABTP-REQ-F-100** (formatting): The system shall allow only the account number to be entered until account details are fetched, and allow no edits while a change awaits confirmation or once it has been saved. *As built today:* While the account details have not been fetched, or the screen is in any state other than shown, failed validation, awaiting confirmation or done, the system shall protect all fields except the account id. Rules: ABTP-BR-123.
- **ABTP-REQ-F-101** (formatting): The system shall allow only the account number to be entered until account details are fetched, and allow no edits while a change awaits confirmation or once it has been saved. *As built today:* While the changes have been validated and await confirmation, or have been saved, the system shall protect every field on the screen. Rules: ABTP-BR-124.
- **ABTP-REQ-F-102** (design note): The system shall never let the operator change the account id, customer number or country of an account being updated. *As built today:* While the account details have already been fetched, when the customer ID comes back from the screen as '*' or blank, the system shall treat it as not supplied, and otherwise take the returned value as the proposed customer ID, which the operator cannot edit. Rules: ABTP-BR-125.
- **ABTP-REQ-F-103** (design note): The system shall treat a FICO score, account active status or date-of-birth part that is left blank or entered as '*' as unchanged, and take any other entry as the proposed new value. *As built today:* When the operator submits the account update screen after the account details have been fetched, the system shall treat a credit (FICO) score entry of '*' or blank as no score entered and otherwise take the entered value as the proposed new score. Rules: ABTP-BR-126.
- **ABTP-REQ-F-104** (design note): The system shall treat a FICO score, account active status or date-of-birth part that is left blank or entered as '*' as unchanged, and take any other entry as the proposed new value. *As built today:* When the operator submits the account update screen after the account details have been fetched, the system shall treat an account active status entry of '*' or blank as no status entered and otherwise take the entered value as the proposed new active status. Rules: ABTP-BR-127.
- **ABTP-REQ-F-105** (design note): The system shall treat a FICO score, account active status or date-of-birth part that is left blank or entered as '*' as unchanged, and take any other entry as the proposed new value. *As built today:* When the operator submits the account update screen after the account details have been fetched, the system shall treat each part of the customer's date of birth (year, month, day) entered as '*' or blank as not entered and otherwise take the entered part as the proposed new value. Rules: ABTP-BR-128.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-121 | Fields editable during update | formatting | WHEN the account update screen is sent while the details are shown or the changes have failed validation, THE account update SHALL let the operator edit the account status, limits, balances, cycle amounts, open/expiry/reissue dates, customer SSN, date of birth, FICO score, names, address (except country), both phone numbers, government id, EFT account and primary holder flag. | medium | app/cbl/COACTUPC.cbl:2986-3007, app/cbl/COACTUPC.cbl:3441-3496, app/cbl/COACTUPC.cbl:3500-3564 |
| ABTP-BR-122 | Fields editable during update | formatting | WHEN the account update screen is sent while the details are shown or the changes have failed validation, THE account update SHALL protect the account id, customer number and country (country because most edits are USA-specific). | medium | app/cbl/COACTUPC.cbl:2986-3007, app/cbl/COACTUPC.cbl:3441-3496, app/cbl/COACTUPC.cbl:3500-3564 |
| ABTP-BR-123 | Fields editable during update | formatting | WHEN the account details have not been fetched, or the screen is in any state other than shown, failed validation, awaiting confirmation or done, THE account update SHALL protect all fields except the account id. | medium | app/cbl/COACTUPC.cbl:2986-3007, app/cbl/COACTUPC.cbl:3441-3496, app/cbl/COACTUPC.cbl:3500-3564 |
| ABTP-BR-124 | Fields editable during update | formatting | WHEN the changes have been validated and await confirmation, or have been saved, THE account update SHALL protect every field on the screen. | medium | app/cbl/COACTUPC.cbl:2986-3007, app/cbl/COACTUPC.cbl:3441-3496, app/cbl/COACTUPC.cbl:3500-3564 |
| ABTP-BR-125 | Stage entered customer identifier | design note | WHEN account details have already been fetched and the customer ID comes back from the screen as '*' or blank, THE Account Update screen SHALL treat it as not supplied, and otherwise take the returned value as the proposed customer ID; the operator cannot edit this field. | medium | app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1222-1229, app/cbl/COACTUPC.cbl:3531 |
| ABTP-BR-126 | Stage entered credit score | design note | WHEN the operator submits the account update screen after the account details have been fetched, THE account update SHALL treat a credit (FICO) score entry of '*' or blank as no score entered (low-values) and otherwise take the entered value as the proposed new score (ACUP-NEW-CUST-FICO-SCORE-X). | medium | app/cbl/COACTUPC.cbl:1279-1284, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:2514-2531 |
| ABTP-BR-127 | Stage entered account active status | design note | WHEN the operator submits the account update screen after the account details have been fetched, THE account update SHALL treat an account active status entry of '*' or blank as no status entered (low-values) and otherwise take the entered value as the proposed new active status (ACUP-NEW-ACTIVE-STATUS). | medium | app/cbl/COACTUPC.cbl:1065-1070, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1473-1474 |
| ABTP-BR-128 | Stage entered date of birth parts | design note | WHEN the operator submits the account update screen after the account details have been fetched, THE account update SHALL treat each part of the customer's date of birth (year, month, day) entered as '*' or blank as not entered (low-values) and otherwise take the entered part as the proposed new value. | medium | app/cbl/COACTUPC.cbl:1256-1275, app/cbl/COACTUPC.cbl:1060-1062 |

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

- SME-060: Should operators be able to change the customer identifier on the account update screen? The old system describes it as not editable, but it still captures what is typed there and checks it for changes. (Product owner) On ABTP-BR-125, ABTP-BR-126, ABTP-BR-127, ABTP-BR-128.

### Decision table gaps

- Field protection on the account update screen: The rules protect every field except the account id but do not state outright that the account id is editable before details are fetched; confirm.
- Field protection on the account update screen: R9 lists 'done' among the states it excludes while R10 says 'saved'; confirm that 'done' and 'saved' are the same state.
