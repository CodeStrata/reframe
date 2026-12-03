# Requirements: Validate account status, holder flag and amounts (ABTP-C15)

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
