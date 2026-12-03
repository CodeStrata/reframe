# Implementation plan: Validate and confirm a bill payment request (ABTP-C26)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 90 of 144, money, security and audit. Money, security or audit, so last: it touches money; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. ABTP-C26-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: ABTP-REQ-F-214, ABTP-REQ-F-215, ABTP-REQ-F-216, ABTP-REQ-F-217, ABTP-REQ-F-218, ABTP-REQ-F-219, ABTP-REQ-F-220, ABTP-REQ-F-221_
- [ ] 2. ABTP-C26-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-214, ABTP-REQ-F-215, ABTP-REQ-F-217, ABTP-REQ-F-218, ABTP-REQ-F-219, ABTP-REQ-F-220, ABTP-REQ-F-221_
  - _Rules: ABTP-BR-246, ABTP-BR-247, ABTP-BR-249, ABTP-BR-250, ABTP-BR-251, ABTP-BR-252, ABTP-BR-253, ABTP-BR-254_
  - _After: ABTP-C26-T1_
- [ ] 3. ABTP-C26-T3 [api] Build the services behind the screens
  - ABTP-BR-248: Look up the account by its account ID with a lock held for the update, either a row lock or an optimistic version check. The lock must last from the balance check through posting the payment, so that a concurrent change cannot alter the amount being paid.
  - _Requirements: ABTP-REQ-F-216_
  - _Rules: ABTP-BR-248_
  - _After: ABTP-C26-T1, ABTP-C26-T2_
- [ ] 4. ABTP-C26-T4 [ui-modernization] Build the screen Pay bill (S-BILL-PAY)
  - To the prototype: ui-reference/index.html#/S-BILL-PAY.
  - text "Account ID": Required: 'Acct ID can NOT be empty...' Must exist: 'Account ID NOT found...'
  - button "Show balance"
  - display "Current balance": Payment allowed only when the balance is more than zero: 'You have nothing to pay...'
  - dialog "Pay the full balance now?"
  - button "Pay <amount>"
  - _Requirements: ABTP-REQ-F-214, ABTP-REQ-F-215, ABTP-REQ-F-216, ABTP-REQ-F-218, ABTP-REQ-F-219, ABTP-REQ-F-220, ABTP-REQ-F-221_
  - _Rules: ABTP-BR-246, ABTP-BR-247, ABTP-BR-248, ABTP-BR-250, ABTP-BR-251, ABTP-BR-252, ABTP-BR-253, ABTP-BR-254_
  - _After: ABTP-C26-T2, ABTP-C26-T3_
- [ ] 5. ABTP-C26-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C26.json: 20 cases, 14 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-214, ABTP-REQ-F-215, ABTP-REQ-F-216, ABTP-REQ-F-217, ABTP-REQ-F-218, ABTP-REQ-F-219, ABTP-REQ-F-220, ABTP-REQ-F-221_
  - _Criteria: ABTP-C26-AC-01, ABTP-C26-AC-02, ABTP-C26-AC-03, ABTP-C26-AC-04, ABTP-C26-AC-05, ABTP-C26-AC-06, ABTP-C26-AC-07, ABTP-C26-AC-08, ABTP-C26-AC-09, ABTP-C26-AC-10, ABTP-C26-AC-11, ABTP-C26-AC-12, ABTP-C26-AC-13_
  - _Golden cases: ABTP-C26-GD-01, ABTP-C26-GD-02, ABTP-C26-GD-03, ABTP-C26-GD-04, ABTP-C26-GD-05, ABTP-C26-GD-06, ABTP-C26-GD-07, ABTP-C26-GD-08, ABTP-C26-GD-09, ABTP-C26-GD-10, ABTP-C26-GD-11, ABTP-C26-GD-12, ABTP-C26-GD-13, ABTP-C26-GD-14, ABTP-C26-GD-15, ABTP-C26-GD-16, ABTP-C26-GD-17, ABTP-C26-GD-18, ABTP-C26-GD-19, ABTP-C26-GD-20_
  - _After: ABTP-C26-T1, ABTP-C26-T2, ABTP-C26-T3, ABTP-C26-T4_
- [ ] 6. ABTP-C26-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-214, ABTP-REQ-F-215, ABTP-REQ-F-216, ABTP-REQ-F-217, ABTP-REQ-F-218, ABTP-REQ-F-219, ABTP-REQ-F-220, ABTP-REQ-F-221_
  - _After: ABTP-C26-T1, ABTP-C26-T2, ABTP-C26-T3, ABTP-C26-T4_
