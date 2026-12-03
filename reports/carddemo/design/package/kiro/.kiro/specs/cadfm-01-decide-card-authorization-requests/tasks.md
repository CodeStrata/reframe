# Implementation plan: Decide card authorization requests (CADFM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 100 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. CADFM-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CADFM-REQ-F-001, CADFM-REQ-F-002, CADFM-REQ-F-003, CADFM-REQ-F-004, CADFM-REQ-F-005, CADFM-REQ-F-006, CADFM-REQ-F-007_
- [ ] 2. CADFM-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-001, CADFM-REQ-F-002, CADFM-REQ-F-003, CADFM-REQ-F-004, CADFM-REQ-F-005, CADFM-REQ-F-006, CADFM-REQ-F-007_
  - _Rules: CADFM-BR-001, CADFM-BR-002, CADFM-BR-003, CADFM-BR-004, CADFM-BR-005, CADFM-BR-006, CADFM-BR-007_
  - _After: CADFM-C01-T1_
- [ ] 3. CADFM-C01-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CADFM-REQ-F-001, CADFM-REQ-F-002, CADFM-REQ-F-003, CADFM-REQ-F-004, CADFM-REQ-F-005, CADFM-REQ-F-006, CADFM-REQ-F-007_
  - _Rules: CADFM-BR-001, CADFM-BR-002, CADFM-BR-003, CADFM-BR-004, CADFM-BR-005, CADFM-BR-006, CADFM-BR-007_
  - _After: CADFM-C01-T1, CADFM-C01-T2_
- [ ] 4. CADFM-C01-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C01.json: 17 cases, 10 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-001, CADFM-REQ-F-002, CADFM-REQ-F-003, CADFM-REQ-F-004, CADFM-REQ-F-005, CADFM-REQ-F-006, CADFM-REQ-F-007_
  - _Criteria: CADFM-C01-AC-01, CADFM-C01-AC-02, CADFM-C01-AC-03, CADFM-C01-AC-04, CADFM-C01-AC-05, CADFM-C01-AC-06, CADFM-C01-AC-07, CADFM-C01-AC-08, CADFM-C01-AC-09, CADFM-C01-AC-10, CADFM-C01-AC-11_
  - _Golden cases: CADFM-C01-GD-01, CADFM-C01-GD-02, CADFM-C01-GD-03, CADFM-C01-GD-04, CADFM-C01-GD-05, CADFM-C01-GD-06, CADFM-C01-GD-07, CADFM-C01-GD-08, CADFM-C01-GD-09, CADFM-C01-GD-10, CADFM-C01-GD-11, CADFM-C01-GD-12, CADFM-C01-GD-13, CADFM-C01-GD-14, CADFM-C01-GD-15, CADFM-C01-GD-16, CADFM-C01-GD-17_
  - _After: CADFM-C01-T1, CADFM-C01-T2, CADFM-C01-T3_
- [ ] 5. CADFM-C01-T5 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-001, CADFM-REQ-F-002, CADFM-REQ-F-003, CADFM-REQ-F-004, CADFM-REQ-F-005, CADFM-REQ-F-006, CADFM-REQ-F-007_
  - _After: CADFM-C01-T1, CADFM-C01-T2, CADFM-C01-T3_
