# Implementation plan: Edit account and customer details on the update screen (ABTP-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 83 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data, security; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. ABTP-C12-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-098, ABTP-REQ-F-099, ABTP-REQ-F-100, ABTP-REQ-F-101, ABTP-REQ-F-102, ABTP-REQ-F-103, ABTP-REQ-F-104, ABTP-REQ-F-105_
- [ ] 2. ABTP-C12-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ABTP-REQ-F-098, ABTP-REQ-F-099, ABTP-REQ-F-100, ABTP-REQ-F-101_
  - _Rules: ABTP-BR-121, ABTP-BR-122, ABTP-BR-123, ABTP-BR-124_
  - _After: ABTP-C12-T1_
- [ ] 3. ABTP-C12-T3 [api] Build the services behind the screens
  - ABTP-BR-125: The customer id is read-only on the edit form. Take it from the fetched snapshot rather than from the submitted form, so that it cannot be altered.
  - ABTP-BR-126: Edit-form binding for the FICO score: blank or '*' means no change, and anything else is the proposed score.
  - ABTP-BR-127: Edit-form binding for the account active status: blank or '*' means no change, and anything else is the proposed status.
  - ABTP-BR-128: Edit-form binding for the year, month and day parts of the date of birth: blank or '*' means that part is not entered.
  - _Requirements: ABTP-REQ-F-102, ABTP-REQ-F-103, ABTP-REQ-F-104, ABTP-REQ-F-105_
  - _Rules: ABTP-BR-125, ABTP-BR-126, ABTP-BR-127, ABTP-BR-128_
  - _After: ABTP-C12-T1, ABTP-C12-T2_
- [ ] 4. ABTP-C12-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - text "Account number": Required: 'No input received'. Must be an 11-digit number that is not all zeros: 'Account Number if supplied must be a 11 digit Non-Zero Number'.
  - radio "Account status": Required: 'Account Status must be supplied.' Only Active (Y) or Inactive (N): 'Account Status must be Y or N.'
  - display "Customer ID"
  - number "FICO score": Required: 'FICO Score must be supplied.' Digits only: 'FICO Score must be all numeric.' Not zero: 'FICO Score must not be zero.' Range: 'FICO Score: should be between 300 and 850'.
  - display "Country"
  - button "Review changes"
  - dialog "Save these changes?"
  - _Requirements: ABTP-REQ-F-099, ABTP-REQ-F-101, ABTP-REQ-F-102, ABTP-REQ-F-103, ABTP-REQ-F-104_
  - _Rules: ABTP-BR-122, ABTP-BR-124, ABTP-BR-125, ABTP-BR-126, ABTP-BR-127_
  - _After: ABTP-C12-T2, ABTP-C12-T3_
- [ ] 5. ABTP-C12-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C12.json: 9 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-098, ABTP-REQ-F-099, ABTP-REQ-F-100, ABTP-REQ-F-101, ABTP-REQ-F-102, ABTP-REQ-F-103, ABTP-REQ-F-104, ABTP-REQ-F-105_
  - _Criteria: ABTP-C12-AC-01, ABTP-C12-AC-02, ABTP-C12-AC-03, ABTP-C12-AC-04, ABTP-C12-AC-05, ABTP-C12-AC-06, ABTP-C12-AC-07, ABTP-C12-AC-08, ABTP-C12-AC-09, ABTP-C12-AC-10_
  - _Golden cases: ABTP-C12-GD-01, ABTP-C12-GD-02, ABTP-C12-GD-03, ABTP-C12-GD-04, ABTP-C12-GD-05, ABTP-C12-GD-06, ABTP-C12-GD-07, ABTP-C12-GD-08, ABTP-C12-GD-09_
  - _After: ABTP-C12-T1, ABTP-C12-T2, ABTP-C12-T3, ABTP-C12-T4_
- [ ] 6. ABTP-C12-T6 [compliance] Review the handling of money, personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-098, ABTP-REQ-F-099, ABTP-REQ-F-100, ABTP-REQ-F-101, ABTP-REQ-F-102, ABTP-REQ-F-103, ABTP-REQ-F-104, ABTP-REQ-F-105_
  - _After: ABTP-C12-T1, ABTP-C12-T2, ABTP-C12-T3, ABTP-C12-T4_
