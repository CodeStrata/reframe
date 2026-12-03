# Implementation plan: Add a new user (USPM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 124 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. USPM-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-025, USPM-REQ-F-026, USPM-REQ-F-027, USPM-REQ-F-028, USPM-REQ-F-029, USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033, USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038, USPM-REQ-F-039_
- [ ] 2. USPM-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-025, USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033, USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-038_
  - _Rules: USPM-BR-028, USPM-BR-033, USPM-BR-034, USPM-BR-035, USPM-BR-036, USPM-BR-037, USPM-BR-038, USPM-BR-039, USPM-BR-041_
  - _After: USPM-C03-T1_
- [ ] 3. USPM-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-039, USPM-REQ-F-026, USPM-REQ-F-028, USPM-REQ-F-037_
  - _Rules: USPM-BR-029, USPM-BR-031, USPM-BR-040, USPM-BR-042_
  - _After: USPM-C03-T1_
- [ ] 4. USPM-C03-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-025, USPM-REQ-F-026, USPM-REQ-F-028, USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033, USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038, USPM-REQ-F-039_
  - _Rules: USPM-BR-028, USPM-BR-029, USPM-BR-031, USPM-BR-033, USPM-BR-034, USPM-BR-035, USPM-BR-036, USPM-BR-037, USPM-BR-038, USPM-BR-039, USPM-BR-040, USPM-BR-041, USPM-BR-042_
  - _After: USPM-C03-T1, USPM-C03-T2, USPM-C03-T3_
- [ ] 5. USPM-C03-T5 [ui-modernization] Build the screen Add user (S-USER-ADD)
  - To the prototype: ui-reference/index.html#/S-USER-ADD.
  - form "New user"
  - text "First name": Required: 'First Name can NOT be empty...'
  - text "Last name": Required: 'Last Name can NOT be empty...'
  - text "User ID": Required: 'User ID can NOT be empty...'. Must be new: 'User ID already exist...' with focus on User ID
  - password "Password": Required: 'Password can NOT be empty...'
  - select "User type": Required: 'User Type can NOT be empty...'
  - button "Add user"
  - button "Clear form"
  - link "Cancel"
  - message "Status": Keys other than the listed shortcuts are ignored and nothing is saved, so 'Invalid key pressed. Please see below...' is not needed
  - _Requirements: USPM-REQ-F-026, USPM-REQ-F-027, USPM-REQ-F-028, USPM-REQ-F-029, USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033, USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038, USPM-REQ-F-039_
  - _Rules: USPM-BR-029, USPM-BR-030, USPM-BR-031, USPM-BR-032, USPM-BR-033, USPM-BR-034, USPM-BR-035, USPM-BR-036, USPM-BR-037, USPM-BR-038, USPM-BR-039, USPM-BR-040, USPM-BR-041, USPM-BR-042_
  - _After: USPM-C03-T2, USPM-C03-T3, USPM-C03-T4_
- [ ] 6. USPM-C03-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Admin home"
  - _Requirements: USPM-REQ-F-027_
  - _Rules: USPM-BR-030_
  - _After: USPM-C03-T2, USPM-C03-T3, USPM-C03-T4_
- [ ] 7. USPM-C03-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C03.json: 20 cases, 15 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-025, USPM-REQ-F-026, USPM-REQ-F-027, USPM-REQ-F-028, USPM-REQ-F-029, USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033, USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038, USPM-REQ-F-039_
  - _Criteria: USPM-C03-AC-01, USPM-C03-AC-02, USPM-C03-AC-03, USPM-C03-AC-04, USPM-C03-AC-05, USPM-C03-AC-06, USPM-C03-AC-07, USPM-C03-AC-08, USPM-C03-AC-09, USPM-C03-AC-10, USPM-C03-AC-11, USPM-C03-AC-12, USPM-C03-AC-13_
  - _Golden cases: USPM-C03-GD-01, USPM-C03-GD-02, USPM-C03-GD-03, USPM-C03-GD-04, USPM-C03-GD-05, USPM-C03-GD-06, USPM-C03-GD-07, USPM-C03-GD-08, USPM-C03-GD-09, USPM-C03-GD-10, USPM-C03-GD-11, USPM-C03-GD-12, USPM-C03-GD-13, USPM-C03-GD-14, USPM-C03-GD-15, USPM-C03-GD-16, USPM-C03-GD-17, USPM-C03-GD-18, USPM-C03-GD-19, USPM-C03-GD-20_
  - _After: USPM-C03-T1, USPM-C03-T2, USPM-C03-T3, USPM-C03-T4, USPM-C03-T5, USPM-C03-T6_
- [ ] 8. USPM-C03-T8 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-025, USPM-REQ-F-026, USPM-REQ-F-027, USPM-REQ-F-028, USPM-REQ-F-029, USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033, USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038, USPM-REQ-F-039_
  - _After: USPM-C03-T1, USPM-C03-T2, USPM-C03-T3, USPM-C03-T4, USPM-C03-T5, USPM-C03-T6_
