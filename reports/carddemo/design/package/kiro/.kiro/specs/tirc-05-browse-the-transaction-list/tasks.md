# Implementation plan: Browse the transaction list (TIRC-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 113 of 144, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk. Follows Calculate and post monthly interest: they share CVTRA05Y.

- [ ] 1. TIRC-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: TIRC-REQ-F-044, TIRC-REQ-F-045, TIRC-REQ-F-046, TIRC-REQ-F-047, TIRC-REQ-F-048, TIRC-REQ-F-049, TIRC-REQ-F-050, TIRC-REQ-F-051, TIRC-REQ-F-052, TIRC-REQ-F-053, TIRC-REQ-F-054, TIRC-REQ-F-055, TIRC-REQ-F-056, TIRC-REQ-F-057, TIRC-REQ-F-058, TIRC-REQ-F-059, TIRC-REQ-F-060, TIRC-REQ-F-061, TIRC-REQ-F-062_
- [ ] 2. TIRC-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-044, TIRC-REQ-F-045, TIRC-REQ-F-046, TIRC-REQ-F-048, TIRC-REQ-F-049, TIRC-REQ-F-054, TIRC-REQ-F-055, TIRC-REQ-F-059_
  - _Rules: TIRC-BR-042, TIRC-BR-043, TIRC-BR-044, TIRC-BR-046, TIRC-BR-047, TIRC-BR-052, TIRC-BR-053, TIRC-BR-054, TIRC-BR-057_
  - _After: TIRC-C05-T1_
- [ ] 3. TIRC-C05-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-061, TIRC-REQ-F-062, TIRC-REQ-F-047, TIRC-REQ-F-051, TIRC-REQ-F-056_
  - _Rules: TIRC-BR-045, TIRC-BR-048, TIRC-BR-049, TIRC-BR-054, TIRC-BR-059, TIRC-BR-060_
  - _After: TIRC-C05-T1_
- [ ] 4. TIRC-C05-T4 [api] Build the services behind the screens
  - TIRC-BR-050: Keep the first and last transaction IDs of the current page in the paging state (keyset or cursor pagination), so the previous page is read backward from the first ID and the next page forward from the last ID.
  - _Requirements: TIRC-REQ-F-052_
  - _Rules: TIRC-BR-050_
  - _After: TIRC-C05-T1, TIRC-C05-T2, TIRC-C05-T3_
- [ ] 5. TIRC-C05-T5 [ui-modernization] Build the screen Transactions (S-TRANSACTION-LIST)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-LIST.
  - search "Start at transaction ID": Digits only: 'Tran ID must be Numeric ...'. If no transaction is at or after it: 'You are at the top of the page...'
  - button "Go"
  - table "Transactions"
  - link "View"
  - button "Previous page / Next page"
  - message "Message"
  - _Requirements: TIRC-REQ-F-044, TIRC-REQ-F-045, TIRC-REQ-F-046, TIRC-REQ-F-047, TIRC-REQ-F-048, TIRC-REQ-F-049, TIRC-REQ-F-050, TIRC-REQ-F-051, TIRC-REQ-F-052, TIRC-REQ-F-053, TIRC-REQ-F-054, TIRC-REQ-F-055, TIRC-REQ-F-062, TIRC-REQ-F-057, TIRC-REQ-F-058, TIRC-REQ-F-060_
  - _Rules: TIRC-BR-042, TIRC-BR-043, TIRC-BR-044, TIRC-BR-045, TIRC-BR-046, TIRC-BR-047, TIRC-BR-048, TIRC-BR-049, TIRC-BR-050, TIRC-BR-051, TIRC-BR-052, TIRC-BR-053, TIRC-BR-054, TIRC-BR-055, TIRC-BR-056, TIRC-BR-058, TIRC-BR-060_
  - _After: TIRC-C05-T2, TIRC-C05-T3, TIRC-C05-T4_
- [ ] 6. TIRC-C05-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 19 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C05.json: 20 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-044, TIRC-REQ-F-045, TIRC-REQ-F-046, TIRC-REQ-F-047, TIRC-REQ-F-048, TIRC-REQ-F-049, TIRC-REQ-F-050, TIRC-REQ-F-051, TIRC-REQ-F-052, TIRC-REQ-F-053, TIRC-REQ-F-054, TIRC-REQ-F-055, TIRC-REQ-F-056, TIRC-REQ-F-057, TIRC-REQ-F-058, TIRC-REQ-F-059, TIRC-REQ-F-060, TIRC-REQ-F-061, TIRC-REQ-F-062_
  - _Criteria: TIRC-C05-AC-01, TIRC-C05-AC-02, TIRC-C05-AC-03, TIRC-C05-AC-04, TIRC-C05-AC-05, TIRC-C05-AC-06, TIRC-C05-AC-07, TIRC-C05-AC-08, TIRC-C05-AC-09, TIRC-C05-AC-10, TIRC-C05-AC-11, TIRC-C05-AC-12, TIRC-C05-AC-13, TIRC-C05-AC-14, TIRC-C05-AC-15, TIRC-C05-AC-16, TIRC-C05-AC-17, TIRC-C05-AC-18, TIRC-C05-AC-19_
  - _Golden cases: TIRC-C05-GD-01, TIRC-C05-GD-02, TIRC-C05-GD-03, TIRC-C05-GD-04, TIRC-C05-GD-05, TIRC-C05-GD-06, TIRC-C05-GD-07, TIRC-C05-GD-08, TIRC-C05-GD-09, TIRC-C05-GD-10, TIRC-C05-GD-11, TIRC-C05-GD-12, TIRC-C05-GD-13, TIRC-C05-GD-14, TIRC-C05-GD-15, TIRC-C05-GD-16, TIRC-C05-GD-17, TIRC-C05-GD-18, TIRC-C05-GD-19, TIRC-C05-GD-20_
  - _After: TIRC-C05-T1, TIRC-C05-T2, TIRC-C05-T3, TIRC-C05-T4, TIRC-C05-T5_
- [ ] 7. TIRC-C05-T7 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-044, TIRC-REQ-F-045, TIRC-REQ-F-046, TIRC-REQ-F-047, TIRC-REQ-F-048, TIRC-REQ-F-049, TIRC-REQ-F-050, TIRC-REQ-F-051, TIRC-REQ-F-052, TIRC-REQ-F-053, TIRC-REQ-F-054, TIRC-REQ-F-055, TIRC-REQ-F-056, TIRC-REQ-F-057, TIRC-REQ-F-058, TIRC-REQ-F-059, TIRC-REQ-F-060, TIRC-REQ-F-061, TIRC-REQ-F-062_
  - _After: TIRC-C05-T1, TIRC-C05-T2, TIRC-C05-T3, TIRC-C05-T4, TIRC-C05-T5_
