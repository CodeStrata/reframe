# Implementation plan: Start over after an update (CCRM-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 46 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] 1. CCRM-C13-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-118, CCRM-REQ-F-119_
- [ ] 2. CCRM-C13-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-118, CCRM-REQ-F-119_
  - _Rules: CCRM-BR-140, CCRM-BR-141_
  - _After: CCRM-C13-T1_
- [ ] 3. CCRM-C13-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-118, CCRM-REQ-F-119_
  - _Rules: CCRM-BR-140, CCRM-BR-141_
  - _After: CCRM-C13-T1, CCRM-C13-T2_
- [ ] 4. CCRM-C13-T4 [ui-modernization] Build the screen Update card (S-CARD-UPDATE)
  - To the prototype: ui-reference/index.html#/S-CARD-UPDATE.
  - button "Update another card"
  - link "Back to card list"
  - _Requirements: CCRM-REQ-F-118, CCRM-REQ-F-119_
  - _Rules: CCRM-BR-140, CCRM-BR-141_
  - _After: CCRM-C13-T2, CCRM-C13-T3_
- [ ] 5. CCRM-C13-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C13.json: 2 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-118, CCRM-REQ-F-119_
  - _Criteria: CCRM-C13-AC-01, CCRM-C13-AC-02_
  - _Golden cases: CCRM-C13-GD-01, CCRM-C13-GD-02_
  - _After: CCRM-C13-T1, CCRM-C13-T2, CCRM-C13-T3, CCRM-C13-T4_
- [ ] 6. CCRM-C13-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-118, CCRM-REQ-F-119_
  - _After: CCRM-C13-T1, CCRM-C13-T2, CCRM-C13-T3, CCRM-C13-T4_
