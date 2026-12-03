# Tasks: Delete a user (USPM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 129 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] USPM-C08-T1 [data] Model the data the capability reads and writes. Requirements: USPM-REQ-F-067, USPM-REQ-F-068.
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
- [ ] USPM-C08-T2 [business-rules] Implement the business rules. Requirements: USPM-REQ-F-067. Rules: USPM-BR-070, USPM-BR-071. After: USPM-C08-T1.
  - Keep each business rule exactly as specified.
- [ ] USPM-C08-T3 [business-rules] Implement error handling and messages. Requirements: USPM-REQ-F-068. Rules: USPM-BR-072. After: USPM-C08-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] USPM-C08-T4 [api] Build the services behind the screens. Requirements: USPM-REQ-F-067, USPM-REQ-F-068. Rules: USPM-BR-070, USPM-BR-071, USPM-BR-072. After: USPM-C08-T1, USPM-C08-T2, USPM-C08-T3.
  - Expose the rules as the service the screens call.
- [ ] USPM-C08-T5 [ui-modernization] Build the screen Users (S-USER-LIST). Requirements: USPM-REQ-F-067. Rules: USPM-BR-070, USPM-BR-071. After: USPM-C08-T2, USPM-C08-T3, USPM-C08-T4.
  - To the prototype: ui-reference/index.html#/S-USER-LIST.
  - message "Status": A failed read stops the page and shows 'Unable to lookup User...'. Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed
- [ ] USPM-C08-T6 [ui-modernization] Build the screen User details (S-USER-DETAIL). Requirements: USPM-REQ-F-067, USPM-REQ-F-068. Rules: USPM-BR-070, USPM-BR-071, USPM-BR-072. After: USPM-C08-T2, USPM-C08-T3, USPM-C08-T4.
  - To the prototype: ui-reference/index.html#/S-USER-DETAIL.
  - button "Delete user"
  - dialog "Delete this user?": User ID must not be empty: 'User ID can NOT be empty...'. If the user no longer exists: 'User ID NOT found...', and nothing is deleted
- [ ] USPM-C08-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: USPM-REQ-F-067, USPM-REQ-F-068. Criteria: USPM-C08-AC-01, USPM-C08-AC-02. Golden cases: USPM-C08-GD-01, USPM-C08-GD-02, USPM-C08-GD-03, USPM-C08-GD-04, USPM-C08-GD-05. After: USPM-C08-T1, USPM-C08-T2, USPM-C08-T3, USPM-C08-T4, USPM-C08-T5, USPM-C08-T6.
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C08.json: 5 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] USPM-C08-T8 [compliance] Review the handling of personal data, security. Requirements: USPM-REQ-F-067, USPM-REQ-F-068. After: USPM-C08-T1, USPM-C08-T2, USPM-C08-T3, USPM-C08-T4, USPM-C08-T5, USPM-C08-T6.
  - Check storage, logs, screens and audit against the rules.
