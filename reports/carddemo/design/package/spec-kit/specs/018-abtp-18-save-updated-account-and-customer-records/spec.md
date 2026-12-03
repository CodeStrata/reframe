# Feature specification: Save updated account and customer records

**Feature:** ABTP-C18 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C18)

As an account maintenance operator, I want my confirmed changes written to the account and customer records in the stored formats, provided nobody else changed them meanwhile, so that the master data is updated correctly.

Turns the operator's confirmed entries into the updated account and customer records, in the formats the stored records use, provided nobody changed them since they were fetched. It serves account maintenance operators and everything downstream that reads the account and customer master data. It must never overwrite someone else's change or store dates, phones or SSN in a different format.

**Acceptance scenarios:**

1. **Given** locked account record: unchanged since fetch; entered credit limit: 5000.00, **when** the account update processes these inputs, **then** The account record to be written carries credit limit 5000.00 (ABTP-C18-AC-01)
2. **Given** SSN entered: 123 / 45 / 6789, **when** the account update processes these inputs, **then** SSN stored as 123456789 (ABTP-C18-AC-02)
3. **Given** A confirmed update with Open Date year 2020, month 01, day 05 and Date of Birth 1985 / 11 / 30, **when** The account and customer are saved, **then** The account open date is stored as '2020-01-05' and the customer date of birth as '1985-11-30' (ABTP-C18-AC-03)
4. **Given** A confirmed update with Phone Number 1 area code 212, prefix 555, line number 1234, **when** The customer is saved, **then** Phone Number 1 is stored as '(212)555-1234' (ABTP-C18-AC-04)
5. **Given** A confirmed update where the operator entered account group 'GOLD', **when** The account is saved, **then** 'GOLD' is written immediately after the current cycle debit, where the account master keeps the account ZIP code, and the account master's group field is left blank (ABTP-C18-AC-05)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C18-N-01**: The system shall build the updated account and customer from the operator's entered values only when the stored account and customer still match what was first fetched. (restates ABTP-REQ-F-152)
- **ABTP-C18-N-02**: The system shall store account open, expiry and reissue dates and the customer date of birth as YYYY-MM-DD, phone numbers as '(area code)prefix-line number', and the SSN as one 9-digit number without separators. (restates ABTP-REQ-F-153, ABTP-REQ-F-154, ABTP-REQ-F-155)
- **ABTP-C18-N-03**: The system shall save the account group the operator enters with the account; the legacy save writes it where the account keeps its ZIP code and leaves the group blank, which the owner must confirm or correct. (restates ABTP-REQ-F-156)

## Requirements

### Functional requirements

- **ABTP-REQ-F-152** (design note): The system shall build the updated account and customer from the operator's entered values only when the stored account and customer still match what was first fetched. *As built today:* When the operator confirms a save and the locked account and customer records still match the values first fetched, the system shall build new account and customer records from the entered values. Rules: ABTP-BR-176.
- **ABTP-REQ-F-153** (design note): The system shall store account open, expiry and reissue dates and the customer date of birth as YYYY-MM-DD, phone numbers as '(area code)prefix-line number', and the SSN as one 9-digit number without separators. *As built today:* The system shall store the account open, expiry and reissue dates and the customer date of birth as year-month-day separated by hyphens. Rules: ABTP-BR-177.
- **ABTP-REQ-F-154** (design note): The system shall store account open, expiry and reissue dates and the customer date of birth as YYYY-MM-DD, phone numbers as '(area code)prefix-line number', and the SSN as one 9-digit number without separators. *As built today:* The system shall store each customer phone number as '(' area code ')' prefix '-' line number. Rules: ABTP-BR-178.
- **ABTP-REQ-F-155** (design note): The system shall store account open, expiry and reissue dates and the customer date of birth as YYYY-MM-DD, phone numbers as '(area code)prefix-line number', and the SSN as one 9-digit number without separators. *As built today:* The system shall store the customer SSN as one 9-digit number without separators. Rules: ABTP-BR-179.
- **ABTP-REQ-F-156** (design note): The system shall save the account group the operator enters with the account; the legacy save writes it where the account keeps its ZIP code and leaves the group blank, which the owner must confirm or correct. *As built today:* The system shall place the entered account group immediately after the current cycle debit in the record it writes, which is where the account master keeps the account ZIP code, leaving the master's group field blank. Rules: ABTP-BR-180.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-176 | Prepare account and customer update records | design note | WHEN the operator confirms a save and the locked account and customer records still match the values first fetched, THE account update SHALL build new account and customer records from the entered values. | high | app/cbl/COACTUPC.cbl:3940-3959, app/cbl/COACTUPC.cbl:3976-4002, app/cbl/COACTUPC.cbl:4027-4052, app/cbl/COACTUPC.cbl:418-433 |
| ABTP-BR-177 | Prepare account and customer update records | design note | THE account update SHALL store the account open, expiry and reissue dates and the customer date of birth as year-month-day separated by hyphens. | high | app/cbl/COACTUPC.cbl:3940-3959, app/cbl/COACTUPC.cbl:3976-4002, app/cbl/COACTUPC.cbl:4027-4052, app/cbl/COACTUPC.cbl:418-433 |
| ABTP-BR-178 | Prepare account and customer update records | design note | THE account update SHALL store each customer phone number as '(' area code ')' prefix '-' line number. | high | app/cbl/COACTUPC.cbl:3940-3959, app/cbl/COACTUPC.cbl:3976-4002, app/cbl/COACTUPC.cbl:4027-4052, app/cbl/COACTUPC.cbl:418-433 |
| ABTP-BR-179 | Formatting of updated account and customer records on save | design note | THE account update SHALL store the customer SSN as one 9-digit number without separators. | high | app/cbl/COACTUPC.cbl:3940-3959, app/cbl/COACTUPC.cbl:3976-4002, app/cbl/COACTUPC.cbl:4027-4052, app/cbl/COACTUPC.cbl:418-433 |
| ABTP-BR-180 | Formatting of updated account and customer records on save | design note | THE account update SHALL place the entered account group immediately after the current cycle debit in the record it writes, which is where the account master keeps the account ZIP code, leaving the master's group field blank. | high | app/cbl/COACTUPC.cbl:3940-3959, app/cbl/COACTUPC.cbl:3976-4002, app/cbl/COACTUPC.cbl:4027-4052, app/cbl/COACTUPC.cbl:418-433 |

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

- SME-067: When an account update is saved, must the account and customer changes succeed or fail together? Today the account change can be saved even if the customer change then fails. (Architecture team) On ABTP-BR-178.
- SME-068: How should the account and customer records be locked while an update is saved, and when should the operator see 'Could not lock account record for update'? (Architecture team) On ABTP-BR-178.
- DEF-006: Is this intended? The account update record has no ZIP field, unlike the account master layout. Each save writes the group id into the master's ZIP position and blanks the master's group id field. (Subject-matter expert) On ABTP-BR-178, ABTP-BR-180.

### Decision table gaps

None.
