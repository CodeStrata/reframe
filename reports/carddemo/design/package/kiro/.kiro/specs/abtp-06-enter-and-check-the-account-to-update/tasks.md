# Implementation plan: Enter and check the account to update (ABTP-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 79 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. ABTP-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-051, ABTP-REQ-F-052, ABTP-REQ-F-053, ABTP-REQ-F-054, ABTP-REQ-F-055, ABTP-REQ-F-056, ABTP-REQ-F-057, ABTP-REQ-F-058, ABTP-REQ-F-059_
- [ ] 2. ABTP-C06-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-053, ABTP-REQ-F-054, ABTP-REQ-F-055_
  - _Rules: ABTP-BR-066, ABTP-BR-067, ABTP-BR-068, ABTP-BR-069_
  - _After: ABTP-C06-T1_
- [ ] 3. ABTP-C06-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-056, ABTP-REQ-F-057, ABTP-REQ-F-058, ABTP-REQ-F-059_
  - _Rules: ABTP-BR-070, ABTP-BR-071, ABTP-BR-072, ABTP-BR-073_
  - _After: ABTP-C06-T1_
- [ ] 4. ABTP-C06-T4 [api] Build the services behind the screens
  - ABTP-BR-061: Model the screen as a two-step form. The search step binds only the account number (blank or '*' means empty) and discards any pending new values. The edit step is reached only after the account has been fetched.
  - ABTP-BR-062: Input normalisation for the account number: blank or '*' means no value, and any other entry is the search key.
  - ABTP-BR-063: In the search step the request model contains only the account number. Other fields are not bound.
  - ABTP-BR-064: On a search submission, clear any account and customer data that the session holds from an earlier lookup before validating the account number.
  - ABTP-BR-065: Validation in the search step checks only the account number. The field validations of the edit step are not applied.
  - _Requirements: ABTP-REQ-F-051, ABTP-REQ-F-052_
  - _Rules: ABTP-BR-061, ABTP-BR-062, ABTP-BR-063, ABTP-BR-064, ABTP-BR-065_
  - _After: ABTP-C06-T1, ABTP-C06-T2, ABTP-C06-T3_
- [ ] 5. ABTP-C06-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - text "Account number": Required: 'No input received'. Must be an 11-digit number that is not all zeros: 'Account Number if supplied must be a 11 digit Non-Zero Number'.
  - message "Status"
  - _Requirements: ABTP-REQ-F-051, ABTP-REQ-F-052, ABTP-REQ-F-053, ABTP-REQ-F-056, ABTP-REQ-F-057, ABTP-REQ-F-058_
  - _Rules: ABTP-BR-061, ABTP-BR-062, ABTP-BR-063, ABTP-BR-064, ABTP-BR-065, ABTP-BR-066, ABTP-BR-067, ABTP-BR-070, ABTP-BR-071, ABTP-BR-072_
  - _After: ABTP-C06-T2, ABTP-C06-T3, ABTP-C06-T4_
- [ ] 6. ABTP-C06-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 17 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C06.json: 12 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-051, ABTP-REQ-F-052, ABTP-REQ-F-053, ABTP-REQ-F-054, ABTP-REQ-F-055, ABTP-REQ-F-056, ABTP-REQ-F-057, ABTP-REQ-F-058, ABTP-REQ-F-059_
  - _Criteria: ABTP-C06-AC-01, ABTP-C06-AC-02, ABTP-C06-AC-03, ABTP-C06-AC-04, ABTP-C06-AC-05, ABTP-C06-AC-06, ABTP-C06-AC-07, ABTP-C06-AC-08, ABTP-C06-AC-09, ABTP-C06-AC-10, ABTP-C06-AC-11, ABTP-C06-AC-12, ABTP-C06-AC-13, ABTP-C06-AC-14, ABTP-C06-AC-15, ABTP-C06-AC-16, ABTP-C06-AC-17_
  - _Golden cases: ABTP-C06-GD-01, ABTP-C06-GD-02, ABTP-C06-GD-03, ABTP-C06-GD-04, ABTP-C06-GD-05, ABTP-C06-GD-06, ABTP-C06-GD-07, ABTP-C06-GD-08, ABTP-C06-GD-09, ABTP-C06-GD-10, ABTP-C06-GD-11, ABTP-C06-GD-12_
  - _After: ABTP-C06-T1, ABTP-C06-T2, ABTP-C06-T3, ABTP-C06-T4, ABTP-C06-T5_
- [ ] 7. ABTP-C06-T7 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-051, ABTP-REQ-F-052, ABTP-REQ-F-053, ABTP-REQ-F-054, ABTP-REQ-F-055, ABTP-REQ-F-056, ABTP-REQ-F-057, ABTP-REQ-F-058, ABTP-REQ-F-059_
  - _After: ABTP-C06-T1, ABTP-C06-T2, ABTP-C06-T3, ABTP-C06-T4, ABTP-C06-T5_
