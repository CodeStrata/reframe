# Implementation plan: Navigate the account update screen (ABTP-C22)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 29 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.

- [ ] 1. ABTP-C22-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-180, ABTP-REQ-F-181, ABTP-REQ-F-182, ABTP-REQ-F-183, ABTP-REQ-F-184, ABTP-REQ-F-185, ABTP-REQ-F-186, ABTP-REQ-F-187_
- [ ] 2. ABTP-C22-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-181, ABTP-REQ-F-183, ABTP-REQ-F-185, ABTP-REQ-F-187_
  - _Rules: ABTP-BR-205, ABTP-BR-207, ABTP-BR-208, ABTP-BR-210, ABTP-BR-211, ABTP-BR-213_
  - _After: ABTP-C22-T1_
- [ ] 3. ABTP-C22-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-180_
  - _Rules: ABTP-BR-204_
  - _After: ABTP-C22-T1_
- [ ] 4. ABTP-C22-T4 [api] Build the services behind the screens
  - ABTP-BR-206: Model the update screen as a request/response state machine: each submission reads the inputs, runs the checks for the current state, computes the next state and renders the screen; first arrival, exit and post-save submissions are handled before this path.
  - ABTP-BR-211: Enable actions by state: Submit and Exit always, Save only in 'validated awaiting confirmation', Reset only after details are fetched; any other action is handled as Submit. Enforce this on the server, not only by hiding buttons.
  - ABTP-BR-212: Exit ends the edit session's open work and navigates to the calling screen recorded in the session, or to the main menu when none is recorded.
  - _Requirements: ABTP-REQ-F-182, ABTP-REQ-F-186_
  - _Rules: ABTP-BR-206, ABTP-BR-212_
  - _After: ABTP-C22-T1, ABTP-C22-T2, ABTP-C22-T3_
- [ ] 5. ABTP-C22-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - text "Account number": Required: 'No input received'. Must be an 11-digit number that is not all zeros: 'Account Number if supplied must be a 11 digit Non-Zero Number'.
  - button "Load account"
  - message "Status"
  - button "Discard changes"
  - dialog "Save these changes?"
  - message "Save result"
  - _Requirements: ABTP-REQ-F-183, ABTP-REQ-F-184_
  - _Rules: ABTP-BR-207, ABTP-BR-208, ABTP-BR-209_
  - _After: ABTP-C22-T2, ABTP-C22-T3, ABTP-C22-T4_
- [ ] 6. ABTP-C22-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - nav "Main navigation"
  - _Requirements: ABTP-REQ-F-186_
  - _Rules: ABTP-BR-212_
  - _After: ABTP-C22-T2, ABTP-C22-T3, ABTP-C22-T4_
- [ ] 7. ABTP-C22-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C22.json: 14 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-180, ABTP-REQ-F-181, ABTP-REQ-F-182, ABTP-REQ-F-183, ABTP-REQ-F-184, ABTP-REQ-F-185, ABTP-REQ-F-186, ABTP-REQ-F-187_
  - _Criteria: ABTP-C22-AC-01, ABTP-C22-AC-02, ABTP-C22-AC-03, ABTP-C22-AC-04, ABTP-C22-AC-05, ABTP-C22-AC-06, ABTP-C22-AC-07, ABTP-C22-AC-08, ABTP-C22-AC-09, ABTP-C22-AC-10, ABTP-C22-AC-11_
  - _Golden cases: ABTP-C22-GD-01, ABTP-C22-GD-02, ABTP-C22-GD-03, ABTP-C22-GD-04, ABTP-C22-GD-05, ABTP-C22-GD-06, ABTP-C22-GD-07, ABTP-C22-GD-08, ABTP-C22-GD-09, ABTP-C22-GD-10, ABTP-C22-GD-11, ABTP-C22-GD-12, ABTP-C22-GD-13, ABTP-C22-GD-14_
  - _After: ABTP-C22-T1, ABTP-C22-T2, ABTP-C22-T3, ABTP-C22-T4, ABTP-C22-T5, ABTP-C22-T6_
- [ ] 8. ABTP-C22-T8 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-180, ABTP-REQ-F-181, ABTP-REQ-F-182, ABTP-REQ-F-183, ABTP-REQ-F-184, ABTP-REQ-F-185, ABTP-REQ-F-186, ABTP-REQ-F-187_
  - _After: ABTP-C22-T1, ABTP-C22-T2, ABTP-C22-T3, ABTP-C22-T4, ABTP-C22-T5, ABTP-C22-T6_
