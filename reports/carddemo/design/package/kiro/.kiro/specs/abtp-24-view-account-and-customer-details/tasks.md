# Implementation plan: View account and customer details (ABTP-C24)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 88 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data, security; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. ABTP-C24-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-199, ABTP-REQ-F-200, ABTP-REQ-F-201, ABTP-REQ-F-202, ABTP-REQ-F-203, ABTP-REQ-F-204, ABTP-REQ-F-205, ABTP-REQ-F-206, ABTP-REQ-F-207, ABTP-REQ-F-208, ABTP-REQ-N-001_
- [ ] 2. ABTP-C24-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-N-001_
  - _Rules: ABTP-BR-240_
  - _After: ABTP-C24-T1_
- [ ] 3. ABTP-C24-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-204, ABTP-REQ-F-205, ABTP-REQ-F-206, ABTP-REQ-F-207, ABTP-REQ-F-208_
  - _Rules: ABTP-BR-234, ABTP-BR-235, ABTP-BR-236, ABTP-BR-237, ABTP-BR-238, ABTP-BR-239_
  - _After: ABTP-C24-T1_
- [ ] 4. ABTP-C24-T4 [api] Build the services behind the screens
  - ABTP-BR-228: On a fresh start or arrival from the main menu, reset the navigation context passed between screens and the view's own session state before handling input.
  - _Requirements: ABTP-REQ-F-199_
  - _Rules: ABTP-BR-228_
  - _After: ABTP-C24-T1, ABTP-C24-T2, ABTP-C24-T3_
- [ ] 5. ABTP-C24-T5 [ui-modernization] Build the screen Account (S-ACCOUNT-VIEW)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-VIEW.
  - text "Account number": Required: 'No input received' (the field is marked in error). Must be an 11-digit number that is not all zeros: 'Account Filter must be a non-zero 11 digit number'.
  - button "Find account"
  - message "Lookup result"
  - display "Status"
  - display "Customer ID"
  - display "SSN"
  - _Requirements: ABTP-REQ-F-201, ABTP-REQ-F-207, ABTP-REQ-F-208, ABTP-REQ-N-001, ABTP-REQ-F-200, ABTP-REQ-F-202, ABTP-REQ-F-203_
  - _Rules: ABTP-BR-229, ABTP-BR-230, ABTP-BR-231, ABTP-BR-232, ABTP-BR-233, ABTP-BR-238, ABTP-BR-239, ABTP-BR-240_
  - _After: ABTP-C24-T2, ABTP-C24-T3, ABTP-C24-T4_
- [ ] 6. ABTP-C24-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - nav "Main navigation"
  - _Requirements: ABTP-REQ-F-203_
  - _Rules: ABTP-BR-233_
  - _After: ABTP-C24-T2, ABTP-C24-T3, ABTP-C24-T4_
- [ ] 7. ABTP-C24-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C24.json: 6 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-199, ABTP-REQ-F-200, ABTP-REQ-F-201, ABTP-REQ-F-202, ABTP-REQ-F-203, ABTP-REQ-F-204, ABTP-REQ-F-205, ABTP-REQ-F-206, ABTP-REQ-F-207, ABTP-REQ-F-208, ABTP-REQ-N-001_
  - _Criteria: ABTP-C24-AC-01, ABTP-C24-AC-02, ABTP-C24-AC-03, ABTP-C24-AC-04, ABTP-C24-AC-05, ABTP-C24-AC-06, ABTP-C24-AC-07, ABTP-C24-AC-08_
  - _Golden cases: ABTP-C24-GD-01, ABTP-C24-GD-02, ABTP-C24-GD-03, ABTP-C24-GD-04, ABTP-C24-GD-05, ABTP-C24-GD-06_
  - _After: ABTP-C24-T1, ABTP-C24-T2, ABTP-C24-T3, ABTP-C24-T4, ABTP-C24-T5, ABTP-C24-T6_
- [ ] 8. ABTP-C24-T8 [compliance] Review the handling of money, personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-199, ABTP-REQ-F-200, ABTP-REQ-F-201, ABTP-REQ-F-202, ABTP-REQ-F-203, ABTP-REQ-F-204, ABTP-REQ-F-205, ABTP-REQ-F-206, ABTP-REQ-F-207, ABTP-REQ-F-208, ABTP-REQ-N-001_
  - _After: ABTP-C24-T1, ABTP-C24-T2, ABTP-C24-T3, ABTP-C24-T4, ABTP-C24-T5, ABTP-C24-T6_
