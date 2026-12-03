# Implementation plan: Delete a user (USPM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 129 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. USPM-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-067, USPM-REQ-F-068_
- [ ] 2. USPM-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-067_
  - _Rules: USPM-BR-070, USPM-BR-071_
  - _After: USPM-C08-T1_
- [ ] 3. USPM-C08-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-068_
  - _Rules: USPM-BR-072_
  - _After: USPM-C08-T1_
- [ ] 4. USPM-C08-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-067, USPM-REQ-F-068_
  - _Rules: USPM-BR-070, USPM-BR-071, USPM-BR-072_
  - _After: USPM-C08-T1, USPM-C08-T2, USPM-C08-T3_
- [ ] 5. USPM-C08-T5 [ui-modernization] Build the screen Users (S-USER-LIST)
  - To the prototype: ui-reference/index.html#/S-USER-LIST.
  - message "Status": A failed read stops the page and shows 'Unable to lookup User...'. Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed
  - _Requirements: USPM-REQ-F-067_
  - _Rules: USPM-BR-070, USPM-BR-071_
  - _After: USPM-C08-T2, USPM-C08-T3, USPM-C08-T4_
- [ ] 6. USPM-C08-T6 [ui-modernization] Build the screen User details (S-USER-DETAIL)
  - To the prototype: ui-reference/index.html#/S-USER-DETAIL.
  - button "Delete user"
  - dialog "Delete this user?": User ID must not be empty: 'User ID can NOT be empty...'. If the user no longer exists: 'User ID NOT found...', and nothing is deleted
  - _Requirements: USPM-REQ-F-067, USPM-REQ-F-068_
  - _Rules: USPM-BR-070, USPM-BR-071, USPM-BR-072_
  - _After: USPM-C08-T2, USPM-C08-T3, USPM-C08-T4_
- [ ] 7. USPM-C08-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C08.json: 5 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-067, USPM-REQ-F-068_
  - _Criteria: USPM-C08-AC-01, USPM-C08-AC-02_
  - _Golden cases: USPM-C08-GD-01, USPM-C08-GD-02, USPM-C08-GD-03, USPM-C08-GD-04, USPM-C08-GD-05_
  - _After: USPM-C08-T1, USPM-C08-T2, USPM-C08-T3, USPM-C08-T4, USPM-C08-T5, USPM-C08-T6_
- [ ] 8. USPM-C08-T8 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-067, USPM-REQ-F-068_
  - _After: USPM-C08-T1, USPM-C08-T2, USPM-C08-T3, USPM-C08-T4, USPM-C08-T5, USPM-C08-T6_
