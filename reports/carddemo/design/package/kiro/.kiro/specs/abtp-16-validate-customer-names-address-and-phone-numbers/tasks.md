# Implementation plan: Validate customer names, address and phone numbers (ABTP-C16)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 25 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.

- [ ] 1. ABTP-C16-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-133, ABTP-REQ-F-134, ABTP-REQ-F-135, ABTP-REQ-F-136, ABTP-REQ-F-137, ABTP-REQ-F-138, ABTP-REQ-F-139, ABTP-REQ-F-140, ABTP-REQ-F-141, ABTP-REQ-F-142, ABTP-REQ-F-143, ABTP-REQ-F-144_
- [ ] 2. ABTP-C16-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-133, ABTP-REQ-F-134, ABTP-REQ-F-135, ABTP-REQ-F-136, ABTP-REQ-F-137, ABTP-REQ-F-138, ABTP-REQ-F-139, ABTP-REQ-F-140, ABTP-REQ-F-141, ABTP-REQ-F-142, ABTP-REQ-F-143, ABTP-REQ-F-144_
  - _Rules: ABTP-BR-157, ABTP-BR-158, ABTP-BR-159, ABTP-BR-160, ABTP-BR-161, ABTP-BR-162, ABTP-BR-163, ABTP-BR-164, ABTP-BR-165, ABTP-BR-166, ABTP-BR-167, ABTP-BR-168, ABTP-BR-169_
  - _After: ABTP-C16-T1_
- [ ] 3. ABTP-C16-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: ABTP-REQ-F-133, ABTP-REQ-F-134, ABTP-REQ-F-135, ABTP-REQ-F-136, ABTP-REQ-F-137, ABTP-REQ-F-138, ABTP-REQ-F-139, ABTP-REQ-F-140, ABTP-REQ-F-141, ABTP-REQ-F-142, ABTP-REQ-F-143, ABTP-REQ-F-144_
  - _Rules: ABTP-BR-157, ABTP-BR-158, ABTP-BR-159, ABTP-BR-160, ABTP-BR-161, ABTP-BR-162, ABTP-BR-163, ABTP-BR-164, ABTP-BR-165, ABTP-BR-166, ABTP-BR-167, ABTP-BR-168, ABTP-BR-169_
  - _After: ABTP-C16-T1, ABTP-C16-T2_
- [ ] 4. ABTP-C16-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - text "SSN": Each part required, numeric and not zero ('SSN must be supplied.', 'SSN must be all numeric.', 'SSN must not be zero.'); the first 3 digits cannot be 000, 666 or 900-999: 'SSN: should not be 000, 666, or between 900 and 999'.
  - text "First name": Required: 'First Name must be supplied.' Letters and spaces only: 'First Name can have alphabets only.'
  - text "Middle name (optional)": Optional; letters and spaces only: 'Middle Name can have alphabets only.'
  - text "Last name": Required: 'Last Name must be supplied.' Letters and spaces only: 'Last Name can have alphabets only.'
  - text "Address line 1": Required: 'Address Line 1 must be supplied.'
  - text "City": Required: 'City must be supplied.' Letters and spaces only: 'City can have alphabets only.'
  - select "State": Required: 'State must be supplied.' Letters only: 'State can have alphabets only.' Must be a US state or territory code: 'State: is not a valid state code'.
  - text "ZIP code": Required: 'Zip must be supplied.' Digits only: 'Zip must be all numeric.' Not zero: 'Zip must not be zero.' The state and the first two ZIP digits must agree, else both are flagged: 'Invalid zip code for state'.
  - text "Phone 1 (optional)": Optional: accepted blank when area code and prefix are empty. Otherwise each part is checked: 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'. The part in error is highlighted.
  - text "Phone 2 (optional)": The same checks as Phone 1, with messages naming Phone Number 2 (e.g. 'Phone Number 2: Area code must be supplied.').
  - _Requirements: ABTP-REQ-F-133, ABTP-REQ-F-134, ABTP-REQ-F-135, ABTP-REQ-F-136, ABTP-REQ-F-137, ABTP-REQ-F-139, ABTP-REQ-F-140, ABTP-REQ-F-141, ABTP-REQ-F-142_
  - _Rules: ABTP-BR-157, ABTP-BR-158, ABTP-BR-159, ABTP-BR-160, ABTP-BR-161, ABTP-BR-163, ABTP-BR-164, ABTP-BR-165, ABTP-BR-166, ABTP-BR-167_
  - _After: ABTP-C16-T2, ABTP-C16-T3_
- [ ] 5. ABTP-C16-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 16 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C16.json: 18 cases, 17 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-133, ABTP-REQ-F-134, ABTP-REQ-F-135, ABTP-REQ-F-136, ABTP-REQ-F-137, ABTP-REQ-F-138, ABTP-REQ-F-139, ABTP-REQ-F-140, ABTP-REQ-F-141, ABTP-REQ-F-142, ABTP-REQ-F-143, ABTP-REQ-F-144_
  - _Criteria: ABTP-C16-AC-01, ABTP-C16-AC-02, ABTP-C16-AC-03, ABTP-C16-AC-04, ABTP-C16-AC-05, ABTP-C16-AC-06, ABTP-C16-AC-07, ABTP-C16-AC-08, ABTP-C16-AC-09, ABTP-C16-AC-10, ABTP-C16-AC-11, ABTP-C16-AC-12, ABTP-C16-AC-13, ABTP-C16-AC-14, ABTP-C16-AC-15, ABTP-C16-AC-16_
  - _Golden cases: ABTP-C16-GD-01, ABTP-C16-GD-02, ABTP-C16-GD-03, ABTP-C16-GD-04, ABTP-C16-GD-05, ABTP-C16-GD-06, ABTP-C16-GD-07, ABTP-C16-GD-08, ABTP-C16-GD-09, ABTP-C16-GD-10, ABTP-C16-GD-11, ABTP-C16-GD-12, ABTP-C16-GD-13, ABTP-C16-GD-14, ABTP-C16-GD-15, ABTP-C16-GD-16, ABTP-C16-GD-17, ABTP-C16-GD-18_
  - _After: ABTP-C16-T1, ABTP-C16-T2, ABTP-C16-T3, ABTP-C16-T4_
- [ ] 6. ABTP-C16-T6 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-133, ABTP-REQ-F-134, ABTP-REQ-F-135, ABTP-REQ-F-136, ABTP-REQ-F-137, ABTP-REQ-F-138, ABTP-REQ-F-139, ABTP-REQ-F-140, ABTP-REQ-F-141, ABTP-REQ-F-142, ABTP-REQ-F-143, ABTP-REQ-F-144_
  - _After: ABTP-C16-T1, ABTP-C16-T2, ABTP-C16-T3, ABTP-C16-T4_
