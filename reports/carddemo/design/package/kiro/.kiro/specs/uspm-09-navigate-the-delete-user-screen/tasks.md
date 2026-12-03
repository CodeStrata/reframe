# Implementation plan: Navigate the Delete User screen (USPM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 130 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. USPM-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-069, USPM-REQ-F-070, USPM-REQ-F-071, USPM-REQ-F-072_
- [ ] 2. USPM-C09-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-070_
  - _Rules: USPM-BR-074_
  - _After: USPM-C09-T1_
- [ ] 3. USPM-C09-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-070_
  - _Rules: USPM-BR-074_
  - _After: USPM-C09-T1, USPM-C09-T2_
- [ ] 4. USPM-C09-T4 [ui-modernization] Build the screen User details (S-USER-DETAIL)
  - To the prototype: ui-reference/index.html#/S-USER-DETAIL.
  - button "Clear"
  - link "Back to users"
  - message "Status": Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed
  - _Requirements: USPM-REQ-F-069, USPM-REQ-F-070, USPM-REQ-F-072, USPM-REQ-F-071_
  - _Rules: USPM-BR-073, USPM-BR-074, USPM-BR-075, USPM-BR-076_
  - _After: USPM-C09-T2, USPM-C09-T3_
- [ ] 5. USPM-C09-T5 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Admin home"
  - _Requirements: USPM-REQ-F-071_
  - _Rules: USPM-BR-075_
  - _After: USPM-C09-T2, USPM-C09-T3_
- [ ] 6. USPM-C09-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 1 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C09.json: 7 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-069, USPM-REQ-F-070, USPM-REQ-F-071, USPM-REQ-F-072_
  - _Criteria: USPM-C09-AC-01_
  - _Golden cases: USPM-C09-GD-01, USPM-C09-GD-02, USPM-C09-GD-03, USPM-C09-GD-04, USPM-C09-GD-05, USPM-C09-GD-06, USPM-C09-GD-07_
  - _After: USPM-C09-T1, USPM-C09-T2, USPM-C09-T3, USPM-C09-T4, USPM-C09-T5_
- [ ] 7. USPM-C09-T7 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-069, USPM-REQ-F-070, USPM-REQ-F-071, USPM-REQ-F-072_
  - _After: USPM-C09-T1, USPM-C09-T2, USPM-C09-T3, USPM-C09-T4, USPM-C09-T5_
