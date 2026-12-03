# Tasks: Sign on to CardDemo and be routed by user type (AMS-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 118 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] AMS-C01-T1 [data] Model the data the capability reads and writes. Requirements: AMS-REQ-F-001, AMS-REQ-F-002, AMS-REQ-F-003, AMS-REQ-F-004, AMS-REQ-F-005, AMS-REQ-F-006, AMS-REQ-F-007, AMS-REQ-F-008, AMS-REQ-F-009, AMS-REQ-F-010, AMS-REQ-F-011, AMS-REQ-F-012, AMS-REQ-F-013, AMS-REQ-F-014.
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
- [ ] AMS-C01-T2 [business-rules] Implement the business rules. Requirements: AMS-REQ-F-002, AMS-REQ-F-003, AMS-REQ-F-004, AMS-REQ-F-005, AMS-REQ-F-006, AMS-REQ-F-007, AMS-REQ-F-008, AMS-REQ-F-010, AMS-REQ-F-011, AMS-REQ-F-012. Rules: AMS-BR-002, AMS-BR-003, AMS-BR-004, AMS-BR-005, AMS-BR-006, AMS-BR-007, AMS-BR-008, AMS-BR-009, AMS-BR-011, AMS-BR-012, AMS-BR-013. After: AMS-C01-T1.
  - Keep each business rule exactly as specified.
- [ ] AMS-C01-T3 [business-rules] Implement error handling and messages. Requirements: AMS-REQ-F-009, AMS-REQ-F-001. Rules: AMS-BR-001, AMS-BR-010. After: AMS-C01-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] AMS-C01-T4 [api] Build the services and the scheduled job. Requirements: AMS-REQ-F-014. Rules: AMS-BR-015. After: AMS-C01-T1, AMS-C01-T2, AMS-C01-T3.
  - AMS-BR-015: The sign-on page stays open and accepts the next submission until the user signs on or leaves. Each submission is handled as its own request, and the only thing kept between requests is the session (no state on the server per screen).
- [ ] AMS-C01-T5 [ui-modernization] Build the screen Sign in to CardDemo (S-SIGN-ON). Requirements: AMS-REQ-F-001, AMS-REQ-F-002, AMS-REQ-F-003, AMS-REQ-F-004, AMS-REQ-F-005, AMS-REQ-F-006, AMS-REQ-F-007, AMS-REQ-F-008, AMS-REQ-F-009, AMS-REQ-F-010, AMS-REQ-F-011, AMS-REQ-F-012, AMS-REQ-F-013, AMS-REQ-F-014. Rules: AMS-BR-001, AMS-BR-002, AMS-BR-003, AMS-BR-004, AMS-BR-005, AMS-BR-006, AMS-BR-007, AMS-BR-008, AMS-BR-009, AMS-BR-010, AMS-BR-011, AMS-BR-012, AMS-BR-013, AMS-BR-014, AMS-BR-015. After: AMS-C01-T2, AMS-C01-T3, AMS-C01-T4.
  - To the prototype: ui-reference/index.html#/S-SIGN-ON.
  - form "Sign in"
  - text "User ID": Required. If blank: 'Please enter User ID ...', focus returns to User ID and the user is not looked up. If no user has this ID: 'User not found. Try again ...' and focus returns to User ID.
  - password "Password": Required when a User ID is given. If blank: 'Please enter Password ...', focus moves to Password and the user is not looked up. If it does not match the stored password: 'Wrong Password. Try again ...' and focus moves to Password.
  - button "Sign in"
  - message "Sign-in problem": Shows the message of the sign-in check that failed. Empty when the page first opens.
  - button "Exit CardDemo"
- [ ] AMS-C01-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: AMS-REQ-F-001, AMS-REQ-F-002, AMS-REQ-F-003, AMS-REQ-F-004, AMS-REQ-F-005, AMS-REQ-F-006, AMS-REQ-F-007, AMS-REQ-F-008, AMS-REQ-F-009, AMS-REQ-F-010, AMS-REQ-F-011, AMS-REQ-F-012, AMS-REQ-F-013, AMS-REQ-F-014. Criteria: AMS-C01-AC-01, AMS-C01-AC-02, AMS-C01-AC-03, AMS-C01-AC-04, AMS-C01-AC-05, AMS-C01-AC-06, AMS-C01-AC-07, AMS-C01-AC-08, AMS-C01-AC-09, AMS-C01-AC-10, AMS-C01-AC-11, AMS-C01-AC-12, AMS-C01-AC-13, AMS-C01-AC-14, AMS-C01-AC-15. Golden cases: AMS-C01-GD-01, AMS-C01-GD-02, AMS-C01-GD-03, AMS-C01-GD-04, AMS-C01-GD-05, AMS-C01-GD-06, AMS-C01-GD-07, AMS-C01-GD-08, AMS-C01-GD-09, AMS-C01-GD-10, AMS-C01-GD-11, AMS-C01-GD-12, AMS-C01-GD-13, AMS-C01-GD-14, AMS-C01-GD-15, AMS-C01-GD-16, AMS-C01-GD-17, AMS-C01-GD-18, AMS-C01-GD-19, AMS-C01-GD-20, AMS-C01-GD-21, AMS-C01-GD-22, AMS-C01-GD-23. After: AMS-C01-T1, AMS-C01-T2, AMS-C01-T3, AMS-C01-T4, AMS-C01-T5.
  - 15 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/AMS-C01.json: 23 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] AMS-C01-T7 [compliance] Review the handling of personal data, security. Requirements: AMS-REQ-F-001, AMS-REQ-F-002, AMS-REQ-F-003, AMS-REQ-F-004, AMS-REQ-F-005, AMS-REQ-F-006, AMS-REQ-F-007, AMS-REQ-F-008, AMS-REQ-F-009, AMS-REQ-F-010, AMS-REQ-F-011, AMS-REQ-F-012, AMS-REQ-F-013, AMS-REQ-F-014. After: AMS-C01-T1, AMS-C01-T2, AMS-C01-T3, AMS-C01-T4, AMS-C01-T5.
  - Check storage, logs, screens and audit against the rules.
