# Implementation plan: Leave the card update screen (CCRM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 42 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] 1. CCRM-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-097, CCRM-REQ-F-098, CCRM-REQ-F-099_
- [ ] 2. CCRM-C09-T2 [api] Build the services behind the screens
  - CCRM-BR-120: When navigating back to the card list, remove the selected account and card number from the navigation context passed to it.
  - _Requirements: CCRM-REQ-F-099_
  - _Rules: CCRM-BR-120_
  - _After: CCRM-C09-T1_
- [ ] 3. CCRM-C09-T3 [ui-modernization] Build the screen Update card (S-CARD-UPDATE)
  - To the prototype: ui-reference/index.html#/S-CARD-UPDATE.
  - link "Back to card list"
  - _Requirements: CCRM-REQ-F-097, CCRM-REQ-F-098, CCRM-REQ-F-099_
  - _Rules: CCRM-BR-118, CCRM-BR-119, CCRM-BR-120_
  - _After: CCRM-C09-T2_
- [ ] 4. CCRM-C09-T4 [test-generation] Write a test for every acceptance criterion
  - 1 acceptance criteria, each a test named by its ID.
  - _Requirements: CCRM-REQ-F-097, CCRM-REQ-F-098, CCRM-REQ-F-099_
  - _Criteria: CCRM-C09-AC-01_
  - _After: CCRM-C09-T1, CCRM-C09-T2, CCRM-C09-T3_
- [ ] 5. CCRM-C09-T5 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-097, CCRM-REQ-F-098, CCRM-REQ-F-099_
  - _After: CCRM-C09-T1, CCRM-C09-T2, CCRM-C09-T3_
