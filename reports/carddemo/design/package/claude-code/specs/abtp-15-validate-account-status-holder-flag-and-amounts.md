# Validate account status, holder flag and amounts (ABTP-C15)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk high

## Introduction

Checks the account status, primary card holder flag, credit and cash limits, current balance and cycle credit and debit entered on an account update. It serves account maintenance operators. It must never save a yes/no flag other than Y or N, or a missing or malformed amount.

**User story:** As an account maintenance operator, I want the account status, primary holder flag, limits and balances I enter to be checked, so that only well-formed account values are saved.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C15-N-01**: The system shall require Account Status and Primary Card Holder to be supplied and to be 'Y' or 'N', rejecting them with '<field> must be supplied.' or '<field> must be Y or N.' (restates ABTP-REQ-F-127, ABTP-REQ-F-128)
- **ABTP-C15-N-02**: The system shall accept Credit Limit, Cash Credit Limit, Current Balance, Current Cycle Credit and Current Cycle Debit as signed currency amounts (commas, decimal point and sign allowed), treating a blank or '*' entry as not supplied. (restates ABTP-REQ-F-129, ABTP-REQ-F-130)
- **ABTP-C15-N-03**: The system shall reject a changed account whose amount is missing with '<field name> must be supplied.' or malformed with '<field name> is not valid', using the names 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit'. (restates ABTP-REQ-F-131, ABTP-REQ-F-132)

## Requirements

### Requirement 1: ABTP-REQ-F-127 (business rule)

**Business need (ABTP-C15-N-01):** The system shall require Account Status and Primary Card Holder to be supplied and to be 'Y' or 'N', rejecting them with '<field> must be supplied.' or '<field> must be Y or N.'

**As built today:** If an account being updated has its Account Status or Primary Card Holder indicator left blank, spaces, zero or '*', then the system shall reject the change with '<field> must be supplied.' (for example 'Account Status must be supplied.').

#### Acceptance criteria

1. If an account being updated has its Account Status or Primary Card Holder indicator left blank, spaces, zero or '*', then the system shall reject the change with '<field> must be supplied.' (for example 'Account Status must be supplied.'). (rules ABTP-BR-151)
2. GIVEN An account being updated with Account Status left blank and no earlier error WHEN The operator submits the change THEN The change is rejected with 'Account Status must be supplied.' (ABTP-C15-AC-06; ABTP-BR-151)
3. GIVEN An account being updated with Primary Card Holder entered as '*' and no earlier error WHEN The operator submits the change THEN The change is rejected with 'Primary Card Holder must be supplied.' (ABTP-C15-AC-07; ABTP-BR-151)

### Requirement 2: ABTP-REQ-F-128 (business rule)

**Business need (ABTP-C15-N-01):** The system shall require Account Status and Primary Card Holder to be supplied and to be 'Y' or 'N', rejecting them with '<field> must be supplied.' or '<field> must be Y or N.'

**As built today:** If the Account Status or Primary Card Holder indicator holds any value other than uppercase 'Y' or 'N', then the system shall reject the change with '<field> must be Y or N.' and stop checking that indicator.

#### Acceptance criteria

1. If the Account Status or Primary Card Holder indicator holds any value other than uppercase 'Y' or 'N', then the system shall reject the change with '<field> must be Y or N.' and stop checking that indicator. (rules ABTP-BR-152)
2. GIVEN Account Status: N WHEN the account update screen processes these inputs THEN Accepted (ABTP-C15-AC-01; ABTP-BR-152) *Legacy interaction: Y or N. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: ABTP-REQ-F-129 (design note)

**Business need (ABTP-C15-N-02):** The system shall accept Credit Limit, Cash Credit Limit, Current Balance, Current Cycle Credit and Current Cycle Debit as signed currency amounts (commas, decimal point and sign allowed), treating a blank or '*' entry as not supplied.

**As built today:** When the operator submits the account update screen after the account has been fetched and enters '*' or leaves blank the credit limit, cash credit limit, current balance, current cycle credit or current cycle debit, the system shall treat that amount as not supplied.

#### Acceptance criteria

1. When the operator submits the account update screen after the account has been fetched and enters '*' or leaves blank the credit limit, cash credit limit, current balance, current cycle credit or current cycle debit, the system shall treat that amount as not supplied. (rules ABTP-BR-153)
2. GIVEN Credit limit entered: * WHEN the Account Update screen processes these inputs THEN The credit limit is held as not supplied. (ABTP-C15-AC-02; ABTP-BR-153)
3. GIVEN Current cycle debit entered: (blank) WHEN the Account Update screen processes these inputs THEN The cycle debit is held as not supplied. (ABTP-C15-AC-03; ABTP-BR-153)

### Requirement 4: ABTP-REQ-F-130 (design note)

**Business need (ABTP-C15-N-02):** The system shall accept Credit Limit, Cash Credit Limit, Current Balance, Current Cycle Credit and Current Cycle Debit as signed currency amounts (commas, decimal point and sign allowed), treating a blank or '*' entry as not supplied.

**As built today:** When one of those five amounts is entered as a valid currency value (commas, decimal point and a sign allowed), the system shall keep the text as entered and convert it to its signed numeric amount as the proposed new value.

#### Acceptance criteria

1. When one of those five amounts is entered as a valid currency value (commas, decimal point and a sign allowed), the system shall keep the text as entered and convert it to its signed numeric amount as the proposed new value. (rules ABTP-BR-154)
2. GIVEN Credit limit entered: 7,500.00 WHEN the Account Update screen processes these inputs THEN Proposed credit limit is 7500.00. (ABTP-C15-AC-04; ABTP-BR-154)
3. GIVEN Cash credit limit entered: -200 WHEN the Account Update screen processes these inputs THEN Proposed cash credit limit is -200.00. (ABTP-C15-AC-05; ABTP-BR-154)

### Requirement 5: ABTP-REQ-F-131 (business rule)

**Business need (ABTP-C15-N-03):** The system shall reject a changed account whose amount is missing with '<field name> must be supplied.' or malformed with '<field name> is not valid', using the names 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit'.

**As built today:** If the submitted changes differ from the account on file and any of the five amounts is not supplied, then the system shall reject the input with '<field name> must be supplied.' (field names 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit', 'Current Cycle Debit Limit').

#### Acceptance criteria

1. If the submitted changes differ from the account on file and any of the five amounts is not supplied, then the system shall reject the input with '<field name> must be supplied.' (field names 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit', 'Current Cycle Debit Limit'). (rules ABTP-BR-155)
2. GIVEN A changed account whose Cash Credit Limit is blank and no earlier error WHEN The operator submits the change THEN The input is rejected with 'Cash Credit Limit must be supplied.' (ABTP-C15-AC-08; ABTP-BR-155)

### Requirement 6: ABTP-REQ-F-132 (business rule)

**Business need (ABTP-C15-N-03):** The system shall reject a changed account whose amount is missing with '<field name> must be supplied.' or malformed with '<field name> is not valid', using the names 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit'.

**As built today:** If the submitted changes differ from the account on file and any of the five amounts is not a valid currency value, then the system shall reject the input with '<field name> is not valid'.

#### Acceptance criteria

1. If the submitted changes differ from the account on file and any of the five amounts is not a valid currency value, then the system shall reject the input with '<field name> is not valid'. (rules ABTP-BR-156)
2. GIVEN A changed account whose Credit Limit is entered as '12A0.00' and no earlier error WHEN The operator submits the change THEN The input is rejected with 'Credit Limit is not valid' (ABTP-C15-AC-09; ABTP-BR-156)

## Screens and components

### Update account (S-ACCOUNT-EDIT)

Change an account's status, dates, limits and balances and its customer's personal and contact details; every field is checked, the changes are reviewed against the stored values in a dialog, and then saved as one unit.

Prototype: `ui-reference/index.html#/S-ACCOUNT-EDIT`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account status | radio | Active / Inactive | Required: 'Account Status must be supplied.' Only Active (Y) or Inactive (N): 'Account Status must be Y or N.' |  | ABTP-REQ-F-127, ABTP-REQ-F-128 |
| Credit limit | money | Credit limit, signed currency amount | Required: 'Credit Limit must be supplied.' Must be a valid amount (sign, commas and decimal point allowed): 'Credit Limit is not valid'. |  | ABTP-REQ-F-129, ABTP-REQ-F-130, ABTP-REQ-F-131 |
| Cash credit limit | money | Cash credit limit, signed currency amount | Required: 'Cash Credit Limit must be supplied.' Must be a valid amount (sign, commas and decimal point allowed): 'Cash Credit Limit is not valid'. |  | ABTP-REQ-F-131, ABTP-REQ-F-132 |
| Current balance | money | Current balance, signed currency amount | Required: 'Current Balance must be supplied.' Must be a valid amount (sign, commas and decimal point allowed): 'Current Balance is not valid'. |  | ABTP-REQ-F-131, ABTP-REQ-F-132 |
| Current cycle credit | money | Current cycle credit, signed currency amount | Required: 'Current Cycle Credit must be supplied.' Must be a valid amount (sign, commas and decimal point allowed): 'Current Cycle Credit is not valid'. |  | ABTP-REQ-F-131, ABTP-REQ-F-132 |
| Current cycle debit | money | Current cycle debit, signed currency amount | Required: 'Current Cycle Debit must be supplied.' Must be a valid amount (sign, commas and decimal point allowed): 'Current Cycle Debit is not valid'. |  | ABTP-REQ-F-131, ABTP-REQ-F-132 |
| Primary card holder | radio | Yes / No | Required: 'Primary Card Holder must be supplied.' Only Yes (Y) or No (N): 'Primary Card Holder must be Y or N.' |  | ABTP-REQ-F-127, ABTP-REQ-F-128 |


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
| ABTP-BR-151 | Require yes or no answer | business rule | WHEN an account being updated has its Account Status or Primary Card Holder indicator left blank, spaces, zero or '*', THE account update screen SHALL reject the change with '<field> must be supplied.' (for example 'Account Status must be supplied.'). | high | app/cbl/COACTUPC.cbl:76-80, app/cbl/COACTUPC.cbl:1419-1424, app/cbl/COACTUPC.cbl:1472-1476, app/cbl/COACTUPC.cbl:1657-1662 |
| ABTP-BR-152 | Require yes or no answer | business rule | WHEN the Account Status or Primary Card Holder indicator holds any value other than uppercase 'Y' or 'N', THE account update screen SHALL reject the change with '<field> must be Y or N.' and stop checking that indicator; only 'Y' or 'N' is accepted. | high | app/cbl/COACTUPC.cbl:76-80, app/cbl/COACTUPC.cbl:1419-1424, app/cbl/COACTUPC.cbl:1472-1476, app/cbl/COACTUPC.cbl:1657-1662 |
| ABTP-BR-153 | Capture entered credit limit | design note | WHEN the operator submits the account update screen after the account has been fetched and enters '*' or leaves blank the credit limit, cash credit limit, current balance, current cycle credit or current cycle debit, THE Account Update screen SHALL treat that amount as not supplied. | high | app/cbl/COACTUPC.cbl:1072-1140, app/cbl/COACTUPC.cbl:1460-1527, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1681-1705 |
| ABTP-BR-154 | Capture entered credit limit | design note | WHEN one of those five amounts is entered as a valid currency value (commas, decimal point and a sign allowed), THE Account Update screen SHALL keep the text as entered and convert it to its signed numeric amount as the proposed new value. | high | app/cbl/COACTUPC.cbl:1072-1140, app/cbl/COACTUPC.cbl:1460-1527, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1681-1705 |
| ABTP-BR-155 | Require valid signed amount | business rule | WHEN the submitted changes differ from the account on file and any of the five amounts is not supplied, THE Account Update screen SHALL reject the input with the message '<field name> must be supplied.' (field names 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit', 'Current Cycle Debit Limit'). | high | app/cbl/COACTUPC.cbl:1072-1140, app/cbl/COACTUPC.cbl:1460-1527, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1681-1705 |
| ABTP-BR-156 | Require valid signed amount | business rule | WHEN the submitted changes differ from the account on file and any of the five amounts is not a valid currency value, THE Account Update screen SHALL reject the input with the message '<field name> is not valid'. | high | app/cbl/COACTUPC.cbl:1072-1140, app/cbl/COACTUPC.cbl:1460-1527, app/cbl/COACTUPC.cbl:2180-2223, app/cbl/COACTUPC.cbl:1681-1705 |

### Worked examples

- ABTP-BR-152: Account Status = N → Accepted
- ABTP-BR-153: Credit limit entered = * → The credit limit is held as not supplied.
- ABTP-BR-153: Current cycle debit entered = (blank) → The cycle debit is held as not supplied.
- ABTP-BR-154: Credit limit entered = 7,500.00 → Proposed credit limit is 7500.00.
- ABTP-BR-154: Cash credit limit entered = -200 → Proposed cash credit limit is -200.00.

## Decision tables

#### Amount entry (credit limit, cash credit limit, current balance, cycle credit, cycle debit)

| Entry is '*' or blank | Entry is a valid currency value | Result | Rule |
|---|---|---|---|
| Yes | - | Not supplied; reject with '<field name> must be supplied.' when changes differ from the account on file | ABTP-BR-155 |
| No | Yes | Keep text as entered and convert to signed numeric proposed value | ABTP-BR-154 |
| No | No | Reject with '<field name> is not valid' | ABTP-BR-156 |


## Design notes

- ABTP-BR-153: When reading the five amount inputs, map a blank or '*' value to 'not supplied' (null) so the required-amount check can report it.
- ABTP-BR-154: Parse each amount input as a signed decimal currency value allowing grouping commas, a decimal point and a sign; keep the operator's text for redisplay and use the parsed decimal as the proposed new value.

## Open questions

- SME-060: Should operators be able to change the customer identifier on the account update screen? The old system describes it as not editable, but it still captures what is typed there and checks it for changes. (Product owner) On ABTP-BR-154, ABTP-BR-156.
- SME-061: Where is the complete official list of valid state and ZIP-code-prefix pairs? The old system's check is described as rough and gives only examples. Should the new system keep this check, or use a stricter ZIP-code check instead? (Data governance) On ABTP-BR-152, ABTP-BR-156.
- SME-062: Are customer phone numbers optional? Should a phone number count as 'not supplied' only when all three parts (area code, prefix and line number) are blank? Today, a number with a blank area code and prefix but a filled-in line number is accepted as empty. (Customer data owner) On ABTP-BR-152, ABTP-BR-156.
- SME-063: Where is the complete official list of valid North American area codes (about 400 codes, from 201 to 989) that phone numbers must be checked against? (Data governance) On ABTP-BR-152, ABTP-BR-156.
- SME-069: Should the second and third parts of a social security number be checked only when the first part passes its check, or always? (Business analyst) On ABTP-BR-152, ABTP-BR-156.
- SME-070: What limits apply to account amounts? Must the credit limit be positive, and must the cash credit limit be no higher than the credit limit? Should operators be able to edit the current balance and the current-cycle credit and debit totals directly? (Credit policy owner) On ABTP-BR-156.
- DEF-044: Is this intended? The cycle credit and cycle debit amounts are named 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit' in their error messages, though they are cycle totals, not limits. (Subject-matter expert) On ABTP-BR-154, ABTP-BR-156.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (9 in all).
