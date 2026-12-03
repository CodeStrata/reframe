# Tasks: Leave or navigate the Update User screen (USPM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 127 of 144, money, security and audit. Money, security or audit, so last: it touches security, record updates; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] USPM-C06-T1 [data] Model the data the capability reads and writes. Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061.
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
- [ ] USPM-C06-T2 [api] Build the services behind the screens. Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061. Rules: USPM-BR-061, USPM-BR-062, USPM-BR-063. After: USPM-C06-T1.
  - Expose the rules as the service the screens call.
- [ ] USPM-C06-T3 [ui-modernization] Build the screen User details (S-USER-DETAIL). Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061. Rules: USPM-BR-061, USPM-BR-062, USPM-BR-063. After: USPM-C06-T2.
  - To the prototype: ui-reference/index.html#/S-USER-DETAIL.
  - button "Save and return"
  - link "Cancel"
  - message "Status": Keys other than the listed shortcuts are ignored, so 'Invalid key pressed. Please see below...' is not needed
- [ ] USPM-C06-T4 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL). Requirements: USPM-REQ-F-060. Rules: USPM-BR-062. After: USPM-C06-T2.
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Admin home"
- [ ] USPM-C06-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061. Golden cases: USPM-C06-GD-01, USPM-C06-GD-02, USPM-C06-GD-03. After: USPM-C06-T1, USPM-C06-T2, USPM-C06-T3, USPM-C06-T4.
  - 0 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C06.json: 3 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] USPM-C06-T6 [compliance] Review the handling of security. Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061. After: USPM-C06-T1, USPM-C06-T2, USPM-C06-T3, USPM-C06-T4.
  - Check storage, logs, screens and audit against the rules.
