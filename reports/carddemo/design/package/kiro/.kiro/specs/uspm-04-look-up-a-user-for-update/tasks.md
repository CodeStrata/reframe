# Implementation plan: Look up a user for update (USPM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 125 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. USPM-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046_
- [ ] 2. USPM-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045_
  - _Rules: USPM-BR-043, USPM-BR-044, USPM-BR-045, USPM-BR-046, USPM-BR-047, USPM-BR-048_
  - _After: USPM-C04-T1_
- [ ] 3. USPM-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-046_
  - _Rules: USPM-BR-049_
  - _After: USPM-C04-T1_
- [ ] 4. USPM-C04-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046_
  - _Rules: USPM-BR-043, USPM-BR-044, USPM-BR-045, USPM-BR-046, USPM-BR-047, USPM-BR-048, USPM-BR-049_
  - _After: USPM-C04-T1, USPM-C04-T2, USPM-C04-T3_
- [ ] 5. USPM-C04-T5 [ui-modernization] Build the screen User details (S-USER-DETAIL)
  - To the prototype: ui-reference/index.html#/S-USER-DETAIL.
  - text "User ID": Required for find, save or delete: 'User ID can NOT be empty...'. Unknown ID: 'User ID NOT found...'; the profile fields stay blank and focus stays on User ID
  - button "Find"
  - button "Clear"
  - message "Status": Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed
  - _Requirements: USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046_
  - _Rules: USPM-BR-044, USPM-BR-045, USPM-BR-046, USPM-BR-047, USPM-BR-048, USPM-BR-049_
  - _After: USPM-C04-T2, USPM-C04-T3, USPM-C04-T4_
- [ ] 6. USPM-C04-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C04.json: 13 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046_
  - _Criteria: USPM-C04-AC-01, USPM-C04-AC-02, USPM-C04-AC-03, USPM-C04-AC-04, USPM-C04-AC-05, USPM-C04-AC-06, USPM-C04-AC-07, USPM-C04-AC-08, USPM-C04-AC-09_
  - _Golden cases: USPM-C04-GD-01, USPM-C04-GD-02, USPM-C04-GD-03, USPM-C04-GD-04, USPM-C04-GD-05, USPM-C04-GD-06, USPM-C04-GD-07, USPM-C04-GD-08, USPM-C04-GD-09, USPM-C04-GD-10, USPM-C04-GD-11, USPM-C04-GD-12, USPM-C04-GD-13_
  - _After: USPM-C04-T1, USPM-C04-T2, USPM-C04-T3, USPM-C04-T4, USPM-C04-T5_
- [ ] 7. USPM-C04-T7 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046_
  - _After: USPM-C04-T1, USPM-C04-T2, USPM-C04-T3, USPM-C04-T4, USPM-C04-T5_
