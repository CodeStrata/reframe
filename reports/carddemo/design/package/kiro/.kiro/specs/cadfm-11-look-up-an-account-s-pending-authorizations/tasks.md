# Implementation plan: Look up an account's pending authorizations (CADFM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 105 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Export account master extracts: they share CVACT01Y.

- [ ] 1. CADFM-C11-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CVACT02Y.
  - _Requirements: CADFM-REQ-F-074, CADFM-REQ-F-075, CADFM-REQ-F-076, CADFM-REQ-F-077, CADFM-REQ-F-078, CADFM-REQ-F-079, CADFM-REQ-F-080, CADFM-REQ-F-081, CADFM-REQ-F-082, CADFM-REQ-F-083, CADFM-REQ-F-084, CADFM-REQ-F-085, CADFM-REQ-F-086, CADFM-REQ-F-087_
- [ ] 2. CADFM-C11-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CADFM-REQ-F-075, CADFM-REQ-F-076, CADFM-REQ-F-077, CADFM-REQ-F-078, CADFM-REQ-F-080, CADFM-REQ-F-081_
  - _Rules: CADFM-BR-073, CADFM-BR-074, CADFM-BR-075, CADFM-BR-076, CADFM-BR-077, CADFM-BR-078, CADFM-BR-080, CADFM-BR-081_
  - _After: CADFM-C11-T1_
- [ ] 3. CADFM-C11-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CADFM-REQ-F-082, CADFM-REQ-F-079, CADFM-REQ-F-084, CADFM-REQ-F-085_
  - _Rules: CADFM-BR-079, CADFM-BR-082, CADFM-BR-084, CADFM-BR-085_
  - _After: CADFM-C11-T1_
- [ ] 4. CADFM-C11-T4 [api] Build the services behind the screens
  - CADFM-BR-078: A single account-view query: look up the card link by account number, then the account and customer by their keys, and return the details with the first page of pending authorizations (empty when there are none), with paging reset to the start.
  - CADFM-BR-083: A keyed lookup of the pending totals by account id; absence is a normal result (zero totals, no list), not an error.
  - _Requirements: CADFM-REQ-F-083_
  - _Rules: CADFM-BR-078, CADFM-BR-083_
  - _After: CADFM-C11-T1, CADFM-C11-T2, CADFM-C11-T3_
- [ ] 5. CADFM-C11-T5 [ui-modernization] Build the screen Pending authorizations (S-AUTH-LIST)
  - To the prototype: ui-reference/index.html#/S-AUTH-LIST.
  - form "Find account"
  - search "Account ID": Required: 'Please enter Acct Id...'. Digits only: 'Acct Id must be Numeric ...'. Must exist: 'Account:<account> not found in XREF file.', 'Account:<account> not found in ACCT file.' or 'Customer:<customer> not found in CUST file.' Errors appear under the field, focus returns to it and the previous account's details are cleared.
  - button "Find"
  - message "Status message": Unsupported key (anything other than Enter, Main menu, Previous page or Next page): 'Invalid key pressed. Please see below...' with focus returned to Account ID and the screen redisplayed. System errors: 'Account:<key> System error while reading XREF file.' (or ACCT / CUST file) with the response and reason codes.
  - display "Customer ID"
  - display "Customer name"
  - display "Address"
  - display "Phone"
  - display "Credit limit"
  - display "Cash limit"
  - display "Credit balance"
  - display "Cash balance"
  - display "Approved"
  - display "Declined"
  - link "View details": Only a row that holds an authorization can be opened; the legacy 'Invalid selection. Valid value is S' cannot occur because there is no selection code to type.
  - _Requirements: CADFM-REQ-F-074, CADFM-REQ-F-075, CADFM-REQ-F-076, CADFM-REQ-F-077, CADFM-REQ-F-078, CADFM-REQ-F-079, CADFM-REQ-F-080, CADFM-REQ-F-081, CADFM-REQ-F-082, CADFM-REQ-F-083, CADFM-REQ-F-084, CADFM-REQ-F-085, CADFM-REQ-F-087, CADFM-REQ-F-086_
  - _Rules: CADFM-BR-072, CADFM-BR-073, CADFM-BR-074, CADFM-BR-075, CADFM-BR-076, CADFM-BR-077, CADFM-BR-078, CADFM-BR-079, CADFM-BR-080, CADFM-BR-081, CADFM-BR-082, CADFM-BR-083, CADFM-BR-084, CADFM-BR-085, CADFM-BR-086, CADFM-BR-087_
  - _After: CADFM-C11-T2, CADFM-C11-T3, CADFM-C11-T4_
- [ ] 6. CADFM-C11-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 18 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C11.json: 14 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CADFM-REQ-F-074, CADFM-REQ-F-075, CADFM-REQ-F-076, CADFM-REQ-F-077, CADFM-REQ-F-078, CADFM-REQ-F-079, CADFM-REQ-F-080, CADFM-REQ-F-081, CADFM-REQ-F-082, CADFM-REQ-F-083, CADFM-REQ-F-084, CADFM-REQ-F-085, CADFM-REQ-F-086, CADFM-REQ-F-087_
  - _Criteria: CADFM-C11-AC-01, CADFM-C11-AC-02, CADFM-C11-AC-03, CADFM-C11-AC-04, CADFM-C11-AC-05, CADFM-C11-AC-06, CADFM-C11-AC-07, CADFM-C11-AC-08, CADFM-C11-AC-09, CADFM-C11-AC-10, CADFM-C11-AC-11, CADFM-C11-AC-12, CADFM-C11-AC-13, CADFM-C11-AC-14, CADFM-C11-AC-15, CADFM-C11-AC-16, CADFM-C11-AC-17, CADFM-C11-AC-18_
  - _Golden cases: CADFM-C11-GD-01, CADFM-C11-GD-02, CADFM-C11-GD-03, CADFM-C11-GD-04, CADFM-C11-GD-05, CADFM-C11-GD-06, CADFM-C11-GD-07, CADFM-C11-GD-08, CADFM-C11-GD-09, CADFM-C11-GD-10, CADFM-C11-GD-11, CADFM-C11-GD-12, CADFM-C11-GD-13, CADFM-C11-GD-14_
  - _After: CADFM-C11-T1, CADFM-C11-T2, CADFM-C11-T3, CADFM-C11-T4, CADFM-C11-T5_
- [ ] 7. CADFM-C11-T7 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CADFM-REQ-F-074, CADFM-REQ-F-075, CADFM-REQ-F-076, CADFM-REQ-F-077, CADFM-REQ-F-078, CADFM-REQ-F-079, CADFM-REQ-F-080, CADFM-REQ-F-081, CADFM-REQ-F-082, CADFM-REQ-F-083, CADFM-REQ-F-084, CADFM-REQ-F-085, CADFM-REQ-F-086, CADFM-REQ-F-087_
  - _After: CADFM-C11-T1, CADFM-C11-T2, CADFM-C11-T3, CADFM-C11-T4, CADFM-C11-T5_
