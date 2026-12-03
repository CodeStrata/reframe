# Implementation plan: Select a card to view or update (CCRM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 38 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] 1. CCRM-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037, CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040, CCRM-REQ-F-041_
- [ ] 2. CCRM-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037, CCRM-REQ-F-038, CCRM-REQ-F-040_
  - _Rules: CCRM-BR-038, CCRM-BR-039, CCRM-BR-040, CCRM-BR-041, CCRM-BR-042, CCRM-BR-044_
  - _After: CCRM-C03-T1_
- [ ] 3. CCRM-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-039_
  - _Rules: CCRM-BR-043_
  - _After: CCRM-C03-T1_
- [ ] 4. CCRM-C03-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037, CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040_
  - _Rules: CCRM-BR-038, CCRM-BR-039, CCRM-BR-040, CCRM-BR-041, CCRM-BR-042, CCRM-BR-043, CCRM-BR-044_
  - _After: CCRM-C03-T1, CCRM-C03-T2, CCRM-C03-T3_
- [ ] 5. CCRM-C03-T5 [ui-modernization] Build the screen Credit cards (S-CARD-LIST)
  - To the prototype: ui-reference/index.html#/S-CARD-LIST.
  - button "Apply filter"
  - message "Filter error"
  - button "View"
  - button "Edit"
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037, CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040, CCRM-REQ-F-041_
  - _Rules: CCRM-BR-038, CCRM-BR-039, CCRM-BR-040, CCRM-BR-041, CCRM-BR-042, CCRM-BR-043, CCRM-BR-044, CCRM-BR-045_
  - _After: CCRM-C03-T2, CCRM-C03-T3, CCRM-C03-T4_
- [ ] 6. CCRM-C03-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C03.json: 13 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037, CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040, CCRM-REQ-F-041_
  - _Criteria: CCRM-C03-AC-01, CCRM-C03-AC-02, CCRM-C03-AC-03, CCRM-C03-AC-04, CCRM-C03-AC-05, CCRM-C03-AC-06, CCRM-C03-AC-07, CCRM-C03-AC-08_
  - _Golden cases: CCRM-C03-GD-01, CCRM-C03-GD-02, CCRM-C03-GD-03, CCRM-C03-GD-04, CCRM-C03-GD-05, CCRM-C03-GD-06, CCRM-C03-GD-07, CCRM-C03-GD-08, CCRM-C03-GD-09, CCRM-C03-GD-10, CCRM-C03-GD-11, CCRM-C03-GD-12, CCRM-C03-GD-13_
  - _After: CCRM-C03-T1, CCRM-C03-T2, CCRM-C03-T3, CCRM-C03-T4, CCRM-C03-T5_
- [ ] 7. CCRM-C03-T7 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037, CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040, CCRM-REQ-F-041_
  - _After: CCRM-C03-T1, CCRM-C03-T2, CCRM-C03-T3, CCRM-C03-T4, CCRM-C03-T5_
