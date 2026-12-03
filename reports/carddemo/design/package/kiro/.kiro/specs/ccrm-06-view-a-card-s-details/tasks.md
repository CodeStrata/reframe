# Implementation plan: View a card's details (CCRM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 39 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] 1. CCRM-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-056, CCRM-REQ-F-057, CCRM-REQ-F-058, CCRM-REQ-F-059, CCRM-REQ-F-060, CCRM-REQ-F-061, CCRM-REQ-F-062, CCRM-REQ-F-063, CCRM-REQ-F-064, CCRM-REQ-N-002, CCRM-REQ-F-065, CCRM-REQ-N-003_
- [ ] 2. CCRM-C06-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-056, CCRM-REQ-F-060, CCRM-REQ-F-062_
  - _Rules: CCRM-BR-061, CCRM-BR-065, CCRM-BR-067_
  - _After: CCRM-C06-T1_
- [ ] 3. CCRM-C06-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-063, CCRM-REQ-F-057, CCRM-REQ-F-061_
  - _Rules: CCRM-BR-062, CCRM-BR-066, CCRM-BR-068_
  - _After: CCRM-C06-T1_
- [ ] 4. CCRM-C06-T4 [api] Build the services behind the screens
  - CCRM-BR-064: The detail screen offers only two actions: search (Enter) and exit (PF3/PF15). Map any other key or action the client sends to search rather than rejecting it.
  - CCRM-BR-070: Keep a per-session inquiry state that records whether the detail screen has already been shown. Each response marks it 'already shown', so the next request is handled as a re-entry, not a first entry. A request with no such state, and not an exit, ends with 'UNEXPECTED DATA SCENARIO'.
  - CCRM-BR-072: On exit, pass a navigation context to the destination screen: the origin is the card detail inquiry, the user type is regular user ('U'), and the destination must treat the request as a fresh entry.
  - _Requirements: CCRM-REQ-F-059, CCRM-REQ-N-002, CCRM-REQ-N-003_
  - _Rules: CCRM-BR-064, CCRM-BR-070, CCRM-BR-072_
  - _After: CCRM-C06-T1, CCRM-C06-T2, CCRM-C06-T3_
- [ ] 5. CCRM-C06-T5 [ui-modernization] Build the screen Card details (S-CARD-DETAIL)
  - To the prototype: ui-reference/index.html#/S-CARD-DETAIL.
  - page "Card details"
  - form "Find a card"
  - button "Find card": Both blank, '*' or zero: 'No input received' and no lookup; enter the account number and card number. Card not on file: 'Did not find cards for this search condition', both fields marked invalid; check both numbers.
  - message "Status message"
  - link "Back to card list"
  - _Requirements: CCRM-REQ-F-056, CCRM-REQ-F-057, CCRM-REQ-F-058, CCRM-REQ-F-060, CCRM-REQ-F-061, CCRM-REQ-F-062, CCRM-REQ-F-063, CCRM-REQ-F-064, CCRM-REQ-F-065, CCRM-REQ-N-003_
  - _Rules: CCRM-BR-061, CCRM-BR-062, CCRM-BR-063, CCRM-BR-065, CCRM-BR-066, CCRM-BR-067, CCRM-BR-068, CCRM-BR-069, CCRM-BR-071, CCRM-BR-072_
  - _After: CCRM-C06-T2, CCRM-C06-T3, CCRM-C06-T4_
- [ ] 6. CCRM-C06-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - link "Look up a card"
  - _Requirements: CCRM-REQ-F-057_
  - _Rules: CCRM-BR-062_
  - _After: CCRM-C06-T2, CCRM-C06-T3, CCRM-C06-T4_
- [ ] 7. CCRM-C06-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C06.json: 15 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-056, CCRM-REQ-F-057, CCRM-REQ-F-058, CCRM-REQ-F-059, CCRM-REQ-F-060, CCRM-REQ-F-061, CCRM-REQ-F-062, CCRM-REQ-F-063, CCRM-REQ-F-064, CCRM-REQ-N-002, CCRM-REQ-F-065, CCRM-REQ-N-003_
  - _Criteria: CCRM-C06-AC-01, CCRM-C06-AC-02, CCRM-C06-AC-03, CCRM-C06-AC-04, CCRM-C06-AC-05, CCRM-C06-AC-06, CCRM-C06-AC-07, CCRM-C06-AC-08, CCRM-C06-AC-09, CCRM-C06-AC-10_
  - _Golden cases: CCRM-C06-GD-01, CCRM-C06-GD-02, CCRM-C06-GD-03, CCRM-C06-GD-04, CCRM-C06-GD-05, CCRM-C06-GD-06, CCRM-C06-GD-07, CCRM-C06-GD-08, CCRM-C06-GD-09, CCRM-C06-GD-10, CCRM-C06-GD-11, CCRM-C06-GD-12, CCRM-C06-GD-13, CCRM-C06-GD-14, CCRM-C06-GD-15_
  - _After: CCRM-C06-T1, CCRM-C06-T2, CCRM-C06-T3, CCRM-C06-T4, CCRM-C06-T5, CCRM-C06-T6_
- [ ] 8. CCRM-C06-T8 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-056, CCRM-REQ-F-057, CCRM-REQ-F-058, CCRM-REQ-F-059, CCRM-REQ-F-060, CCRM-REQ-F-061, CCRM-REQ-F-062, CCRM-REQ-F-063, CCRM-REQ-F-064, CCRM-REQ-N-002, CCRM-REQ-F-065, CCRM-REQ-N-003_
  - _After: CCRM-C06-T1, CCRM-C06-T2, CCRM-C06-T3, CCRM-C06-T4, CCRM-C06-T5, CCRM-C06-T6_
