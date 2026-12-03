# Implementation plan: Validate credit score, SSN and EFT account (ABTP-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 86 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. ABTP-C17-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-145, ABTP-REQ-F-146, ABTP-REQ-F-147, ABTP-REQ-F-148, ABTP-REQ-F-149, ABTP-REQ-F-150, ABTP-REQ-F-151_
- [ ] 2. ABTP-C17-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-145, ABTP-REQ-F-146, ABTP-REQ-F-147, ABTP-REQ-F-148, ABTP-REQ-F-149, ABTP-REQ-F-150, ABTP-REQ-F-151_
  - _Rules: ABTP-BR-165, ABTP-BR-170, ABTP-BR-171, ABTP-BR-172, ABTP-BR-173, ABTP-BR-174, ABTP-BR-175_
  - _After: ABTP-C17-T1_
- [ ] 3. ABTP-C17-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: ABTP-REQ-F-145, ABTP-REQ-F-146, ABTP-REQ-F-147, ABTP-REQ-F-148, ABTP-REQ-F-149, ABTP-REQ-F-150, ABTP-REQ-F-151_
  - _Rules: ABTP-BR-165, ABTP-BR-170, ABTP-BR-171, ABTP-BR-172, ABTP-BR-173, ABTP-BR-174, ABTP-BR-175_
  - _After: ABTP-C17-T1, ABTP-C17-T2_
- [ ] 4. ABTP-C17-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - text "SSN": Each part required, numeric and not zero ('SSN must be supplied.', 'SSN must be all numeric.', 'SSN must not be zero.'); the first 3 digits cannot be 000, 666 or 900-999: 'SSN: should not be 000, 666, or between 900 and 999'.
  - number "FICO score": Required: 'FICO Score must be supplied.' Digits only: 'FICO Score must be all numeric.' Not zero: 'FICO Score must not be zero.' Range: 'FICO Score: should be between 300 and 850'.
  - text "ZIP code": Required: 'Zip must be supplied.' Digits only: 'Zip must be all numeric.' Not zero: 'Zip must not be zero.' The state and the first two ZIP digits must agree, else both are flagged: 'Invalid zip code for state'.
  - text "EFT account ID": Required: 'EFT Account Id must be supplied.' Digits only: 'EFT Account Id must be all numeric.' Not zero: 'EFT Account Id must not be zero.'
  - _Requirements: ABTP-REQ-F-145, ABTP-REQ-F-146, ABTP-REQ-F-147, ABTP-REQ-F-149, ABTP-REQ-F-150_
  - _Rules: ABTP-BR-165, ABTP-BR-170, ABTP-BR-171, ABTP-BR-173, ABTP-BR-174_
  - _After: ABTP-C17-T2, ABTP-C17-T3_
- [ ] 5. ABTP-C17-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C17.json: 11 cases, 10 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-145, ABTP-REQ-F-146, ABTP-REQ-F-147, ABTP-REQ-F-148, ABTP-REQ-F-149, ABTP-REQ-F-150, ABTP-REQ-F-151_
  - _Criteria: ABTP-C17-AC-01, ABTP-C17-AC-02, ABTP-C17-AC-03, ABTP-C17-AC-04, ABTP-C17-AC-05, ABTP-C17-AC-06, ABTP-C17-AC-07, ABTP-C17-AC-08_
  - _Golden cases: ABTP-C17-GD-01, ABTP-C17-GD-02, ABTP-C17-GD-03, ABTP-C17-GD-04, ABTP-C17-GD-05, ABTP-C17-GD-06, ABTP-C17-GD-07, ABTP-C17-GD-08, ABTP-C17-GD-09, ABTP-C17-GD-10, ABTP-C17-GD-11_
  - _After: ABTP-C17-T1, ABTP-C17-T2, ABTP-C17-T3, ABTP-C17-T4_
- [ ] 6. ABTP-C17-T6 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-145, ABTP-REQ-F-146, ABTP-REQ-F-147, ABTP-REQ-F-148, ABTP-REQ-F-149, ABTP-REQ-F-150, ABTP-REQ-F-151_
  - _After: ABTP-C17-T1, ABTP-C17-T2, ABTP-C17-T3, ABTP-C17-T4_
