# Implementation plan: Protect the save against concurrent changes (ABTP-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 82 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. ABTP-C11-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-096, ABTP-REQ-F-097_
- [ ] 2. ABTP-C11-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-096, ABTP-REQ-F-097_
  - _Rules: ABTP-BR-120_
  - _After: ABTP-C11-T1_
- [ ] 3. ABTP-C11-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: ABTP-REQ-F-096, ABTP-REQ-F-097_
  - _Rules: ABTP-BR-120_
  - _After: ABTP-C11-T1, ABTP-C11-T2_
- [ ] 4. ABTP-C11-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - button "Save changes"
  - _Requirements: ABTP-REQ-F-096, ABTP-REQ-F-097_
  - _Rules: ABTP-BR-120_
  - _After: ABTP-C11-T2, ABTP-C11-T3_
- [ ] 5. ABTP-C11-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C11.json: 3 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-096, ABTP-REQ-F-097_
  - _Criteria: ABTP-C11-AC-01, ABTP-C11-AC-02, ABTP-C11-AC-03_
  - _Golden cases: ABTP-C11-GD-01, ABTP-C11-GD-02, ABTP-C11-GD-03_
  - _After: ABTP-C11-T1, ABTP-C11-T2, ABTP-C11-T3, ABTP-C11-T4_
- [ ] 6. ABTP-C11-T6 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-096, ABTP-REQ-F-097_
  - _After: ABTP-C11-T1, ABTP-C11-T2, ABTP-C11-T3, ABTP-C11-T4_
