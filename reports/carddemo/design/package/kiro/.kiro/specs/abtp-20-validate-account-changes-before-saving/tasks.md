# Implementation plan: Validate account changes before saving (ABTP-C20)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 27 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.

- [ ] 1. ABTP-C20-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-166, ABTP-REQ-F-167, ABTP-REQ-F-168, ABTP-REQ-F-169, ABTP-REQ-F-170, ABTP-REQ-F-171_
- [ ] 2. ABTP-C20-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-166, ABTP-REQ-F-167, ABTP-REQ-F-168, ABTP-REQ-F-169, ABTP-REQ-F-170, ABTP-REQ-F-171_
  - _Rules: ABTP-BR-189, ABTP-BR-190, ABTP-BR-191, ABTP-BR-192, ABTP-BR-193, ABTP-BR-194_
  - _After: ABTP-C20-T1_
- [ ] 3. ABTP-C20-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: ABTP-REQ-F-166, ABTP-REQ-F-167, ABTP-REQ-F-168, ABTP-REQ-F-169, ABTP-REQ-F-170, ABTP-REQ-F-171_
  - _Rules: ABTP-BR-189, ABTP-BR-190, ABTP-BR-191, ABTP-BR-192, ABTP-BR-193, ABTP-BR-194_
  - _After: ABTP-C20-T1, ABTP-C20-T2_
- [ ] 4. ABTP-C20-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - message "Status"
  - message "Fix these fields"
  - text "ZIP code": Required: 'Zip must be supplied.' Digits only: 'Zip must be all numeric.' Not zero: 'Zip must not be zero.' The state and the first two ZIP digits must agree, else both are flagged: 'Invalid zip code for state'.
  - button "Review changes"
  - _Requirements: ABTP-REQ-F-170, ABTP-REQ-F-171_
  - _Rules: ABTP-BR-193, ABTP-BR-194_
  - _After: ABTP-C20-T2, ABTP-C20-T3_
- [ ] 5. ABTP-C20-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C20.json: 9 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-166, ABTP-REQ-F-167, ABTP-REQ-F-168, ABTP-REQ-F-169, ABTP-REQ-F-170, ABTP-REQ-F-171_
  - _Criteria: ABTP-C20-AC-01, ABTP-C20-AC-02, ABTP-C20-AC-03, ABTP-C20-AC-04, ABTP-C20-AC-05, ABTP-C20-AC-06, ABTP-C20-AC-07, ABTP-C20-AC-08_
  - _Golden cases: ABTP-C20-GD-01, ABTP-C20-GD-02, ABTP-C20-GD-03, ABTP-C20-GD-04, ABTP-C20-GD-05, ABTP-C20-GD-06, ABTP-C20-GD-07, ABTP-C20-GD-08, ABTP-C20-GD-09_
  - _After: ABTP-C20-T1, ABTP-C20-T2, ABTP-C20-T3, ABTP-C20-T4_
- [ ] 6. ABTP-C20-T6 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-166, ABTP-REQ-F-167, ABTP-REQ-F-168, ABTP-REQ-F-169, ABTP-REQ-F-170, ABTP-REQ-F-171_
  - _After: ABTP-C20-T1, ABTP-C20-T2, ABTP-C20-T3, ABTP-C20-T4_
