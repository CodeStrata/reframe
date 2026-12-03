# Implementation plan: Validate account status, holder flag and amounts (ABTP-C15)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 85 of 144, money, security and audit. Money, security or audit, so last: it touches money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. ABTP-C15-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-127, ABTP-REQ-F-128, ABTP-REQ-F-129, ABTP-REQ-F-130, ABTP-REQ-F-131, ABTP-REQ-F-132_
- [ ] 2. ABTP-C15-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-127, ABTP-REQ-F-128, ABTP-REQ-F-131, ABTP-REQ-F-132_
  - _Rules: ABTP-BR-151, ABTP-BR-152, ABTP-BR-155, ABTP-BR-156_
  - _After: ABTP-C15-T1_
- [ ] 3. ABTP-C15-T3 [api] Build the services behind the screens
  - ABTP-BR-153: When reading the five amount inputs, map a blank or '*' value to 'not supplied' (null) so the required-amount check can report it.
  - ABTP-BR-154: Parse each amount input as a signed decimal currency value allowing grouping commas, a decimal point and a sign; keep the operator's text for redisplay and use the parsed decimal as the proposed new value.
  - _Requirements: ABTP-REQ-F-129, ABTP-REQ-F-130_
  - _Rules: ABTP-BR-153, ABTP-BR-154_
  - _After: ABTP-C15-T1, ABTP-C15-T2_
- [ ] 4. ABTP-C15-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - radio "Account status": Required: 'Account Status must be supplied.' Only Active (Y) or Inactive (N): 'Account Status must be Y or N.'
  - money "Credit limit": Required: 'Credit Limit must be supplied.' Must be a valid amount (sign, commas and decimal point allowed): 'Credit Limit is not valid'.
  - money "Cash credit limit": Required: 'Cash Credit Limit must be supplied.' Must be a valid amount (sign, commas and decimal point allowed): 'Cash Credit Limit is not valid'.
  - money "Current balance": Required: 'Current Balance must be supplied.' Must be a valid amount (sign, commas and decimal point allowed): 'Current Balance is not valid'.
  - money "Current cycle credit": Required: 'Current Cycle Credit must be supplied.' Must be a valid amount (sign, commas and decimal point allowed): 'Current Cycle Credit is not valid'.
  - money "Current cycle debit": Required: 'Current Cycle Debit must be supplied.' Must be a valid amount (sign, commas and decimal point allowed): 'Current Cycle Debit is not valid'.
  - radio "Primary card holder": Required: 'Primary Card Holder must be supplied.' Only Yes (Y) or No (N): 'Primary Card Holder must be Y or N.'
  - _Requirements: ABTP-REQ-F-127, ABTP-REQ-F-128, ABTP-REQ-F-129, ABTP-REQ-F-130, ABTP-REQ-F-131, ABTP-REQ-F-132_
  - _Rules: ABTP-BR-151, ABTP-BR-152, ABTP-BR-153, ABTP-BR-154, ABTP-BR-155, ABTP-BR-156_
  - _After: ABTP-C15-T2, ABTP-C15-T3_
- [ ] 5. ABTP-C15-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C15.json: 4 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-127, ABTP-REQ-F-128, ABTP-REQ-F-129, ABTP-REQ-F-130, ABTP-REQ-F-131, ABTP-REQ-F-132_
  - _Criteria: ABTP-C15-AC-01, ABTP-C15-AC-02, ABTP-C15-AC-03, ABTP-C15-AC-04, ABTP-C15-AC-05, ABTP-C15-AC-06, ABTP-C15-AC-07, ABTP-C15-AC-08, ABTP-C15-AC-09_
  - _Golden cases: ABTP-C15-GD-01, ABTP-C15-GD-02, ABTP-C15-GD-03, ABTP-C15-GD-04_
  - _After: ABTP-C15-T1, ABTP-C15-T2, ABTP-C15-T3, ABTP-C15-T4_
- [ ] 6. ABTP-C15-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-127, ABTP-REQ-F-128, ABTP-REQ-F-129, ABTP-REQ-F-130, ABTP-REQ-F-131, ABTP-REQ-F-132_
  - _After: ABTP-C15-T1, ABTP-C15-T2, ABTP-C15-T3, ABTP-C15-T4_
