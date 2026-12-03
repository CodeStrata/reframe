# Implementation plan: Browse and select transactions from the transaction list (TIRC-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 114 of 144, money, security and audit. Money, security or audit, so last: it touches card data, security; high risk. Follows Calculate and post monthly interest: they share CVTRA05Y.

- [ ] 1. TIRC-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: TIRC-REQ-F-063, TIRC-REQ-F-064, TIRC-REQ-F-065, TIRC-REQ-F-066, TIRC-REQ-F-067, TIRC-REQ-F-068, TIRC-REQ-F-069, TIRC-REQ-F-070, TIRC-REQ-F-071, TIRC-REQ-F-072, TIRC-REQ-F-073, TIRC-REQ-F-074, TIRC-REQ-N-001_
- [ ] 2. TIRC-C06-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-063, TIRC-REQ-F-068, TIRC-REQ-F-072, TIRC-REQ-F-074_
  - _Rules: TIRC-BR-061, TIRC-BR-064, TIRC-BR-068, TIRC-BR-070_
  - _After: TIRC-C06-T1_
- [ ] 3. TIRC-C06-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-064_
  - _Rules: TIRC-BR-062_
  - _After: TIRC-C06-T1_
- [ ] 4. TIRC-C06-T4 [api] Build the services behind the screens
  - TIRC-BR-069: Hold the selected row and transaction ID only for the current request, and clear them from the screen state when no row is marked, so a stale selection never opens a transaction.
  - TIRC-BR-071: Keep the list's paging state (page number, first and last IDs, next-page flag) in the user's session or the client between requests, so the screen stays stateful across interactions.
  - _Requirements: TIRC-REQ-F-073, TIRC-REQ-N-001_
  - _Rules: TIRC-BR-069, TIRC-BR-071_
  - _After: TIRC-C06-T1, TIRC-C06-T2, TIRC-C06-T3_
- [ ] 5. TIRC-C06-T5 [ui-modernization] Build the screen Transactions (S-TRANSACTION-LIST)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-LIST.
  - search "Start at transaction ID": Digits only: 'Tran ID must be Numeric ...'. If no transaction is at or after it: 'You are at the top of the page...'
  - button "Go"
  - link "View"
  - button "Previous page / Next page"
  - message "Message"
  - _Requirements: TIRC-REQ-F-064, TIRC-REQ-F-065, TIRC-REQ-F-071, TIRC-REQ-F-072, TIRC-REQ-F-066, TIRC-REQ-F-067, TIRC-REQ-F-069, TIRC-REQ-F-070_
  - _Rules: TIRC-BR-062, TIRC-BR-063, TIRC-BR-065, TIRC-BR-066, TIRC-BR-067, TIRC-BR-068_
  - _After: TIRC-C06-T2, TIRC-C06-T3, TIRC-C06-T4_
- [ ] 6. TIRC-C06-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - display "Signed in as"
  - _Requirements: TIRC-REQ-F-063_
  - _Rules: TIRC-BR-061_
  - _After: TIRC-C06-T2, TIRC-C06-T3, TIRC-C06-T4_
- [ ] 7. TIRC-C06-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C06.json: 17 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-063, TIRC-REQ-F-064, TIRC-REQ-F-065, TIRC-REQ-F-066, TIRC-REQ-F-067, TIRC-REQ-F-068, TIRC-REQ-F-069, TIRC-REQ-F-070, TIRC-REQ-F-071, TIRC-REQ-F-072, TIRC-REQ-F-073, TIRC-REQ-F-074, TIRC-REQ-N-001_
  - _Criteria: TIRC-C06-AC-01, TIRC-C06-AC-02, TIRC-C06-AC-03, TIRC-C06-AC-04, TIRC-C06-AC-05, TIRC-C06-AC-06, TIRC-C06-AC-07, TIRC-C06-AC-08, TIRC-C06-AC-09_
  - _Golden cases: TIRC-C06-GD-01, TIRC-C06-GD-02, TIRC-C06-GD-03, TIRC-C06-GD-04, TIRC-C06-GD-05, TIRC-C06-GD-06, TIRC-C06-GD-07, TIRC-C06-GD-08, TIRC-C06-GD-09, TIRC-C06-GD-10, TIRC-C06-GD-11, TIRC-C06-GD-12, TIRC-C06-GD-13, TIRC-C06-GD-14, TIRC-C06-GD-15, TIRC-C06-GD-16, TIRC-C06-GD-17_
  - _After: TIRC-C06-T1, TIRC-C06-T2, TIRC-C06-T3, TIRC-C06-T4, TIRC-C06-T5, TIRC-C06-T6_
- [ ] 8. TIRC-C06-T8 [compliance] Review the handling of card data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-063, TIRC-REQ-F-064, TIRC-REQ-F-065, TIRC-REQ-F-066, TIRC-REQ-F-067, TIRC-REQ-F-068, TIRC-REQ-F-069, TIRC-REQ-F-070, TIRC-REQ-F-071, TIRC-REQ-F-072, TIRC-REQ-F-073, TIRC-REQ-F-074, TIRC-REQ-N-001_
  - _After: TIRC-C06-T1, TIRC-C06-T2, TIRC-C06-T3, TIRC-C06-T4, TIRC-C06-T5, TIRC-C06-T6_
