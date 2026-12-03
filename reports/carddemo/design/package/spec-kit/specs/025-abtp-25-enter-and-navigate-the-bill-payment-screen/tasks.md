# Tasks: Enter and navigate the bill payment screen (ABTP-C25)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 89 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Export account master extracts: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ABTP-C25-T1 [data] Model the data the capability reads and writes. Requirements: ABTP-REQ-F-209, ABTP-REQ-F-210, ABTP-REQ-F-211, ABTP-REQ-F-212, ABTP-REQ-F-213, ABTP-REQ-N-002.
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
- [ ] ABTP-C25-T2 [business-rules] Implement the business rules. Requirements: ABTP-REQ-N-002. Rules: ABTP-BR-245. After: ABTP-C25-T1.
  - Keep each business rule exactly as specified.
- [ ] ABTP-C25-T3 [business-rules] Implement error handling and messages. Requirements: ABTP-REQ-F-209. Rules: ABTP-BR-241. After: ABTP-C25-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] ABTP-C25-T4 [api] Build the services behind the screens. Requirements: ABTP-REQ-F-211. Rules: ABTP-BR-243. After: ABTP-C25-T1, ABTP-C25-T2, ABTP-C25-T3.
  - ABTP-BR-243: The session must record which screen opened bill payment, so that Back can return there. When the session has no calling screen, Back goes to the main menu.
- [ ] ABTP-C25-T5 [ui-modernization] Build the screen Pay bill (S-BILL-PAY). Requirements: ABTP-REQ-F-209, ABTP-REQ-F-210, ABTP-REQ-F-212, ABTP-REQ-F-213. Rules: ABTP-BR-241, ABTP-BR-242, ABTP-BR-244. After: ABTP-C25-T2, ABTP-C25-T3, ABTP-C25-T4.
  - To the prototype: ui-reference/index.html#/S-BILL-PAY.
  - text "Account ID": Required: 'Acct ID can NOT be empty...' Must exist: 'Account ID NOT found...'
  - button "Clear"
- [ ] ABTP-C25-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL). Requirements: ABTP-REQ-F-211, ABTP-REQ-N-002. Rules: ABTP-BR-243, ABTP-BR-245. After: ABTP-C25-T2, ABTP-C25-T3, ABTP-C25-T4.
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - display "Signed in as"
  - nav "Main navigation"
- [ ] ABTP-C25-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: ABTP-REQ-F-209, ABTP-REQ-F-210, ABTP-REQ-F-211, ABTP-REQ-F-212, ABTP-REQ-F-213, ABTP-REQ-N-002. Criteria: ABTP-C25-AC-01, ABTP-C25-AC-02, ABTP-C25-AC-03, ABTP-C25-AC-04. Golden cases: ABTP-C25-GD-01, ABTP-C25-GD-02. After: ABTP-C25-T1, ABTP-C25-T2, ABTP-C25-T3, ABTP-C25-T4, ABTP-C25-T5, ABTP-C25-T6.
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C25.json: 2 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] ABTP-C25-T8 [compliance] Review the handling of security. Requirements: ABTP-REQ-F-209, ABTP-REQ-F-210, ABTP-REQ-F-211, ABTP-REQ-F-212, ABTP-REQ-F-213, ABTP-REQ-N-002. After: ABTP-C25-T1, ABTP-C25-T2, ABTP-C25-T3, ABTP-C25-T4, ABTP-C25-T5, ABTP-C25-T6.
  - Check storage, logs, screens and audit against the rules.
