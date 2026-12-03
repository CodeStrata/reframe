# Implementation plan: Validate customer date of birth (ABTP-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 21 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk.

- [ ] 1. ABTP-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-050_
- [ ] 2. ABTP-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-050_
  - _Rules: ABTP-BR-059, ABTP-BR-060_
  - _After: ABTP-C05-T1_
- [ ] 3. ABTP-C05-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: ABTP-REQ-F-050_
  - _Rules: ABTP-BR-059, ABTP-BR-060_
  - _After: ABTP-C05-T1, ABTP-C05-T2_
- [ ] 4. ABTP-C05-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - date "Date of birth": The same calendar-date checks as Open date, with messages naming Date of Birth (e.g. 'Date of Birth : Year must be supplied.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'). Must be earlier than today, otherwise day, month and year are flagged: the date cannot be in the future.
  - _Requirements: ABTP-REQ-F-050_
  - _Rules: ABTP-BR-059, ABTP-BR-060_
  - _After: ABTP-C05-T2, ABTP-C05-T3_
- [ ] 5. ABTP-C05-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C05.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-050_
  - _Criteria: ABTP-C05-AC-01, ABTP-C05-AC-02_
  - _Golden cases: ABTP-C05-GD-01, ABTP-C05-GD-02_
  - _After: ABTP-C05-T1, ABTP-C05-T2, ABTP-C05-T3, ABTP-C05-T4_
- [ ] 6. ABTP-C05-T6 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-050_
  - _After: ABTP-C05-T1, ABTP-C05-T2, ABTP-C05-T3, ABTP-C05-T4_
