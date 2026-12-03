# Feature specification: Validate account status, holder flag and amounts

**Feature:** ABTP-C15 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C15)

As an account maintenance operator, I want the account status, primary holder flag, limits and balances I enter to be checked, so that only well-formed account values are saved.

Checks the account status, primary card holder flag, credit and cash limits, current balance and cycle credit and debit entered on an account update. It serves account maintenance operators. It must never save a yes/no flag other than Y or N, or a missing or malformed amount.

**Acceptance scenarios:**

1. **Given** Account Status: N, **when** the account update screen processes these inputs, **then** Accepted (ABTP-C15-AC-01)
2. **Given** Credit limit entered: *, **when** the Account Update screen processes these inputs, **then** The credit limit is held as not supplied. (ABTP-C15-AC-02)
3. **Given** Current cycle debit entered: (blank), **when** the Account Update screen processes these inputs, **then** The cycle debit is held as not supplied. (ABTP-C15-AC-03)
4. **Given** Credit limit entered: 7,500.00, **when** the Account Update screen processes these inputs, **then** Proposed credit limit is 7500.00. (ABTP-C15-AC-04)
5. **Given** Cash credit limit entered: -200, **when** the Account Update screen processes these inputs, **then** Proposed cash credit limit is -200.00. (ABTP-C15-AC-05)
6. **Given** An account being updated with Account Status left blank and no earlier error, **when** The operator submits the change, **then** The change is rejected with 'Account Status must be supplied.' (ABTP-C15-AC-06)
7. **Given** An account being updated with Primary Card Holder entered as '*' and no earlier error, **when** The operator submits the change, **then** The change is rejected with 'Primary Card Holder must be supplied.' (ABTP-C15-AC-07)
8. **Given** A changed account whose Cash Credit Limit is blank and no earlier error, **when** The operator submits the change, **then** The input is rejected with 'Cash Credit Limit must be supplied.' (ABTP-C15-AC-08)
9. **Given** A changed account whose Credit Limit is entered as '12A0.00' and no earlier error, **when** The operator submits the change, **then** The input is rejected with 'Credit Limit is not valid' (ABTP-C15-AC-09)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C15-N-01**: The system shall require Account Status and Primary Card Holder to be supplied and to be 'Y' or 'N', rejecting them with '<field> must be supplied.' or '<field> must be Y or N.' (restates ABTP-REQ-F-127, ABTP-REQ-F-128)
- **ABTP-C15-N-02**: The system shall accept Credit Limit, Cash Credit Limit, Current Balance, Current Cycle Credit and Current Cycle Debit as signed currency amounts (commas, decimal point and sign allowed), treating a blank or '*' entry as not supplied. (restates ABTP-REQ-F-129, ABTP-REQ-F-130)
- **ABTP-C15-N-03**: The system shall reject a changed account whose amount is missing with '<field name> must be supplied.' or malformed with '<field name> is not valid', using the names 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit'. (restates ABTP-REQ-F-131, ABTP-REQ-F-132)

## Requirements

### Functional requirements

- **ABTP-REQ-F-127** (business rule): The system shall require Account Status and Primary Card Holder to be supplied and to be 'Y' or 'N', rejecting them with '<field> must be supplied.' or '<field> must be Y or N.' *As built today:* If an account being updated has its Account Status or Primary Card Holder indicator left blank, spaces, zero or '*', then the system shall reject the change with '<field> must be supplied.' (for example 'Account Status must be supplied.'). Rules: ABTP-BR-151.
- **ABTP-REQ-F-128** (business rule): The system shall require Account Status and Primary Card Holder to be supplied and to be 'Y' or 'N', rejecting them with '<field> must be supplied.' or '<field> must be Y or N.' *As built today:* If the Account Status or Primary Card Holder indicator holds any value other than uppercase 'Y' or 'N', then the system shall reject the change with '<field> must be Y or N.' and stop checking that indicator. Rules: ABTP-BR-152.
- **ABTP-REQ-F-129** (design note): The system shall accept Credit Limit, Cash Credit Limit, Current Balance, Current Cycle Credit and Current Cycle Debit as signed currency amounts (commas, decimal point and sign allowed), treating a blank or '*' entry as not supplied. *As built today:* When the operator submits the account update screen after the account has been fetched and enters '*' or leaves blank the credit limit, cash credit limit, current balance, current cycle credit or current cycle debit, the system shall treat that amount as not supplied. Rules: ABTP-BR-153.
- **ABTP-REQ-F-130** (design note): The system shall accept Credit Limit, Cash Credit Limit, Current Balance, Current Cycle Credit and Current Cycle Debit as signed currency amounts (commas, decimal point and sign allowed), treating a blank or '*' entry as not supplied. *As built today:* When one of those five amounts is entered as a valid currency value (commas, decimal point and a sign allowed), the system shall keep the text as entered and convert it to its signed numeric amount as the proposed new value. Rules: ABTP-BR-154.
- **ABTP-REQ-F-131** (business rule): The system shall reject a changed account whose amount is missing with '<field name> must be supplied.' or malformed with '<field name> is not valid', using the names 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit'. *As built today:* If the submitted changes differ from the account on file and any of the five amounts is not supplied, then the system shall reject the input with '<field name> must be supplied.' (field names 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit', 'Current Cycle Debit Limit'). Rules: ABTP-BR-155.
- **ABTP-REQ-F-132** (business rule): The system shall reject a changed account whose amount is missing with '<field name> must be supplied.' or malformed with '<field name> is not valid', using the names 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit'. *As built today:* If the submitted changes differ from the account on file and any of the five amounts is not a valid currency value, then the system shall reject the input with '<field name> is not valid'. Rules: ABTP-BR-156.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-151 | Require yes or no answer | business rule | WHEN an account being updated has its Account Status or Primary Card Holder indicator left blank, spaces, zero or '*', THE account update screen SHALL reject the change with '<field> must be supplied.' (for example 'Account Status must be supplied.'). | high | app/cbl/COACTUPC.cbl:76-80, app/cbl/COACTUPC.cbl:1419-1424, app/cbl/COACTUPC.cbl:1472-1476, app/cbl/COACTUPC.cbl:1657-1662 |
| ABTP-BR-152 | Require yes or no answer | business rule | WHEN the Account Status or Primary Card Holder indicator holds any value other than uppercase 'Y' or 'N', THE account update screen SHALL reject the change with '<field> must be Y or N.' and stop checking that indicator; only 'Y' or 'N' is accepted. | high | app/cbl/COACTUPC.cbl:76-80, app/cbl/COACTUPC.cbl:1419-1424, app/cbl/COACTUPC.cbl:1472-1476, app/cbl/COACTUPC.cbl:1657-1662 |
| ABTP-BR-153 | Capture entered credit limit | design note | WHEN the operator submits the account update screen after the account has been fetched and enters '*' or leaves blank the credit limit, cash credit limit, current balance, current cycle credit or current cycle debit, THE Account Update screen SHALL treat that amount as not supplied. | high | app/cbl/COACTUPC.cbl:1072-1140, app/cbl/COACTUPC.cbl:1460-1527, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1681-1705 |
| ABTP-BR-154 | Capture entered credit limit | design note | WHEN one of those five amounts is entered as a valid currency value (commas, decimal point and a sign allowed), THE Account Update screen SHALL keep the text as entered and convert it to its signed numeric amount as the proposed new value. | high | app/cbl/COACTUPC.cbl:1072-1140, app/cbl/COACTUPC.cbl:1460-1527, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1681-1705 |
| ABTP-BR-155 | Require valid signed amount | business rule | WHEN the submitted changes differ from the account on file and any of the five amounts is not supplied, THE Account Update screen SHALL reject the input with the message '<field name> must be supplied.' (field names 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit', 'Current Cycle Debit Limit'). | high | app/cbl/COACTUPC.cbl:1072-1140, app/cbl/COACTUPC.cbl:1460-1527, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1681-1705 |
| ABTP-BR-156 | Require valid signed amount | business rule | WHEN the submitted changes differ from the account on file and any of the five amounts is not a valid currency value, THE Account Update screen SHALL reject the input with the message '<field name> is not valid'. | high | app/cbl/COACTUPC.cbl:1072-1140, app/cbl/COACTUPC.cbl:1460-1527, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1681-1705 |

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

- SME-060: Should operators be able to change the customer identifier on the account update screen? The old system describes it as not editable, but it still captures what is typed there and checks it for changes. (Product owner) On ABTP-BR-154, ABTP-BR-156.
- SME-061: Where is the complete official list of valid state and ZIP-code-prefix pairs? The old system's check is described as rough and gives only examples. Should the new system keep this check, or use a stricter ZIP-code check instead? (Data governance) On ABTP-BR-152, ABTP-BR-156.
- SME-062: Are customer phone numbers optional? Should a phone number count as 'not supplied' only when all three parts (area code, prefix and line number) are blank? Today, a number with a blank area code and prefix but a filled-in line number is accepted as empty. (Customer data owner) On ABTP-BR-152, ABTP-BR-156.
- SME-063: Where is the complete official list of valid North American area codes (about 400 codes, from 201 to 989) that phone numbers must be checked against? (Data governance) On ABTP-BR-152, ABTP-BR-156.
- SME-069: Should the second and third parts of a social security number be checked only when the first part passes its check, or always? (Business analyst) On ABTP-BR-152, ABTP-BR-156.
- SME-070: What limits apply to account amounts? Must the credit limit be positive, and must the cash credit limit be no higher than the credit limit? Should operators be able to edit the current balance and the current-cycle credit and debit totals directly? (Credit policy owner) On ABTP-BR-156.
- DEF-044: Is this intended? The cycle credit and cycle debit amounts are named 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit' in their error messages, though they are cycle totals, not limits. (Subject-matter expert) On ABTP-BR-154, ABTP-BR-156.

### Decision table gaps

None.
