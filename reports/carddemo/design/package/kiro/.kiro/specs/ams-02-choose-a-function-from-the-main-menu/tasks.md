# Implementation plan: Choose a function from the main menu (AMS-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 119 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. AMS-C02-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COCOM01Y, COMEN02Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
  - _Requirements: AMS-REQ-N-001, AMS-REQ-F-015, AMS-REQ-F-016, AMS-REQ-F-017, AMS-REQ-F-018, AMS-REQ-F-019, AMS-REQ-F-020, AMS-REQ-N-002, AMS-REQ-F-021, AMS-REQ-F-022, AMS-REQ-F-023, AMS-REQ-F-024, AMS-REQ-F-025, AMS-REQ-F-026_
- [ ] 2. AMS-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: AMS-BR-028.
  - _Requirements: AMS-REQ-F-020, AMS-REQ-N-002, AMS-REQ-F-022, AMS-REQ-F-025_
  - _Rules: AMS-BR-022, AMS-BR-023, AMS-BR-025, AMS-BR-028_
  - _After: AMS-C02-T1_
- [ ] 3. AMS-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: AMS-REQ-F-024, AMS-REQ-F-018_
  - _Rules: AMS-BR-020, AMS-BR-027_
  - _After: AMS-C02-T1_
- [ ] 4. AMS-C02-T4 [api] Build the services behind the screens
  - AMS-BR-017: Treat the first request for the menu (arrival from sign-on or from a function) differently from a submitted form: on arrival, show the menu with no message and no input to check.
  - AMS-BR-018: Handle a submitted menu form by its action: 'select' checks and dispatches the option, 'back/exit' goes to the sign-on screen, and any other action is rejected with the invalid-key message.
  - AMS-BR-021: Turn the option field into a two-digit number before checking it (trim it, pad with leading zeros so '3' becomes '03') and show the result back in the field. A numeric input of up to two digits does the same job.
  - AMS-BR-029: When no function is opened, keep the signed-on session and the menu as the current page, so the user's next action is handled by the main menu.
  - _Requirements: AMS-REQ-F-015, AMS-REQ-F-016, AMS-REQ-F-019, AMS-REQ-F-026_
  - _Rules: AMS-BR-017, AMS-BR-018, AMS-BR-021, AMS-BR-029_
  - _After: AMS-C02-T1, AMS-C02-T2, AMS-C02-T3_
- [ ] 5. AMS-C02-T5 [ui-modernization] Build the screen Home (S-HOME)
  - To the prototype: ui-reference/index.html#/S-HOME.
  - section "Accounts"
  - link "View account"
  - link "Update account"
  - link "Pay bill"
  - link "Credit cards"
  - link "View card"
  - link "Update card"
  - link "Pending authorizations"
  - link "Transactions"
  - link "View transaction"
  - link "Add transaction"
  - link "Transaction reports"
  - message "Function not available": Only listed, installed functions for the user's type open. A regular user asking for an admin-only function is refused with 'No access - Admin Only option... '. An option that is not numeric, is zero or is greater than 11 gives 'Please enter a valid option number...' and opens nothing. An unsupported key gives 'Invalid key pressed. Please see below...' and does nothing else.
  - button "Sign out"
  - _Requirements: AMS-REQ-N-001, AMS-REQ-F-015, AMS-REQ-F-016, AMS-REQ-F-017, AMS-REQ-F-018, AMS-REQ-F-019, AMS-REQ-F-020, AMS-REQ-N-002, AMS-REQ-F-021, AMS-REQ-F-022, AMS-REQ-F-023, AMS-REQ-F-024, AMS-REQ-F-025, AMS-REQ-F-026_
  - _Rules: AMS-BR-016, AMS-BR-017, AMS-BR-018, AMS-BR-019, AMS-BR-020, AMS-BR-021, AMS-BR-022, AMS-BR-023, AMS-BR-024, AMS-BR-025, AMS-BR-026, AMS-BR-027, AMS-BR-028, AMS-BR-029_
  - _After: AMS-C02-T2, AMS-C02-T3, AMS-C02-T4_
- [ ] 6. AMS-C02-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 15 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/AMS-C02.json: 17 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: AMS-REQ-N-001, AMS-REQ-F-015, AMS-REQ-F-016, AMS-REQ-F-017, AMS-REQ-F-018, AMS-REQ-F-019, AMS-REQ-F-020, AMS-REQ-N-002, AMS-REQ-F-021, AMS-REQ-F-022, AMS-REQ-F-023, AMS-REQ-F-024, AMS-REQ-F-025, AMS-REQ-F-026_
  - _Criteria: AMS-C02-AC-01, AMS-C02-AC-02, AMS-C02-AC-03, AMS-C02-AC-04, AMS-C02-AC-05, AMS-C02-AC-06, AMS-C02-AC-07, AMS-C02-AC-08, AMS-C02-AC-09, AMS-C02-AC-10, AMS-C02-AC-11, AMS-C02-AC-12, AMS-C02-AC-13, AMS-C02-AC-14, AMS-C02-AC-15_
  - _Golden cases: AMS-C02-GD-01, AMS-C02-GD-02, AMS-C02-GD-03, AMS-C02-GD-04, AMS-C02-GD-05, AMS-C02-GD-06, AMS-C02-GD-07, AMS-C02-GD-08, AMS-C02-GD-09, AMS-C02-GD-10, AMS-C02-GD-11, AMS-C02-GD-12, AMS-C02-GD-13, AMS-C02-GD-14, AMS-C02-GD-15, AMS-C02-GD-16, AMS-C02-GD-17_
  - _After: AMS-C02-T1, AMS-C02-T2, AMS-C02-T3, AMS-C02-T4, AMS-C02-T5_
- [ ] 7. AMS-C02-T7 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: AMS-REQ-N-001, AMS-REQ-F-015, AMS-REQ-F-016, AMS-REQ-F-017, AMS-REQ-F-018, AMS-REQ-F-019, AMS-REQ-F-020, AMS-REQ-N-002, AMS-REQ-F-021, AMS-REQ-F-022, AMS-REQ-F-023, AMS-REQ-F-024, AMS-REQ-F-025, AMS-REQ-F-026_
  - _After: AMS-C02-T1, AMS-C02-T2, AMS-C02-T3, AMS-C02-T4, AMS-C02-T5_
