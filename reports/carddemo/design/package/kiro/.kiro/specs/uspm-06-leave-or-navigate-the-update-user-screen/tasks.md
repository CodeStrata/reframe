# Implementation plan: Leave or navigate the Update User screen (USPM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 127 of 144, money, security and audit. Money, security or audit, so last: it touches security, record updates; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. USPM-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061_
- [ ] 2. USPM-C06-T2 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061_
  - _Rules: USPM-BR-061, USPM-BR-062, USPM-BR-063_
  - _After: USPM-C06-T1_
- [ ] 3. USPM-C06-T3 [ui-modernization] Build the screen User details (S-USER-DETAIL)
  - To the prototype: ui-reference/index.html#/S-USER-DETAIL.
  - button "Save and return"
  - link "Cancel"
  - message "Status": Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061_
  - _Rules: USPM-BR-061, USPM-BR-062, USPM-BR-063_
  - _After: USPM-C06-T2_
- [ ] 4. USPM-C06-T4 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Admin home"
  - _Requirements: USPM-REQ-F-060_
  - _Rules: USPM-BR-062_
  - _After: USPM-C06-T2_
- [ ] 5. USPM-C06-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 0 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C06.json: 3 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061_
  - _Golden cases: USPM-C06-GD-01, USPM-C06-GD-02, USPM-C06-GD-03_
  - _After: USPM-C06-T1, USPM-C06-T2, USPM-C06-T3, USPM-C06-T4_
- [ ] 6. USPM-C06-T6 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061_
  - _After: USPM-C06-T1, USPM-C06-T2, USPM-C06-T3, USPM-C06-T4_
