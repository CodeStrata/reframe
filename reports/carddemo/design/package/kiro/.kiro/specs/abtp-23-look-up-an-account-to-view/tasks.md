# Implementation plan: Look up an account to view (ABTP-C23)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 30 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y.

- [ ] 1. ABTP-C23-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-188, ABTP-REQ-F-189, ABTP-REQ-F-190, ABTP-REQ-F-191, ABTP-REQ-F-192, ABTP-REQ-F-193, ABTP-REQ-F-194, ABTP-REQ-F-195, ABTP-REQ-F-196, ABTP-REQ-F-197, ABTP-REQ-F-198_
- [ ] 2. ABTP-C23-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: ABTP-BR-217.
  - _Requirements: ABTP-REQ-F-188, ABTP-REQ-F-190, ABTP-REQ-F-191, ABTP-REQ-F-192, ABTP-REQ-F-194, ABTP-REQ-F-195, ABTP-REQ-F-196, ABTP-REQ-F-189_
  - _Rules: ABTP-BR-214, ABTP-BR-215, ABTP-BR-216, ABTP-BR-217, ABTP-BR-218, ABTP-BR-219, ABTP-BR-220, ABTP-BR-222, ABTP-BR-223, ABTP-BR-224_
  - _After: ABTP-C23-T1_
- [ ] 3. ABTP-C23-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-197, ABTP-REQ-F-198_
  - _Rules: ABTP-BR-225, ABTP-BR-226, ABTP-BR-227_
  - _After: ABTP-C23-T1_
- [ ] 4. ABTP-C23-T4 [api] Build the services behind the screens
  - ABTP-BR-221: A keyed lookup of the card cross-reference by account number (a secondary index on account) that returns the customer id and card number used for the customer lookup.
  - _Requirements: ABTP-REQ-F-193_
  - _Rules: ABTP-BR-221_
  - _After: ABTP-C23-T1, ABTP-C23-T2, ABTP-C23-T3_
- [ ] 5. ABTP-C23-T5 [ui-modernization] Build the screen Account (S-ACCOUNT-VIEW)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-VIEW.
  - text "Account number": Required: 'No input received' (the field is marked in error). Must be an 11-digit number that is not all zeros: 'Account Filter must be a non-zero 11 digit number'.
  - button "Find account"
  - message "Lookup result"
  - _Requirements: ABTP-REQ-F-188, ABTP-REQ-F-189, ABTP-REQ-F-190, ABTP-REQ-F-192, ABTP-REQ-F-193, ABTP-REQ-F-194, ABTP-REQ-F-195, ABTP-REQ-F-196_
  - _Rules: ABTP-BR-214, ABTP-BR-215, ABTP-BR-216, ABTP-BR-217, ABTP-BR-218, ABTP-BR-220, ABTP-BR-221, ABTP-BR-222, ABTP-BR-223, ABTP-BR-224_
  - _After: ABTP-C23-T2, ABTP-C23-T3, ABTP-C23-T4_
- [ ] 6. ABTP-C23-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 15 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C23.json: 16 cases, 13 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-188, ABTP-REQ-F-189, ABTP-REQ-F-190, ABTP-REQ-F-191, ABTP-REQ-F-192, ABTP-REQ-F-193, ABTP-REQ-F-194, ABTP-REQ-F-195, ABTP-REQ-F-196, ABTP-REQ-F-197, ABTP-REQ-F-198_
  - _Criteria: ABTP-C23-AC-01, ABTP-C23-AC-02, ABTP-C23-AC-03, ABTP-C23-AC-04, ABTP-C23-AC-05, ABTP-C23-AC-06, ABTP-C23-AC-07, ABTP-C23-AC-08, ABTP-C23-AC-09, ABTP-C23-AC-10, ABTP-C23-AC-11, ABTP-C23-AC-12, ABTP-C23-AC-13, ABTP-C23-AC-14, ABTP-C23-AC-15_
  - _Golden cases: ABTP-C23-GD-01, ABTP-C23-GD-02, ABTP-C23-GD-03, ABTP-C23-GD-04, ABTP-C23-GD-05, ABTP-C23-GD-06, ABTP-C23-GD-07, ABTP-C23-GD-08, ABTP-C23-GD-09, ABTP-C23-GD-10, ABTP-C23-GD-11, ABTP-C23-GD-12, ABTP-C23-GD-13, ABTP-C23-GD-14, ABTP-C23-GD-15, ABTP-C23-GD-16_
  - _After: ABTP-C23-T1, ABTP-C23-T2, ABTP-C23-T3, ABTP-C23-T4, ABTP-C23-T5_
- [ ] 7. ABTP-C23-T7 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-188, ABTP-REQ-F-189, ABTP-REQ-F-190, ABTP-REQ-F-191, ABTP-REQ-F-192, ABTP-REQ-F-193, ABTP-REQ-F-194, ABTP-REQ-F-195, ABTP-REQ-F-196, ABTP-REQ-F-197, ABTP-REQ-F-198_
  - _After: ABTP-C23-T1, ABTP-C23-T2, ABTP-C23-T3, ABTP-C23-T4, ABTP-C23-T5_
