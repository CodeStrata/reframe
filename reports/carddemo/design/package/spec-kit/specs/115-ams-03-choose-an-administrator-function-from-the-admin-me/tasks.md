# Tasks: Choose an administrator function from the admin menu (AMS-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 120 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] AMS-C03-T1 [data] Model the data the capability reads and writes. Requirements: AMS-REQ-F-027, AMS-REQ-F-028, AMS-REQ-F-029, AMS-REQ-F-030, AMS-REQ-F-031, AMS-REQ-F-032, AMS-REQ-F-033, AMS-REQ-F-034, AMS-REQ-F-035, AMS-REQ-N-003.
  - Working records it passes or builds: COADM02Y, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
- [ ] AMS-C03-T2 [business-rules] Implement the business rules. Requirements: AMS-REQ-F-028, AMS-REQ-F-030, AMS-REQ-F-031, AMS-REQ-N-003, AMS-REQ-F-033. Rules: AMS-BR-031, AMS-BR-033, AMS-BR-034, AMS-BR-036, AMS-BR-039. After: AMS-C03-T1.
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: AMS-BR-036.
- [ ] AMS-C03-T3 [business-rules] Implement error handling and messages. Requirements: AMS-REQ-F-032, AMS-REQ-F-027. Rules: AMS-BR-030, AMS-BR-035. After: AMS-C03-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] AMS-C03-T4 [api] Build the services behind the screens. Requirements: AMS-REQ-F-029. Rules: AMS-BR-032. After: AMS-C03-T1, AMS-C03-T2, AMS-C03-T3.
  - AMS-BR-032: Turn the admin option field into a two-digit number before checking it (trim it, pad with leading zeros) and show the result back in the field. A numeric input of up to two digits does the same job.
- [ ] AMS-C03-T5 [ui-modernization] Build the screen Administration (S-ADMIN-HOME). Requirements: AMS-REQ-F-027, AMS-REQ-F-028, AMS-REQ-F-029, AMS-REQ-F-030, AMS-REQ-F-031, AMS-REQ-F-032, AMS-REQ-F-033, AMS-REQ-F-034, AMS-REQ-F-035, AMS-REQ-N-003. Rules: AMS-BR-030, AMS-BR-031, AMS-BR-032, AMS-BR-033, AMS-BR-034, AMS-BR-035, AMS-BR-036, AMS-BR-037, AMS-BR-038, AMS-BR-039. After: AMS-C03-T2, AMS-C03-T3, AMS-C03-T4.
  - To the prototype: ui-reference/index.html#/S-ADMIN-HOME.
  - section "User security"
  - link "Users"
  - link "Add user"
  - link "Update user"
  - link "Delete user"
  - link "Transaction types"
  - link "Maintain transaction type"
  - message "Function not available": An option that is not a number, is zero or is greater than 6 gives 'Please enter a valid option number...' and opens nothing. An unsupported key gives 'Invalid key pressed. Please see below...'. A function that is not installed gives 'This option is not installed ...'.
  - button "Sign out"
- [ ] AMS-C03-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: AMS-REQ-F-027, AMS-REQ-F-028, AMS-REQ-F-029, AMS-REQ-F-030, AMS-REQ-F-031, AMS-REQ-F-032, AMS-REQ-F-033, AMS-REQ-F-034, AMS-REQ-F-035, AMS-REQ-N-003. Criteria: AMS-C03-AC-01, AMS-C03-AC-02, AMS-C03-AC-03, AMS-C03-AC-04, AMS-C03-AC-05, AMS-C03-AC-06, AMS-C03-AC-07, AMS-C03-AC-08, AMS-C03-AC-09, AMS-C03-AC-10, AMS-C03-AC-11, AMS-C03-AC-12. Golden cases: AMS-C03-GD-01, AMS-C03-GD-02, AMS-C03-GD-03, AMS-C03-GD-04, AMS-C03-GD-05, AMS-C03-GD-06, AMS-C03-GD-07, AMS-C03-GD-08, AMS-C03-GD-09, AMS-C03-GD-10, AMS-C03-GD-11, AMS-C03-GD-12, AMS-C03-GD-13, AMS-C03-GD-14. After: AMS-C03-T1, AMS-C03-T2, AMS-C03-T3, AMS-C03-T4, AMS-C03-T5.
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/AMS-C03.json: 14 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] AMS-C03-T7 [compliance] Review the handling of security. Requirements: AMS-REQ-F-027, AMS-REQ-F-028, AMS-REQ-F-029, AMS-REQ-F-030, AMS-REQ-F-031, AMS-REQ-F-032, AMS-REQ-F-033, AMS-REQ-F-034, AMS-REQ-F-035, AMS-REQ-N-003. After: AMS-C03-T1, AMS-C03-T2, AMS-C03-T3, AMS-C03-T4, AMS-C03-T5.
  - Check storage, logs, screens and audit against the rules.
