# Implementation plan: Update a user's security record (USPM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 126 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. USPM-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049, USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052, USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058_
- [ ] 2. USPM-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049, USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052, USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056_
  - _Rules: USPM-BR-050, USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057, USPM-BR-058, USPM-BR-059_
  - _After: USPM-C05-T1_
- [ ] 3. USPM-C05-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-057, USPM-REQ-F-058_
  - _Rules: USPM-BR-060_
  - _After: USPM-C05-T1_
- [ ] 4. USPM-C05-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049, USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052, USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058_
  - _Rules: USPM-BR-050, USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057, USPM-BR-058, USPM-BR-059, USPM-BR-060_
  - _After: USPM-C05-T1, USPM-C05-T2, USPM-C05-T3_
- [ ] 5. USPM-C05-T5 [ui-modernization] Build the screen User details (S-USER-DETAIL)
  - To the prototype: ui-reference/index.html#/S-USER-DETAIL.
  - text "User ID": Required for find, save or delete: 'User ID can NOT be empty...'. Unknown ID: 'User ID NOT found...'; the profile fields stay blank and focus stays on User ID
  - text "First name": Required: 'First Name can NOT be empty...'
  - text "Last name": Required: 'Last Name can NOT be empty...'
  - password "Password": Required: 'Password can NOT be empty...'
  - select "User type": Required: 'User Type can NOT be empty...'
  - button "Save": If nothing changed: 'Please modify to update ...'
  - message "Status": Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed
  - _Requirements: USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049, USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052, USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058_
  - _Rules: USPM-BR-050, USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057, USPM-BR-058, USPM-BR-059, USPM-BR-060_
  - _After: USPM-C05-T2, USPM-C05-T3, USPM-C05-T4_
- [ ] 6. USPM-C05-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C05.json: 20 cases, 15 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049, USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052, USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058_
  - _Criteria: USPM-C05-AC-01, USPM-C05-AC-02, USPM-C05-AC-03, USPM-C05-AC-04, USPM-C05-AC-05, USPM-C05-AC-06, USPM-C05-AC-07, USPM-C05-AC-08, USPM-C05-AC-09, USPM-C05-AC-10, USPM-C05-AC-11, USPM-C05-AC-12_
  - _Golden cases: USPM-C05-GD-01, USPM-C05-GD-02, USPM-C05-GD-03, USPM-C05-GD-04, USPM-C05-GD-05, USPM-C05-GD-06, USPM-C05-GD-07, USPM-C05-GD-08, USPM-C05-GD-09, USPM-C05-GD-10, USPM-C05-GD-11, USPM-C05-GD-12, USPM-C05-GD-13, USPM-C05-GD-14, USPM-C05-GD-15, USPM-C05-GD-16, USPM-C05-GD-17, USPM-C05-GD-18, USPM-C05-GD-19, USPM-C05-GD-20_
  - _After: USPM-C05-T1, USPM-C05-T2, USPM-C05-T3, USPM-C05-T4, USPM-C05-T5_
- [ ] 7. USPM-C05-T7 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049, USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052, USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058_
  - _After: USPM-C05-T1, USPM-C05-T2, USPM-C05-T3, USPM-C05-T4, USPM-C05-T5_
