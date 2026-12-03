# Tasks: Protect the save against concurrent changes (ABTP-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 82 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ABTP-C11-T1 [data] Model the data the capability reads and writes. Requirements: ABTP-REQ-F-096, ABTP-REQ-F-097.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
- [ ] ABTP-C11-T2 [business-rules] Implement error handling and messages. Requirements: ABTP-REQ-F-096, ABTP-REQ-F-097. Rules: ABTP-BR-120. After: ABTP-C11-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] ABTP-C11-T3 [api] Build the services behind the screens. Requirements: ABTP-REQ-F-096, ABTP-REQ-F-097. Rules: ABTP-BR-120. After: ABTP-C11-T1, ABTP-C11-T2.
  - Expose the rules as the service the screens call.
- [ ] ABTP-C11-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT). Requirements: ABTP-REQ-F-096, ABTP-REQ-F-097. Rules: ABTP-BR-120. After: ABTP-C11-T2, ABTP-C11-T3.
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - button "Save changes"
- [ ] ABTP-C11-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: ABTP-REQ-F-096, ABTP-REQ-F-097. Criteria: ABTP-C11-AC-01, ABTP-C11-AC-02, ABTP-C11-AC-03. Golden cases: ABTP-C11-GD-01, ABTP-C11-GD-02, ABTP-C11-GD-03. After: ABTP-C11-T1, ABTP-C11-T2, ABTP-C11-T3, ABTP-C11-T4.
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C11.json: 3 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] ABTP-C11-T6 [compliance] Review the handling of money, personal data. Requirements: ABTP-REQ-F-096, ABTP-REQ-F-097. After: ABTP-C11-T1, ABTP-C11-T2, ABTP-C11-T3, ABTP-C11-T4.
  - Check storage, logs, screens and audit against the rules.
