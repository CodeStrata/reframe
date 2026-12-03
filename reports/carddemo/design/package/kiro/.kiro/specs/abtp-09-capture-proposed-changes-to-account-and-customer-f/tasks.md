# Implementation plan: Capture proposed changes to account and customer fields (ABTP-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 22 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.

- [ ] 1. ABTP-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-078, ABTP-REQ-F-079, ABTP-REQ-F-080, ABTP-REQ-F-081, ABTP-REQ-F-082, ABTP-REQ-F-083, ABTP-REQ-F-084, ABTP-REQ-F-085_
- [ ] 2. ABTP-C09-T2 [api] Build the services behind the screens
  - ABTP-BR-092: Edit-form binding for address line 2: blank or '*' binds to 'no change' (null), and anything else binds to the proposed value.
  - ABTP-BR-093: Edit-form binding for address line 1: blank or '*' binds to 'no change', and anything else binds to the proposed value.
  - ABTP-BR-094: Edit-form binding for the city, which is stored as the customer's address line 3: blank or '*' means no change.
  - ABTP-BR-095: Edit-form binding for the country code: blank or '*' means no change, and anything else is the proposed country code.
  - ABTP-BR-096: Edit-form binding for the ZIP code: blank or '*' means no change, and anything else is the proposed ZIP.
  - ABTP-BR-097: Edit-form binding for the state code: blank or '*' means no change, and anything else is the proposed state.
  - ABTP-BR-098: Edit-form binding for the area code, prefix and line number of both phones, one part at a time: blank or '*' means that part is not supplied.
  - ABTP-BR-099: Edit-form binding for the year, month and day parts of the expiry date: blank or '*' means that part is not supplied.
  - ABTP-BR-100: Edit-form binding for the year, month and day parts of the card reissue date: blank or '*' means that part is not supplied.
  - ABTP-BR-101: Edit-form binding for the year, month and day parts of the open date: blank or '*' means that part is not supplied.
  - ABTP-BR-102: Edit-form binding for the three SSN parts: blank or '*' means that part is not supplied. Keep SSN handling within the application's controls for sensitive data.
  - ABTP-BR-103: Edit-form binding for the first, middle and last name: blank or '*' means no change.
  - ABTP-BR-104: Edit-form binding for the government-issued id: blank or '*' means no change.
  - ABTP-BR-105: The same blank-or-'*' binding applies to both the government-issued id and the EFT account id. One shared input normaliser can serve all of these fields.
  - ABTP-BR-106: Edit-form binding for the EFT account id: blank or '*' means no change.
  - ABTP-BR-107: Edit-form binding for the primary card holder flag: blank or '*' means no change.
  - ABTP-BR-108: Edit-form binding for the account group: blank or '*' means no change.
  - _Requirements: ABTP-REQ-F-078, ABTP-REQ-F-079, ABTP-REQ-F-080, ABTP-REQ-F-081, ABTP-REQ-F-082, ABTP-REQ-F-083, ABTP-REQ-F-084, ABTP-REQ-F-085_
  - _Rules: ABTP-BR-092, ABTP-BR-093, ABTP-BR-094, ABTP-BR-095, ABTP-BR-096, ABTP-BR-097, ABTP-BR-098, ABTP-BR-099, ABTP-BR-100, ABTP-BR-101, ABTP-BR-102, ABTP-BR-103, ABTP-BR-104, ABTP-BR-105, ABTP-BR-106, ABTP-BR-107, ABTP-BR-108_
  - _After: ABTP-C09-T1_
- [ ] 3. ABTP-C09-T3 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - text "Account group"
  - text "SSN": Each part required, numeric and not zero ('SSN must be supplied.', 'SSN must be all numeric.', 'SSN must not be zero.'); the first 3 digits cannot be 000, 666 or 900-999: 'SSN: should not be 000, 666, or between 900 and 999'.
  - text "First name": Required: 'First Name must be supplied.' Letters and spaces only: 'First Name can have alphabets only.'
  - text "Address line 1": Required: 'Address Line 1 must be supplied.'
  - text "Address line 2 (optional)"
  - select "State": Required: 'State must be supplied.' Letters only: 'State can have alphabets only.' Must be a US state or territory code: 'State: is not a valid state code'.
  - text "Phone 1 (optional)": Optional: accepted blank when area code and prefix are empty. Otherwise each part is checked: 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'. The part in error is highlighted.
  - text "Phone 2 (optional)": The same checks as Phone 1, with messages naming Phone Number 2 (e.g. 'Phone Number 2: Area code must be supplied.').
  - text "Government-issued ID"
  - text "EFT account ID": Required: 'EFT Account Id must be supplied.' Digits only: 'EFT Account Id must be all numeric.' Not zero: 'EFT Account Id must not be zero.'
  - button "Review changes"
  - _Requirements: ABTP-REQ-F-078, ABTP-REQ-F-079, ABTP-REQ-F-080, ABTP-REQ-F-081, ABTP-REQ-F-082, ABTP-REQ-F-083, ABTP-REQ-F-084, ABTP-REQ-F-085_
  - _Rules: ABTP-BR-092, ABTP-BR-093, ABTP-BR-094, ABTP-BR-095, ABTP-BR-096, ABTP-BR-097, ABTP-BR-098, ABTP-BR-099, ABTP-BR-100, ABTP-BR-101, ABTP-BR-102, ABTP-BR-103, ABTP-BR-104, ABTP-BR-105, ABTP-BR-106, ABTP-BR-107, ABTP-BR-108_
  - _After: ABTP-C09-T2_
- [ ] 4. ABTP-C09-T4 [test-generation] Write a test for every acceptance criterion
  - 22 acceptance criteria, each a test named by its ID.
  - _Requirements: ABTP-REQ-F-078, ABTP-REQ-F-079, ABTP-REQ-F-080, ABTP-REQ-F-081, ABTP-REQ-F-082, ABTP-REQ-F-083, ABTP-REQ-F-084, ABTP-REQ-F-085_
  - _Criteria: ABTP-C09-AC-01, ABTP-C09-AC-02, ABTP-C09-AC-03, ABTP-C09-AC-04, ABTP-C09-AC-05, ABTP-C09-AC-06, ABTP-C09-AC-07, ABTP-C09-AC-08, ABTP-C09-AC-09, ABTP-C09-AC-10, ABTP-C09-AC-11, ABTP-C09-AC-12, ABTP-C09-AC-13, ABTP-C09-AC-14, ABTP-C09-AC-15, ABTP-C09-AC-16, ABTP-C09-AC-17, ABTP-C09-AC-18, ABTP-C09-AC-19, ABTP-C09-AC-20, ABTP-C09-AC-21, ABTP-C09-AC-22_
  - _After: ABTP-C09-T1, ABTP-C09-T2, ABTP-C09-T3_
- [ ] 5. ABTP-C09-T5 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-078, ABTP-REQ-F-079, ABTP-REQ-F-080, ABTP-REQ-F-081, ABTP-REQ-F-082, ABTP-REQ-F-083, ABTP-REQ-F-084, ABTP-REQ-F-085_
  - _After: ABTP-C09-T1, ABTP-C09-T2, ABTP-C09-T3_
