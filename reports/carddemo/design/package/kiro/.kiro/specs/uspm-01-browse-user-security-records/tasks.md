# Implementation plan: Browse user security records (USPM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 122 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. USPM-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-001, USPM-REQ-F-002, USPM-REQ-F-003, USPM-REQ-F-004, USPM-REQ-F-005, USPM-REQ-F-006, USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-010, USPM-REQ-F-011, USPM-REQ-F-012, USPM-REQ-F-013, USPM-REQ-F-014, USPM-REQ-F-015, USPM-REQ-F-016, USPM-REQ-F-017, USPM-REQ-F-018, USPM-REQ-F-019_
- [ ] 2. USPM-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-007, USPM-REQ-F-012, USPM-REQ-F-013, USPM-REQ-F-014_
  - _Rules: USPM-BR-007, USPM-BR-008, USPM-BR-014, USPM-BR-015, USPM-BR-016_
  - _After: USPM-C01-T1_
- [ ] 3. USPM-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-018, USPM-REQ-F-015_
  - _Rules: USPM-BR-017, USPM-BR-020_
  - _After: USPM-C01-T1_
- [ ] 4. USPM-C01-T4 [api] Build the services behind the screens
  - USPM-BR-003: Each request to the user list starts from a clean view state: no error, end-of-list or more-pages flags, an empty message and focus on the search field; carry nothing over from the previous response except the paging state.
  - USPM-BR-018: Return the user ID of the first row with each page (as a 'before' cursor) so the previous-page request can read the users keyed before it.
  - USPM-BR-019: Return the user ID of the last row with each page (as an 'after' cursor) so the next-page request can read the users keyed after it; this needs a user ID-ordered range query.
  - USPM-BR-021: Keep the list's paging state (page number, first and last user ID shown, more-pages flag) in the client or session between requests rather than in a conversational transaction.
  - _Requirements: USPM-REQ-F-003, USPM-REQ-F-016, USPM-REQ-F-017, USPM-REQ-F-019_
  - _Rules: USPM-BR-003, USPM-BR-018, USPM-BR-019, USPM-BR-021_
  - _After: USPM-C01-T1, USPM-C01-T2, USPM-C01-T3_
- [ ] 5. USPM-C01-T5 [ui-modernization] Build the screen Users (S-USER-LIST)
  - To the prototype: ui-reference/index.html#/S-USER-LIST.
  - search "Start from user ID"
  - button "Search"
  - table "Users": Previous is disabled on the first page and announces 'You are already at the top of the page...'. Next is disabled on the last page and announces 'You are already at the bottom of the page...'. On reaching the end it says 'You have reached the bottom of the page...' or 'You have reached the top of the page...'. Rows offer only the Edit and Delete actions, so 'Invalid selection. Valid values are U and D' cannot occur
  - message "Status": A failed read stops the page and shows 'Unable to lookup User...'. Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed
  - _Requirements: USPM-REQ-F-002, USPM-REQ-F-003, USPM-REQ-F-004, USPM-REQ-F-006, USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-010, USPM-REQ-F-011, USPM-REQ-F-012, USPM-REQ-F-013, USPM-REQ-F-014, USPM-REQ-F-015, USPM-REQ-F-016, USPM-REQ-F-017, USPM-REQ-F-018, USPM-REQ-F-019, USPM-REQ-F-001, USPM-REQ-F-005_
  - _Rules: USPM-BR-001, USPM-BR-002, USPM-BR-003, USPM-BR-004, USPM-BR-005, USPM-BR-006, USPM-BR-007, USPM-BR-008, USPM-BR-009, USPM-BR-010, USPM-BR-011, USPM-BR-012, USPM-BR-013, USPM-BR-014, USPM-BR-015, USPM-BR-016, USPM-BR-017, USPM-BR-018, USPM-BR-019, USPM-BR-020, USPM-BR-021_
  - _After: USPM-C01-T2, USPM-C01-T3, USPM-C01-T4_
- [ ] 6. USPM-C01-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Admin home"
  - _Requirements: USPM-REQ-F-005_
  - _Rules: USPM-BR-005_
  - _After: USPM-C01-T2, USPM-C01-T3, USPM-C01-T4_
- [ ] 7. USPM-C01-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C01.json: 18 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-001, USPM-REQ-F-002, USPM-REQ-F-003, USPM-REQ-F-004, USPM-REQ-F-005, USPM-REQ-F-006, USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-010, USPM-REQ-F-011, USPM-REQ-F-012, USPM-REQ-F-013, USPM-REQ-F-014, USPM-REQ-F-015, USPM-REQ-F-016, USPM-REQ-F-017, USPM-REQ-F-018, USPM-REQ-F-019_
  - _Criteria: USPM-C01-AC-01, USPM-C01-AC-02, USPM-C01-AC-03, USPM-C01-AC-04, USPM-C01-AC-05, USPM-C01-AC-06, USPM-C01-AC-07, USPM-C01-AC-08, USPM-C01-AC-09, USPM-C01-AC-10, USPM-C01-AC-11, USPM-C01-AC-12_
  - _Golden cases: USPM-C01-GD-01, USPM-C01-GD-02, USPM-C01-GD-03, USPM-C01-GD-04, USPM-C01-GD-05, USPM-C01-GD-06, USPM-C01-GD-07, USPM-C01-GD-08, USPM-C01-GD-09, USPM-C01-GD-10, USPM-C01-GD-11, USPM-C01-GD-12, USPM-C01-GD-13, USPM-C01-GD-14, USPM-C01-GD-15, USPM-C01-GD-16, USPM-C01-GD-17, USPM-C01-GD-18_
  - _After: USPM-C01-T1, USPM-C01-T2, USPM-C01-T3, USPM-C01-T4, USPM-C01-T5, USPM-C01-T6_
- [ ] 8. USPM-C01-T8 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-001, USPM-REQ-F-002, USPM-REQ-F-003, USPM-REQ-F-004, USPM-REQ-F-005, USPM-REQ-F-006, USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-010, USPM-REQ-F-011, USPM-REQ-F-012, USPM-REQ-F-013, USPM-REQ-F-014, USPM-REQ-F-015, USPM-REQ-F-016, USPM-REQ-F-017, USPM-REQ-F-018, USPM-REQ-F-019_
  - _After: USPM-C01-T1, USPM-C01-T2, USPM-C01-T3, USPM-C01-T4, USPM-C01-T5, USPM-C01-T6_
