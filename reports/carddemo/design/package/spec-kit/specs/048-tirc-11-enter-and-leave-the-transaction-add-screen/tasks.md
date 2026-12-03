# Tasks: Enter and leave the Transaction Add screen (TIRC-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 98 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Export account master extracts: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TIRC-C11-T1 [data] Model the data the capability reads and writes. Requirements: TIRC-REQ-F-118, TIRC-REQ-F-119, TIRC-REQ-F-120, TIRC-REQ-F-121.
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
- [ ] TIRC-C11-T2 [business-rules] Implement the business rules. Requirements: TIRC-REQ-F-118. Rules: TIRC-BR-117. After: TIRC-C11-T1.
  - Keep each business rule exactly as specified.
- [ ] TIRC-C11-T3 [business-rules] Implement error handling and messages. Requirements: TIRC-REQ-F-119. Rules: TIRC-BR-118. After: TIRC-C11-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] TIRC-C11-T4 [api] Build the services behind the screens. Requirements: TIRC-REQ-F-118, TIRC-REQ-F-119. Rules: TIRC-BR-117, TIRC-BR-118. After: TIRC-C11-T1, TIRC-C11-T2, TIRC-C11-T3.
  - Expose the rules as the service the screens call.
- [ ] TIRC-C11-T5 [ui-modernization] Build the screen Add transaction (S-TRANSACTION-ADD). Requirements: TIRC-REQ-F-119, TIRC-REQ-F-121, TIRC-REQ-F-120. Rules: TIRC-BR-118, TIRC-BR-119, TIRC-BR-120. After: TIRC-C11-T2, TIRC-C11-T3, TIRC-C11-T4.
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-ADD.
  - text "Account ID": Enter an account ID or a card number: 'Account or Card Number must be entered...'. Digits only: 'Account ID must be Numeric...'. Must exist: 'Account ID NOT found...'
  - message "Result"
- [ ] TIRC-C11-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL). Requirements: TIRC-REQ-F-118, TIRC-REQ-F-120. Rules: TIRC-BR-117, TIRC-BR-119. After: TIRC-C11-T2, TIRC-C11-T3, TIRC-C11-T4.
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - display "Signed in as"
  - nav "Main navigation"
- [ ] TIRC-C11-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: TIRC-REQ-F-118, TIRC-REQ-F-119, TIRC-REQ-F-120, TIRC-REQ-F-121. Criteria: TIRC-C11-AC-01, TIRC-C11-AC-02. Golden cases: TIRC-C11-GD-01, TIRC-C11-GD-02, TIRC-C11-GD-03, TIRC-C11-GD-04, TIRC-C11-GD-05, TIRC-C11-GD-06. After: TIRC-C11-T1, TIRC-C11-T2, TIRC-C11-T3, TIRC-C11-T4, TIRC-C11-T5, TIRC-C11-T6.
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C11.json: 6 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] TIRC-C11-T8 [compliance] Review the handling of security. Requirements: TIRC-REQ-F-118, TIRC-REQ-F-119, TIRC-REQ-F-120, TIRC-REQ-F-121. After: TIRC-C11-T1, TIRC-C11-T2, TIRC-C11-T3, TIRC-C11-T4, TIRC-C11-T5, TIRC-C11-T6.
  - Check storage, logs, screens and audit against the rules.
