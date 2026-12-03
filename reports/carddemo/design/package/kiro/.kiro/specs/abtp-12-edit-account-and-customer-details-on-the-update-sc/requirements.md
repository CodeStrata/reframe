# Requirements: Edit account and customer details on the update screen (ABTP-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk high

## Introduction

The account update screen lets the operator edit only the fields that may change at each step, and reads their entries so that blank or '*' means no change. It serves account maintenance operators. It must never let anyone change the account id, customer number or country, and must allow no edits while a change awaits confirmation or after it has been saved.

**User story:** As an account maintenance operator, I want the update screen to let me edit only the right fields at each step and to read my entries correctly, so that I can propose changes to an account and its customer without touching fields that must not change.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C12-N-01**: The system shall let the operator edit the account status, limits, balances, cycle amounts and open, expiry and reissue dates, and the customer's SSN, date of birth, FICO score, names, address except country, both phone numbers, government id, EFT account and primary holder flag, once details are shown or after a failed validation. (restates ABTP-REQ-F-098)
- **ABTP-C12-N-02**: The system shall never let the operator change the account id, customer number or country of an account being updated. (restates ABTP-REQ-F-099, ABTP-REQ-F-102)
- **ABTP-C12-N-03**: The system shall allow only the account number to be entered until account details are fetched, and allow no edits while a change awaits confirmation or once it has been saved. (restates ABTP-REQ-F-100, ABTP-REQ-F-101)
- **ABTP-C12-N-04**: The system shall treat a FICO score, account active status or date-of-birth part that is left blank or entered as '*' as unchanged, and take any other entry as the proposed new value. (restates ABTP-REQ-F-103, ABTP-REQ-F-104, ABTP-REQ-F-105)

## Requirements

### Requirement 1: ABTP-REQ-F-098 (formatting)

**Business need (ABTP-C12-N-01):** The system shall let the operator edit the account status, limits, balances, cycle amounts and open, expiry and reissue dates, and the customer's SSN, date of birth, FICO score, names, address except country, both phone numbers, government id, EFT account and primary holder flag, once details are shown or after a failed validation.

**As built today:** While the account update screen is sent with the details shown or with changes that have failed validation, the system shall let the operator edit the account status, limits, balances, cycle amounts, open/expiry/reissue dates, customer SSN, date of birth, FICO score, names, address (except country), both phone numbers, government id, EFT account and primary holder flag.

#### Acceptance criteria

1. While the account update screen is sent with the details shown or with changes that have failed validation, the system shall let the operator edit the account status, limits, balances, cycle amounts, open/expiry/reissue dates, customer SSN, date of birth, FICO score, names, address (except country), both phone numbers, government id, EFT account and primary holder flag. (rules ABTP-BR-121)
2. GIVEN Screen state: details shown ('S') WHEN the account update processes these inputs THEN Credit limit, names, address lines and phone numbers can be typed over. (ABTP-C12-AC-01; ABTP-BR-121)

### Requirement 2: ABTP-REQ-F-099 (formatting)

**Business need (ABTP-C12-N-02):** The system shall never let the operator change the account id, customer number or country of an account being updated.

**As built today:** While the account update screen is sent with the details shown or with changes that have failed validation, the system shall protect the account id, customer number and country (country because most edits are USA-specific).

#### Acceptance criteria

1. While the account update screen is sent with the details shown or with changes that have failed validation, the system shall protect the account id, customer number and country (country because most edits are USA-specific). (rules ABTP-BR-122)
2. GIVEN Screen state: changes not OK ('E') WHEN the account update processes these inputs THEN Account id, customer number and country cannot be changed. (ABTP-C12-AC-02; ABTP-BR-122)

### Requirement 3: ABTP-REQ-F-100 (formatting)

**Business need (ABTP-C12-N-03):** The system shall allow only the account number to be entered until account details are fetched, and allow no edits while a change awaits confirmation or once it has been saved.

**As built today:** While the account details have not been fetched, or the screen is in any state other than shown, failed validation, awaiting confirmation or done, the system shall protect all fields except the account id.

#### Acceptance criteria

1. While the account details have not been fetched, or the screen is in any state other than shown, failed validation, awaiting confirmation or done, the system shall protect all fields except the account id. (rules ABTP-BR-123)
2. GIVEN Screen state: details not fetched WHEN the account update processes these inputs THEN Only the account id can be entered. (ABTP-C12-AC-03; ABTP-BR-123)

### Requirement 4: ABTP-REQ-F-101 (formatting)

**Business need (ABTP-C12-N-03):** The system shall allow only the account number to be entered until account details are fetched, and allow no edits while a change awaits confirmation or once it has been saved.

**As built today:** While the changes have been validated and await confirmation, or have been saved, the system shall protect every field on the screen.

#### Acceptance criteria

1. While the changes have been validated and await confirmation, or have been saved, the system shall protect every field on the screen. (rules ABTP-BR-124)
2. GIVEN Screen state: changes validated, awaiting F5 confirmation WHEN the account update processes these inputs THEN No field can be edited. (ABTP-C12-AC-04; ABTP-BR-124)

### Requirement 5: ABTP-REQ-F-102 (design note)

**Business need (ABTP-C12-N-02):** The system shall never let the operator change the account id, customer number or country of an account being updated.

**As built today:** While the account details have already been fetched, when the customer ID comes back from the screen as '*' or blank, the system shall treat it as not supplied, and otherwise take the returned value as the proposed customer ID, which the operator cannot edit.

#### Acceptance criteria

1. While the account details have already been fetched, when the customer ID comes back from the screen as '*' or blank, the system shall treat it as not supplied, and otherwise take the returned value as the proposed customer ID, which the operator cannot edit. (rules ABTP-BR-125)
2. GIVEN Details fetched: yes; Customer ID shown: 000000001 WHEN the Account Update screen processes these inputs THEN The proposed customer ID is 000000001, unchanged from the one shown (ABTP-C12-AC-05; ABTP-BR-125)

### Requirement 6: ABTP-REQ-F-103 (design note)

**Business need (ABTP-C12-N-04):** The system shall treat a FICO score, account active status or date-of-birth part that is left blank or entered as '*' as unchanged, and take any other entry as the proposed new value.

**As built today:** When the operator submits the account update screen after the account details have been fetched, the system shall treat a credit (FICO) score entry of '*' or blank as no score entered and otherwise take the entered value as the proposed new score.

#### Acceptance criteria

1. When the operator submits the account update screen after the account details have been fetched, the system shall treat a credit (FICO) score entry of '*' or blank as no score entered and otherwise take the entered value as the proposed new score. (rules ABTP-BR-126)
2. GIVEN FICO score entry: '*' WHEN the account update processes these inputs THEN Proposed FICO score is empty (low-values); it is checked later against the 300-850 range. (ABTP-C12-AC-06; ABTP-BR-126)
3. GIVEN FICO score entry: 720 WHEN the account update processes these inputs THEN Proposed FICO score is 720. (ABTP-C12-AC-07; ABTP-BR-126)

### Requirement 7: ABTP-REQ-F-104 (design note)

**Business need (ABTP-C12-N-04):** The system shall treat a FICO score, account active status or date-of-birth part that is left blank or entered as '*' as unchanged, and take any other entry as the proposed new value.

**As built today:** When the operator submits the account update screen after the account details have been fetched, the system shall treat an account active status entry of '*' or blank as no status entered and otherwise take the entered value as the proposed new active status.

#### Acceptance criteria

1. When the operator submits the account update screen after the account details have been fetched, the system shall treat an account active status entry of '*' or blank as no status entered and otherwise take the entered value as the proposed new active status. (rules ABTP-BR-127)
2. GIVEN Active status entry: blank WHEN the account update processes these inputs THEN Proposed active status is empty (low-values); the later Y/N check flags it. (ABTP-C12-AC-08; ABTP-BR-127)
3. GIVEN Active status entry: 'N' WHEN the account update processes these inputs THEN Proposed active status is 'N'. (ABTP-C12-AC-09; ABTP-BR-127)

### Requirement 8: ABTP-REQ-F-105 (design note)

**Business need (ABTP-C12-N-04):** The system shall treat a FICO score, account active status or date-of-birth part that is left blank or entered as '*' as unchanged, and take any other entry as the proposed new value.

**As built today:** When the operator submits the account update screen after the account details have been fetched, the system shall treat each part of the customer's date of birth (year, month, day) entered as '*' or blank as not entered and otherwise take the entered part as the proposed new value.

#### Acceptance criteria

1. When the operator submits the account update screen after the account details have been fetched, the system shall treat each part of the customer's date of birth (year, month, day) entered as '*' or blank as not entered and otherwise take the entered part as the proposed new value. (rules ABTP-BR-128)
2. GIVEN Birth year: 1980; Birth month: '*'; Birth day: 15 WHEN the account update processes these inputs THEN Proposed birth year 1980, birth month empty (low-values), birth day 15. (ABTP-C12-AC-10; ABTP-BR-128)
