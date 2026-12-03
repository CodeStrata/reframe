# Implementation plan: Identify the account and card for a new transaction (TIRC-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 31 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y, CVACT03Y.

- [ ] 1. TIRC-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
  - _Requirements: TIRC-REQ-F-089, TIRC-REQ-F-090, TIRC-REQ-F-091, TIRC-REQ-F-092, TIRC-REQ-F-093, TIRC-REQ-F-094, TIRC-REQ-F-095, TIRC-REQ-F-096_
- [ ] 2. TIRC-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-089, TIRC-REQ-F-090, TIRC-REQ-F-091, TIRC-REQ-F-092, TIRC-REQ-F-093, TIRC-REQ-F-094, TIRC-REQ-F-095_
  - _Rules: TIRC-BR-088, TIRC-BR-089, TIRC-BR-090, TIRC-BR-091, TIRC-BR-092, TIRC-BR-093, TIRC-BR-094_
  - _After: TIRC-C08-T1_
- [ ] 3. TIRC-C08-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-096_
  - _Rules: TIRC-BR-095_
  - _After: TIRC-C08-T1_
- [ ] 4. TIRC-C08-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TIRC-REQ-F-089, TIRC-REQ-F-090, TIRC-REQ-F-091, TIRC-REQ-F-092, TIRC-REQ-F-093, TIRC-REQ-F-094, TIRC-REQ-F-095, TIRC-REQ-F-096_
  - _Rules: TIRC-BR-088, TIRC-BR-089, TIRC-BR-090, TIRC-BR-091, TIRC-BR-092, TIRC-BR-093, TIRC-BR-094, TIRC-BR-095_
  - _After: TIRC-C08-T1, TIRC-C08-T2, TIRC-C08-T3_
- [ ] 5. TIRC-C08-T5 [ui-modernization] Build the screen Add transaction (S-TRANSACTION-ADD)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-ADD.
  - text "Account ID": Enter an account ID or a card number: 'Account or Card Number must be entered...'. Digits only: 'Account ID must be Numeric...'. Must exist: 'Account ID NOT found...'
  - text "Card number": Digits only: 'Card Number must be Numeric...'. Must exist: 'Card Number NOT found...'
  - _Requirements: TIRC-REQ-F-089, TIRC-REQ-F-090, TIRC-REQ-F-091, TIRC-REQ-F-092, TIRC-REQ-F-093, TIRC-REQ-F-095_
  - _Rules: TIRC-BR-088, TIRC-BR-089, TIRC-BR-090, TIRC-BR-091, TIRC-BR-092, TIRC-BR-094_
  - _After: TIRC-C08-T2, TIRC-C08-T3, TIRC-C08-T4_
- [ ] 6. TIRC-C08-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C08.json: 17 cases, 13 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-089, TIRC-REQ-F-090, TIRC-REQ-F-091, TIRC-REQ-F-092, TIRC-REQ-F-093, TIRC-REQ-F-094, TIRC-REQ-F-095, TIRC-REQ-F-096_
  - _Criteria: TIRC-C08-AC-01, TIRC-C08-AC-02, TIRC-C08-AC-03, TIRC-C08-AC-04, TIRC-C08-AC-05, TIRC-C08-AC-06, TIRC-C08-AC-07, TIRC-C08-AC-08, TIRC-C08-AC-09, TIRC-C08-AC-10_
  - _Golden cases: TIRC-C08-GD-01, TIRC-C08-GD-02, TIRC-C08-GD-03, TIRC-C08-GD-04, TIRC-C08-GD-05, TIRC-C08-GD-06, TIRC-C08-GD-07, TIRC-C08-GD-08, TIRC-C08-GD-09, TIRC-C08-GD-10, TIRC-C08-GD-11, TIRC-C08-GD-12, TIRC-C08-GD-13, TIRC-C08-GD-14, TIRC-C08-GD-15, TIRC-C08-GD-16, TIRC-C08-GD-17_
  - _After: TIRC-C08-T1, TIRC-C08-T2, TIRC-C08-T3, TIRC-C08-T4, TIRC-C08-T5_
- [ ] 7. TIRC-C08-T7 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-089, TIRC-REQ-F-090, TIRC-REQ-F-091, TIRC-REQ-F-092, TIRC-REQ-F-093, TIRC-REQ-F-094, TIRC-REQ-F-095, TIRC-REQ-F-096_
  - _After: TIRC-C08-T1, TIRC-C08-T2, TIRC-C08-T3, TIRC-C08-T4, TIRC-C08-T5_
