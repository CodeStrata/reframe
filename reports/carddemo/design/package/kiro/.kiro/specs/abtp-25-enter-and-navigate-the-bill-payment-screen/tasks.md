# Implementation plan: Enter and navigate the bill payment screen (ABTP-C25)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 89 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. ABTP-C25-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: ABTP-REQ-F-209, ABTP-REQ-F-210, ABTP-REQ-F-211, ABTP-REQ-F-212, ABTP-REQ-F-213, ABTP-REQ-N-002_
- [ ] 2. ABTP-C25-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-N-002_
  - _Rules: ABTP-BR-245_
  - _After: ABTP-C25-T1_
- [ ] 3. ABTP-C25-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-209_
  - _Rules: ABTP-BR-241_
  - _After: ABTP-C25-T1_
- [ ] 4. ABTP-C25-T4 [api] Build the services behind the screens
  - ABTP-BR-243: The session must record which screen opened bill payment, so that Back can return there. When the session has no calling screen, Back goes to the main menu.
  - _Requirements: ABTP-REQ-F-211_
  - _Rules: ABTP-BR-243_
  - _After: ABTP-C25-T1, ABTP-C25-T2, ABTP-C25-T3_
- [ ] 5. ABTP-C25-T5 [ui-modernization] Build the screen Pay bill (S-BILL-PAY)
  - To the prototype: ui-reference/index.html#/S-BILL-PAY.
  - text "Account ID": Required: 'Acct ID can NOT be empty...' Must exist: 'Account ID NOT found...'
  - button "Clear"
  - _Requirements: ABTP-REQ-F-209, ABTP-REQ-F-210, ABTP-REQ-F-212, ABTP-REQ-F-213_
  - _Rules: ABTP-BR-241, ABTP-BR-242, ABTP-BR-244_
  - _After: ABTP-C25-T2, ABTP-C25-T3, ABTP-C25-T4_
- [ ] 6. ABTP-C25-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - display "Signed in as"
  - nav "Main navigation"
  - _Requirements: ABTP-REQ-F-211, ABTP-REQ-N-002_
  - _Rules: ABTP-BR-243, ABTP-BR-245_
  - _After: ABTP-C25-T2, ABTP-C25-T3, ABTP-C25-T4_
- [ ] 7. ABTP-C25-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C25.json: 2 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-209, ABTP-REQ-F-210, ABTP-REQ-F-211, ABTP-REQ-F-212, ABTP-REQ-F-213, ABTP-REQ-N-002_
  - _Criteria: ABTP-C25-AC-01, ABTP-C25-AC-02, ABTP-C25-AC-03, ABTP-C25-AC-04_
  - _Golden cases: ABTP-C25-GD-01, ABTP-C25-GD-02_
  - _After: ABTP-C25-T1, ABTP-C25-T2, ABTP-C25-T3, ABTP-C25-T4, ABTP-C25-T5, ABTP-C25-T6_
- [ ] 8. ABTP-C25-T8 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-209, ABTP-REQ-F-210, ABTP-REQ-F-211, ABTP-REQ-F-212, ABTP-REQ-F-213, ABTP-REQ-N-002_
  - _After: ABTP-C25-T1, ABTP-C25-T2, ABTP-C25-T3, ABTP-C25-T4, ABTP-C25-T5, ABTP-C25-T6_
