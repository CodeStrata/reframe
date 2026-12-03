# Tasks: Show account and customer values on the update screen (ABTP-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 81 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data, reporting only; high risk. Follows Export account master extracts: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ABTP-C08-T1 [data] Model the data the capability reads and writes. Requirements: ABTP-REQ-F-072, ABTP-REQ-F-073, ABTP-REQ-F-074, ABTP-REQ-F-075, ABTP-REQ-F-076, ABTP-REQ-F-077.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
- [ ] ABTP-C08-T2 [business-rules] Implement error handling and messages. Requirements: ABTP-REQ-F-072, ABTP-REQ-F-073, ABTP-REQ-F-074, ABTP-REQ-F-075, ABTP-REQ-F-076, ABTP-REQ-F-077. Rules: ABTP-BR-086, ABTP-BR-087, ABTP-BR-088, ABTP-BR-089, ABTP-BR-090, ABTP-BR-091. After: ABTP-C08-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] ABTP-C08-T3 [api] Build the services behind the screens. Requirements: ABTP-REQ-F-072, ABTP-REQ-F-073, ABTP-REQ-F-074, ABTP-REQ-F-075, ABTP-REQ-F-076, ABTP-REQ-F-077. Rules: ABTP-BR-086, ABTP-BR-087, ABTP-BR-088, ABTP-BR-089, ABTP-BR-090, ABTP-BR-091. After: ABTP-C08-T1, ABTP-C08-T2.
  - Expose the rules as the service the screens call.
- [ ] ABTP-C08-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT). Requirements: ABTP-REQ-F-077. Rules: ABTP-BR-091. After: ABTP-C08-T2, ABTP-C08-T3.
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - text "Account number": Required: 'No input received'. Must be an 11-digit number that is not all zeros: 'Account Number if supplied must be a 11 digit Non-Zero Number'.
  - message "Status"
  - button "Discard changes"
- [ ] ABTP-C08-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: ABTP-REQ-F-072, ABTP-REQ-F-073, ABTP-REQ-F-074, ABTP-REQ-F-075, ABTP-REQ-F-076, ABTP-REQ-F-077. Criteria: ABTP-C08-AC-01, ABTP-C08-AC-02, ABTP-C08-AC-03, ABTP-C08-AC-04, ABTP-C08-AC-05, ABTP-C08-AC-06, ABTP-C08-AC-07. Golden cases: ABTP-C08-GD-01, ABTP-C08-GD-02, ABTP-C08-GD-03, ABTP-C08-GD-04, ABTP-C08-GD-05, ABTP-C08-GD-06, ABTP-C08-GD-07, ABTP-C08-GD-08, ABTP-C08-GD-09, ABTP-C08-GD-10, ABTP-C08-GD-11. After: ABTP-C08-T1, ABTP-C08-T2, ABTP-C08-T3, ABTP-C08-T4.
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C08.json: 11 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] ABTP-C08-T6 [compliance] Review the handling of money, personal data. Requirements: ABTP-REQ-F-072, ABTP-REQ-F-073, ABTP-REQ-F-074, ABTP-REQ-F-075, ABTP-REQ-F-076, ABTP-REQ-F-077. After: ABTP-C08-T1, ABTP-C08-T2, ABTP-C08-T3, ABTP-C08-T4.
  - Check storage, logs, screens and audit against the rules.
