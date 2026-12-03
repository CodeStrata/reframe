# Tasks: View a transaction's details (TIRC-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 115 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, security; high risk. Follows Calculate and post monthly interest: they share CVTRA05Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TIRC-C07-T1 [data] Model the data the capability reads and writes. Requirements: TIRC-REQ-F-075, TIRC-REQ-F-076, TIRC-REQ-F-077, TIRC-REQ-F-078, TIRC-REQ-F-079, TIRC-REQ-F-080, TIRC-REQ-F-081, TIRC-REQ-F-082, TIRC-REQ-F-083, TIRC-REQ-F-084, TIRC-REQ-F-085, TIRC-REQ-F-086, TIRC-REQ-F-087, TIRC-REQ-F-088, TIRC-REQ-N-002, TIRC-REQ-N-003.
  - Stored records (file records, tables or entities): CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
- [ ] TIRC-C07-T2 [business-rules] Implement the business rules. Requirements: TIRC-REQ-F-075, TIRC-REQ-F-077, TIRC-REQ-F-078, TIRC-REQ-F-079, TIRC-REQ-F-081. Rules: TIRC-BR-072, TIRC-BR-074, TIRC-BR-075, TIRC-BR-076, TIRC-BR-078. After: TIRC-C07-T1.
  - Keep each business rule exactly as specified.
- [ ] TIRC-C07-T3 [business-rules] Implement error handling and messages. Requirements: TIRC-REQ-F-082, TIRC-REQ-F-083, TIRC-REQ-F-084, TIRC-REQ-F-086. Rules: TIRC-BR-079, TIRC-BR-080, TIRC-BR-081, TIRC-BR-083. After: TIRC-C07-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] TIRC-C07-T4 [api] Build the services behind the screens. Requirements: TIRC-REQ-F-080, TIRC-REQ-N-002, TIRC-REQ-N-003. Rules: TIRC-BR-077, TIRC-BR-086, TIRC-BR-087. After: TIRC-C07-T1, TIRC-C07-T2, TIRC-C07-T3.
  - TIRC-BR-077: Get the transaction by its primary key (transaction ID) with a single read-only lookup, and clear the previous result before showing the new one.
  - TIRC-BR-086: Read the transaction without any lock. The legacy update lock is never used to change the record, so a plain read-only query is enough.
  - TIRC-BR-087: Keep the user's session (signed-on user, calling screen, selected transaction) between requests, so each interaction returns to the same view.
- [ ] TIRC-C07-T5 [ui-modernization] Build the screen Transaction (S-TRANSACTION-VIEW). Requirements: TIRC-REQ-F-076, TIRC-REQ-F-077, TIRC-REQ-F-078, TIRC-REQ-F-079, TIRC-REQ-F-080, TIRC-REQ-F-081, TIRC-REQ-F-082, TIRC-REQ-F-083, TIRC-REQ-F-084, TIRC-REQ-F-086, TIRC-REQ-F-087, TIRC-REQ-F-088, TIRC-REQ-N-002, TIRC-REQ-F-085. Rules: TIRC-BR-073, TIRC-BR-074, TIRC-BR-075, TIRC-BR-076, TIRC-BR-077, TIRC-BR-078, TIRC-BR-079, TIRC-BR-080, TIRC-BR-081, TIRC-BR-082, TIRC-BR-083, TIRC-BR-084, TIRC-BR-085, TIRC-BR-086. After: TIRC-C07-T2, TIRC-C07-T3, TIRC-C07-T4.
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-VIEW.
  - search "Transaction ID": Required: 'Tran ID can NOT be empty...' Must exist: 'Transaction ID NOT found...'
  - button "Show transaction"
  - button "Clear"
  - link "Back to transactions"
  - message "Message"
  - display "Transaction ID"
  - display "Amount"
- [ ] TIRC-C07-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL). Requirements: TIRC-REQ-F-075, TIRC-REQ-F-085. Rules: TIRC-BR-072, TIRC-BR-082. After: TIRC-C07-T2, TIRC-C07-T3, TIRC-C07-T4.
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - display "Signed in as"
  - nav "Main navigation"
- [ ] TIRC-C07-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: TIRC-REQ-F-075, TIRC-REQ-F-076, TIRC-REQ-F-077, TIRC-REQ-F-078, TIRC-REQ-F-079, TIRC-REQ-F-080, TIRC-REQ-F-081, TIRC-REQ-F-082, TIRC-REQ-F-083, TIRC-REQ-F-084, TIRC-REQ-F-085, TIRC-REQ-F-086, TIRC-REQ-F-087, TIRC-REQ-F-088, TIRC-REQ-N-002, TIRC-REQ-N-003. Criteria: TIRC-C07-AC-01, TIRC-C07-AC-02, TIRC-C07-AC-03, TIRC-C07-AC-04, TIRC-C07-AC-05, TIRC-C07-AC-06, TIRC-C07-AC-07, TIRC-C07-AC-08, TIRC-C07-AC-09, TIRC-C07-AC-10, TIRC-C07-AC-11, TIRC-C07-AC-12, TIRC-C07-AC-13. Golden cases: TIRC-C07-GD-01, TIRC-C07-GD-02, TIRC-C07-GD-03, TIRC-C07-GD-04, TIRC-C07-GD-05, TIRC-C07-GD-06, TIRC-C07-GD-07, TIRC-C07-GD-08, TIRC-C07-GD-09, TIRC-C07-GD-10, TIRC-C07-GD-11, TIRC-C07-GD-12, TIRC-C07-GD-13, TIRC-C07-GD-14, TIRC-C07-GD-15, TIRC-C07-GD-16, TIRC-C07-GD-17, TIRC-C07-GD-18. After: TIRC-C07-T1, TIRC-C07-T2, TIRC-C07-T3, TIRC-C07-T4, TIRC-C07-T5, TIRC-C07-T6.
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C07.json: 18 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] TIRC-C07-T8 [compliance] Review the handling of card data, money, security. Requirements: TIRC-REQ-F-075, TIRC-REQ-F-076, TIRC-REQ-F-077, TIRC-REQ-F-078, TIRC-REQ-F-079, TIRC-REQ-F-080, TIRC-REQ-F-081, TIRC-REQ-F-082, TIRC-REQ-F-083, TIRC-REQ-F-084, TIRC-REQ-F-085, TIRC-REQ-F-086, TIRC-REQ-F-087, TIRC-REQ-F-088, TIRC-REQ-N-002, TIRC-REQ-N-003. After: TIRC-C07-T1, TIRC-C07-T2, TIRC-C07-T3, TIRC-C07-T4, TIRC-C07-T5, TIRC-C07-T6.
  - Check storage, logs, screens and audit against the rules.
