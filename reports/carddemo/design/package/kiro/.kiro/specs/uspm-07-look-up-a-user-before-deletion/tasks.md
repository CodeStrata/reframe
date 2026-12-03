# Implementation plan: Look up a user before deletion (USPM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 128 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. USPM-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066_
- [ ] 2. USPM-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065_
  - _Rules: USPM-BR-064, USPM-BR-065, USPM-BR-066, USPM-BR-067, USPM-BR-068_
  - _After: USPM-C07-T1_
- [ ] 3. USPM-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-066_
  - _Rules: USPM-BR-069_
  - _After: USPM-C07-T1_
- [ ] 4. USPM-C07-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066_
  - _Rules: USPM-BR-064, USPM-BR-065, USPM-BR-066, USPM-BR-067, USPM-BR-068, USPM-BR-069_
  - _After: USPM-C07-T1, USPM-C07-T2, USPM-C07-T3_
- [ ] 5. USPM-C07-T5 [ui-modernization] Build the screen User details (S-USER-DETAIL)
  - To the prototype: ui-reference/index.html#/S-USER-DETAIL.
  - text "User ID": Required for find, save or delete: 'User ID can NOT be empty...'. Unknown ID: 'User ID NOT found...'; the profile fields stay blank and focus stays on User ID
  - button "Find"
  - dialog "Delete this user?": User ID must not be empty: 'User ID can NOT be empty...'. If the user no longer exists: 'User ID NOT found...', and nothing is deleted
  - _Requirements: USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066_
  - _Rules: USPM-BR-064, USPM-BR-065, USPM-BR-066, USPM-BR-067, USPM-BR-068, USPM-BR-069_
  - _After: USPM-C07-T2, USPM-C07-T3, USPM-C07-T4_
- [ ] 6. USPM-C07-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C07.json: 9 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066_
  - _Criteria: USPM-C07-AC-01, USPM-C07-AC-02, USPM-C07-AC-03, USPM-C07-AC-04, USPM-C07-AC-05, USPM-C07-AC-06, USPM-C07-AC-07, USPM-C07-AC-08_
  - _Golden cases: USPM-C07-GD-01, USPM-C07-GD-02, USPM-C07-GD-03, USPM-C07-GD-04, USPM-C07-GD-05, USPM-C07-GD-06, USPM-C07-GD-07, USPM-C07-GD-08, USPM-C07-GD-09_
  - _After: USPM-C07-T1, USPM-C07-T2, USPM-C07-T3, USPM-C07-T4, USPM-C07-T5_
- [ ] 7. USPM-C07-T7 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066_
  - _After: USPM-C07-T1, USPM-C07-T2, USPM-C07-T3, USPM-C07-T4, USPM-C07-T5_
