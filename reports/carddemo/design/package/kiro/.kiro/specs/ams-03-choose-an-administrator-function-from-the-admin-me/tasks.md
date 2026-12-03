# Implementation plan: Choose an administrator function from the admin menu (AMS-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 120 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. AMS-C03-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COADM02Y, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
  - _Requirements: AMS-REQ-F-027, AMS-REQ-F-028, AMS-REQ-F-029, AMS-REQ-F-030, AMS-REQ-F-031, AMS-REQ-F-032, AMS-REQ-F-033, AMS-REQ-F-034, AMS-REQ-F-035, AMS-REQ-N-003_
- [ ] 2. AMS-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: AMS-BR-036.
  - _Requirements: AMS-REQ-F-028, AMS-REQ-F-030, AMS-REQ-F-031, AMS-REQ-N-003, AMS-REQ-F-033_
  - _Rules: AMS-BR-031, AMS-BR-033, AMS-BR-034, AMS-BR-036, AMS-BR-039_
  - _After: AMS-C03-T1_
- [ ] 3. AMS-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: AMS-REQ-F-032, AMS-REQ-F-027_
  - _Rules: AMS-BR-030, AMS-BR-035_
  - _After: AMS-C03-T1_
- [ ] 4. AMS-C03-T4 [api] Build the services behind the screens
  - AMS-BR-032: Turn the admin option field into a two-digit number before checking it (trim it, pad with leading zeros) and show the result back in the field. A numeric input of up to two digits does the same job.
  - _Requirements: AMS-REQ-F-029_
  - _Rules: AMS-BR-032_
  - _After: AMS-C03-T1, AMS-C03-T2, AMS-C03-T3_
- [ ] 5. AMS-C03-T5 [ui-modernization] Build the screen Administration (S-ADMIN-HOME)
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
  - _Requirements: AMS-REQ-F-027, AMS-REQ-F-028, AMS-REQ-F-029, AMS-REQ-F-030, AMS-REQ-F-031, AMS-REQ-F-032, AMS-REQ-F-033, AMS-REQ-F-034, AMS-REQ-F-035, AMS-REQ-N-003_
  - _Rules: AMS-BR-030, AMS-BR-031, AMS-BR-032, AMS-BR-033, AMS-BR-034, AMS-BR-035, AMS-BR-036, AMS-BR-037, AMS-BR-038, AMS-BR-039_
  - _After: AMS-C03-T2, AMS-C03-T3, AMS-C03-T4_
- [ ] 6. AMS-C03-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/AMS-C03.json: 14 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: AMS-REQ-F-027, AMS-REQ-F-028, AMS-REQ-F-029, AMS-REQ-F-030, AMS-REQ-F-031, AMS-REQ-F-032, AMS-REQ-F-033, AMS-REQ-F-034, AMS-REQ-F-035, AMS-REQ-N-003_
  - _Criteria: AMS-C03-AC-01, AMS-C03-AC-02, AMS-C03-AC-03, AMS-C03-AC-04, AMS-C03-AC-05, AMS-C03-AC-06, AMS-C03-AC-07, AMS-C03-AC-08, AMS-C03-AC-09, AMS-C03-AC-10, AMS-C03-AC-11, AMS-C03-AC-12_
  - _Golden cases: AMS-C03-GD-01, AMS-C03-GD-02, AMS-C03-GD-03, AMS-C03-GD-04, AMS-C03-GD-05, AMS-C03-GD-06, AMS-C03-GD-07, AMS-C03-GD-08, AMS-C03-GD-09, AMS-C03-GD-10, AMS-C03-GD-11, AMS-C03-GD-12, AMS-C03-GD-13, AMS-C03-GD-14_
  - _After: AMS-C03-T1, AMS-C03-T2, AMS-C03-T3, AMS-C03-T4, AMS-C03-T5_
- [ ] 7. AMS-C03-T7 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: AMS-REQ-F-027, AMS-REQ-F-028, AMS-REQ-F-029, AMS-REQ-F-030, AMS-REQ-F-031, AMS-REQ-F-032, AMS-REQ-F-033, AMS-REQ-F-034, AMS-REQ-F-035, AMS-REQ-N-003_
  - _After: AMS-C03-T1, AMS-C03-T2, AMS-C03-T3, AMS-C03-T4, AMS-C03-T5_
