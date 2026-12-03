# Implementation plan: Find cards in the card list (CCRM-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 116 of 144, money, security and audit. Money, security or audit, so last: it touches card data, security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] 1. CCRM-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
  - _Requirements: CCRM-REQ-F-001, CCRM-REQ-F-002, CCRM-REQ-F-003, CCRM-REQ-F-004, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-009, CCRM-REQ-F-010, CCRM-REQ-F-011, CCRM-REQ-F-012, CCRM-REQ-N-001, CCRM-REQ-F-013, CCRM-REQ-F-014, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017, CCRM-REQ-F-018, CCRM-REQ-F-019, CCRM-REQ-F-020, CCRM-REQ-F-021, CCRM-REQ-F-022_
- [ ] 2. CCRM-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-001, CCRM-REQ-F-002, CCRM-REQ-F-003, CCRM-REQ-F-004, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-011, CCRM-REQ-F-012, CCRM-REQ-N-001_
  - _Rules: CCRM-BR-001, CCRM-BR-002, CCRM-BR-003, CCRM-BR-004, CCRM-BR-005, CCRM-BR-006, CCRM-BR-007, CCRM-BR-008, CCRM-BR-011, CCRM-BR-012, CCRM-BR-013_
  - _After: CCRM-C01-T1_
- [ ] 3. CCRM-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-013, CCRM-REQ-F-014, CCRM-REQ-F-015, CCRM-REQ-F-020, CCRM-REQ-F-021, CCRM-REQ-F-022_
  - _Rules: CCRM-BR-014, CCRM-BR-015, CCRM-BR-016, CCRM-BR-021, CCRM-BR-022, CCRM-BR-023_
  - _After: CCRM-C01-T1_
- [ ] 4. CCRM-C01-T4 [api] Build the services behind the screens
  - CCRM-BR-010: Opening the list with no carried context creates a new browse session for the user with these defaults: regular user, page 1, and 'last page shown' set to false. Keep this browse state (page number, first and next-page cards, filters) per user session on the server, not in the page.
  - _Requirements: CCRM-REQ-F-010_
  - _Rules: CCRM-BR-010_
  - _After: CCRM-C01-T1, CCRM-C01-T2, CCRM-C01-T3_
- [ ] 5. CCRM-C01-T5 [ui-modernization] Build the screen Credit cards (S-CARD-LIST)
  - To the prototype: ui-reference/index.html#/S-CARD-LIST.
  - page "Credit cards"
  - form "Filter cards"
  - text "Account number": Optional; blank or all zeros means no account filter. If supplied and not an 11-digit number: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER', shown under the field, which is marked invalid and focused; the list is not re-read. Enter all 11 digits or clear the field.
  - text "Card number": Optional; blank or all zeros means no card number filter. If supplied and not a 16-digit number: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER', shown under the field, which is marked invalid; the list is not re-read (the account message leads the summary if both fail). Enter all 16 digits or clear the field.
  - button "Apply filter"
  - button "Clear filters"
  - message "Filter error"
  - table "Cards"
  - button "View"
  - message "List status"
  - _Requirements: CCRM-REQ-F-001, CCRM-REQ-F-002, CCRM-REQ-F-003, CCRM-REQ-F-004, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-009, CCRM-REQ-F-010, CCRM-REQ-F-011, CCRM-REQ-F-012, CCRM-REQ-N-001, CCRM-REQ-F-013, CCRM-REQ-F-014, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017, CCRM-REQ-F-018, CCRM-REQ-F-019, CCRM-REQ-F-020, CCRM-REQ-F-021, CCRM-REQ-F-022_
  - _Rules: CCRM-BR-001, CCRM-BR-002, CCRM-BR-003, CCRM-BR-004, CCRM-BR-005, CCRM-BR-006, CCRM-BR-007, CCRM-BR-008, CCRM-BR-009, CCRM-BR-010, CCRM-BR-011, CCRM-BR-012, CCRM-BR-013, CCRM-BR-014, CCRM-BR-015, CCRM-BR-016, CCRM-BR-017, CCRM-BR-018, CCRM-BR-019, CCRM-BR-020, CCRM-BR-021, CCRM-BR-022, CCRM-BR-023_
  - _After: CCRM-C01-T2, CCRM-C01-T3, CCRM-C01-T4_
- [ ] 6. CCRM-C01-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Card list"
  - _Requirements: CCRM-REQ-F-011_
  - _Rules: CCRM-BR-011_
  - _After: CCRM-C01-T2, CCRM-C01-T3, CCRM-C01-T4_
- [ ] 7. CCRM-C01-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 28 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C01.json: 33 cases, 13 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-001, CCRM-REQ-F-002, CCRM-REQ-F-003, CCRM-REQ-F-004, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-009, CCRM-REQ-F-010, CCRM-REQ-F-011, CCRM-REQ-F-012, CCRM-REQ-N-001, CCRM-REQ-F-013, CCRM-REQ-F-014, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017, CCRM-REQ-F-018, CCRM-REQ-F-019, CCRM-REQ-F-020, CCRM-REQ-F-021, CCRM-REQ-F-022_
  - _Criteria: CCRM-C01-AC-01, CCRM-C01-AC-02, CCRM-C01-AC-03, CCRM-C01-AC-04, CCRM-C01-AC-05, CCRM-C01-AC-06, CCRM-C01-AC-07, CCRM-C01-AC-08, CCRM-C01-AC-09, CCRM-C01-AC-10, CCRM-C01-AC-11, CCRM-C01-AC-12, CCRM-C01-AC-13, CCRM-C01-AC-14, CCRM-C01-AC-15, CCRM-C01-AC-16, CCRM-C01-AC-17, CCRM-C01-AC-18, CCRM-C01-AC-19, CCRM-C01-AC-20, CCRM-C01-AC-21, CCRM-C01-AC-22, CCRM-C01-AC-23, CCRM-C01-AC-24, CCRM-C01-AC-25, CCRM-C01-AC-26, CCRM-C01-AC-27, CCRM-C01-AC-28_
  - _Golden cases: CCRM-C01-GD-01, CCRM-C01-GD-02, CCRM-C01-GD-03, CCRM-C01-GD-04, CCRM-C01-GD-05, CCRM-C01-GD-06, CCRM-C01-GD-07, CCRM-C01-GD-08, CCRM-C01-GD-09, CCRM-C01-GD-10, CCRM-C01-GD-11, CCRM-C01-GD-12, CCRM-C01-GD-13, CCRM-C01-GD-14, CCRM-C01-GD-15, CCRM-C01-GD-16, CCRM-C01-GD-17, CCRM-C01-GD-18, CCRM-C01-GD-19, CCRM-C01-GD-20, CCRM-C01-GD-21, CCRM-C01-GD-22, CCRM-C01-GD-23, CCRM-C01-GD-24, CCRM-C01-GD-25, CCRM-C01-GD-26, CCRM-C01-GD-27, CCRM-C01-GD-28, CCRM-C01-GD-29, CCRM-C01-GD-30, CCRM-C01-GD-31, CCRM-C01-GD-32, CCRM-C01-GD-33_
  - _After: CCRM-C01-T1, CCRM-C01-T2, CCRM-C01-T3, CCRM-C01-T4, CCRM-C01-T5, CCRM-C01-T6_
- [ ] 8. CCRM-C01-T8 [compliance] Review the handling of card data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-001, CCRM-REQ-F-002, CCRM-REQ-F-003, CCRM-REQ-F-004, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-009, CCRM-REQ-F-010, CCRM-REQ-F-011, CCRM-REQ-F-012, CCRM-REQ-N-001, CCRM-REQ-F-013, CCRM-REQ-F-014, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017, CCRM-REQ-F-018, CCRM-REQ-F-019, CCRM-REQ-F-020, CCRM-REQ-F-021, CCRM-REQ-F-022_
  - _After: CCRM-C01-T1, CCRM-C01-T2, CCRM-C01-T3, CCRM-C01-T4, CCRM-C01-T5, CCRM-C01-T6_
