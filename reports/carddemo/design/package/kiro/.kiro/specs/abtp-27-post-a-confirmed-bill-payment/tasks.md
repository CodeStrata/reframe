# Implementation plan: Post a confirmed bill payment (ABTP-C27)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 91 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. ABTP-C27-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: ABTP-REQ-F-222, ABTP-REQ-F-223, ABTP-REQ-F-224, ABTP-REQ-F-225, ABTP-REQ-F-226, ABTP-REQ-F-227, ABTP-REQ-F-228, ABTP-REQ-F-229, ABTP-REQ-F-230, ABTP-REQ-F-231, ABTP-REQ-F-232, ABTP-REQ-F-233, ABTP-REQ-F-234_
- [ ] 2. ABTP-C27-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-222, ABTP-REQ-F-224, ABTP-REQ-F-225, ABTP-REQ-F-226, ABTP-REQ-F-227, ABTP-REQ-F-229_
  - _Rules: ABTP-BR-255, ABTP-BR-256, ABTP-BR-258, ABTP-BR-259, ABTP-BR-260, ABTP-BR-261, ABTP-BR-263_
  - _After: ABTP-C27-T1_
- [ ] 3. ABTP-C27-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-223, ABTP-REQ-F-230, ABTP-REQ-F-231, ABTP-REQ-F-232, ABTP-REQ-F-233, ABTP-REQ-F-234_
  - _Rules: ABTP-BR-257, ABTP-BR-264, ABTP-BR-265, ABTP-BR-266, ABTP-BR-267, ABTP-BR-268_
  - _After: ABTP-C27-T1_
- [ ] 4. ABTP-C27-T4 [api] Build the services behind the screens
  - ABTP-BR-258: Take the new transaction ID as the highest existing transaction ID plus one, or 1 when there are none. Do this inside the same unit of work that inserts the transaction, for example with a sequence or a max-key read under a lock. The transaction ID's uniqueness constraint still rejects a collision.
  - ABTP-BR-262: Read the current date and time once from the server clock and use it for both the origin and processing timestamps. Format both as 'YYYY-MM-DD HH:MM:SS' with the fractional seconds stored as zeros.
  - _Requirements: ABTP-REQ-F-228_
  - _Rules: ABTP-BR-262_
  - _After: ABTP-C27-T1, ABTP-C27-T2, ABTP-C27-T3_
- [ ] 5. ABTP-C27-T5 [ui-modernization] Build the screen Pay bill (S-BILL-PAY)
  - To the prototype: ui-reference/index.html#/S-BILL-PAY.
  - message "Payment result"
  - button "Pay <amount>"
  - _Requirements: ABTP-REQ-F-222, ABTP-REQ-F-223, ABTP-REQ-F-224, ABTP-REQ-F-231, ABTP-REQ-F-232_
  - _Rules: ABTP-BR-255, ABTP-BR-256, ABTP-BR-257, ABTP-BR-258, ABTP-BR-265, ABTP-BR-266_
  - _After: ABTP-C27-T2, ABTP-C27-T3, ABTP-C27-T4_
- [ ] 6. ABTP-C27-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 15 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C27.json: 15 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-222, ABTP-REQ-F-223, ABTP-REQ-F-224, ABTP-REQ-F-225, ABTP-REQ-F-226, ABTP-REQ-F-227, ABTP-REQ-F-228, ABTP-REQ-F-229, ABTP-REQ-F-230, ABTP-REQ-F-231, ABTP-REQ-F-232, ABTP-REQ-F-233, ABTP-REQ-F-234_
  - _Criteria: ABTP-C27-AC-01, ABTP-C27-AC-02, ABTP-C27-AC-03, ABTP-C27-AC-04, ABTP-C27-AC-05, ABTP-C27-AC-06, ABTP-C27-AC-07, ABTP-C27-AC-08, ABTP-C27-AC-09, ABTP-C27-AC-10, ABTP-C27-AC-11, ABTP-C27-AC-12, ABTP-C27-AC-13, ABTP-C27-AC-14, ABTP-C27-AC-15_
  - _Golden cases: ABTP-C27-GD-01, ABTP-C27-GD-02, ABTP-C27-GD-03, ABTP-C27-GD-04, ABTP-C27-GD-05, ABTP-C27-GD-06, ABTP-C27-GD-07, ABTP-C27-GD-08, ABTP-C27-GD-09, ABTP-C27-GD-10, ABTP-C27-GD-11, ABTP-C27-GD-12, ABTP-C27-GD-13, ABTP-C27-GD-14, ABTP-C27-GD-15_
  - _After: ABTP-C27-T1, ABTP-C27-T2, ABTP-C27-T3, ABTP-C27-T4, ABTP-C27-T5_
- [ ] 7. ABTP-C27-T7 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-222, ABTP-REQ-F-223, ABTP-REQ-F-224, ABTP-REQ-F-225, ABTP-REQ-F-226, ABTP-REQ-F-227, ABTP-REQ-F-228, ABTP-REQ-F-229, ABTP-REQ-F-230, ABTP-REQ-F-231, ABTP-REQ-F-232, ABTP-REQ-F-233, ABTP-REQ-F-234_
  - _After: ABTP-C27-T1, ABTP-C27-T2, ABTP-C27-T3, ABTP-C27-T4, ABTP-C27-T5_
