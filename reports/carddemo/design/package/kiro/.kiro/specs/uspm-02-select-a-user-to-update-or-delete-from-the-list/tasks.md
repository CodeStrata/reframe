# Implementation plan: Select a user to update or delete from the list (USPM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 123 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] 1. USPM-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024_
- [ ] 2. USPM-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024_
  - _Rules: USPM-BR-022, USPM-BR-023, USPM-BR-024, USPM-BR-025, USPM-BR-026, USPM-BR-027_
  - _After: USPM-C02-T1_
- [ ] 3. USPM-C02-T3 [api] Build the services behind the screens
  - USPM-BR-023: When the list is submitted with no row marked, discard any previously remembered selected user and action, so a stale selection can never open the update or delete screen.
  - _Requirements: USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024_
  - _Rules: USPM-BR-022, USPM-BR-023, USPM-BR-024, USPM-BR-025, USPM-BR-026, USPM-BR-027_
  - _After: USPM-C02-T1, USPM-C02-T2_
- [ ] 4. USPM-C02-T4 [ui-modernization] Build the screen Users (S-USER-LIST)
  - To the prototype: ui-reference/index.html#/S-USER-LIST.
  - table "Users": Previous is disabled on the first page and announces 'You are already at the top of the page...'. Next is disabled on the last page and announces 'You are already at the bottom of the page...'. On reaching the end it says 'You have reached the bottom of the page...' or 'You have reached the top of the page...'. Rows offer only the Edit and Delete actions, so 'Invalid selection. Valid values are U and D' cannot occur
  - button "Edit"
  - button "Delete"
  - _Requirements: USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024_
  - _Rules: USPM-BR-022, USPM-BR-023, USPM-BR-024, USPM-BR-025, USPM-BR-026, USPM-BR-027_
  - _After: USPM-C02-T2, USPM-C02-T3_
- [ ] 5. USPM-C02-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C02.json: 11 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024_
  - _Criteria: USPM-C02-AC-01, USPM-C02-AC-02, USPM-C02-AC-03, USPM-C02-AC-04, USPM-C02-AC-05, USPM-C02-AC-06, USPM-C02-AC-07_
  - _Golden cases: USPM-C02-GD-01, USPM-C02-GD-02, USPM-C02-GD-03, USPM-C02-GD-04, USPM-C02-GD-05, USPM-C02-GD-06, USPM-C02-GD-07, USPM-C02-GD-08, USPM-C02-GD-09, USPM-C02-GD-10, USPM-C02-GD-11_
  - _After: USPM-C02-T1, USPM-C02-T2, USPM-C02-T3, USPM-C02-T4_
- [ ] 6. USPM-C02-T6 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024_
  - _After: USPM-C02-T1, USPM-C02-T2, USPM-C02-T3, USPM-C02-T4_
