# Implementation plan: Validate proposed account and customer changes (ABTP-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 23 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.

- [ ] 1. ABTP-C10-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: ABTP-REQ-F-086, ABTP-REQ-F-087, ABTP-REQ-F-088, ABTP-REQ-F-089, ABTP-REQ-F-090, ABTP-REQ-F-091, ABTP-REQ-F-092, ABTP-REQ-F-093, ABTP-REQ-F-094, ABTP-REQ-F-095_
- [ ] 2. ABTP-C10-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ABTP-REQ-F-086, ABTP-REQ-F-087, ABTP-REQ-F-088, ABTP-REQ-F-089, ABTP-REQ-F-090, ABTP-REQ-F-091, ABTP-REQ-F-092, ABTP-REQ-F-093, ABTP-REQ-F-094, ABTP-REQ-F-095_
  - _Rules: ABTP-BR-109, ABTP-BR-110, ABTP-BR-111, ABTP-BR-112, ABTP-BR-113, ABTP-BR-114, ABTP-BR-115, ABTP-BR-116, ABTP-BR-117, ABTP-BR-118, ABTP-BR-119_
  - _After: ABTP-C10-T1_
- [ ] 3. ABTP-C10-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: ABTP-REQ-F-086, ABTP-REQ-F-087, ABTP-REQ-F-088, ABTP-REQ-F-089, ABTP-REQ-F-090, ABTP-REQ-F-091, ABTP-REQ-F-092, ABTP-REQ-F-093, ABTP-REQ-F-094, ABTP-REQ-F-095_
  - _Rules: ABTP-BR-109, ABTP-BR-110, ABTP-BR-111, ABTP-BR-112, ABTP-BR-113, ABTP-BR-114, ABTP-BR-115, ABTP-BR-116, ABTP-BR-117, ABTP-BR-118, ABTP-BR-119_
  - _After: ABTP-C10-T1, ABTP-C10-T2_
- [ ] 4. ABTP-C10-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-EDIT)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-EDIT.
  - message "Fix these fields"
  - text "SSN": Each part required, numeric and not zero ('SSN must be supplied.', 'SSN must be all numeric.', 'SSN must not be zero.'); the first 3 digits cannot be 000, 666 or 900-999: 'SSN: should not be 000, 666, or between 900 and 999'.
  - date "Date of birth": The same calendar-date checks as Open date, with messages naming Date of Birth (e.g. 'Date of Birth : Year must be supplied.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'). Must be earlier than today, otherwise day, month and year are flagged: the date cannot be in the future.
  - text "First name": Required: 'First Name must be supplied.' Letters and spaces only: 'First Name can have alphabets only.'
  - select "State": Required: 'State must be supplied.' Letters only: 'State can have alphabets only.' Must be a US state or territory code: 'State: is not a valid state code'.
  - text "Phone 1 (optional)": Optional: accepted blank when area code and prefix are empty. Otherwise each part is checked: 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'. The part in error is highlighted.
  - button "Review changes"
  - _Requirements: ABTP-REQ-F-086, ABTP-REQ-F-087, ABTP-REQ-F-089, ABTP-REQ-F-090, ABTP-REQ-F-091, ABTP-REQ-F-092_
  - _Rules: ABTP-BR-109, ABTP-BR-110, ABTP-BR-112, ABTP-BR-113, ABTP-BR-114, ABTP-BR-115, ABTP-BR-116_
  - _After: ABTP-C10-T2, ABTP-C10-T3_
- [ ] 5. ABTP-C10-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C10.json: 16 cases, 13 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ABTP-REQ-F-086, ABTP-REQ-F-087, ABTP-REQ-F-088, ABTP-REQ-F-089, ABTP-REQ-F-090, ABTP-REQ-F-091, ABTP-REQ-F-092, ABTP-REQ-F-093, ABTP-REQ-F-094, ABTP-REQ-F-095_
  - _Criteria: ABTP-C10-AC-01, ABTP-C10-AC-02, ABTP-C10-AC-03, ABTP-C10-AC-04, ABTP-C10-AC-05, ABTP-C10-AC-06, ABTP-C10-AC-07, ABTP-C10-AC-08, ABTP-C10-AC-09, ABTP-C10-AC-10, ABTP-C10-AC-11, ABTP-C10-AC-12, ABTP-C10-AC-13_
  - _Golden cases: ABTP-C10-GD-01, ABTP-C10-GD-02, ABTP-C10-GD-03, ABTP-C10-GD-04, ABTP-C10-GD-05, ABTP-C10-GD-06, ABTP-C10-GD-07, ABTP-C10-GD-08, ABTP-C10-GD-09, ABTP-C10-GD-10, ABTP-C10-GD-11, ABTP-C10-GD-12, ABTP-C10-GD-13, ABTP-C10-GD-14, ABTP-C10-GD-15, ABTP-C10-GD-16_
  - _After: ABTP-C10-T1, ABTP-C10-T2, ABTP-C10-T3, ABTP-C10-T4_
- [ ] 6. ABTP-C10-T6 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ABTP-REQ-F-086, ABTP-REQ-F-087, ABTP-REQ-F-088, ABTP-REQ-F-089, ABTP-REQ-F-090, ABTP-REQ-F-091, ABTP-REQ-F-092, ABTP-REQ-F-093, ABTP-REQ-F-094, ABTP-REQ-F-095_
  - _After: ABTP-C10-T1, ABTP-C10-T2, ABTP-C10-T3, ABTP-C10-T4_
