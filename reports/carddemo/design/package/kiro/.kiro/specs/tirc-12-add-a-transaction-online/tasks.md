# Implementation plan: Add a transaction online (TIRC-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 99 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. TIRC-C12-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
  - _Requirements: TIRC-REQ-F-122, TIRC-REQ-F-123, TIRC-REQ-F-124, TIRC-REQ-F-125, TIRC-REQ-F-126, TIRC-REQ-F-127, TIRC-REQ-F-128, TIRC-REQ-F-129, TIRC-REQ-F-130, TIRC-REQ-F-131, TIRC-REQ-F-132, TIRC-REQ-F-133, TIRC-REQ-F-134, TIRC-REQ-F-135, TIRC-REQ-F-136, TIRC-REQ-F-137, TIRC-REQ-F-138, TIRC-REQ-F-139_
- [ ] 2. TIRC-C12-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-123, TIRC-REQ-F-124, TIRC-REQ-F-125, TIRC-REQ-F-126, TIRC-REQ-F-127, TIRC-REQ-F-128, TIRC-REQ-F-129, TIRC-REQ-F-130, TIRC-REQ-F-131, TIRC-REQ-F-132, TIRC-REQ-F-133, TIRC-REQ-F-134, TIRC-REQ-F-135, TIRC-REQ-F-136, TIRC-REQ-F-139_
  - _Rules: TIRC-BR-122, TIRC-BR-123, TIRC-BR-124, TIRC-BR-125, TIRC-BR-126, TIRC-BR-127, TIRC-BR-128, TIRC-BR-129, TIRC-BR-130, TIRC-BR-131, TIRC-BR-132, TIRC-BR-133, TIRC-BR-134, TIRC-BR-135, TIRC-BR-138_
  - _After: TIRC-C12-T1_
- [ ] 3. TIRC-C12-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-137_
  - _Rules: TIRC-BR-136_
  - _After: TIRC-C12-T1_
- [ ] 4. TIRC-C12-T4 [api] Build the services behind the screens
  - TIRC-BR-121: Handle the add request in one server-side step that validates the whole entry and then either asks for confirmation or saves the transaction.
  - _Requirements: TIRC-REQ-F-122_
  - _Rules: TIRC-BR-121_
  - _After: TIRC-C12-T1, TIRC-C12-T2, TIRC-C12-T3_
- [ ] 5. TIRC-C12-T5 [ui-modernization] Build the screen Add transaction (S-TRANSACTION-ADD)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-ADD.
  - button "Copy last transaction"
  - text "Type code": Required: 'Type CD can NOT be empty...' Digits only: 'Type CD must be Numeric...'
  - text "Category code": Required: 'Category CD can NOT be empty...' Digits only: 'Category CD must be Numeric...'
  - date "Original date": Required: 'Orig Date can NOT be empty...' Format: 'Orig Date should be in format YYYY-MM-DD'. Real date: 'Orig Date - Not a valid date...' (dates outside the checker's supported range are accepted)
  - date "Processed date": Required: 'Proc Date can NOT be empty...' Format: 'Proc Date should be in format YYYY-MM-DD'. Real date: 'Proc Date - Not a valid date...'
  - text "Merchant ID": Required: 'Merchant ID can NOT be empty...' Digits only: 'Merchant ID must be Numeric...'
  - button "Add transaction"
  - button "Clear"
  - message "Result"
  - dialog "Add this transaction?"
  - button "Add transaction"
  - _Requirements: TIRC-REQ-F-122, TIRC-REQ-F-123, TIRC-REQ-F-124, TIRC-REQ-F-125, TIRC-REQ-F-126, TIRC-REQ-F-127, TIRC-REQ-F-128, TIRC-REQ-F-129, TIRC-REQ-F-131, TIRC-REQ-F-133, TIRC-REQ-F-134, TIRC-REQ-F-138, TIRC-REQ-F-139_
  - _Rules: TIRC-BR-121, TIRC-BR-122, TIRC-BR-123, TIRC-BR-124, TIRC-BR-125, TIRC-BR-126, TIRC-BR-127, TIRC-BR-128, TIRC-BR-130, TIRC-BR-132, TIRC-BR-133, TIRC-BR-137, TIRC-BR-138_
  - _After: TIRC-C12-T2, TIRC-C12-T3, TIRC-C12-T4_
- [ ] 6. TIRC-C12-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 20 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C12.json: 23 cases, 16 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-122, TIRC-REQ-F-123, TIRC-REQ-F-124, TIRC-REQ-F-125, TIRC-REQ-F-126, TIRC-REQ-F-127, TIRC-REQ-F-128, TIRC-REQ-F-129, TIRC-REQ-F-130, TIRC-REQ-F-131, TIRC-REQ-F-132, TIRC-REQ-F-133, TIRC-REQ-F-134, TIRC-REQ-F-135, TIRC-REQ-F-136, TIRC-REQ-F-137, TIRC-REQ-F-138, TIRC-REQ-F-139_
  - _Criteria: TIRC-C12-AC-01, TIRC-C12-AC-02, TIRC-C12-AC-03, TIRC-C12-AC-04, TIRC-C12-AC-05, TIRC-C12-AC-06, TIRC-C12-AC-07, TIRC-C12-AC-08, TIRC-C12-AC-09, TIRC-C12-AC-10, TIRC-C12-AC-11, TIRC-C12-AC-12, TIRC-C12-AC-13, TIRC-C12-AC-14, TIRC-C12-AC-15, TIRC-C12-AC-16, TIRC-C12-AC-17, TIRC-C12-AC-18, TIRC-C12-AC-19, TIRC-C12-AC-20_
  - _Golden cases: TIRC-C12-GD-01, TIRC-C12-GD-02, TIRC-C12-GD-03, TIRC-C12-GD-04, TIRC-C12-GD-05, TIRC-C12-GD-06, TIRC-C12-GD-07, TIRC-C12-GD-08, TIRC-C12-GD-09, TIRC-C12-GD-10, TIRC-C12-GD-11, TIRC-C12-GD-12, TIRC-C12-GD-13, TIRC-C12-GD-14, TIRC-C12-GD-15, TIRC-C12-GD-16, TIRC-C12-GD-17, TIRC-C12-GD-18, TIRC-C12-GD-19, TIRC-C12-GD-20, TIRC-C12-GD-21, TIRC-C12-GD-22, TIRC-C12-GD-23_
  - _After: TIRC-C12-T1, TIRC-C12-T2, TIRC-C12-T3, TIRC-C12-T4, TIRC-C12-T5_
- [ ] 7. TIRC-C12-T7 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-122, TIRC-REQ-F-123, TIRC-REQ-F-124, TIRC-REQ-F-125, TIRC-REQ-F-126, TIRC-REQ-F-127, TIRC-REQ-F-128, TIRC-REQ-F-129, TIRC-REQ-F-130, TIRC-REQ-F-131, TIRC-REQ-F-132, TIRC-REQ-F-133, TIRC-REQ-F-134, TIRC-REQ-F-135, TIRC-REQ-F-136, TIRC-REQ-F-137, TIRC-REQ-F-138, TIRC-REQ-F-139_
  - _After: TIRC-C12-T1, TIRC-C12-T2, TIRC-C12-T3, TIRC-C12-T4, TIRC-C12-T5_
